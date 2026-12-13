import json,os,sys,subprocess,urllib.request,hashlib,re
sys.path.insert(0,'/workspace/sfx-v075'); os.chdir('/workspace/sfx-v075')
src=open('process.py').read(); exec(src[:src.index('res={}')].replace('from picks import P',''))
os.chdir('/workspace/sfx-v075/step2'); os.makedirs('raw',exist_ok=True); os.makedirs('out',exist_ok=True)
from names import DROP,RENAME
from scipy.signal import find_peaks
def feats(x):
    n=4096; fr=np.fft.rfftfreq(n,1/SR); band=(fr>60)&(fr<16000)
    frames=[x[i:i+n]*np.hanning(n) for i in range(0,max(1,len(x)-n),n//2)] or [np.pad(x,(0,n-len(x)))*np.hanning(n)]
    S=np.mean([np.abs(np.fft.rfft(f))**2 for f in frames],axis=0)[band]+1e-20
    flat=10*np.log10(np.exp(np.mean(np.log(S)))/np.mean(S)); db=10*np.log10(S/S.max()); pk,_=find_peaks(db,height=-30,distance=8)
    return flat,len(pk)
def slug(n): return 'ol_'+re.sub(r'[^a-z]+','_',n.lower()).strip('_')
picks=json.load(open('picks.json')); qa=json.load(open('qa.json')) if os.path.exists('qa.json') else {}
rej=set(json.load(open('reject.json')))
for slot,p in picks.items():
    if slot in DROP: continue
    name=RENAME.get(slot,slot); id=slug(name); cat=p['cat']
    if id in qa and qa[id]['fsid']==p['id']: continue
    raw='raw/%d.mp3'%p['id']
    if not os.path.exists(raw): urllib.request.urlretrieve(p['prev'],raw)
    x=decode(raw); amb=cat=='ambience'; mx=6.0 if amb else (5.5 if cat=='cinematic' else 4.5)
    if not amb: x=trim(x)
    n=int(mx*SR)
    if len(x)>n:
        if amb: x=fades(liveliest(x,n),.4,.7)
        else: x=fades(x[:n],.005,min(.8,mx*.18))
    else: x=fades(x,.005,.02 if len(x)>.2*SR else .005)
    if len(x)<int(.35*SR): x=np.concatenate([x,np.zeros(int(.35*SR)-len(x))])
    L0=integ(x) if amb else stmax(x); tgt=-20.0 if amb else -16.0
    y=x*10**((tgt-L0)/20); pk=tp(y)
    if pk>-2.0:
        over=pk+2.0; lim=min(over,6.0); y*=10**((-(over-lim))/20)
        if lim>0.3: y=limit(y,10**(-2.0/20))
        pk=tp(y)
        if pk>-1.5: y*=10**((-1.5-pk)/20)
    f='out/%s.m4a'%id
    enc=lambda: subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','96k','-ar','48000','-ac','1','-movflags','+faststart',f],input=y.astype(np.float64).tobytes(),check=True)
    enc(); z=decode(f); P2=tp(z)
    for it in range(6):
        if P2<=-1.0: break
        y*=10**((-1.0-P2-0.4)/20); enc(); z=decode(f); P2=tp(z)
    d=len(z)/SR; I=integ(z); M=stmax(z); fl,npk=feats(z); fails=[]
    if not (0.35-0.01<=d<=mx+0.02): fails.append('duration')
    if P2>-1.0: fails.append('peak')
    if M<-26 or I<-35: fails.append('quiet')
    if npk<3 or fl<-60: fails.append('pure-tone')
    if fails:
        print('FAIL',slot,p['title'][:30],fails,flush=True); rej.add(p['id']); os.remove(f); continue
    qa[id]=dict(slot=slot,name=name,cat=cat,fsid=p['id'],title=p['title'],user=p['user'],pack=p['pack'],url=p['url'],lic=p['lic'],tags=p['tags'],
        ms=int(round(d*1000)),tp=round(P2,2),I=round(I,1),M=round(M,1),flat=round(fl,1),peaks=npk,bytes=os.path.getsize(f),sha256=hashlib.sha256(open(f,'rb').read()).hexdigest())
    json.dump(qa,open('qa.json','w'),indent=1)
json.dump(sorted(rej),open('reject.json','w'))
# drop stale outputs whose slot now maps to another pick
keep={k for k,v in qa.items() if v['slot'] in picks and picks[v['slot']]['id']==v['fsid'] and v['slot'] not in DROP}
for k in list(qa):
    if k not in keep: qa.pop(k); os.path.exists('out/%s.m4a'%k) and os.remove('out/%s.m4a'%k)
json.dump(qa,open('qa.json','w'),indent=1)
print('ok',len(qa))
