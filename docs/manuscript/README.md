# What one observation changes

The [observed exercise](02_binary_inference.md) and [future experiment](02b_future_readings.md)
use the same sensor to ask different questions. Read [the abstract](00_abstract.md),
[study materials](01_materials.md), [verification](03_verification.md), [limits](04_limits.md)
and [references](99_references.md) for context.

The [cover](figures/cover.png) is followed by four visual abstracts in the
order declared in [config.yaml](config.yaml).

| Page | Calculation | What to look for |
|---|---|---|
| 2 | [Joint weights](front_update.md) | The observed column determines the evidence. |
| 3 | [Variational minimum](front_minimum.md) | A fixed observation gives a posterior divergence. |
| 4 | [Future sensors](front_future.md) | A new state prior and a candidate belief play different roles. |
| 5 | [Support limits](front_support.md) | A tiny positive weight can have a finite log cost even when its reciprocal overflows. |

## Verify or regenerate figures

From the project root, run `./run.sh vfe` for the shared Julia model and the
figure-data regressions. Run `python3 scripts/binary_plates.py` for independent
analytic checks on [the input table](figures/values.csv) and source and PNG
checksums. These checks require only Julia and the Python standard library.

The [companion script](../../scripts/paper_values.jl) prints the table. From
the pinned renderer environment below, run `scripts/draw_binary.py` without
arguments to compare new image bytes with this edition. Use `--write` only
when refreshing the checked-in data, images and [manifest](figures/hashes.json).
Different plotting-library versions can produce different image bytes.

## Render and verify

Start in a clean, disposable checkout. The render writes beneath `output/`.
Use Git, Julia, uv, Node.js with npm, Pandoc, pandoc-crossref, XeLaTeX,
BibTeX and the [Template LaTeX dependencies](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/startup-and-setup.md).

```bash
slug=Parr_et_al_2022_ActInf_Textbook
source_root="$(pwd -P)"
revision="$(git rev-parse HEAD)"
renderer_checkout="$(mktemp -d)/template"
git init -q "$renderer_checkout"
git -C "$renderer_checkout" remote add origin https://github.com/docxology/template.git
git -C "$renderer_checkout" fetch --depth=1 --filter=blob:none origin 87704feae0a4490ef7dad9c931d268e8c30273c2
git -C "$renderer_checkout" sparse-checkout set docs infrastructure scripts projects
git -C "$renderer_checkout" checkout --detach FETCH_HEAD
cd "$renderer_checkout"
uv sync --locked
npm ci --ignore-scripts --no-audit --no-fund
mkdir -p projects/working
source_checkout="$renderer_checkout/projects/working/$slug"
git clone --no-checkout --no-hardlinks "$source_root" "$source_checkout"
git -C "$source_checkout" checkout --detach "$revision"
.venv/bin/python "$source_checkout/scripts/draw_binary.py"
.venv/bin/python "$source_checkout/scripts/paper.py" stage
uv run --no-sync python scripts/pipeline/stage_03_render.py --project "working/$slug"
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project "working/$slug"
.venv/bin/python "$source_checkout/scripts/paper.py" verify
```

The staged project in `$source_checkout` contains the assembled PDF at
`output/pdf/${slug}_combined.pdf`, the HTML reader at `output/web/index.html`
and the validation and provenance records under `output/reports/`.

## Reading the equations offline

The renderer installs local math assets beneath its project directory. Stage
the committed revision inside the template checkout as shown above. A
symbolic link to a source directory outside that checkout fails the asset
path check. Keep the full `output/web/` directory together. Serve it on the loopback
interface to load the locally bundled MathJax scripts and fonts, then open
[the local edition](http://127.0.0.1:8000/) in a browser.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$source_checkout/output/web"
```

The PDF and HTML use the same numbered displays. To cite a particular
formula, use the stable `eq:` identifier on its Markdown display. The
printed number can change when a section moves.
