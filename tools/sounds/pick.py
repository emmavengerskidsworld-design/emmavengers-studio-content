import json,collections,sys
sys.path.insert(0,'/workspace/sfx-v075')
from slots import S
cand=json.load(open('cand.json')); meta1=json.load(open('/workspace/sfx-v075/meta.json'))
over=json.load(open('override.json')) if __import__('os').path.exists('override.json') else {}
used=set(); users=collections.Counter(); packs=collections.Counter(); ucat=collections.Counter(); pcat=collections.Counter()
for m in meta1.values():
    if m['source']=='Freesound': used.add(int(m['url'].rstrip('/').split('/')[-1])); users[m['author']]+=1
skip=set(json.load(open('reject.json'))) if __import__('os').path.exists('reject.json') else set()
picks={}
order=sorted(S,key=lambda s:len(cand.get(s[0],[])))
for (name,cat,q,a,b,e) in order:
    if over.get(name)=='DROP': continue
    must=[w for w in q.lower().split() if w not in ('small','soft','light','heavy','bright','kids','crowd')] or q.lower().split()
    for c in cand.get(name,[]):
        hay=(c['title']+' '+' '.join(c['tags'])).lower()
        if not all(w.rstrip('s') in hay for w in must): continue
        if c['id'] in used or c['id'] in skip: continue
        if over.get(name) and c['id']!=over[name]: continue
        if users[c['user']]>=3 or ucat[(cat,c['user'])]>=2: continue
        pk=c['pack']
        if pk and (packs[pk]>=2 or pcat[(cat,pk)]>=1): continue
        picks[name]=dict(c,cat=cat); used.add(c['id']); users[c['user']]+=1; ucat[(cat,c['user'])]+=1
        if pk: packs[pk]+=1; pcat[(cat,pk)]+=1
        break
json.dump(picks,open('picks.json','w'),indent=1)
cnt=collections.Counter(p['cat'] for p in picks.values())
missing=[s[0] for s in S if s[0] not in picks and over.get(s[0])!='DROP']
if '-q' not in sys.argv:
    for (name,cat,*_ ) in S:
        if name in picks: p=picks[name]; print('%-9s %-20s <- %-40s %4.1fs %-14s'%(cat,name,p['title'][:40],p['dur'],p['user'][:14]))
print(dict(cnt),'total',len(picks),'missing',missing)
