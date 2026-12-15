import sys; from tfix import fix, clean; from stlio import load,save
for p in (sys.argv[1:] or ['SpeedPulser_Ford_PostMount_Housing.STL','SpeedPulser_Ford_PostMount_BasePlate.STL']):
    T,n=fix(load(p),tol=1e-4); T=clean(T); save(p,T,b'SpeedPulser post-mount'); print(p,'tris',len(T))
