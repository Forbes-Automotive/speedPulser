"""SpeedPulser housing: Smiths 5/8"-18 UNF with clearance for a panel lamp beside the drive.
Base: sp_speedo_smiths_5-8in-unf_narrow.stl (axis = Y at x=25, z=23.5; speedo face at y=74; Ø38 nose y 60-74,
internal 5/8" UNF thread y 57-74, Ø47 body below).
Lamp (from the customer's sketch): Ø8 bulb holder, near edge 11.75 from the drive centre, standing 10 proud of the
speedo case; the drive thread starts 10 above the case, so the housing face lands about level with the top of the lamp.
- The last NOSE_L mm of the nose is slimmed to Ø(2*NOSE_R) so the lamp and its wire sit under a shoulder NOSE_L above the face
- The three motor-screw counterbores (Ø8 at r 12.48) are filled inside the slim nose (r < NOSE_R) so the thread
  keeps a solid wall; they stay open from the shoulder down, so the screws still drop in from the shoulder."""
import sys, time
import csg, csgfast
from stlio import load, save, volume
SRC = sys.argv[1] if len(sys.argv)>1 else 'sp_speedo_smiths_5-8in-unf_narrow.stl'
OUT = sys.argv[2] if len(sys.argv)>2 else 'sp_speedo_smiths_5-8in-unf_lamp.stl'
CX,CZ  = 25.0,23.5
FACE   = 74.0
NOSE_R = 10.0     # slim nose radius (thread major r 7.94; lamp near edge r 11.75)
NOSE_L = 12.0     # slim length, from the face down to the shoulder
FILL_RI= 8.2      # fill ring inner radius: just outside the thread crests
t0=time.time()
T=load(SRC); P=csg.from_tris(T)
YS=FACE-NOSE_L
# 1) fill the counterbore grooves inside the slim nose (ring r 8.2 -> NOSE_R+0.4), kept just under the face
fill=csg.revolve_y([(FILL_RI,YS-0.3),(NOSE_R+0.4,YS-0.3),(NOSE_R+0.4,FACE-0.3),(FILL_RI,FACE-0.3),(FILL_RI,YS-0.3)],CX,CZ,160)
P=csgfast.union(P,fill)
# 2) cut the nose back to Ø2*NOSE_R for the last NOSE_L mm
cut=csg.revolve_y([(NOSE_R,YS),(30.0,YS),(30.0,FACE+1),(NOSE_R,FACE+1),(NOSE_R,YS)],CX,CZ,160)
P=csgfast.subtract(P,cut)
T=csg.to_tris(P); save(OUT,T,b'SpeedPulser Smiths 5/8 UNF lamp clearance')
print('tris',len(T),'vol',round(volume(T)),round(time.time()-t0,1),'s')
