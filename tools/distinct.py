#!/usr/bin/env python3
"""Distinctness gate: renders every In and Combo motion on a synthetic test picture with a Python port of the app engine and fails when
two animations look (almost) the same.  In: peak-weighted frame difference over 14 frames.  Combo: pose-trajectory distance (visible-amplitude
units, any loop phase).  Mirrored directions are fine: they move differently, so they pass.
Usage: python3 tools/distinct.py [--report]"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sim_engine as engine
R = os.path.join(HERE, '..', 'motions')
IN_FAIL, IN_WARN = 0.075, 0.10      # frame-difference units (0 = identical, 0.2+ = clearly different)
CO_FAIL, CO_WARN = 0.40, 0.55       # trajectory units (visible-amplitude)
H, W = 64, 36
yy, xx = np.mgrid[0:H, 0:W]
IMG = np.stack([(xx / W) * .5 + .5, (yy / H) * .5 + .5, ((xx + yy) % 8 < 4) * .4 + .55], axis=2)
N = 14
def frames(p): return np.stack([engine.render(IMG, engine.pose(p, (i / (N - 1)) ** 1.6)).reshape(-1) for i in range(N)])
def in_matrix(ps):
    F = np.stack([frames(p) for p in ps]); n = len(ps); D = np.zeros((n, n))
    for i in range(n):
        d = np.abs(F - F[i][None]).mean(axis=2); D[i] = d.max(axis=1) * .6 + d.mean(axis=1) * .4
    return D
UNIT = dict(tx=.02, ty=.02, sx=.04, sy=.04, rot=2.5, rx=4, ry=4, alpha=.12, blur=.12, rgb=.12, glow=.12)
def traj(p, n=96):
    out = []
    for i in range(n):
        P = engine.pose(p, i / n)
        out.append([P['tx'] / UNIT['tx'], P['ty'] / UNIT['ty'], np.log(max(P['sx'], .1)) / UNIT['sx'], np.log(max(P['sy'], .1)) / UNIT['sy'], P['rot'] / UNIT['rot'],
                    P['rx'] / UNIT['rx'], P['ry'] / UNIT['ry'], P['alpha'] / UNIT['alpha'], P['blur'] / UNIT['blur'], P['rgb'] / UNIT['rgb'], P['glow'] / UNIT['glow']])
    return np.array(out)
def combo_matrix(ps, n=96, shifts=12):
    T = [traj(p, n) for p in ps]; k = len(ps); D = np.zeros((k, k))
    for i in range(k):
        for j in range(k):
            D[i, j] = min(np.sqrt(((T[i] - np.roll(T[j], s, axis=0)) ** 2).mean()) for s in range(0, n, max(1, n // shifts)))
    return D
def load():
    cat = json.load(open(os.path.join(R, 'catalog.json'))); out = []
    for e in cat['motions']:
        p = json.load(open(os.path.join(R, e['file'])))
        if p.get('renderer', 1) < 4: out.append(p)   # effects (renderer 4) have their own gate: fx_distinct.py
    return out
def check(report=False):
    lib = load(); problems = []; warns = []
    for kind, mat, fail, warn in (("in", in_matrix, IN_FAIL, IN_WARN), ("combo", combo_matrix, CO_FAIL, CO_WARN)):
        ps = [p for p in lib if p["kind"] == kind]; D = mat(ps); np.fill_diagonal(D, 9)
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                if D[i, j] < fail: problems.append(f"{kind}: '{ps[i]['id']}' and '{ps[j]['id']}' look the same (distance {D[i, j]:.3f} < {fail})")
                elif D[i, j] < warn: warns.append(f"{kind}: '{ps[i]['id']}' ~ '{ps[j]['id']}' are close ({D[i, j]:.3f})")
        print(f"{kind}: {len(ps)} motions, closest pair {np.unravel_index(D.argmin(), D.shape) and (ps[np.unravel_index(D.argmin(), D.shape)[0]]['id'], ps[np.unravel_index(D.argmin(), D.shape)[1]]['id'], round(float(D.min()), 3))}")
    return problems, warns
if __name__ == "__main__":
    problems, warns = check()
    if "--report" in sys.argv or problems:
        for w in warns: print(" ~", w)
    for p in problems: print(" -", p)
    print(f"distinctness: {len(problems)} too-similar pairs, {len(warns)} close pairs")
    sys.exit(1 if problems else 0)
