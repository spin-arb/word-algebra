"""Render the admitted library records and build the GitHub Pages site."""
import argparse
import csv
from dataclasses import dataclass
from html import escape
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import tomllib
from urllib.parse import quote, urlsplit

from record_math import typeset


SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
STAGE = SITE / "_stage"
DOCS = STAGE / "docs"
GITHUB = "https://github.com/spin-arb/word-algebra"
MANIFEST = tomllib.loads((SITE / "public.toml").read_text())
CONFIG = (ROOT / "zensical.toml").read_text()
SITE_PREFIX = urlsplit(tomllib.loads(CONFIG)["project"]["site_url"]).path
SOURCE_FILE = re.compile(r"(?:library|research)/[a-zA-Z0-9_./-]+")
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(([^)\s]+)\)")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


@dataclass
class Record:
    path: str
    page: str
    title: str
    meta: dict
    body: str
    version: str | None


def checked_path(path, prefix):
    local = PurePosixPath(path)
    if local.parts[:1] != (prefix,) or ".." in local.parts:
        raise ValueError(f"Outside the {prefix} publication boundary: {path}")
    candidate = ROOT / path
    if not candidate.is_file() or candidate.resolve() != candidate:
        raise ValueError(f"Expected a regular repository file: {path}")
    return candidate


def load_record(path, page, version):
    text = checked_path(path, "library").read_text()
    match = re.search(r"(?ms)^(?:\+\+\+|```toml)\n(.*?)\n(?:\+\+\+|```)[ \t]*$", text)
    if not match:
        raise ValueError(f"No TOML metadata in {path}")
    meta = tomllib.loads(match[1])
    for key in ("id", "kind", "notation", "standing", "statement", "hypotheses", "sources", "dependencies"):
        if key not in meta:
            raise ValueError(f"Missing {key} in {path}")
    body = (text[:match.start()] + text[match.end():]).strip()
    if re.search(r"<(?:[A-Za-z][A-Za-z0-9]*(?=[\s/>])|!--)", body):
        raise ValueError(f"Raw HTML requires a publication review in {path}")
    title, rest = body.split("\n", 1)
    if not title.startswith("# "):
        raise ValueError(f"Expected a title in {path}")
    return Record(path, page, title[2:], meta, rest.lstrip(), version)


def read_catalogue():
    records, canonical, concepts = {}, {}, {}
    for entry in MANIFEST["concept"]:
        slug = entry["slug"]
        paths = entry["records"]
        versions = entry.get("versions", [None])
        if not SLUG.fullmatch(slug) or slug in concepts or slug in {"index", "sources"}:
            raise ValueError(f"Invalid or repeated concept route: {slug}")
        family = []
        for path, version in zip(paths, versions, strict=True):
            if path in records or (version and not SLUG.fullmatch(version)):
                raise ValueError(f"Invalid or repeated record: {path}")
            page = f"{slug}/{version}.md" if version else f"{slug}.md"
            record = load_record(path, page, version)
            family.append(record)
            records[path] = record
            previous = canonical.setdefault(record.meta["id"], slug)
            if previous != slug:
                raise ValueError(f"Shared identifier {record.meta['id']} needs a single concept")
        if len({r.meta["id"] for r in family}) != 1 or len({r.page for r in family}) != len(family):
            raise ValueError(f"Expected one identifier and distinct versions for {slug}")
        concepts[slug] = (entry, family)
    return records, canonical, concepts


RECORDS, CANONICAL, CONCEPTS = read_catalogue()
EVIDENCE = dict.fromkeys(MANIFEST["evidence"]["files"], "")
EVIDENCE.update(MANIFEST["evidence"].get("sections", {}))
for evidence in EVIDENCE:
    checked_path(evidence, "research")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def blob(path, fragment=""):
    pin = git("log", "-1", "--format=%H", "--", path)
    if not pin:
        raise ValueError(f"Cannot pin {path}. Commit it before adding a public link.")
    return f"{GITHUB}/blob/{pin}/{quote(path)}" + (f"#{fragment}" if fragment else "")


