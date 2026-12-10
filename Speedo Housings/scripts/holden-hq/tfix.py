import numpy as np
from scipy.spatial import cKDTree
def weld(T,tol=1e-4):
    from scipy.sparse.csgraph import connected_components
    from scipy.sparse import coo_matrix
    V=T.reshape(-1,3); n=len(V)
    pr=cKDTree(V).query_pairs(tol*2,output_type='ndarray')
    k,lab=connected_components(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(n,n)),directed=False)
    first=np.zeros(k,int); first[lab[::-1]]=np.arange(n)[::-1]
    return V[first].copy(), lab.reshape(-1,3)
def open_edges(F):
    E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]; Es=np.sort(E,axis=1)
    _,inv,c=np.unique(Es,axis=0,return_inverse=True,return_counts=True)
    return (c[inv]%2==1).reshape(3,-1).T   # per face, per edge
def fix(T,tol=1e-4,maxit=30,ctol=3e-4):
    V,F=weld(T,tol)
    for it in range(maxit):
        F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
        O=open_edges(F)
        if not O.any(): break
        cand=np.unique(np.r_[F[O[:,0]][:,[0,1]].ravel(),F[O[:,1]][:,[1,2]].ravel(),F[O[:,2]][:,[2,0]].ravel()])
        tree=cKDTree(V[cand])
        newF=[];changed=0
        for fi in range(len(F)):
            f=F[fi]; done=False
            for e in range(3):
                if not O[fi,e]: continue
                a,b=f[e],f[(e+1)%3]; o=f[(e+2)%3]
                pa,pb=V[a],V[b]; L=np.linalg.norm(pb-pa)
                ks=tree.query_ball_point((pa+pb)/2,L/2+ctol)
                hits=[]
                for k in ks:
                    vk=cand[k]
                    if vk in (a,b): continue
                    t=(V[vk]-pa)@(pb-pa)/(L*L)
                    if t<=1e-6 or t>=1-1e-6: continue
                    if np.linalg.norm(pa+t*(pb-pa)-V[vk])<ctol: hits.append((t,vk))
                if hits:
                    hits.sort(); chain=[a]+[h[1] for h in hits]+[b]
                    for i in range(len(chain)-1): newF.append([chain[i],chain[i+1],o])
                    done=True; changed+=1; break
            if not done: newF.append(list(f))
        F=np.array(newF)
        if changed==0: break
    O=open_edges(F)
    return V[F], int(O.sum())
def clean(T,tol=1e-4):
    V,F=weld(T,tol)
    F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    key=np.sort(F,axis=1)
    # orientation sign: even/odd permutation relative to sorted
    def par(f):
        a,b,c=f; return 1 if (a<b<c or b<c<a or c<a<b) else -1
    from collections import defaultdict
    groups=defaultdict(list)
    for i,(k,f) in enumerate(zip(map(tuple,key),F)): groups[k].append((par(f),i))
    keep=[]
    for k,lst in groups.items():
        pos=[i for s,i in lst if s>0]; neg=[i for s,i in lst if s<0]
        n=min(len(pos),len(neg)); pos=pos[n:]; neg=neg[n:]   # cancel opposite pairs
        keep+= pos[:1]+neg[:1]                                # drop exact duplicates
    return V[F[sorted(keep)]]
