import numpy as np
import csg
from csg import Polygon, Node, EPS
def _split_all(node, polys):
    """split polys by every plane in the tree (both sides kept)"""
    out=[]; stack=[(node,polys)]
    while stack:
        nd,ps=stack.pop()
        if nd is None or nd.plane is None: out+=ps; continue
        f=[];b=[]
        for p in ps: nd.plane.split(p,f,b,f,b)
        if f: stack.append((nd.front,f)) if nd.front else out.extend(f)
        if b: stack.append((nd.back,b)) if nd.back else out.extend(b)
    return out
def _inside(points, T):
    """parity ray cast along +x, +y, +z (majority vote); per-point bbox prefilter"""
    mn=T.min(1); mx=T.max(1)
    res=np.zeros((len(points),3),bool)
    for k in range(3):
        a,b=[i for i in range(3) if i!=k]
        for n,P in enumerate(points):
            m=(mn[:,a]<=P[a])&(mx[:,a]>=P[a])&(mn[:,b]<=P[b])&(mx[:,b]>=P[b])&(mx[:,k]>=P[k])
            if not m.any(): continue
            t=T[m]; v0=t[:,0]; e1=t[:,1]-v0; e2=t[:,2]-v0
            d=np.zeros(3); d[k]=1.0
            p=np.cross(d,e2); det=np.einsum('ij,ij->i',e1,p); ok=np.abs(det)>1e-12
            inv=np.where(ok,1/np.where(ok,det,1),0)
            s=P-v0; u=np.einsum('ij,ij->i',s,p)*inv
            q=np.cross(s,e1); vv=(q@d)*inv; tt=np.einsum('ij,ij->i',q,e2)*inv
            hit=ok&(u>=0)&(vv>=0)&(u+vv<=1)&(tt>1e-9)
            res[n,k]=hit.sum()%2==1
    return res.sum(1)>=2
def _op(A,B,mode,pad=1e-3):
    BV=np.vstack([p.v for p in B]); lo=BV.min(0)-pad; hi=BV.max(0)+pad
    near=[];far=[]
    for p in A: (near if (p.v.max(0)>=lo).all() and (p.v.min(0)<=hi).all() else far).append(p)
    import time; t0=time.time(); TA=csg.to_tris(A)
    bt=Node(B)
    keepA=bt.clip_polys(near)              # parts of near-A outside B
    an=Node(near) if near else None
    frags=_split_all(an,list(B)) if an else list(B)
    C=np.array([f.v.mean(0) for f in frags])
    t1=time.time(); ins=_inside(C,TA); print(f'   near {len(near)} frags {len(frags)} split {t1-t0:.1f}s inside {time.time()-t1:.1f}s',flush=True)
    if mode=='sub': keepB=[f.flipped() for f,i in zip(frags,ins) if i]
    else:           keepB=[f for f,i in zip(frags,ins) if not i]
    return far+keepA+keepB
def subtract(A,B): return _op(A,B,'sub')
def union(A,B):    return _op(A,B,'uni')
