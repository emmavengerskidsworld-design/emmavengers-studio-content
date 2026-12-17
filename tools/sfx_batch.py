#!/usr/bin/env python3
"""Weekly Sound FX batch pipeline for the Emmavengers Studio online library (sounds/).

  python3 tools/sfx_batch.py status
  python3 tools/sfx_batch.py ledger              # rebuild tools/sounds/used.json (every Freesound ID / uploader / pack ever used)
  python3 tools/sfx_batch.py curate  003         # Freesound search for every slot of tools/sounds/batches/batch003.py
  python3 tools/sfx_batch.py pick    003 --propose  # proposals (title/tags/description) -> HUMAN review -> batch003_review.json; plain 'pick' locks the reviewed IDs
  python3 tools/sfx_batch.py screen  003         # re-read each locked pick's full Freesound description/licence (forbidden sources, AI voices)
  python3 tools/sfx_batch.py process 003         # download previews, trim, normalise, encode, QA each sound
  python3 tools/sfx_batch.py check   003         # names + duplicate files + acoustic similarity vs ALL sounds + peak/loudness
  python3 tools/sfx_batch.py publish 003         # copy into sounds/audio, extend sounds/catalog.json (version+1), LICENSES.md, ledger
  python3 tools/sfx_batch.py reel    003         # ~75 s preview reel of 25 highlights (mp3 + order list)

The RULES (a batch must pass all of them; see README "Sound FX weekly batch"):
  * CC0 only, read per sound from Freesound ('publicdomain/zero'); rated >= 4.0 with >= 3 votes; no Pixabay / BBC / Zapsplat / Sonniss / Mixkit
    content (uploader or description); IDs in used.json "banned" never return (banned = removed for licensing or quality reasons only;
    Emmavengers Studio is a general editor, so there are no content restrictions); no synthetic beeps / loops / music unless the slot allows electronic AND the pure-tone QA passes.
  * NO REPEATS EVER: a Freesound ID is used once in the whole library (used.json); names are unique after normalisation (plural/case/number
    stripped, near-identical names refused, no numbered packs); no identical file (sha256) and no near-identical audio (spectrum + loudness envelope + duration).
  * Caps: at most 3 sounds per uploader over the whole library (bundled + online), 2 per uploader per category, 2 per uploader per batch;
    at most 1 per Freesound pack per category and 2 per pack overall.
  * QA per sound: silence trimmed, 5 ms fade in, tail fade, max momentary loudness -16 LUFS (ambience -20 LUFS integrated, 6 s), true peak <= -1 dBTP after AAC,
    AAC 96 kbps mono 48 kHz .m4a, duration 0.35-6.5 s, not too quiet, not clipped at the source, not mostly silent, not a near-pure tone.
Secrets: the Freesound key is read from the FREESOUND_API_KEY environment variable (or, if unset, the app project's local.properties, SFX_APP_REPO) INSIDE this script, sent only as an Authorization header,
and is never printed, logged or written anywhere. Previews are the public 128 kbps MP3 previews (no OAuth download), re-encoded to AAC 96 kbps.
Work files (candidates, raw previews, encoded output) live in SFX_WORK (default /workspace/sfx-work/<batch>) and are not committed.
"""
import os, sys, re, json, glob, time, hashlib, shutil, subprocess, itertools, difflib, datetime, collections, importlib.util, math
import urllib.request, urllib.parse
import numpy as np
from scipy.signal import lfilter, resample_poly, find_peaks
from scipy.ndimage import maximum_filter1d, minimum_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.dirname(HERE)                       # emmavengers-studio-content
APP = os.environ.get('SFX_APP_REPO', '/workspace/emmavengers-android')
SOUNDS = os.path.join(CONTENT, 'sounds'); AUDIO = os.path.join(SOUNDS, 'audio')
TOOLS = os.path.join(HERE, 'sounds'); LEDGER = os.path.join(TOOLS, 'used.json')
SR = 48000
# chip order in the app (Sfx.kt SfxCatalog.CATEGORIES). New categories must also be added in the app (Sfx.kt, SfxPanel.catLabel, strings.xml).
CATS = ['originals', 'whoosh', 'cinematic', 'impact', 'notify', 'pop', 'cartoon', 'comedy', 'ui', 'game', 'magic', 'animals', 'ambience']
# 'originals' (Emmavengers Originals, 2026-12-15) = sounds made for Emmavengers in Suno on Emmanuel's Suno Pro account, owned by Emmavengers.
# They are NOT Freesound / CC0: they never go through the Freesound weekly batch (its rules - CC0 only, no AI-generated content - apply to Freesound picks only).
ORIGINAL_CATS = ['originals']
ORIGINAL_LICENSE = 'Emmavengers-Original'
def is_original(s): return s.get('category') in ORIGINAL_CATS or s.get('source') == 'Suno'
MAXDUR = {'ambience': 6.0, 'cinematic': 5.5}; DEFMAX = 4.5
BAD_UPLOADERS = {'zapsplat.com', 'zapsplat', 'sonniss', 'sonniss.com', 'bbcsoundeffects', 'bbc'}
BAD_TEXT = re.compile(r'zapsplat|sonniss|pixabay|mixkit|soundsnap|bbc sound|\bbbc\b|ripped from|taken from the game|from the game|copyrighted|all rights reserved|youtube\.com/|not cc0|cc[- ]by|\bAI\b|\bRVC\b|voice changer|text[- ]to[- ]speech|eleven ?labs|ai[- ]generated', re.I)
BAD_TITLE = re.compile(r'synth|8.?bit|chiptune|bfxr|sfxr|beep|generated|lofi|retro|music|song|loop|jingle loop|ai generated', re.I)
BAD_TITLE_AMB = re.compile(r'synth|8.?bit|chiptune|bfxr|sfxr|beep|generated|lofi|music|song|ai generated', re.I)
FIELDS = 'id,name,duration,license,username,avg_rating,num_ratings,num_downloads,tags,previews,url,pack,description'
STOP = {'cc0','wav','mp3','aif','aiff','flac','ogg','mono','stereo','sound','sounds','sfx','fx','effect','effects','free','zoom','field','recording','audio','sample','foley','hq','short','long','the','and','of','in','a','an'}

