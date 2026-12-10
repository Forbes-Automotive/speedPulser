# Minimal BSP CSG (port of csg.js), float64, positions only.
import numpy as np, sys
sys.setrecursionlimit(1000000)
EPS=1e-5
COPLANAR,FRONT,BACK,SPANNING=0,1,2,3
class Plane:
    __slots__=('n','w')
    def __init__(s,n,w): s.n=n; s.w=w
    @staticmethod
    def from_pts(a,b,c):
        n=np.cross(b-a,c-a); l=np.linalg.norm(n)
        n=n/l; return Plane(n,float(n@a))
    def flip(s): s.n=-s.n; s.w=-s.w
    def split(s,poly,cf,cb,f,b):
        V=poly.v; d=V@s.n-s.w
        types=np.where(d<-EPS,BACK,np.where(d>EPS,FRONT,COPLANAR))
        pt=0
        for t in types: pt|=int(t)
        if pt==COPLANAR:
            (cf if s.n@poly.plane.n>0 else cb).append(poly)
        elif pt==FRONT: f.append(poly)
        elif pt==BACK: b.append(poly)
        else:
            fv=[];bv=[]; n=len(V)
            for i in range(n):
                j=(i+1)%n; ti=types[i]; tj=types[j]; vi=V[i]; vj=V[j]
                if ti!=BACK: fv.append(vi)
                if ti!=FRONT: bv.append(vi)
                if (ti|tj)==SPANNING:
                    t=(s.w-s.n@vi)/(s.n@(vj-vi)); v=vi+t*(vj-vi)
                    fv.append(v); bv.append(v)
            if len(fv)>=3: f.append(Polygon(np.array(fv),poly.plane))
            if len(bv)>=3: b.append(Polygon(np.array(bv),poly.plane))
class Polygon:
    __slots__=('v','plane')
    def __init__(s,v,plane=None):
        s.v=v; s.plane=plane if plane is not None else Plane.from_pts(v[0],v[1],v[2])
    def flipped(s):
        p=Plane(-s.plane.n,-s.plane.w); return Polygon(s.v[::-1].copy(),p)
class Node:
    __slots__=('plane','front','back','polys')
    def __init__(s,polys=None):
        s.plane=None; s.front=None; s.back=None; s.polys=[]
        if polys: s.build(polys)
    def invert(s):
        stack=[s]
        while stack:
            nd=stack.pop()
            nd.polys=[p.flipped() for p in nd.polys]
            if nd.plane: nd.plane.flip()
            nd.front,nd.back=nd.back,nd.front
            if nd.front: stack.append(nd.front)
            if nd.back: stack.append(nd.back)
    def clip_polys(s,polys):
        if s.plane is None: return list(polys)
        f=[];b=[]
        for p in polys: s.plane.split(p,f,b,f,b)
        if s.front: f=s.front.clip_polys(f)
        if s.back: b=s.back.clip_polys(b)
        else: b=[]
        return f+b
    def clip_to(s,bsp):
        stack=[s]
        while stack:
            nd=stack.pop()
            nd.polys=bsp.clip_polys(nd.polys)
            if nd.front: stack.append(nd.front)
            if nd.back: stack.append(nd.back)
    def all_polys(s):
        out=[]; stack=[s]
        while stack:
            nd=stack.pop(); out+=nd.polys
            if nd.front: stack.append(nd.front)
            if nd.back: stack.append(nd.back)
        return out
    def build(s,polys):
        stack=[(s,polys)]
        while stack:
            nd,ps=stack.pop()
            if not ps: continue
            if nd.plane is None: nd.plane=Plane(ps[0].plane.n.copy(),ps[0].plane.w)
            f=[];b=[]
            for p in ps: nd.plane.split(p,nd.polys,nd.polys,f,b)
            if f:
                if nd.front is None: nd.front=Node()
                stack.append((nd.front,f))
            if b:
                if nd.back is None: nd.back=Node()
                stack.append((nd.back,b))
def from_tris(T):
    out=[]
    for t in np.asarray(T,float):
        if np.linalg.norm(np.cross(t[1]-t[0],t[2]-t[0]))<1e-9: continue
        out.append(Polygon(t.copy()))
    return out
def to_tris(polys):
    T=[]
    for p in polys:
        for i in range(1,len(p.v)-1): T.append([p.v[0],p.v[i],p.v[i+1]])
    return np.array(T)
def subtract(A,B):
    a=Node(A); b=Node(B)
    a.invert(); a.clip_to(b); b.clip_to(a); b.invert(); b.clip_to(a); b.invert(); a.build(b.all_polys()); a.invert()
    return a.all_polys()
def union(A,B):
    a=Node(A); b=Node(B)
    a.clip_to(b); b.clip_to(a); b.invert(); b.clip_to(a); b.invert(); a.build(b.all_polys())
    return a.all_polys()
