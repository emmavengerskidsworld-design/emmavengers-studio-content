"""Faithful Python port of the Studio motion engine (Preset.kt Eases/PresetEngine, Homography.kt, MotionShader FS)."""
import json, math
import numpy as np

EASES = ["linear","inCubic","outCubic","inOutCubic","outQuint","inOutSine","outBack","outElastic","outBounce","spring","hold","inQuad","outQuad","inOutQuad","inExpo","outExpo","inBack"]
CH = ["tx","ty","sx","sy","s","rot","rx","ry","alpha","blur","reveal","rgb","glow"]
REST = [0,0,1,1,1,0,0,0,1,0,1,0,0]
MIN = [-4,-4,-8,-8,-8,-3600,-180,-180,0,0,0,0,0]
MAX = [4,4,8,8,8,3600,180,180,1,1,1,1,1]
def cl(t): return min(1.0,max(0.0,t))
def ease(name,t):
    t=cl(t); n=name or "linear"
    if n=="linear": return t
    if n=="inCubic": return t**3
    if n=="outCubic": return 1-(1-t)**3
    if n=="inOutCubic": return 4*t**3 if t<.5 else 1-(-2*t+2)**3/2
    if n=="outQuint": return 1-(1-t)**5
    if n=="inOutSine": return -(math.cos(math.pi*t)-1)/2
    if n=="outBack":
        x=t-1; s=1.70158; return 1+(s+1)*x**3+s*x*x
    if n=="outElastic":
        if t in (0,1): return t
        return 2**(-10*t)*math.sin((t*10-.75)*(2*math.pi/3))+1
    if n=="outBounce":
        x=t; nn=7.5625; d=2.75
        if x<1/d: return nn*x*x
        if x<2/d: x-=1.5/d; return nn*x*x+.75
        if x<2.5/d: x-=2.25/d; return nn*x*x+.9375
        x-=2.625/d; return nn*x*x+.984375
    if n=="spring":
        return 1.0 if t>=1 else 1-math.exp(-6*t)*math.cos(9*t)
    if n=="hold": return 1.0 if t>=1 else 0.0
    if n=="inQuad": return t*t
    if n=="outQuad": return 1-(1-t)**2
    if n=="inOutQuad": return 2*t*t if t<.5 else 1-(-2*t+2)**2/2
    if n=="inExpo": return 0.0 if t==0 else 2**(10*t-10)
    if n=="outExpo": return 1.0 if t==1 else 1-2**(-10*t)
    if n=="inBack":
        c=1.70158; return (c+1)*t**3-c*t*t
    return t
def sample(keys,u):
    if u<=keys[0][0]: return keys[0][1]
    if u>=keys[-1][0]: return keys[-1][1]
    lo,hi=0,len(keys)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if keys[m][0]<=u: lo=m
        else: hi=m
    a,b=keys[lo],keys[hi]; span=b[0]-a[0]
    if span<=0: return b[1]
    e=a[2] if len(a)>2 else "linear"
    return a[1]+(b[1]-a[1])*ease(e,(u-a[0])/span)
def _fl(x): return x-math.floor(x)
F32=np.float32
def noise(x,seed):
    """float32 arithmetic on purpose: the Kotlin engine hashes in Float, and the result of the hash is very sensitive to rounding."""
    x=F32(x); i=F32(math.floor(x)); f=F32(x-i)
    def h(n):
        a=F32(F32(F32(n)+F32(F32(seed)*F32(57.13)))*F32(127.1)); s=F32(F32(math.sin(float(a)))*F32(43758.547)); return float(F32(F32(s-F32(math.floor(s)))*F32(2))-F32(1))
    w=float(F32(f*f)*F32(F32(3)-F32(2)*f)); a=h(float(i)); b=h(float(i)+1); return a+(b-a)*w
def wave(w,u):
    x=w.get("freq",1)*u+w.get("phase",0); sh=w.get("shape","sin")
    if sh=="abs": s=abs(math.sin(math.pi*x))
    elif sh=="cos01": s=(1-math.cos(2*math.pi*x))/2
    elif sh=="noise": s=noise(x,w.get("phase",0))
    elif sh=="pulse": f=_fl(x); s=math.exp(-((f-.1)/.06)**2)
    elif sh=="saw": s=_fl(x)
    elif sh=="square": s=1.0 if _fl(x)<.5 else -1.0
    else: s=math.sin(2*math.pi*x)
    env=w.get("env","none"); e={"fadeOut":1-u,"fadeIn":u,"bell":math.sin(math.pi*u)}.get(env,1.0)
    return w.get("amp",0)*e*s
def pose(p,u):
    u=cl(u); v=[]
    for i,c in enumerate(CH):
        tr=p.get("tracks",{}).get(c)
        v.append(sample(tr,u) if tr else REST[i])
    for w in p.get("waves",[]):
        c=CH.index(w["ch"]); v[c]+=wave(w,u)
    v=[min(MAX[i],max(MIN[i],x)) for i,x in enumerate(v)]
    wp=p.get("wipe",[1,0]); an=p.get("anchor",[0,0])
    return dict(tx=v[0],ty=v[1],sx=v[2]*v[4],sy=v[3]*v[4],rot=v[5],rx=v[6],ry=v[7],alpha=v[8],blur=v[9],reveal=v[10],rgb=v[11],wx=wp[0],wy=wp[1],ax=an[0],ay=an[1],glow=v[12],shape=p.get('wipeShape','linear'))
