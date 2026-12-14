# Emmavengers Studio content

Online content for the Emmavengers Studio Android app, served free by GitHub Pages.

* Motion catalog: https://emmavengerskidsworld-design.github.io/emmavengers-studio-content/motions/catalog.json
* Motion presets: `motions/presets/<id>.json` (format 1, see `motions/schema.json`)
* Transitions: `motions/transitions/<id>.json` (kind "transition", listed under `transitions` in the same catalog)
* Video effects (the Effects track): `motions/vfx/<id>.json`, listed under `videoEffects` in the same catalog (see "Video effects" below)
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
* Catalog: sounds/catalog.json (schema 1, version goes up by itself when the content changes; now 5) + sounds/audio/<id>.m4a, each listed with bytes and sha256 (the app checks it before caching).
* 311 online sounds in 13 categories: 306 real CC0 recordings (ids ol_*) in 12 categories plus 5 Emmavengers Originals (category originals, added 2026-12-15, catalog v5: sounds made for Emmavengers with Suno on Emmanuel's Suno Pro account, owned by Emmavengers, licence Emmavengers-Original, not CC0; see sounds/LICENSES.md), on top of the 50 ce_* sounds bundled in the APK; never the same recording or name twice. Batch 1-2 = 128 sounds in 8 categories; batch 3 (2026-12-14) = +176 and 4 new categories: impact, game, magic, animals. Apps older than batch 3 (and any app that does not know the originals category or its licence) skip entries whose category or licence they do not know (they keep working, they just do not list those sounds).
* Licences and provenance: sounds/LICENSES.md. Used Freesound IDs / uploaders / packs: tools/sounds/used.json (the no-repeat ledger).

### Sound FX weekly batch (tools/sfx_batch.py)
One command per stage, state in /workspace/sfx-work/batchNNN (SFX_WORK), Freesound key read from the app project's local.properties (SFX_APP_REPO) inside the script only: sent as an Authorization header, never printed, logged or written.
1. Write tools/sounds/batches/batchNNN.py: slots (final name, category, "alt query|alt query", min s, max s, electronic_ok). New categories also need Sfx.kt CATEGORIES, SfxPanel.catLabel and strings.xml in the app.
2. python3 tools/sfx_batch.py ledger            rebuild used.json from the app index + the published catalog.
3. python3 tools/sfx_batch.py curate NNN        Freesound search (CC0, rated >= 4.0 with >= 3 votes, forbidden uploaders / sources / synthetic words filtered).
4. python3 tools/sfx_batch.py pick NNN --propose   proposals (title must name the thing; uploader, pack and used-ID caps). A HUMAN reads title / tags / description and writes tools/sounds/batches/batchNNN_review.json: {slot: {id, name, cat, title}} (+ "_dropped": [slots]). Names must say what you hear (a "Donkey Bray" that is a sneeze becomes "Donkey Sneeze"); imitations, AI voices, gore and mislabelled files are dropped.
5. python3 tools/sfx_batch.py pick NNN && screen NNN   locks the reviewed IDs (caps re-checked) and re-reads each full Freesound description for forbidden sources / AI / extra restrictions.
6. python3 tools/sfx_batch.py process NNN       previews -> trim -> -16 LUFS max-momentary (ambience -20 LUFS, 6 s) with <= 6 dB look-ahead limiting -> AAC 96 kbps mono; refused: clipped source, near-pure tone, mostly silent, too quiet (< -23 LUFS after limiting), wrong duration, true peak > -1 dBTP.
7. python3 tools/sfx_batch.py check NNN         must print PROBLEMS: 0. Names (unique, no numbers, no near-identical), provenance caps, peak / loudness / duration re-measured from the encoded files, and every new sound compared with ALL sounds (sha256 + spectrum + loudness-envelope + duration).
8. python3 tools/sfx_batch.py publish NNN       re-runs check, copies audio, extends catalog.json (version + 1), LICENSES.md, used.json, qa_batchNNN.json.
9. python3 tools/sfx_batch.py reel NNN          75 s preview reel + order list. Then copy the catalog into the app's test resources (app/src/test/resources/sfx/online_catalog.json) and run the app unit tests.
Rules a batch must keep: CC0 only; no Pixabay / BBC / Zapsplat / Sonniss / Mixkit (uploader names containing zapsplat are blocked); no AI-generated content; IDs under "banned" in tools/sounds/used.json (sounds removed for licensing or quality reasons) are never picked again and survive a ledger rebuild; every Freesound ID used once ever; <= 3 sounds per uploader over the whole library, 2 per category, 2 per batch; <= 1 per Freesound pack per category.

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

## Video effects (the Effects track, Effects 2.0)
Whole-frame GLSL effects drawn over the finished video (the purple Effects track). Sources live in `vfx/`:
* `vfx/effects/<id>.glsl`: one effect body defining `vec4 fx(vec2 u)` (plus helpers). It reads the picture with `src(uv)` and may use the
  head library (`vfx/head/r1.glsl`: hash, noise, fbm, hsv, blurD, blurDir, glint, cell, over, addl...), the inputs `t` (seconds), `A` (amount 0..1),
  `D` (layer length), `S` (seed), `R` (size), `ASP` and, with `fxRenderer: 2`, `uP` (p0..p3 controls), `fxColor(own)`, `fxMask(uv)`, `fxDepth(uv)`.
* `vfx/library.json`: name, category, tags (search), kids, trending rank, core (bundled in the APK), legacy (one of the original 79), rev, fxRenderer,
  kind (video | body | photo), needs (mask | pose | depth), params (`{key: p0..p3, label, min, max, default}`), optional measured cost (L/M/H).
* `vfx/revs.lock.json` (generated): the body checksum of each rev. **Changing a shader needs a higher `rev`** (generate.py refuses otherwise):
  phones then replace their copy of that effect (built-ins too, keeping the APK copy as fallback).

`python3 tools/generate.py` publishes `motions/vfx/<id>.json` (sha256 + bytes in `catalog.json` `videoEffects`, categories in
`videoEffectCategories`) and `app-bundle/vfx.json` (the core set; `tools/sync_app.py` copies it to the app's `assets/fx/effects.json`).
`python3 tools/validate.py` runs `tools/vfx_lint.py` (`--report` lists the closest pairs):
* static safety rules (`tools/vfx.py`; the app re-checks the same rules in `VfxGuard.kt` before compiling a download): no `#` lines, no own
  uniforms / varyings / samplers, no direct `texture2D` (use `src()`), no `main`, `discard`, `while`; loops only `for (int i = A; i < B; i++)`
  with number bounds (max 64 runs, 256 nested), about 160 texture reads per pixel at most, 8 KB per body
* compiles headless as GLSL ES 1.00 (the renderer-2 program, and the v0.7.8 program for fxRenderer 1), draws the same pixels twice, no black frame,
  changes the picture; **a new effect must not look like any other** (distance 0.035, relative to how much the effects change the picture)
* the published files, catalog entries and app bundle match.

Each entry carries `fxRenderer` (the effects renderer it needs): older apps skip newer entries, and apps before Effects 2.0 ignore the
whole section (schema stays 1). The app pins an online effect only after the SHA-256, its own shader guard and a compile test on the phone pass.
`tools/shader/vfx_contract.json` is the app's renderer-2 shader contract (copied from the app by generate.py; the app's VfxCatalogTest checks it).