# ---- primitives (Y is the housing axis) ----
def cyl_y(cx,cz,r,y0,y1,seg=96,r1=None):
    r1=r if r1 is None else r1
    a=np.linspace(0,2*np.pi,seg,endpoint=False)
    bot=np.c_[cx+r*np.cos(a),np.full(seg,y0),cz+r*np.sin(a)]
    top=np.c_[cx+r1*np.cos(a),np.full(seg,y1),cz+r1*np.sin(a)]
    P=[Polygon(bot.copy()),Polygon(top[::-1].copy())]
    for i in range(seg):
        j=(i+1)%seg
        P.append(Polygon(np.array([bot[j],bot[i],top[i],top[j]])))
    # make sure outward: check bottom normal points -y
    if P[0].plane.n[1]>0: P=[p.flipped() for p in P]
    return P
def prism_y(loop2d,y0,y1):
    """loop2d: convex CCW-or-CW polygon in (x,z); extruded along y."""
    L=np.asarray(loop2d,float); n=len(L)
    bot=np.c_[L[:,0],np.full(n,y0),L[:,1]]; top=np.c_[L[:,0],np.full(n,y1),L[:,1]]
    P=[Polygon(bot.copy()),Polygon(top[::-1].copy())]
    for i in range(n):
        j=(i+1)%n; P.append(Polygon(np.array([bot[j],bot[i],top[i],top[j]])))
    if P[0].plane.n[1]>0: P=[p.flipped() for p in P]
    return P

def _bbox(polys):
    V=np.vstack([p.v for p in polys]); return V.min(0),V.max(0)
def subtract_local(A,B,pad=1e-3):
    """csg.js subtract, but A polygons outside B's bbox are never split."""
    lo,hi=_bbox(B); lo=lo-pad; hi=hi+pad
    def near(p): return (p.v.max(0)>=lo).all() and (p.v.min(0)<=hi).all()
    a=Node(A); b=Node(B)
    a.invert()
    stack=[a]
    while stack:
        nd=stack.pop()
        nr=[p for p in nd.polys if near(p)]; fr=[p for p in nd.polys if not near(p)]
        nd.polys=fr+b.clip_polys(nr)
        if nd.front: stack.append(nd.front)
        if nd.back: stack.append(nd.back)
    b.clip_to(a); b.invert(); b.clip_to(a); b.invert()
    a.build(b.all_polys()); a.invert()
    return a.all_polys()

def revolve_y(profile,cx,cz,seg=96):
    """profile: list of (r,y) from bottom-axis to top-axis, r>=0; first and last r may be 0 (caps)."""
    a=np.linspace(0,2*np.pi,seg,endpoint=False)
    rings=[np.c_[cx+r*np.cos(a),np.full(seg,y),cz+r*np.sin(a)] for r,y in profile]
    P=[]
    for k in range(len(profile)-1):
        A,B=rings[k],rings[k+1]; rA,rB=profile[k][0],profile[k+1][0]
        for i in range(seg):
            j=(i+1)%seg
            if rA==0: q=np.array([A[0],B[i],B[j]])
            elif rB==0: q=np.array([A[j],A[i],B[0]])
            else: q=np.array([A[j],A[i],B[i],B[j]])
            if np.linalg.norm(np.cross(q[1]-q[0],q[2]-q[0]))>1e-12: P.append(Polygon(q))
    # orientation: check volume sign
    V=sum(np.dot(p.v[0],np.cross(p.v[i],p.v[i+1])) for p in P for i in range(1,len(p.v)-1))
    if V<0: P=[p.flipped() for p in P]
    return P
def cyl_axis(p0,p1,r,seg=32):
    """closed cylinder between points p0,p1"""
    p0=np.asarray(p0,float); p1=np.asarray(p1,float); ax=p1-p0; L=np.linalg.norm(ax); ax/=L
    u=np.cross(ax,[0,1,0] if abs(ax[1])<0.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(ax,u)
    a=np.linspace(0,2*np.pi,seg,endpoint=False)
    c0=np.array([p0+r*(np.cos(t)*u+np.sin(t)*v) for t in a]); c1=c0+ax*L
    P=[Polygon(c0[::-1].copy()),Polygon(c1.copy())]
    for i in range(seg):
        j=(i+1)%seg; P.append(Polygon(np.array([c0[i],c0[j],c1[j],c1[i]])))
    V=sum(np.dot(p.v[0],np.cross(p.v[i],p.v[i+1])) for p in P for i in range(1,len(p.v)-1))
    if V<0: P=[p.flipped() for p in P]
    return P
def union_local(A,B,pad=1e-3):
    """csg.js union with A polys outside B's bbox left unsplit."""
    lo,hi=_bbox(B); lo=lo-pad; hi=hi+pad
    def near(p): return (p.v.max(0)>=lo).all() and (p.v.min(0)<=hi).all()
    a=Node(A); b=Node(B)
    stack=[a]
    while stack:
        nd=stack.pop()
        nr=[p for p in nd.polys if near(p)]; fr=[p for p in nd.polys if not near(p)]
        nd.polys=fr+b.clip_polys(nr)
        if nd.front: stack.append(nd.front)
        if nd.back: stack.append(nd.back)
    b.clip_to(a); b.invert(); b.clip_to(a); b.invert()
    a.build(b.all_polys())
    return a.all_polys()
