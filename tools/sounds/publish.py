"""Writes sounds/ in emmavengers-studio-content from the QA'd online set (qa.json + out/)."""
import json,os,shutil,hashlib,re,datetime
from slots import S
ROOT='/workspace/emmavengers-studio-content'; D=os.path.join(ROOT,'sounds'); A=os.path.join(D,'audio')
os.makedirs(A,exist_ok=True)
qa=json.load(open('qa.json')); q={s[0]:s[2] for s in S}
CATS=['whoosh','cinematic','notify','pop','cartoon','comedy','ui','ambience']
STOP={'cc0','wav','mp3','aif','aiff','flac','ogg','mono','stereo','sound','sounds','sfx','fx','effect','effects','free','zoom','field','recording','audio','sample','foley','hq','short','long','the','and','of','in'}
for f in os.listdir(A):
    if f[:-4] not in qa: os.remove(os.path.join(A,f))
items=[]
order={c:i for i,c in enumerate(CATS)}
for id,v in sorted(qa.items(),key=lambda kv:(order[kv[1]['cat']],kv[1]['name'])):
    assert 'publicdomain/zero' in v['lic'], id
    shutil.copy('out/%s.m4a'%id,os.path.join(A,id+'.m4a'))
    b=open(os.path.join(A,id+'.m4a'),'rb').read()
    tags=[]
    for w in (v['name']+' '+q.get(v['slot'],'')).lower().split()+[t.lower() for t in v['tags']]:
        w=re.sub(r'[^a-z]','',w)
        if 3<=len(w)<=14 and w not in STOP and w not in tags: tags.append(w)
    items.append(dict(id=id,name=v['name'],category=v['cat'],tags=tags[:10],durationMs=v['ms'],bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),
        file='audio/%s.m4a'%id,license='CC0-1.0',source='Freesound',author=v['user'],url=v['url'],added='2026-12-13'))
body={'categories':CATS,'sounds':items}
digest=hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()
old=json.load(open(os.path.join(D,'catalog.json'))) if os.path.exists(os.path.join(D,'catalog.json')) else {}
version=old.get('version',0)+(0 if old.get('digest')==digest else 1)
cat={'schema':1,'version':version,'updated':datetime.date.today().isoformat(),'digest':digest,
     'note':'Emmavengers Studio online Sound FX. Every sound is CC0 1.0: free for commercial use, no credit required. Provenance: sounds/LICENSES.md',
     'categories':CATS,'sounds':items}
json.dump(cat,open(os.path.join(D,'catalog.json'),'w'),indent=1,ensure_ascii=False)
L=['# Online Sound FX - licences and provenance','','Served from sounds/catalog.json + sounds/audio/<id>.m4a. **Every sound is CC0 1.0** (public-domain dedication): free for commercial use in monetised videos and in the Emmavengers Studio app, no attribution required. We still credit every source below.','','Rules: individual Freesound recordings only, licence read per sound from Freesound (http://creativecommons.org/publicdomain/zero/1.0/), rated >= 4.0 with >= 3 votes. Excluded: CC BY / BY-SA / NC / Sampling+, Pixabay, Mixkit, AI-generated and synthetic test tones, and every recording already bundled in the app (the 50 ce_* Creator Essentials sounds). At most 3 sounds per uploader across app + online, 2 per uploader per category, 1 per Freesound pack per category (2 overall), so no repetitive packs.','','QA (tools/sounds/): silence trimmed, 5 ms fades, -16 LUFS max momentary (ambience -20 LUFS integrated, 6 s), true peak <= -1 dBTP, AAC 96 kbps mono 48 kHz; rejected automatically if too quiet, clipping, out of range or a near-pure tone; a duplicate check compares every file with every other file (bundled + online: SHA-256 and spectrum / loudness-envelope / duration similarity).','','| ID | Name | Category | Licence | Freesound ID | Author | Original title | URL |','|---|---|---|---|---|---|---|---|']
for it in items:
    v=qa[it['id']]; L.append('| %s | %s | %s | CC0-1.0 | %d | %s | %s | %s |'%(it['id'],it['name'],it['category'],v['fsid'],v['user'].replace('|','/'),v['title'].replace('|','/'),v['url']))
open(os.path.join(D,'LICENSES.md'),'w').write('\n'.join(L)+'\n')
tot=sum(os.path.getsize(os.path.join(A,f)) for f in os.listdir(A))
print('sounds',len(items),'version',version,'audio bytes',tot,'catalog bytes',os.path.getsize(os.path.join(D,'catalog.json')))
