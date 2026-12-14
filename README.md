# Emmavengers Studio content

Online content for the Emmavengers Studio Android app, served free by GitHub Pages.

* Motion catalog: https://emmavengerskidsworld-design.github.io/emmavengers-studio-content/motions/catalog.json
* Motion presets: `motions/presets/<id>.json` (format 1, see `motions/schema.json`)
* Transitions: `motions/transitions/<id>.json` (kind "transition", listed under `transitions` in the same catalog)
* `app-bundle/builtin.json`: the small offline set the app ships inside the APK (generated; copied into the app project by the app build notes)

All motions here are original work made for Emmanuel's Emmavengers Studio.

## How the animation library works
The app has **one animation library**: the offline core (in the APK) plus everything in `catalog.json`. The Animations sheet shows them as one list
(In / Out / Combo tabs, category chips for browsing, and a search box that searches the whole library: names, tags, synonyms and categories).
Entries that are not on the phone yet show a cloud icon and download when tapped. The app refreshes the catalog (with ETag) whenever the sheet opens.
Out reuses the In list played backwards; Combo (loops, Ken Burns) replaces In and Out for the clip.

## Add a batch of animations (no app update needed)
1. Copy `tools/batches/002_online_batch.py` to `tools/batches/NNN_name.py` (next number). Set `ADDED` and `CORE = False`.
2. Add `m(...)` lines. Look at the neighbours for the style: `tracks` are keyframes `[t, value, ease]`, `waves` loop, `tags` + `keywords` feed the search.
   Use one of the categories in `IN_CATS` / `COMBO_CATS` (in `tools/generate.py`) or add a new one there.
3. `python3 tools/generate.py && python3 tools/validate.py`. The validator checks the format, the safety limits, that In motions end at rest, that every
   alias target exists **and that no new animation looks like an existing one** (`tools/distinct.py`: it renders every motion with a Python copy of the engine).
   `python3 tools/distinct.py --report` lists the closest pairs.
4. Review `motions/catalog.json` (version goes up by itself), commit, push. Phones pick the batch up the next time they open the Animations sheet.

`CORE = True` additionally bundles a motion into the next APK build as an offline fallback (regenerates `app-bundle/builtin.json`). Keep the core small.

## Effect animations (renderer 4)
Effects are small layered scenes described as data, so new ones arrive online like any motion. One preset = keyframed `tracks`/`waves`
(the simple channels plus effect channels: swirl ripple pinch wave zoomblur glitch scan dissolve sweep tint gray bloom curl mask frame clone cloneA
curtain flare hole smoke rainbow vignette leak) and an `fx` block with the building blocks:
* `split`: the picture as pieces (`grid`, `zag` rip, `shards`, `pie`), `stagger` (order + spread) and `piece` tracks (3D flips, bursts, jitter, spin)
* `clones`: echoes, trails, radial copies, twins, fans; `mask`: circle, diamond, star, heart, hexagon, rounded (+ coloured frame)
* `curl`: page curl; `particles`: procedural sparkles, stars, hearts, confetti, balloons, petals, smoke, drops, bubbles, flowers, rings
* `overlay`: curtains, flare, light rays, black hole, smoke, rainbow, vignette, light leak
Kinds: `in`, `out` (authored from rest to gone, listed in the Out tab only) and `combo`. Extra fields: `dur` (default length in ms), `trending`, `targets`.
Write them in a batch with `fx(...)`, `P(...)` (particles) and `O(...)` (overlays); see `tools/batches/003_effects.py`.

The app draws effects with `fx.glsl` (in the app project, copied to `tools/shader/`). The tools render that same shader headless
(`tools/fx_engine.py` builds the scene, `tools/fx_render.py` draws it with Mesa GLES2 over EGL; needs `pip install PyOpenGL pillow numpy` and the Mesa EGL libraries).
`generate.py` writes an **animated thumbnail** per effect: `motions/thumbs/<id>.webp`, a sprite sheet of 24 frames (6 per row, 112 px, played at 15 fps),
listed as `thumb` in the catalog with its sha256; core effects are also copied to `app-bundle/thumbs/` for the APK.
`validate.py` also checks the `fx` block, that an In effect ends (and an Out effect starts) on the untouched picture, thumbnails, and
**that no two effects look alike** in each tab (`tools/fx_distinct.py --report` lists the closest pairs; In effects played backwards count in the Out tab).
An effect may never reuse the id of a simple motion.