# ---------------------------------------------------------------- secrets-safe Freesound access
def _key():
    k = os.environ.get('FREESOUND_API_KEY', '').strip()      # preferred: environment secret (never printed)
    if k:
        parts = [p for p in re.split(r'[^A-Za-z0-9]+', k) if p]
        return next((p for p in parts if len(p) == 40), k)
    for l in open(os.path.join(APP, 'local.properties')):
        if l.startswith('freesoundKey'): k = l.split('=', 1)[1].strip()
    parts = [p for p in re.split(r'[^A-Za-z0-9]+', k) if p]
    return next((p for p in parts if len(p) == 40), k)
_K = None
def _get(url):
    global _K
    if _K is None: _K = _key()
    for a in range(4):
        try:
            rq = urllib.request.Request(url, headers={'Accept': 'application/json', 'Authorization': 'Token ' + _K})
            return json.load(urllib.request.urlopen(rq, timeout=40))
        except urllib.error.HTTPError as e:
            print('  HTTP', e.code, '(retry)', file=sys.stderr, flush=True); time.sleep(8 if e.code == 429 else 3)
        except Exception as e:
            print('  ERR', type(e).__name__, '(retry)', file=sys.stderr, flush=True); time.sleep(3)
    return None
def fs_search(q, dmin, dmax, n=120):
    flt = 'license:"Creative Commons 0" duration:[%s TO %s]' % (dmin, dmax)
    u = 'https://freesound.org/apiv2/search/text/?format=json&query=%s&filter=%s&fields=%s&page_size=%d&sort=downloads_desc' % (urllib.parse.quote(q), urllib.parse.quote(flt), FIELDS, n)
    r = _get(u); return (r or {}).get('results', [])
def fs_sound(i):
    return _get('https://freesound.org/apiv2/sounds/%d/?format=json&fields=%s' % (i, FIELDS + ',license'))