def forward(P,a):
    r=math.radians
    cz,sz=math.cos(r(-P["rot"])),math.sin(r(-P["rot"])); cx,sx=math.cos(r(P["rx"])),math.sin(r(P["rx"])); cy,sy=math.cos(r(P["ry"])),math.sin(r(P["ry"]))
    rz=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]); rxm=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]); rym=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
    R=rym@rxm@rz
    pax=P["ax"]*2*a; pay=-P["ay"]*2
    rsx=R[0,0]*P["sx"]*pax+R[0,1]*P["sy"]*pay; rsy=R[1,0]*P["sx"]*pax+R[1,1]*P["sy"]*pay; rsz=R[2,0]*P["sx"]*pax+R[2,1]*P["sy"]*pay
    tx=P["tx"]*2*a+pax-rsx; ty=-P["ty"]*2+pay-rsy; tz=-rsz
    d=3.2
    m=np.array([[R[0,0]*a*P["sx"],R[0,1]*P["sy"],tx],[R[1,0]*a*P["sx"],R[1,1]*P["sy"],ty],[R[2,0]*a*P["sx"],R[2,1]*P["sy"],tz]])
    return np.array([[m[0,0]*d/a,m[0,1]*d/a,m[0,2]*d/a],[m[1,0]*d,m[1,1]*d,m[1,2]*d],[m[2,0],m[2,1],m[2,2]+d]])
def render(img,P,prevP=None,blurdir=(0,0)):
    """img: float array HxWx3 0..1 (y down). Returns rendered frame (same shader maths)."""
    H_,W_=img.shape[:2]; a=W_/H_
    Fm=forward(P,a)
    if abs(np.linalg.det(Fm))<1e-9: return np.zeros_like(img)
    inv=np.linalg.inv(Fm)
    ys,xs=np.mgrid[0:H_,0:W_]
    ox=(xs+.5)/W_*2-1; oy=1-(ys+.5)/H_*2          # GL y-up output coords
    s=inv[0,0]*ox+inv[0,1]*oy+inv[0,2]; t=inv[1,0]*ox+inv[1,1]*oy+inv[1,2]; z=inv[2,0]*ox+inv[2,1]*oy+inv[2,2]
    ok=z>0; z=np.where(ok,z,1)
    u=s/z*.5+.5; v=t/z*.5+.5   # v in GL (y-up) texture space
    def tap(uu,vv):
        inside=(uu>=0)&(vv>=0)&(uu<=1)&(vv<=1)
        px=np.clip(uu*W_-.5,0,W_-1); py=np.clip((1-vv)*H_-.5,0,H_-1)
        x0=np.floor(px).astype(int); y0=np.floor(py).astype(int); x1=np.minimum(x0+1,W_-1); y1=np.minimum(y0+1,H_-1)
        fx=(px-x0)[...,None]; fy=(py-y0)[...,None]
        c=(img[y0,x0]*(1-fx)*(1-fy)+img[y0,x1]*fx*(1-fy)+img[y1,x0]*(1-fx)*fy+img[y1,x1]*fx*fy)
        return np.where(inside[...,None],c,0.0)
    B=cl(P["blur"])*.025; M=blurdir
    if B>1e-4 or (M[0]*M[0]+M[1]*M[1])>1e-7:
        c=np.zeros((H_,W_,3))
        for k in range(-4,5):
            f=k/4.0; ang=k*2.39996
            c+=tap(u+M[0]*.5*f+B*abs(f)*math.cos(ang), v+M[1]*.5*f+B*abs(f)*math.sin(ang))
        c/=9
    else: c=tap(u,v)
    G=cl(P["rgb"])*.02
    if G>1e-5:
        c[...,0]=tap(u+G,v)[...,0]; c[...,2]=tap(u-G,v)[...,2]
    Rv=cl(P["reveal"]); sh=P.get("shape","linear")
    if sh=="circle": wipe=np.sqrt((ox*a)**2+oy**2)/math.sqrt(a*a+1)
    elif sh=="diamond": wipe=(np.abs(ox)+np.abs(oy))/2
    elif sh=="splitx": wipe=np.abs(ox)
    elif sh=="splity": wipe=np.abs(oy)
    elif sh=="clock": wipe=np.mod(np.arctan2(ox,oy)/(2*math.pi),1.0)
    else: wipe=(ox*P["wx"]+oy*P["wy"])*.5+.5
    e=np.clip((wipe-(Rv-.02))/.0201,0,1); vis=np.ones_like(wipe) if Rv>=.999 else 1-e*e*(3-2*e)
    out=c*cl(P["alpha"])*vis[...,None]
    out=np.where(ok[...,None],out,0.0)
    gl=P.get("glow",0)
    if gl>0:
        inside=((u>=0)&(u<=1)&(v>=0)&(v<=1)&ok)[...,None]
        out=np.where(inside,out+(1-out)*gl*vis[...,None],out)
    return out
def spans_in(ms,dur): return ms
