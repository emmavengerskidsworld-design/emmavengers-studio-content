"""Duplicate / near-duplicate check across the bundled ce_* pack + the online ol_* catalog."""
import glob,os,hashlib,subprocess,itertools,json,re,sys
import numpy as np
SR=16000
def dec(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).astype(np.float64)
files=sorted(glob.glob('/workspace/emmavengers-android/app/src/main/assets/sfx/ce_*.m4a'))+sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'out/*.m4a'))
edges=np.geomspace(60,7900,33); F={}
for f in files:
    x=dec(f); n=1024; fr=np.fft.rfftfreq(n,1/SR)
    fr_=[np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n))) for i in range(0,max(1,len(x)-n),n//2)] or [np.abs(np.fft.rfft(np.pad(x,(0,n-len(x)))*np.hanning(n)))]
    S=np.array(fr_)**2; B=np.stack([S[:,(fr>=edges[i])&(fr<edges[i+1])].sum(1) for i in range(32)],1)+1e-12; L=np.log10(B)
    spec=L.mean(0); spec=(spec-spec.mean())/(spec.std()+1e-9)
    env=np.log10(S.sum(1)+1e-12); env=np.interp(np.linspace(0,len(env)-1,64),np.arange(len(env)),env); env=(env-env.mean())/(env.std()+1e-9)
    F[f]=dict(sha=hashlib.sha256(open(f,'rb').read()).hexdigest(),d=len(x)/SR,spec=spec,env=env,L=L)
sha={}; dup=[]
for f,v in F.items():
    if v['sha'] in sha: dup.append((sha[v['sha']],f))
    sha[v['sha']]=f
near=[]; top=[]
for a,b in itertools.combinations(files,2):
    A,Bv=F[a],F[b]; sc=float(np.dot(A['spec'],Bv['spec'])/32); ec=float(np.dot(A['env'],Bv['env'])/64)
    dr=min(A['d'],Bv['d'])/max(A['d'],Bv['d'])
    score=sc*0.5+ec*0.3+dr*0.2
    top.append((score,os.path.basename(a),os.path.basename(b),sc,ec,dr))
    if sc>0.97 and ec>0.93 and dr>0.9: near.append((os.path.basename(a),os.path.basename(b),round(sc,3),round(ec,3),round(dr,2)))
top.sort(reverse=True)
print('files',len(files),'| exact sha256 duplicates',len(dup),'| near-identical pairs (spectrum corr>0.97 & envelope corr>0.93 & duration ratio>0.9):',len(near))
for n in near: print('  NEAR',n)
print('closest 6 pairs:'); [print('   %.3f %s ~ %s (spec %.2f env %.2f dur %.2f)'%t) for t in top[:6]]
sys.exit(1 if dup or near else 0)
