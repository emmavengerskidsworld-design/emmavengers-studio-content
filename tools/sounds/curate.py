import json,re,sys,time,os,collections
sys.path.insert(0,'/workspace/sfx-v075')
from fs import search, good, BAD
from slots import S
import fs as F
F.FIELDS+=',pack'
meta1=json.load(open('/workspace/sfx-v075/meta.json'))
used_ids=set(); used_users=collections.Counter(); used_packs=collections.Counter()
for m in meta1.values():
    if m['source']=='Freesound':
        used_ids.add(int(m['url'].rstrip('/').split('/')[-1])); used_users[m['author']]+=1
cand=json.load(open('cand.json')) if os.path.exists('cand.json') else {}
for (name,cat,q,a,b,elec) in S:
    if name in cand: continue
    rs=search(q,a,b); time.sleep(1.0)
    ok=[r for r in rs if good(r) and (elec or not BAD.search(r['name']+' '+' '.join(r['tags'])))]
    cand[name]=[dict(id=r['id'],title=r['name'],dur=r['duration'],user=r['username'],pack=r.get('pack'),rating=r['avg_rating'],votes=r['num_ratings'],dl=r['num_downloads'],prev=r['previews']['preview-hq-mp3'],url=r['url'],lic=r['license'],tags=r['tags'][:12]) for r in ok[:25]]
    json.dump(cand,open('cand.json','w'))
    print(name,len(ok),flush=True)