## Retire an animation (keeps old projects working)
Delete its line, then add `"old_id": "replacement_id"` to `tools/aliases.json`. The catalog publishes the table as `aliases`; the app also ships a copy.
A saved project that still names the old id plays the replacement.

## Renderer versions
`renderer` is computed by the generator: 1 = tracks + waves, 2 = + anchor, rgb, noise, 3 = + `glow` channel and `wipeShape` (circle, diamond, splitx, splity, clock), 4 = effect animations (fx block, effect channels, `out` kind).
Older apps skip entries that need a newer renderer, so a new feature never breaks an old phone.

## Add a transition
Add a `t(...)` line in the TRANSITIONS section of `tools/generate.py`. Channels: tx ty s sx sy rot rx ry alpha blur rgb reveal mask flash slice ghost;
extras: `mask={"shape": circle|diamond|heart|star|rect|blinds|bars|clock|diagonal, "cx", "cy"}`, `wipe=[x, y]`, `flash="#RRGGBB"`, `slices={"n", "axis"}`, `ghosts=n`.
At p = 1 the outgoing clip must be gone (the validator checks this).

## Text templates
* Catalog: text-templates/catalog.json (schema 1, templates inline - they are tiny). The app reads it from the same site as the motions and
  merges it with its bundled starter set (app-bundle/text-templates.json -> app resources/text-templates/builtin.json).
* Edit tools/text_templates.py (one T(...) per template), then: python3 tools/text_templates.py. It validates ids, categories, colours
  (#rrggbb / #rrggbbaa), fonts and animation ids (read from the app project next to this repo), limits, and that no two templates look alike.
  The catalog version goes up by itself when the content changes. A template needing a newer app sets minSchema; older apps skip it.

## Sound FX (online library)
* Catalog: sounds/catalog.json (schema 1, version goes up by itself when the content changes) + sounds/audio/<id>.m4a, each listed with bytes and sha256 (the app checks it before caching).
* 128 real CC0 recordings (ids ol_*) in the app's 8 categories, on top of the 50 ce_* sounds bundled in the APK; never the same recording or name twice.
* Licences and provenance: sounds/LICENSES.md. Pipeline: tools/sounds/ (curate.py -> pick.py -> process2.py QA -> simcheck.py duplicate check -> publish.py). curate.py reads the Freesound key from the app project's local.properties and never prints it.

## Renderer 6
Glass cracks (prop kind cracks), cube faces / lit edge bevels (prop kind cube) and glass piece rims (piece.rim). Apps with RENDERER < 6 skip those catalog entries and keep their bundled copy.

## Renderer 7
Particles can be upright (no random base rotation; spin still applies) and stretched (height x 0.2-12: a stretched soft dot is a rain streak). Apps with RENDERER < 7 skip those catalog entries.

## Transition engine v2 (renderer 2, app TransCodec.RENDERER = 2)
Write them with t2(...) in generate.py (the generator sets renderer itself: 2 when a transition uses any v2 feature). Apps with renderer 1 (v0.7.5) skip them.
* tiles: {"cols", "rows" (1-16), "order": index|reverse|lr|rl|tb|bt|diag|center|edges|random, "spread" (0-0.95), "seed", "alt": [channels mirrored on odd tiles],
  "tracks": tx ty sx sy s rot rx ry alpha} - every tile is animated about its own centre (3D flips with perspective, drops, spins, strips). At p = 1 every tile must be gone.
* new mask shapes: hexagon, triangle, cross, checker, dots (halftone; travels along wipe), radial (pinwheel wedges), rings, bubbles (seeded), zigzag and wave
  (edge wipes along wipe); mask extras n (count, 0-24), amp (edge depth, 0-0.25 of the short side), spin (degrees at the end), invert (A stays inside a shrinking shape).
* new channels: sweep (gleam band across A, colour sweepColor), kx (skew), gray (desaturate), pixel (mosaic).
* Geometry lives in tools/trans_geom.py and the app's TransGeom.kt; tools/trans_golden.py writes the parity golden the app's TransV2Test checks.
  tools/trans_render.py draws previews and fails validate.py when a transition of the newest batch looks like any other.
