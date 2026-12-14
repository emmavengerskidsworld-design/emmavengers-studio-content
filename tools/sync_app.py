"""Copies what generate.py produced into the Android app project (EMMAV_APP, default ../../emmavengers-android):
  app-bundle/builtin.json          -> app/src/main/resources/motions/builtin.json
  app-bundle/text-templates.json   -> app/src/main/resources/text-templates/builtin.json
  app-bundle/thumbs/*.webp         -> app/src/main/assets/motion-thumbs/
  app-bundle/vfx.json              -> app/src/main/assets/fx/effects.json (the built-in video effects of the Effects track)
  app-bundle/vfx-thumbs/*.webp     -> app/src/main/assets/vfx-thumbs/
  motions/catalog.json, presets/, transitions/, vfx/ -> app/src/test/resources/motions/ (unit + instrumentation tests)
  tools/shader/vfx_contract.json   -> app/src/test/resources/fx/vfx_contract.json (VfxContractTest: the tools render what the app draws)
Stale generated files are removed, but APP-OWNED files whose name starts with "_" are never touched
(motion-thumbs/_sample.webp is the picture EffectThumbs and GpuEffectBenchTest draw effects on; a plain mirror deleted it in b0135a7).
Run: python3 tools/sync_app.py [--dry-run]"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
APP = os.environ.get("EMMAV_APP", os.path.join(ROOT, "..", "emmavengers-android"))
DRY = "--dry-run" in sys.argv
def app_owned(name): return name.startswith("_")
def copy(src, dst):
    if not DRY: os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copyfile(src, dst)
def mirror(src_dir, dst_dir, ext):
    want = {f for f in os.listdir(src_dir) if f.endswith(ext)}
    for f in sorted(want): copy(os.path.join(src_dir, f), os.path.join(dst_dir, f))
    gone = [f for f in os.listdir(dst_dir) if f.endswith(ext) and f not in want and not app_owned(f)] if os.path.isdir(dst_dir) else []
    for f in gone:
        print("remove stale", os.path.join(dst_dir, f))
        if not DRY: os.remove(os.path.join(dst_dir, f))
    return len(want)
main = os.path.join(APP, "app", "src", "main"); test = os.path.join(APP, "app", "src", "test", "resources", "motions")
copy(os.path.join(ROOT, "app-bundle", "builtin.json"), os.path.join(main, "resources", "motions", "builtin.json"))
copy(os.path.join(ROOT, "app-bundle", "text-templates.json"), os.path.join(main, "resources", "text-templates", "builtin.json"))
n = mirror(os.path.join(ROOT, "app-bundle", "thumbs"), os.path.join(main, "assets", "motion-thumbs"), ".webp")
copy(os.path.join(ROOT, "motions", "catalog.json"), os.path.join(test, "catalog.json"))
p = mirror(os.path.join(ROOT, "motions", "presets"), os.path.join(test, "presets"), ".json")
t = mirror(os.path.join(ROOT, "motions", "transitions"), os.path.join(test, "transitions"), ".json")
copy(os.path.join(ROOT, "app-bundle", "vfx.json"), os.path.join(main, "assets", "fx", "effects.json"))
copy(os.path.join(HERE, "shader", "vfx_contract.json"), os.path.join(APP, "app", "src", "test", "resources", "fx", "vfx_contract.json"))
v = mirror(os.path.join(ROOT, "motions", "vfx"), os.path.join(test, "vfx"), ".json")
vt = mirror(os.path.join(ROOT, "app-bundle", "vfx-thumbs"), os.path.join(main, "assets", "vfx-thumbs"), ".webp") if os.path.isdir(os.path.join(ROOT, "app-bundle", "vfx-thumbs")) else 0
sample = os.path.join(main, "assets", "motion-thumbs", "_sample.webp")
if not os.path.exists(sample): sys.exit("ERROR: " + sample + " is missing (restore it from git: the app and GpuEffectBenchTest need it)")
print(("dry run: " if DRY else "") + "synced %d thumbs, %d presets, %d transitions, %d video effects (%d thumbs) into %s" % (n, p, t, v, vt, os.path.abspath(APP)))
