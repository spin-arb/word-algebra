"""Check canonical routes, local references and the deployment boundary."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build import CONCEPTS, RECORDS, SITE  # noqa: E402


root = SITE / "_build"
prefix = "/word-algebra/"
canonical = "https://spin-arb.github.io" + prefix
expected = {"index.html", "404.html", "sources/index.html"}
expected.update(slug + "/index.html" for slug in CONCEPTS)
expected.update(record.page.removesuffix(".md") + "/index.html" for record in RECORDS.values())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.canonical = [], set(), None
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            self.ids.add(data["id"])
        if tag in {"a", "link", "script", "img"}:
            self.links.extend(data[key] for key in ("href", "src") if key in data)
        if tag == "link" and data.get("rel") == "canonical":
            self.canonical = data["href"]


pages = {path.resolve(): Page(path) for path in root.rglob("*.html")}
assert {path.relative_to(root).as_posix() for path in pages} == expected
assert not (root / "CNAME").exists()
for path in root.rglob("*"):
    assert path.relative_to(root).parts[0] not in {"research", "library", "frontier", ".github"} or path.is_dir()
    assert path.suffix not in {".pdf", ".ps", ".gz", ".toml", ".py", ".tsv", ".md"}

for path, page in pages.items():
    if path.name != "404.html":
        route = path.relative_to(root).as_posix().removesuffix("index.html")
        assert page.canonical == canonical + route, (path, page.canonical)
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            if url.netloc != "spin-arb.github.io":
                continue
        if not url.path:
            target = path
        elif url.path.startswith(prefix):
            target = root / unquote(url.path.removeprefix(prefix))
        else:
            target = path.parent / unquote(url.path)
        target = target.resolve()
        assert target.is_relative_to(root), (path, link, target)
        if target.is_dir():
            target /= "index.html"
        assert target.is_file(), (path, link, target)
        if url.fragment and target in pages:
            assert unquote(url.fragment) in pages[target].ids, (path, link)

print(f"Verified {len(pages)} public routes, canonical metadata, links, anchors and deployment boundary.")
