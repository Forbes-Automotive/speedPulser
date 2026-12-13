import numpy as np, struct
def load(p):
    d=open(p,'rb').read()
    if d[:5]==b'solid' and b'facet' in d[:300]:
        v=[]
        for line in d.decode(errors='ignore').splitlines():
            s=line.strip().split()
            if s and s[0]=='vertex': v.append([float(x) for x in s[1:4]])
        return np.array(v).reshape(-1,3,3)
    n=struct.unpack('<I',d[80:84])[0]
    a=np.frombuffer(d[84:84+n*50],dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]))
    return a['v'].astype(float)
def save(p,T,name=b'mesh'):
    T=np.asarray(T,float)
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); l=np.linalg.norm(n,axis=1); l[l==0]=1; n/=l[:,None]
    a=np.zeros(len(T),dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]))
    a['n']=n; a['v']=T
    with open(p,'wb') as f:
        f.write(name.ljust(80,b' ')); f.write(struct.pack('<I',len(T))); f.write(a.tobytes())
def area_norm(T):
    c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(c,axis=1)/2
    n=c/np.where(A[:,None]>0,2*A[:,None],1); return A,n
def volume(T):
    return np.einsum('ij,ij->i',T[:,0],np.cross(T[:,1],T[:,2])).sum()/6