def relative(page, destination):
    return posixpath.relpath(destination, posixpath.dirname(page) or ".")


def html_url(destination, fragment=""):
    return SITE_PREFIX + destination.removesuffix(".md") + "/" + (f"#{fragment}" if fragment else "")


def public_target(path, page, fragment=""):
    path = path.rstrip("/")
    if path in RECORDS:
        destination = relative(page, RECORDS[path].page)
    elif path in EVIDENCE:
        return blob(path, EVIDENCE[path] or fragment)
    else:
        children = [record for name, record in RECORDS.items() if name.startswith(path + "/")]
        if len(children) != 1:
            return None
        destination = relative(page, children[0].page)
    return destination + (f"#{fragment}" if fragment else "")


def rewrite_links(body, record):
    def replace(match):
        image, label, raw = match.groups()
        target = urlsplit(raw)
        if not target.path and not target.netloc and not target.scheme:
            return match[0]
        if target.scheme == "https" and raw in MANIFEST.get("external_links", []) and not image:
            return match[0]
        if target.scheme or target.netloc or image:
            raise ValueError(f"Unreviewed external link or image in {record.path}: {raw}")
        path = posixpath.normpath(posixpath.join(posixpath.dirname(record.path), target.path))
        mapped = public_target(path, record.page, target.fragment)
        if mapped:
            return f"[{label}]({mapped})"
        if path.startswith(("research/", "library/")):
            return label
        raise ValueError(f"Link outside the mathematical publication boundary in {record.path}: {raw}")

    return LINK.sub(replace, body)


def format_metadata(value, page):
    def path_link(match):
        target = public_target(match[0], page)
        if not target:
            return escape(match[0])
        if not urlsplit(target).scheme:
            location, _, fragment = target.partition("#")
            destination = posixpath.normpath(posixpath.join(posixpath.dirname(page), location))
            target = html_url(destination, fragment)
        return f'<a href="{escape(target)}">{escape(match[0])}</a>'

    if isinstance(value, list):
        return "<ul>" + "".join(f"<li>{format_metadata(item, page)}</li>" for item in value) + "</ul>"
    if isinstance(value, dict):
        return "<dl>" + "".join(
            f"<dt>{escape(key)}</dt><dd>{format_metadata(item, page)}</dd>" for key, item in value.items()
        ) + "</dl>"
    value = str(value)
    if value in CANONICAL:
        link = html_url(CANONICAL[value] + ".md")
        return f'<a href="{escape(link)}">{escape(value)}</a>'
    result, end = [], 0
    for match in SOURCE_FILE.finditer(value):
        result.extend((escape(value[end:match.start()]), path_link(match)))
        end = match.end()
    return "".join(result) + escape(value[end:])


def heading_link(label, page, target):
    return f"[{label}]({relative(page, target)})"


def relations(slug, record):
    entry, _ = CONCEPTS[slug]
    links = dict(entry.get("related", {}))
    dependencies = record.meta["dependencies"] if record else []
    for value in dependencies if isinstance(dependencies, list) else [dependencies]:
        match = SOURCE_FILE.search(value)
        if match and match[0] in RECORDS:
            key = CANONICAL[RECORDS[match[0]].meta["id"]]
        else:
            key = CANONICAL.get(value.split(" (", 1)[0])
        if key and key != slug:
            links.setdefault(key, CONCEPTS[key][0]["label"])
    page = record.page if record else f"{slug}.md"
    return "".join(
        f"- {heading_link(label, page, target + '.md')}\n" for target, label in links.items()
    )


def normalise_lists(body):
    """Bridge CommonMark's compact and Python Markdown's four-space sublists."""
    marker = re.compile(r"^( *)(?:[-+*]|\d+\.) ")
    lines = []
    in_list = False
    previous_marker = None
    for line in body.splitlines():
        item = marker.match(line)
        if item and len(item[1]) < 4:
            depth = 4 if item[1] else 0
            if not depth:
                in_list = True
            line = " " * depth + line.lstrip()
            if lines and lines[-1] and previous_marker != depth:
                lines.append("")
            previous_marker = depth
        elif line and in_list and 2 <= len(line) - len(line.lstrip()) < 4:
            line = "    " + line.lstrip()
            previous_marker = None
        elif line:
            in_list = False
            previous_marker = None
        lines.append(line)
    return "\n".join(lines)


