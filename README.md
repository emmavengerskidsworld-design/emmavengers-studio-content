# Emmavengers Studio content

Online content for the Emmavengers Studio Android app, served free by GitHub Pages.

* Motion catalog: https://emmavengerskidsworld-design.github.io/emmavengers-studio-content/motions/catalog.json
* Presets: `motions/presets/<id>.json` (format 1, see `motions/schema.json`)

All motions here are original work made for Emmavengers Studio.

## Add a motion
1. Add one line in `tools/generate.py` (or drop a hand-written `motions/presets/<id>.json`).
2. `python3 tools/generate.py && python3 tools/validate.py`
3. Commit and push. The app picks up the new catalog on its next refresh (it uses ETag, so unchanged catalogs cost nothing).

Rules: ids are `a-z0-9_-`; "in" presets must end at rest (u = 1); waves in "in" presets must fade out;
use `"renderer": 2` (or higher) for features newer apps need (anchor, rgb, noise) - older apps skip those.
