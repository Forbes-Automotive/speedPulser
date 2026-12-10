"""SpeedPulser housing for the Holden HQ (VDO Australia) clip-on speedo fitting.
Base: sp_speedo_ford.stl (FordSpeedoAdapter; housing axis = Y at x=z=25, speedo face at y=64).
Fitting (from the customer): OD 15.9, tip -> centre of retaining groove 17, groove 3 wide.
- Body stretched EXT mm (all vertices at the face move up) so the face clears the hex fitting/nuts
- Ford clip holes plugged; motor-screw counterbores re-cut Ø8.2
- Tip-stop ring (ID RING_ID) at y TIP_Y: the brass tip bottoms here, just clear of the coupler (top <= y 46.3)
- Bore opened to BORE_D above the ring (body Ø15.9 + rolled bead)
- 2 x Ø2.6 retaining-pin holes either side of the bore at TIP_Y + GROOVE (pins sit in the 3 mm groove)"""
import sys, numpy as np, time
import csg, csgfast
from stlio import load, save, volume
SRC = sys.argv[1] if len(sys.argv)>1 else 'sp_speedo_ford.stl'
OUT = sys.argv[2] if len(sys.argv)>2 else 'sp_speedo_holden-hq.stl'
CX,CZ   = 25.0,25.0
FACE0   = 64.0
EXT     = 10.0          # new face at 74
TIP_Y   = 48.0          # brass tip stop
RING_ID = 8.0           # passes the drive key, stops the Ø~11 brass tip
RING_T  = 1.5
BORE_D  = 16.2
GROOVE  = 17.0          # tip -> groove centre (customer measurement)
SPIGOT_D= 15.9
PIN_D   = 2.6           # same as the Golf clip-on concept
PIN_DEPTH = 1.2         # how far each pin sits into the spigot / groove (groove depth not yet measured)
t0=time.time()
T=load(SRC); V=T.reshape(-1,3)
V[V[:,1]>FACE0-0.01,1]+=EXT                 # stretch: face 64 -> 74 (side walls, bore, counterbores stretch with it)
FACE=FACE0+EXT
P=csg.from_tris(V.reshape(-1,3,3))
# plug the Ford clip holes (two Ø2.6 diagonal holes, 7 mm either side of the axis at y 49.5) - not used here
d=np.array([0.7071,0,-0.7071]); n=np.array([0.7071,0,0.7071]); c0=np.array([CX,49.5,CZ])
for s_ in (-1,1):
    p=c0+n*7.0*s_
    P=csgfast.union(P,csg.cyl_axis(p-d*22.0,p+d*21.4,1.45,48))
ring=csg.revolve_y([(RING_ID/2,TIP_Y-RING_T),(8.3,TIP_Y-RING_T),(8.3,TIP_Y+0.3),(RING_ID/2,TIP_Y+0.3),(RING_ID/2,TIP_Y-RING_T)],CX,CZ,128)
P=csgfast.union(P,ring)
P=csgfast.subtract(P,csg.cyl_y(CX,CZ,BORE_D/2,TIP_Y,FACE+1,160))
for (x,z) in [(14.99,32.47),(23.54,12.61),(36.47,29.94)]:   # motor-screw counterbores (re-cut Ø8.2: clean after the plugs)
    P=csgfast.subtract(P,csg.cyl_y(x,z,4.1,37.7,FACE+1,64))
yg=TIP_Y+GROOVE
# two parallel Ø2.6 retaining-pin holes either side of the bore (same layout as the Golf clip-on concept),
# running diagonally through the body; each pin sits PIN_DEPTH into the spigot (Ø15.9) at the groove
d=np.array([0.7071,0,-0.7071]); n=np.array([0.7071,0,0.7071])
off=SPIGOT_D/2-PIN_DEPTH+PIN_D/2
for s_ in (-1,1):
    p=np.array([CX,yg,CZ])+n*off*s_
    P=csgfast.subtract(P,csg.cyl_axis(p-d*40,p+d*40,PIN_D/2,48))
T=csg.to_tris(P); save(OUT,T,b'SpeedPulser Holden HQ housing')
print('tris',len(T),'vol',round(volume(T)),round(time.time()-t0,1),'s')