def normalise_tables(body):
    # A compact |name| in a data row is an absolute value or a cardinality.
    def row(match):
        return re.sub(r"(?<!\\)\|([A-Za-z][A-Za-z_0-9]*)\|", r"\\|\1\\|", match[0])

    return re.sub(r"(?m)^\|.*\|$", row, body)


def write_record(slug, record):
    labels = {
        "id": "Library identifier", "kind": "Record type", "notation": "Notation",
        "standing": "Standing", "statement": "Statement", "hypotheses": "Hypotheses",
        "sources": "Source locators", "dependencies": "Dependencies", "evidence": "Evidence locators",
    }
    if record.version:
        provenance = MANIFEST["provenance"][record.version]
        group = heading_link(CONCEPTS[slug][0]["label"], record.page, f"{slug}.md")
        intro = f"{group} / {provenance['label']}\n\n"
    else:
        intro = ""
    statement = format_metadata(record.meta["statement"], record.page)
    standing = format_metadata(record.meta["standing"], record.page)
    result = [
        f"# {record.title}\n\n{intro}",
        '<div class="record-statement">\n'
        f"<p>{statement}</p>\n<p class=\"record-standing\"><strong>Standing</strong> {standing}</p>\n</div>\n\n",
        normalise_lists(typeset(normalise_tables(rewrite_links(record.body, record)))).rstrip() + "\n\n",
        "## Record details\n\n<dl class=\"record-meta\">\n",
    ]
    for key, value in record.meta.items():
        if key not in {"statement", "standing"}:
            result.append(f"<dt>{escape(labels.get(key, key))}</dt><dd>{format_metadata(value, record.page)}</dd>\n")
    review = MANIFEST["review"].get(record.path, MANIFEST["review"]["default"])
    result.append(f"<dt>Second reading</dt><dd>{escape(review)}</dd>\n</dl>\n\n")
    result.append(f"[Library file at its recorded revision]({blob(record.path)})")
    if record.version:
        result.append(f" · [Integration #{provenance['integration']}]({GITHUB}/pull/{provenance['integration']})")
    result.append(" · " + heading_link("Sources and standing", record.page, "sources.md") + "\n\n")

    context_paths = [record.path, str(record.meta.get("evidence", "")), str(record.meta["dependencies"]), record.body]
    evidence_dirs = {
        m[0].rstrip("/") if m[0].endswith("/") else posixpath.dirname(m[0])
        for context in context_paths for m in SOURCE_FILE.finditer(context) if m[0].startswith("research/")
    }
    if record.version:
        evidence_dirs.update(
            posixpath.dirname(path) for path in EVIDENCE
            if f"/{record.version.removesuffix('-investigation')}/" in path
        )
    witnesses = [path for path in EVIDENCE if posixpath.dirname(path) in evidence_dirs]
    if witnesses:
        result.extend(("## Computational realisations and evidence\n\n", "".join(
            f"- [{posixpath.basename(path)}]({blob(path, EVIDENCE[path])})\n" for path in witnesses
        ), "\n"))

    related = relations(slug, record)
    if related:
        result.extend(("## Read alongside\n\n", related))

    path = DOCS / record.page
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(result))


def write_family(slug, entry, family):
    page = f"{slug}.md"
    lines = [f"# {entry['label']}\n",
             f"Library identifier **{family[0].meta['id']}**. Read either investigation directly.\n"]
    for record in family:
        provenance = MANIFEST["provenance"][record.version]
        label = provenance["label"]
        lines.append(f"## {heading_link(label, page, record.page)}\n")
        lines.append(f"[Integration #{provenance['integration']}]({GITHUB}/pull/{provenance['integration']}) · "
                     + MANIFEST["review"].get(record.path, MANIFEST["review"]["default"]) + "\n")
    comparisons = entry.get("comparisons", [])
    if comparisons:
        lines.append("## Comparing the records\n")
        for comparison in comparisons:
            references = " · ".join(
                heading_link(link["label"], page, link["target"]) for link in comparison["links"]
            )
            lines.append(f"**{comparison['label']}**\n\n{references}\n")
    related = relations(slug, None)
    if related:
        lines.append("## Read alongside\n")
        lines.append(related)
    (DOCS / page).write_text("\n".join(lines))


