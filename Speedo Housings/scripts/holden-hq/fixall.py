import sys; from tfix import fix, clean; from stlio import load, save
for p in (sys.argv[1:] or ['sp_speedo_holden-hq.stl']):
    T,n=fix(load(p),tol=1e-4,ctol=2e-3); T=clean(T); save(p,T,b'SpeedPulser housing'); print(p,'tris',len(T),'open edges left',n)
