# SpeedPulser housing – Holden HQ (VDO Australia clip-on)

`sp_speedo_holden-hq.stl` is for the Holden HQ speedo head (VDO Australia, Holden 2829819). The cable clips on and is held by a clip in a groove.

## The fitting
- **Measured by the customer:** OD **15.9**, tip to the groove centre **17**, groove width **3**.
- **Estimated from photos:**
  - Brass tip tube about Ø11, about 12 mm long.
  - Rolled bead about Ø16, just below the tube.
  - Hex at the base, about 32 mm from the tip.
  - Two small nuts on the case, about 13 mm either side of the spigot.

## Why `sp_speedo_ford` doesn't fit as is
- The bore steps from Ø15.94 to Ø14.29 at y 44.
- On the Holden, the bead would stop on that step and the Ø11 brass tip would run about 11 mm down into the coupler.

## What's changed from `ford/sp_speedo_ford.stl`
- **Body:** 10 mm longer (74 mm overall). The face sits about 6 mm above the hex and nuts.
- **Tip stop:** a ring (ID 8) at y 48. The brass tip bottoms on it, just above the coupler (coupler top ≤ y 46.3), and the drive key passes through.
  - Because of the ring, the coupler has to go onto the motor shaft before the motor goes into the housing. It can't be pushed in from the speedo end.
- **Bore:** **Ø16.2** above the ring, for the Ø15.9 body and the bead.
- **Retention:** our retaining pins, same idea as the Golf clip-on housing.
  - **Two parallel Ø2.6 holes**, one each side of the bore, run diagonally through the body from the chamfer flat to the opposite corner.
  - They sit **17 mm above the tip stop (y 65)**, on the 3 mm groove.
  - Each pin sits **1.2 mm into the Ø15.9 spigot**, i.e. 8.05 mm off-centre. `PIN_DEPTH` sets this.
  - Each hole crosses a motor-screw counterbore. That's harmless: the screw heads sit 27 mm lower and go in before the pins.
- **Other changes:**
  - The Ford clip holes (two Ø2.6 diagonal holes at y 49.5) are plugged.
  - The motor-screw counterbores are re-cut at Ø8.2 and run up to the new face.
- **Mesh:** closed apart from a handful of tiny slivers. Slicers repair them automatically.

## Still to confirm before it's a regular part
- Bead OD. If it's over 16.2, the bore needs opening up.
- Groove root diameter, to confirm the pins can sit 1.2 mm deep.
- Brass tip OD and the square drive inside it.
- Tip to the top of the hex, so the face clearance holds.

## To tweak
- `scripts/holden-hq/build_holden.py`: `EXT`, `TIP_Y`, `GROOVE`, `BORE_D`, `RING_ID`, `PIN_D`, `PIN_DEPTH`.
- Run `python build_holden.py ../../ford/sp_speedo_ford.stl`, then `python fixall.py sp_speedo_holden-hq.stl`.