def bibliography():
    with (ROOT / "sources/registry.tsv").open() as file:
        editions = list(csv.DictReader(file, delimiter="\t"))
    with (ROOT / "sources/representations.tsv").open() as file:
        representations = {row["id"]: row for row in csv.DictReader(file, delimiter="\t")}
    identifiers = {"cow": "cow-ch1-ms", "acow": "acow-ms", "appcw": "appcw-ms"}
    descriptions = {
        "cow": "Author-hosted chapter 1, PostScript dated 11 March 1998",
        "acow": "Pre-publication manuscript dated 30 May 2001",
        "appcw": "Pre-publication manuscript dated 23 June 2004",
    }
    sections = []
    for row in editions:
        key = row["id"]
        if key not in identifiers:
            continue
        representation = representations[identifiers[key]]
        sections.append(
            f"## {row['title']}\n\n"
            f"**Published work** · {row['author']}. {row['edition']}. "
            f"ISBN {row['print_isbn13']}. [Publisher DOI](https://doi.org/{row['ebook_doi']})\n\n"
            f"**Representation cited** · {descriptions[key]}. "
            f"Registry identifier `{representation['id']}`.\n\n"
            f"SHA-256 `{representation['sha256']}`.\n"
        )
    return "\n".join(sections)


def assets():
    vendor = DOCS / "assets/vendor"
    katex = SITE / "node_modules/katex"
    serif = SITE / "node_modules/@fontsource-variable/source-serif-4"
    for package in (katex, serif):
        if not package.is_dir():
            raise SystemExit("Install the locked assets with npm ci --prefix website --ignore-scripts.")
    vendor.mkdir()
    for name in ("katex.min.css", "katex.min.js"):
        shutil.copyfile(katex / "dist" / name, vendor / name)
    shutil.copytree(katex / "dist/fonts", vendor / "fonts")
    shutil.copyfile(katex / "LICENSE", vendor / "KaTeX-LICENSE.txt")
    shutil.copyfile(serif / "LICENSE", vendor / "Source-Serif-LICENSE.txt")
    for style in ("normal", "italic"):
        name = f"source-serif-4-latin-wght-{style}.woff2"
        shutil.copyfile(serif / "files" / name, vendor / name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate-only", action="store_true")
    args = parser.parse_args()
    if STAGE.exists():
        shutil.rmtree(STAGE)
    DOCS.mkdir(parents=True)
    shutil.copytree(SITE / "docs/assets", DOCS / "assets")
    shutil.copyfile(SITE / "docs/index.md", DOCS / "index.md")
    (DOCS / "sources.md").write_text((SITE / "docs/sources.md").read_text().replace("{{ editions }}", bibliography()))
    assets()

    nav = [("Word algebra", "index.md")]
    for slug, (entry, family) in CONCEPTS.items():
        nav.append((entry["label"], f"{slug}.md"))
        if len(family) > 1:
            write_family(slug, entry, family)
        for record in family:
            write_record(slug, record)
    nav.append(("Sources and standing", "sources.md"))
    nav_toml = ",\n".join(f"  {{{json.dumps(label)} = {json.dumps(page)}}}" for label, page in nav)
    config = CONFIG.replace("[project]\n", f"[project]\nnav = [\n{nav_toml}\n]\n", 1)
    (STAGE / "zensical.toml").write_text(config)
    if not args.generate_only:
        subprocess.run(["zensical", "build", "-f", str(STAGE / "zensical.toml"), "--clean", "--strict"], cwd=ROOT, check=True)
        output = SITE / "_build"
        if output.exists():
            shutil.rmtree(output)
        (STAGE / "public").rename(output)


if __name__ == "__main__":
    main()