# ---------------------------------------------------------------- paths / state
def load_batch(bid):
    p = os.path.join(TOOLS, 'batches', 'batch%s.py' % bid); spec = importlib.util.spec_from_file_location('batch' + bid, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def work(bid):
    w = os.environ.get('SFX_WORK', '/workspace/sfx-work'); d = os.path.join(w, 'batch' + bid)
    for s in ('raw', 'out'): os.makedirs(os.path.join(d, s), exist_ok=True)
    return d
def jload(p, default):
    return json.load(open(p)) if os.path.exists(p) else default
def jsave(p, o): json.dump(o, open(p, 'w'), indent=1, ensure_ascii=False)
def fsid_of(url): return int(url.rstrip('/').split('/')[-1])
def slug(n): return 'ol_' + re.sub(r'[^a-z0-9]+', '_', n.lower()).strip('_')

def bundled_items():
    return json.load(open(os.path.join(APP, 'app/src/main/assets/sfx/index.json')))['items']
def online_catalog():
    return jload(os.path.join(SOUNDS, 'catalog.json'), {'sounds': []})

def norm_name(n): return re.sub(r'[^a-z0-9]+', ' ', n.lower()).strip()
def stem_words(n):
    out = []
    for w in norm_name(n).split():
        if w.endswith('ies') and len(w) > 4: w = w[:-3] + 'y'
        elif w.endswith('s') and not w.endswith('ss') and len(w) > 3: w = w[:-1]
        out.append(w)
    return out
NUMWORD = re.compile(r'(\b\d+\b|\b(one|two|three|four|five|six|seven|eight|nine|ten)\b$|\bv\d\b|\bpack\b|\bset\b|\bvariation\b|\bversion\b|\bpart\b|\balt\b|\bstyle [a-z]\b)')

def ledger_rebuild():
    """used.json = every Freesound ID, uploader count and pack ever used (bundled ce_*, online ol_*, plus what earlier batches recorded)."""
    old = jload(LEDGER, {}); ids = {}; users = collections.Counter(); packs = collections.Counter()
    for it in bundled_items():
        if 'freesound.org' in it['url']: ids[str(fsid_of(it['url']))] = it['id']; users[it['author']] += 1
        else: users[it['author']] += 0
    originals = {}
    for s in online_catalog()['sounds']:
        if is_original(s):                                   # Emmavengers Originals (Suno): no Freesound ID; recorded separately, never flagged
            originals[s['id']] = dict(name=s['name'], category=s['category'], license=s['license'], source=s.get('source', ''), author=s.get('author', ''),
                                      url=s.get('url', ''), sha256=s['sha256'], added=s.get('added', '')); continue
        ids[str(fsid_of(s['url']))] = s['id']; users[s['author']] += 1
    packmap = dict(old.get('pack_of', {}))
    for p in glob.glob(os.path.join(TOOLS, 'qa*.json')):    # batch 2 QA file recorded the Freesound pack of each sound
        for k, v in json.load(open(p)).items():
            if v.get('pack') and k in ids.values(): packmap[k] = v['pack']
    for k, v in packmap.items(): packs[v] += 1
    banned = dict(old.get('banned', {}))                      # removed / refused IDs: kept forever so a rebuild never lets them back
    for k in banned: ids.pop(k, None)
    out = dict(freesound_ids=ids, uploaders=dict(users), packs=dict(packs), pack_of=packmap, banned=banned, originals=originals,
               originals_note='Emmavengers Originals: made for Emmavengers with Suno (Emmanuel\'s Suno Pro account), downloaded via Suno, owned by Emmavengers. Not Freesound, not CC0; exempt from the Freesound no-repeat / CC0 / uploader rules. See sounds/LICENSES.md.',
               updated=datetime.date.today().isoformat())
    jsave(LEDGER, out); return out

# ---------------------------------------------------------------- DSP (ITU-R BS.1770-4, same as the batch-2 pipeline)
def _bq(b0, b1, b2, a0, a1, a2): return np.array([b0, b1, b2]) / a0, np.array([a0, a1, a2]) / a0
def kweight(x):
    f0, G, Q = 1681.974450955533, 3.999843853973347, 0.7071752369554196; K = math.tan(math.pi * f0 / SR); Vh = 10 ** (G / 20); Vb = Vh ** 0.4996667741545416
    a0 = 1 + K / Q + K * K; b, a = _bq(Vh + Vb * K / Q + K * K, 2 * (K * K - Vh), Vh - Vb * K / Q + K * K, a0, 2 * (K * K - 1), 1 - K / Q + K * K)
    y = lfilter(b, a, x, axis=-1); f0, Q = 38.13547087602444, 0.5003270373238773; K = math.tan(math.pi * f0 / SR)
    b, a = _bq(1, -2, 1, 1 + K / Q + K * K, 2 * (K * K - 1), 1 - K / Q + K * K); return lfilter(b, a, y, axis=-1)
def _blocks(x, B=0.4, H=0.1):
    y = kweight(np.atleast_2d(x)); p = np.sum(y ** 2, axis=0); n, b, h = len(p), int(B * SR), int(H * SR)
    if n < b: return np.array([p.mean()]) if n else np.array([0.0])
    c = np.concatenate([[0], np.cumsum(p)]); idx = np.arange(0, n - b + 1, h); return (c[idx + b] - c[idx]) / b
_L = lambda v: -0.691 + 10 * np.log10(np.maximum(v, 1e-12))
def integ(x):
    z = _blocks(x); g = z[_L(z) > -70]
    if not len(g): return -99.0
    g = g[_L(g) > _L(g.mean()) - 10]; return float(_L(g.mean())) if len(g) else -99.0
def stmax(x): return float(_L(_blocks(x, 0.4, 0.1).max()))
def decode(p, sr=SR):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def tp(x): return 20 * np.log10(np.max(np.abs(resample_poly(x, 4, 1))) + 1e-12)
def trim(x, thr=-45):
    a = np.abs(x); T = a.max() * 10 ** (thr / 20); idx = np.nonzero(a > T)[0]
    if not len(idx): return x
    k = int(.01 * SR); return x[max(0, idx[0] - k):min(len(x), idx[-1] + k)]
def liveliest(x, n):
    if len(x) <= n: return x
    e = np.convolve(x ** 2, np.ones(SR // 10), 'same'); c = np.concatenate([[0], np.cumsum(e)]); st = np.arange(0, len(x) - n, SR // 10)
    s = st[np.argmax(c[st + n] - c[st])]; return x[s:s + n]
def fades(x, fi=.005, fo=.005):
    x = x.copy(); a = max(1, int(fi * SR)); b = max(1, int(fo * SR)); x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b) ** 2; return x
def limit(y, c):
    la = int(.003 * SR); env = maximum_filter1d(np.abs(resample_poly(y, 4, 1))[::4][:len(y)], 2 * la + 1)
    g = np.minimum(1.0, c / np.maximum(env, 1e-9)); g = minimum_filter1d(g, 2 * la + 1); a = np.exp(-1 / (.08 * SR)); out = np.empty_like(g); s = 1.0
    for i in range(len(g)):
        s = g[i] if g[i] < s else a * s + (1 - a) * g[i]; out[i] = s
    return y * out
def tonal(x):
    n = 4096; fr = np.fft.rfftfreq(n, 1 / SR); band = (fr > 60) & (fr < 16000)
    frames = [x[i:i + n] * np.hanning(n) for i in range(0, max(1, len(x) - n), n // 2)] or [np.pad(x, (0, n - len(x))) * np.hanning(n)]
    S = np.mean([np.abs(np.fft.rfft(f)) ** 2 for f in frames], axis=0)[band] + 1e-20
    flat = 10 * np.log10(np.exp(np.mean(np.log(S))) / np.mean(S)); db = 10 * np.log10(S / S.max()); pk, _ = find_peaks(db, height=-30, distance=8)
    return float(flat), int(len(pk))
def active_fraction(x):
    n = int(.05 * SR); m = len(x) // n
    if m < 1: return 1.0
    e = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-12; return float((e > e.max() * 10 ** (-45 / 20)).mean())
def clip_runs(x):
    hit = (np.abs(x) >= 0.99).astype(np.int8); runs = 0; run = 0
    for v in hit:
        if v: run += 1
        else:
            if run >= 3: runs += 1
            run = 0
    return runs + (1 if run >= 3 else 0)

# ---------------------------------------------------------------- curate
def stems_of(alt): return [w.rstrip('s') for w in alt.lower().split()]
def cmd_curate(bid):
    B = load_batch(bid); d = work(bid); fn = os.path.join(d, 'cand.json'); cand = jload(fn, {}); n = 0
    for (name, cat, q, a, b, elec) in B.S:
        if name in cand: continue
        pool = {}
        for alt in q.split('|'):
            for r in fs_search(alt, a, b):
                pool.setdefault(r['id'], dict(r, _alt=alt)); 
            time.sleep(1.1)
        ok = []
        for r in pool.values():
            if 'publicdomain/zero' not in r['license'] or r['num_ratings'] < 3 or r['avg_rating'] < 4.0: continue
            if r['username'].lower() in BAD_UPLOADERS: continue
            bad = BAD_TITLE_AMB if cat == 'ambience' else BAD_TITLE
            hay = r['name'] + ' ' + ' '.join(r['tags'])
            if not elec and bad.search(hay): continue
            if BAD_TEXT.search(hay + ' ' + (r.get('description') or '')): continue
            ok.append(dict(id=r['id'], title=r['name'], dur=r['duration'], user=r['username'], pack=r.get('pack'), rating=r['avg_rating'], votes=r['num_ratings'], dl=r['num_downloads'],
                           prev=r['previews']['preview-hq-mp3'], url=r['url'], lic=r['license'], tags=r['tags'][:14], alt=r['_alt'], desc=(r.get('description') or '')[:300]))
        cand[name] = ok; jsave(fn, cand); n += 1
        print('%-22s %-9s %3d candidates' % (name, cat, len(ok)), flush=True)
    print('curated', len(cand), 'slots')

# ---------------------------------------------------------------- pick
def cmd_pick(bid, propose=False):
    """Two stages. 1) python3 tools/sfx_batch.py pick 003 --propose  -> proposals (prints title/tags/description for a HUMAN review: the final name must say what the recording really is).
    2) Write tools/sounds/batches/batchNNN_review.json {slot: {id, name, cat, title}} for the ones you keep; "pick" then locks exactly those Freesound IDs (caps re-checked)."""
    B = load_batch(bid); d = work(bid); cand = json.load(open(os.path.join(d, 'cand.json'))); led = ledger_rebuild()
    used = {int(k) for k in led['freesound_ids']} | {int(k) for k in led.get('banned', {})}; users = collections.Counter(led['uploaders']); packs = collections.Counter(led['packs'])
    existing_names = {tuple(stem_words(i['name'])) for i in bundled_items()} | {tuple(stem_words(s['name'])) for s in online_catalog()['sounds']}
    ucat = collections.Counter(); pcat = collections.Counter(); ubatch = collections.Counter(); picks = {}
    rej = set(jload(os.path.join(d, 'reject.json'), [])); rvf = os.path.join(TOOLS, 'batches', 'batch%s_review.json' % bid); review = jload(rvf, {})
    def take(name, cat, c, slot):
        nonlocal used
        picks[slot] = dict(c, cat=cat, name=name); used.add(c['id']); users[c['user']] += 1; ucat[(cat, c['user'])] += 1; ubatch[c['user']] += 1
        if c['pack']: packs[c['pack']] += 1; pcat[(cat, c['pack'])] += 1
    def ok(c, cat):
        if c['id'] in used or c['id'] in rej: return False
        if c['user'].lower() in BAD_UPLOADERS: return False
        if users[c['user']] >= 3 or ucat[(cat, c['user'])] >= 2 or ubatch[c['user']] >= 2: return False
        pk = c['pack']
        return not (pk and (packs[pk] >= 2 or pcat[(cat, pk)] >= 1))
    dropped = set(review.get('_dropped', []))
    for slot, rv in review.items():                       # locked, human-approved
        if slot == '_dropped': continue
        c = next((x for x in cand.get(slot, []) if x['id'] == rv['id']), None)
        if c is None: print('REVIEWED ID NOT IN CANDIDATES', slot, rv['id']); continue
        if not ok(c, rv['cat']): print('CAP/USED BLOCKS REVIEWED PICK', slot, rv['name']); continue
        if tuple(stem_words(rv['name'])) in existing_names: print('NAME ALREADY EXISTS', rv['name']); continue
        take(rv['name'], rv['cat'], c, slot)
    if propose or not review:
        for (name, cat, q, a, b, elec) in sorted(B.S, key=lambda s: len(cand.get(s[0], []))):
            if name in picks or name in review or name in dropped or tuple(stem_words(name)) in existing_names: continue
            for c in cand.get(name, []):
                if not all(w in c['title'].lower() for w in stems_of(c['alt'])): continue   # the TITLE must name the thing
                if not ok(c, cat): continue
                take(name, cat, c, name); picks[name]['proposal'] = True; break
    jsave(os.path.join(d, 'picks.json'), picks)
    cnt = collections.Counter(p['cat'] for p in picks.values())
    if propose:
        for slot, p in picks.items(): print('%s <- "%s" %.1fs [%s] %s' % (slot, p['title'][:50], p['dur'], ','.join(p['tags'][:7]), p['desc'][:90].replace('\n', ' ')))
    print(dict(cnt), 'total', len(picks), '(%d locked by review)' % sum(1 for p in picks.values() if not p.get('proposal')))

def cmd_screen(bid):
    """Screens each pick's full Freesound description once (cached) for forbidden sources; rejects and lets you re-run pick."""
    d = work(bid); picks = json.load(open(os.path.join(d, 'picks.json'))); fn = os.path.join(d, 'desc.json'); desc = jload(fn, {}); rejfile = os.path.join(d, 'reject.json'); rej = set(jload(rejfile, [])); bad = []
    for name, p in picks.items():
        k = str(p['id'])
        if k not in desc:
            r = fs_sound(p['id']); time.sleep(1.1)
            desc[k] = dict(license=(r or {}).get('license', ''), description=((r or {}).get('description') or '')[:1500], user=(r or {}).get('username', '')); jsave(fn, desc)
        v = desc[k]
        if 'publicdomain/zero' not in v['license'] or BAD_TEXT.search(v['description']) or v['user'].lower() in BAD_UPLOADERS:
            bad.append((name, p['id'], p['title'], (BAD_TEXT.search(v['description']).group(0) if BAD_TEXT.search(v['description']) else v['license']))); rej.add(p['id'])
    jsave(rejfile, sorted(rej)); print('reviewed', len(picks), 'rejected', len(bad))
    for b in bad: print('  REJECT', b)

# ---------------------------------------------------------------- process
def encode(y, f):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'aac', '-b:a', '96k', '-ar', '48000', '-ac', '1', '-movflags', '+faststart', f], input=y.astype(np.float64).tobytes(), check=True)
def cmd_process(bid):
    d = work(bid); os.chdir(d); picks = json.load(open('picks.json')); qa = jload('qa.json', {}); rej = set(jload('reject.json', []))
    for slot, p in picks.items():
        if p.get('proposal'): continue
        name = p['name']; id = slug(name); cat = p['cat']
        if id in qa and qa[id]['fsid'] == p['id']: continue
        raw = 'raw/%d.mp3' % p['id']
        if not os.path.exists(raw): urllib.request.urlretrieve(p['prev'], raw)
        x0 = decode(raw); runs = clip_runs(x0); amb = cat == 'ambience'; mx = MAXDUR.get(cat, DEFMAX)
        x = x0 if amb else trim(x0); n = int(mx * SR)
        if len(x) > n:
            x = fades(liveliest(x, n), .4, .7) if amb else fades(x[:n], .005, min(.8, mx * .18))
        else: x = fades(x, .005, .02 if len(x) > .2 * SR else .005)
        if len(x) < int(.35 * SR): x = np.concatenate([x, np.zeros(int(.35 * SR) - len(x))])
        L0 = integ(x) if amb else stmax(x); tgt = -20.0 if amb else -16.0; y = x * 10 ** ((tgt - L0) / 20); pk = tp(y)
        if pk > -2.0:
            over = pk + 2.0; lim = min(over, 6.0); y *= 10 ** ((-(over - lim)) / 20)
            if lim > 0.3: y = limit(y, 10 ** (-2.0 / 20))
            pk = tp(y)
            if pk > -1.5: y *= 10 ** ((-1.5 - pk) / 20)
        f = 'out/%s.m4a' % id; encode(y, f); z = decode(f); P2 = tp(z)
        for it in range(6):
            if P2 <= -1.0: break
            y *= 10 ** ((-1.0 - P2 - 0.4) / 20); encode(y, f); z = decode(f); P2 = tp(z)
        dur = len(z) / SR; I = integ(z); M = stmax(z); fl, npk = tonal(z); act = active_fraction(z); fails = []
        if not (0.35 - 0.01 <= dur <= mx + 0.02): fails.append('duration')
        if P2 > -1.0: fails.append('peak')
        if (cat != 'ambience' and M < -23.0) or I < (-24.0 if cat == 'ambience' else -35): fails.append('quiet')       # transient-only sounds that stay below -23 LUFS after the 6 dB limiter would jump 7+ dB in a timeline: refused
        if npk < 3 or fl < -60: fails.append('pure-tone')
        if act < 0.15 and dur > 1.0: fails.append('mostly-silent')
        if runs > 2: fails.append('clipped-source')
        if fails:
            print('FAIL', slot, p['title'][:30], fails, flush=True); rej.add(p['id']); os.remove(f); continue
        qa[id] = dict(slot=slot, name=name, cat=cat, fsid=p['id'], title=p['title'], user=p['user'], pack=p['pack'], url=p['url'], lic=p['lic'], tags=p['tags'], alt=p['alt'],
                      ms=int(round(dur * 1000)), tp=round(P2, 2), I=round(I, 1), M=round(M, 1), flat=round(fl, 1), peaks=npk, active=round(act, 2), clipruns=runs, bytes=os.path.getsize(f),
                      sha256=hashlib.sha256(open(f, 'rb').read()).hexdigest())
        jsave('qa.json', qa)
    jsave('reject.json', sorted(rej))
    keep = {k for k, v in qa.items() if v['slot'] in picks and picks[v['slot']]['id'] == v['fsid'] and not picks[v['slot']].get('proposal')}
    for k in list(qa):
        if k not in keep: qa.pop(k); os.path.exists('out/%s.m4a' % k) and os.remove('out/%s.m4a' % k)
    jsave('qa.json', qa); print('ok', len(qa), 'sounds passed QA; failed ones are in reject.json - run pick again to replace them')

# ---------------------------------------------------------------- check
def feats(f):
    SRc = 16000; x = decode(f, SRc); edges = np.geomspace(60, 7900, 33); n = 1024; fr = np.fft.rfftfreq(n, 1 / SRc)
    fr_ = [np.abs(np.fft.rfft(x[i:i + n] * np.hanning(n))) for i in range(0, max(1, len(x) - n), n // 2)] or [np.abs(np.fft.rfft(np.pad(x, (0, n - len(x))) * np.hanning(n)))]
    S = np.array(fr_) ** 2; Bn = np.stack([S[:, (fr >= edges[i]) & (fr < edges[i + 1])].sum(1) for i in range(32)], 1) + 1e-12
    spec = np.log10(Bn).mean(0); spec = (spec - spec.mean()) / (spec.std() + 1e-9)
    env = np.log10(S.sum(1) + 1e-12); env = np.interp(np.linspace(0, len(env) - 1, 64), np.arange(len(env)), env); env = (env - env.mean()) / (env.std() + 1e-9)
    return dict(sha=hashlib.sha256(open(f, 'rb').read()).hexdigest(), d=len(x) / SRc, spec=spec, env=env)
def all_sounds(d):
    """(id, name, cat, file, is_new, meta) for bundled + published online + this batch's out/ (published ones count once)."""
    rows = []
    for it in bundled_items(): rows.append((it['id'], it['name'], it['cat'], os.path.join(APP, 'app/src/main/assets/sfx', it['id'] + '.m4a'), False, it))
    seen = set()
    for s in online_catalog()['sounds']: rows.append((s['id'], s['name'], s['category'], os.path.join(SOUNDS, s['file']), False, s)); seen.add(s['id'])
    qa = jload(os.path.join(d, 'qa.json'), {})
    for k, v in qa.items():
        if k in seen:
            rows = [(r[0], r[1], r[2], r[3], True, r[5]) if r[0] == k else r for r in rows]
        else: rows.append((k, v['name'], v['cat'], os.path.join(d, 'out', k + '.m4a'), True, v))
    return rows, qa
def cmd_check(bid, limit_new=None):
    d = work(bid); rows, qa = all_sounds(d); led = jload(LEDGER, {}); problems = []; B = load_batch(bid)
    new = [r for r in rows if r[4]]; print('library: %d bundled + %d online (existing) + %d new = %d' % (len(bundled_items()), len([r for r in rows if not r[4] and r[0].startswith('ol_')]), len(new), len(rows)))
    # 1 names
    nm = collections.defaultdict(list)
    for r in rows: nm[tuple(stem_words(r[1]))].append(r[0])
    for k, v in nm.items():
        if len(v) > 1: problems.append('duplicate name %s' % v)
    for r in new:
        if NUMWORD.search(norm_name(r[1])): problems.append('numbered/pack-like name: ' + r[1])
        if not (2 <= len(r[1]) <= 28) or r[1] != r[1].strip(): problems.append('bad name length: ' + r[1])
    nearn = []
    for a, b in itertools.combinations(rows, 2):
        if not (a[4] or b[4]): continue
        sa, sb = set(stem_words(a[1])), set(stem_words(b[1]))
        r_ = difflib.SequenceMatcher(None, ' '.join(stem_words(a[1])), ' '.join(stem_words(b[1]))).ratio()
        if (sa and sb and (sa <= sb or sb <= sa) and len(sa) >= 1 and len(sb) >= 1 and min(len(sa), len(sb)) >= 2 and r_ > .8) or r_ >= .9: nearn.append((a[1], b[1], round(r_, 2)))
    for x in nearn: problems.append('near-identical names %s' % (x,))
    print('names: %d unique, near-identical name pairs: %d' % (len(nm), len(nearn)))
    # 2 provenance / caps / ids
    ids_old = {int(k): v for k, v in led.get('freesound_ids', {}).items()}; seen = collections.Counter(); users = collections.Counter(); ucat = collections.Counter(); packs = collections.Counter(); pcat = collections.Counter()
    for k, v in led.get('uploaders', {}).items(): users[k] += v
    for k, v in led.get('packs', {}).items(): packs[k] += v
    for id, v in qa.items():
        if id in {s['id'] for s in online_catalog()['sounds']}: continue            # published: already counted in the ledger
        if v['fsid'] in ids_old: problems.append('Freesound ID reused: %s (%d) already %s' % (id, v['fsid'], ids_old[v['fsid']]))
        if str(v['fsid']) in led.get('banned', {}): problems.append('banned Freesound ID used: %s (%d)' % (id, v['fsid']))
        seen[v['fsid']] += 1; users[v['user']] += 1; ucat[(v['cat'], v['user'])] += 1
        if v['pack']: packs[v['pack']] += 1; pcat[(v['cat'], v['pack'])] += 1
        if 'publicdomain/zero' not in v['lic']: problems.append('not CC0: ' + id)
        if v['user'].lower() in BAD_UPLOADERS: problems.append('forbidden uploader: ' + id)
        if v['cat'] not in CATS or v['cat'] in ORIGINAL_CATS: problems.append('unknown category ' + id)   # originals are never added by a Freesound batch
    problems += ['Freesound ID twice in this batch: %s' % k for k, c in seen.items() if c > 1]
    problems += ['uploader over cap (3): %s=%d' % (k, c) for k, c in users.items() if c > 3]
    problems += ['uploader over cap in category: %s' % (k,) for k, c in ucat.items() if c > 2]
    problems += ['pack over cap: %s' % k for k, c in packs.items() if c > 2] + ['pack twice in category: %s' % (k,) for k, c in pcat.items() if c > 1]
    print('provenance: all CC0, %d distinct Freesound IDs, max sounds per uploader (whole library) %d, max per uploader per category %d' % (len(seen), max(users.values()) if users else 0, max(ucat.values()) if ucat else 0))
    # 3 audio QA re-measured from the encoded files
    worst_tp = -99; lo_m = 99; hi_m = -99; amb_i = []
    for r in new:
        z = decode(r[3]); P = tp(z); M = stmax(z); I = integ(z); dur = len(z) / SR; worst_tp = max(worst_tp, P)
        if P > -1.0: problems.append('true peak %.2f dBTP > -1: %s' % (P, r[0]))
        if r[2] == 'ambience': amb_i.append(I)
        else: lo_m = min(lo_m, M); hi_m = max(hi_m, M)
        if not (0.34 <= dur <= 6.5): problems.append('duration %.2f: %s' % (dur, r[0]))
        if (r[2] != 'ambience' and M < -23.2) or I < (-24.0 if r[2] == 'ambience' else -35): problems.append('too quiet: ' + r[0])
        if (r[2] != 'ambience' and M > -15.0): problems.append('too loud %.1f LUFS: %s' % (M, r[0]))   # target -16 max momentary; peak-limited transients sit lower (floor -23)
        if not os.path.exists(r[3]): problems.append('missing file ' + r[0])
    print('audio: worst true peak %.2f dBTP (limit -1.00) | max-momentary loudness of new non-ambience sounds %.1f..%.1f LUFS (target -16) | ambience integrated %s LUFS' % (worst_tp, lo_m, hi_m, ('%.1f..%.1f' % (min(amb_i), max(amb_i))) if amb_i else '-'))
    # 4 duplicates + acoustic similarity vs ALL
    F = {r[0]: feats(r[3]) for r in rows}; shas = collections.defaultdict(list)
    for k, v in F.items(): shas[v['sha']].append(k)
    for k, v in shas.items():
        if len(v) > 1: problems.append('identical file (sha256): %s' % v)
    near = []; top = []
    for a, b in itertools.combinations(rows, 2):
        if not (a[4] or b[4]): continue
        A, Bv = F[a[0]], F[b[0]]; sc = float(np.dot(A['spec'], Bv['spec']) / 32); ec = float(np.dot(A['env'], Bv['env']) / 64); dr = min(A['d'], Bv['d']) / max(A['d'], Bv['d'])
        score = sc * .5 + ec * .3 + dr * .2; top.append((score, a[0], b[0], sc, ec, dr))
        if sc > .97 and ec > .93 and dr > .9: near.append((a[0], b[0], round(sc, 3), round(ec, 3), round(dr, 2)))
    top.sort(reverse=True)
    for n_ in near: problems.append('near-identical audio %s' % (n_,))
    pairs = sum(1 for a, b in itertools.combinations(rows, 2) if a[4] or b[4])
    print('similarity: %d files, %d pairs checked (every new sound vs all %d library sounds + vs each other), exact duplicates %d, near-identical %d (spectrum>0.97 & envelope>0.93 & duration ratio>0.9)' % (len(rows), pairs, len(rows) - len(new), sum(1 for v in shas.values() if len(v) > 1), len(near)))
    print('closest pairs:'); [print('   %.3f %s ~ %s (spec %.2f env %.2f dur %.2f)' % t) for t in top[:6]]
    # 5 whole-library audit: banned uploaders and banned IDs over every online sound
    lib_flags = []
    for s_ in online_catalog()['sounds']:
        if is_original(s_):                                  # Emmavengers Originals: own licence, checked here instead of the Freesound rules
            if s_.get('license') != ORIGINAL_LICENSE or s_.get('source') != 'Suno' or s_['category'] not in ORIGINAL_CATS: lib_flags.append('original with wrong licence/source/category: ' + s_['id'])
            if s_['id'] not in led.get('originals', {}) and 'originals' in led: lib_flags.append('original missing from the ledger: ' + s_['id'])
            continue
        if s_['category'] in ORIGINAL_CATS: lib_flags.append('non-original sound in the originals category: ' + s_['id'])
        if s_['author'].lower() in BAD_UPLOADERS: lib_flags.append('forbidden uploader in library: ' + s_['id'])
        if str(fsid_of(s_['url'])) in led.get('banned', {}): lib_flags.append('banned ID in library: ' + s_['id'])
    problems += lib_flags
    print('library audit: %d online sounds, %d banned IDs in ledger, flags %d' % (len(online_catalog()['sounds']), len(led.get('banned', {})), len(lib_flags)))
    cats = collections.Counter(r[2] for r in new); print('new per category:', {c: cats[c] for c in CATS if cats[c]}, 'total new', len(new))
    print('PROBLEMS: %d' % len(problems)); [print('  -', p) for p in problems]
    jsave(os.path.join(d, 'check.json'), dict(problems=problems, closest=[list(t) for t in top[:12]], new=len(new), total=len(rows), worst_tp=worst_tp, loud=[lo_m, hi_m]))
    return 1 if problems else 0

# ---------------------------------------------------------------- publish
def cmd_publish(bid):
    B = load_batch(bid); d = work(bid)
    if cmd_check(bid): sys.exit('check failed: nothing published')
    qa = json.load(open(os.path.join(d, 'qa.json'))); cat = online_catalog(); have = {s['id'] for s in cat['sounds']}; rows = {}
    for line in open(os.path.join(SOUNDS, 'LICENSES.md')):
        if line.startswith('| ol_'):
            c = [x.strip() for x in line.strip().strip('|').split('|')]; rows[c[0]] = c
    os.makedirs(AUDIO, exist_ok=True); STOPW = STOP; q = {s[0]: s[2] for s in B.S}; added = 0
    for id, v in sorted(qa.items()):
        if id in have: continue
        shutil.copy(os.path.join(d, 'out', id + '.m4a'), os.path.join(AUDIO, id + '.m4a')); b = open(os.path.join(AUDIO, id + '.m4a'), 'rb').read(); tags = []
        for w in (v['name'] + ' ' + q.get(v['slot'], '').replace('|', ' ')).lower().split() + [t.lower() for t in v['tags']]:
            w = re.sub(r'[^a-z]', '', w)
            if 3 <= len(w) <= 14 and w not in STOPW and w not in tags: tags.append(w)
        if v['cat'] == 'animals' and 'animal' not in tags: tags.insert(1, 'animal')
        cat['sounds'].append(dict(id=id, name=v['name'], category=v['cat'], tags=tags[:10], durationMs=v['ms'], bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), file='audio/%s.m4a' % id,
                                  license='CC0-1.0', source='Freesound', author=v['user'], url=v['url'], added=B.DATE))
        rows[id] = [id, v['name'], v['cat'], 'CC0-1.0', str(v['fsid']), v['user'].replace('|', '/'), v['title'].replace('|', '/'), v['url']]; added += 1
    order = {c: i for i, c in enumerate(CATS)}; cat['sounds'].sort(key=lambda s: (order[s['category']], s['name']))
    body = {'categories': CATS, 'sounds': cat['sounds']}; digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    old = online_catalog(); version = old.get('version', 0) + (0 if old.get('digest') == digest else 1)
    out = {'schema': 1, 'version': version, 'updated': B.DATE, 'digest': digest, 'note': old.get('note', ''), 'categories': CATS, 'sounds': cat['sounds']}
    jsave(os.path.join(SOUNDS, 'catalog.json'), out)
    head = open(os.path.join(SOUNDS, 'LICENSES.md')).read().split('| ID | Name | Category | Licence | Freesound ID')[0].rstrip() + '\n\n'   # the Freesound table header (the Emmavengers Originals section has its own table)
    head = re.sub(r'\nBatch log:.*?(?=\n\n)', '', head, flags=re.S)
    orig_sec = ''
    if '\n## Emmavengers Originals' in head:                 # keep the Suno originals section (it sits between the header text and the Freesound table)
        head, rest = head.split('\n## Emmavengers Originals', 1); orig_sec = '\n## Emmavengers Originals' + rest
    L = [head.rstrip()] + ([orig_sec.rstrip(), ''] if orig_sec else []) + ['', '| ID | Name | Category | Licence | Freesound ID | Author | Original title | URL |', '|---|---|---|---|---|---|---|---|']
    for s in cat['sounds']:
        if is_original(s): continue                          # listed in the Emmavengers Originals section, not in the Freesound table
        L.append('| ' + ' | '.join(rows[s['id']]) + ' |')
    open(os.path.join(SOUNDS, 'LICENSES.md'), 'w').write('\n'.join(L) + '\n')
    led = ledger_rebuild(); tot = sum(os.path.getsize(os.path.join(AUDIO, f)) for f in os.listdir(AUDIO))
    shutil.copy(os.path.join(d, 'qa.json'), os.path.join(TOOLS, 'qa_batch%s.json' % bid)); shutil.copy(os.path.join(d, 'check.json'), os.path.join(TOOLS, 'check_batch%s.json' % bid))
    print('published %d new sounds | library online %d | catalog version %d | audio bytes %d | ledger: %d Freesound IDs, %d uploaders' % (added, len(cat['sounds']), version, tot, len(led['freesound_ids']), len(led['uploaders'])))

# ---------------------------------------------------------------- reel
def cmd_reel(bid, outdir=None, n=25, seg=3.6, gap=0.5):
    """~60-90 s preview of 25 highlights, in order, no speech. Highlights = REEL list in the batch spec (names), else round-robin over categories."""
    B = load_batch(bid); d = work(bid); qa = json.load(open(os.path.join(d, 'qa.json'))); outdir = outdir or '/workspace/studio-shots/sfx-batch%d' % int(bid); os.makedirs(outdir, exist_ok=True)
    byname = {v['name']: (k, v) for k, v in qa.items()}
    chosen = [byname[x] for x in getattr(B, 'REEL', []) if x in byname][:n]
    if len(chosen) < n:
        by = collections.defaultdict(list)
        for id, v in sorted(qa.items()): by[v['cat']].append((id, v))
        for k in range(10):
            for c in [c for c in CATS if by[c]]:
                if k < len(by[c]) and by[c][k] not in chosen and len(chosen) < n: chosen.append(by[c][k])
    parts = []; lst = []; t = 0.0; tmp = os.path.join(d, 'reel'); os.makedirs(tmp, exist_ok=True)
    for j, (id, v) in enumerate(chosen):
        f = os.path.join(AUDIO, id + '.m4a'); f = f if os.path.exists(f) else os.path.join(d, 'out', id + '.m4a'); p = os.path.join(tmp, '%02d.wav' % j)
        dur = min(seg, v['ms'] / 1000)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-t', '%.2f' % dur, '-i', f, '-af', 'afade=t=out:st=%.2f:d=0.2,apad=pad_dur=%.2f' % (max(0, dur - .2), gap), '-ar', '44100', '-ac', '1', p], check=True)
        parts.append(p); lst.append('%2d. [%5.1fs] %s  (%s)' % (j + 1, t, v['name'], v['cat'])); t += dur + gap
    lf = os.path.join(tmp, 'list.txt'); open(lf, 'w').write(''.join("file '%s'\n" % p for p in parts))
    mp3 = os.path.join(outdir, 'sfx_batch%s_reel.mp3' % bid); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lf, '-c:a', 'libmp3lame', '-b:a', '160k', mp3], check=True)
    open(os.path.join(outdir, 'sfx_batch%s_reel_order.txt' % bid), 'w').write('Sound FX batch %d reel - %d highlights, %.0f s, in this order (time = start)\n' % (int(bid), len(chosen), t) + '\n'.join(lst) + '\n')
    print('reel', mp3, '%.0f s' % t, len(chosen), 'sounds')

def cmd_status():
    led = jload(LEDGER, {}); cat = online_catalog(); print('catalog version', cat.get('version'), '| online', len(cat['sounds']), '| bundled', len(bundled_items()), '| ledger IDs', len(led.get('freesound_ids', {})))

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'status'; b = sys.argv[2] if len(sys.argv) > 2 else None
    if c == 'status': cmd_status()
    elif c == 'ledger': l = ledger_rebuild(); print('ledger:', len(l['freesound_ids']), 'IDs,', len(l['uploaders']), 'uploaders,', len(l['packs']), 'packs')
    elif c == 'check': sys.exit(cmd_check(b))
    elif c == 'pick': cmd_pick(b, '--propose' in sys.argv)
    elif c in ('curate', 'screen', 'process', 'publish', 'reel'): globals()['cmd_' + c](b)
    else: sys.exit(__doc__)
