# Public mathematical website

Canonical URL is <https://spin-arb.github.io/word-algebra/>.

## Build and verify

From the repository root, with Node 22 and uv:

```sh
npm ci --prefix website --ignore-scripts
uv run --no-project -p 3.13 --with zensical==0.0.71 python website/build.py
python3 website/tests/check_site.py
uv run --no-project -p 3.13 --with playwright==1.56.0 playwright install chromium
CHROMIUM=bundled uv run --no-project -p 3.13 --with playwright==1.56.0 python website/tests/look.py
```

The browser check also accepts the path to an installed Chromium via
`CHROMIUM`. The deployable output is `website/_build/`. The build reads Git
history to pin outbound links, so use a full checkout. KaTeX and the reading
font are served locally. Legacy Unicode figures and expressions that are not
recognisable mechanically remain text. Records can also use native Arithmatex
with dollar math or escaped parentheses and brackets.

## Publish a record

Add its canonical library path, stable route and navigation label to
`website/public.toml` after assessing the file for public release. Keep the
argument and TOML fields in the library. The generator reads both metadata
styles already in use, converts internal links to public routes, renders the
body, and builds related links from dependencies and the manifest. Updates to
an admitted file regenerate without website-specific copy. Put records with a
shared identifier under one concept route, giving each version a durable
provenance label. The version route presents that specific original file.

Review new or changed admitted content for copyright, private source material
and operational details. Evidence links are separately allowlisted, pin GitHub
revisions and never copy the evidence into Pages. Review source URLs before
adding them to the manifest. Bibliography uses selected public fields of the
source registry. Keep published locators, manuscript locators and independent
second reading distinct; record any new review status against the exact
version it covers.

## Deployment

The workflow builds PRs that touch the site, library or bibliographical
inputs. Successful pushes on master and master dispatches publish the
validated output to `gh-pages`. In **Settings → Pages**, choose **Deploy from
a branch**, **gh-pages**, **/ (root)**, and save. Branch deployment follows the
species-calculus fixes, including the Ubuntu 24.04 runner and independent Pages
activation. The Zensical and KaTeX configuration follows both species-calculus
and knuth-fascicles. No PR previews are pushed to the production branch.
