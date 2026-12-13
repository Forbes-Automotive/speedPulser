"""SpeedPulser housing for the Ford Escort Mk2 RS2000 cluster.
Base: sp_speedo_reliant-scimitar.stl (Z = housing axis, speedo face at z=-57, nose Ø34 x 49).
- Bore opened Ø16.0 -> Ø16.2 full length (RS2000 spigot is Ø15.87, standing 25.5 above the floor, + Ø7.65 x 4.41 brass tip)
- Scimitar Ø4 pin holes (12.4 above the face) plugged: at that height they face the 15 mm channel ribs
- 3 x Ø4.0 holes for M3 heat-set inserts + M3 grub screws at GRUB_H above the face, clear of the rib tops"""
import sys, numpy as np, time
import csg, csgfast
from stlio import load, save, volume
SRC = sys.argv[1] if len(sys.argv)>1 else 'sp_speedo_reliant-scimitar.stl'
OUT = sys.argv[2] if len(sys.argv)>2 else 'sp_speedo_ford-escort-mk2-rs2000.stl'
FACE_Z  = -57.0
OLD_Z   = -44.62        # Scimitar pin-hole centre
BORE_D  = 16.2          # was 16.0
GRUB_H  = 20.0          # insert/grub hole centre above the face (ribs are 15 mm)
INSERT_D= 4.0           # M3 heat-set insert hole, through to the bore
ANGLES  = (0,120,240)   # same angles as the Scimitar holes (clear of the motor-screw counterbores)
R_OUT   = 17.0
t0=time.time()
P=csg.from_tris(load(SRC))
def ax(a): t=np.radians(a); return np.array([np.cos(t),np.sin(t),0.0])
for a in ANGLES:   # plug old holes first (leaves a <=0.2 mm witness dimple outside)
    u=ax(a); c=np.array([0,0,OLD_Z])
    P=csgfast.union(P,csg.cyl_axis(c+u*(BORE_D/2-0.6),c+u*(R_OUT-0.2),2.15,96))   # pokes into the bore; trimmed by the bore cut
P=csgfast.subtract(P,csg.cyl_axis([0,0,FACE_Z-1],[0,0,1.0],BORE_D/2,192))     # open the bore, face to cavity
for a in ANGLES:   # new insert / grub holes
    u=ax(a); c=np.array([0,0,FACE_Z+GRUB_H])
    P=csgfast.subtract(P,csg.cyl_axis(c+u*(BORE_D/2-1),c+u*(R_OUT+3),INSERT_D/2,64))
T=csg.to_tris(P); save(OUT,T,b'SpeedPulser Ford Escort Mk2 RS2000 housing')
print('tris',len(T),'vol',round(volume(T)),round(time.time()-t0,1),'s')
