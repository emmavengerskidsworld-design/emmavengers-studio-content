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

## Retire an animation (keeps old projects working)
Delete its line, then add `"old_id": "replacement_id"` to `tools/aliases.json`. The catalog publishes the table as `aliases`; the app also ships a copy.
A saved project that still names the old id plays the replacement.

## Renderer versions
`renderer` is computed by the generator: 1 = tracks + waves, 2 = + anchor, rgb, noise, 3 = + `glow` channel and `wipeShape` (circle, diamond, splitx, splity, clock).
Older apps skip entries that need a newer renderer, so a new feature never breaks an old phone.

## Add a transition
Add a `t(...)` line in the TRANSITIONS section of `tools/generate.py`. Channels: tx ty s sx sy rot rx ry alpha blur rgb reveal mask flash slice ghost;
extras: `mask={"shape": circle|diamond|heart|star|rect|blinds|bars|clock|diagonal, "cx", "cy"}`, `wipe=[x, y]`, `flash="#RRGGBB"`, `slices={"n", "axis"}`, `ghosts=n`.
At p = 1 the outgoing clip must be gone (the validator checks this).
