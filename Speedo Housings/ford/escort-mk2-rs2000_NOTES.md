# SpeedPulser housing – Ford Escort Mk2 RS2000

`sp_speedo_ford-escort-mk2-rs2000.stl` is for the Mk2 Escort RS2000 cluster. Measurements came from a customer's photos with caliper readings.

## The speedo
- Ford push-on spigot: **Ø15.87** (5/8"), with a brass tip **Ø7.65 × 4.41** beyond its top face.
- Spigot top is about **25.5 mm** above the plastic floor: ribs **15 mm** tall, with the spigot **10.5 mm** above the rib tops. From the spigot top down to the die-cast flange it's **29.25 mm**.
- The spigot sits **central** in a channel between two ribs: about **37.5 mm** inside, **39 mm** overall.
- The two slotted screws holding the die-cast flange are in line with the channel. Going by the 29.25 vs 25.5 difference, their heads sit roughly flush with the plastic floor.
- The nearest bulb holder (in the channel, above the spigot) has its near edge **27.5 mm** from the spigot centre.

## Why not the Ford housings
- `sp_speedo_ford-escort` has the right bore (Ø16.15 × 30). But both Ford housings are **50 mm square** at the speedo end, so they'd sit on the 15 mm ribs and only get ~10 mm on the spigot.

## This housing
- Based on `sp_speedo_reliant-scimitar.stl` (the same base as the Brumby version), because its **Ø34 × 49 mm nose** drops down the 37.5 mm channel to the floor.
- **Clearances:**
  - 1.75 mm a side to the ribs.
  - The Ø46 motor body only starts 49 mm up, well above the ribs.
  - The bulb holder is 10.5 mm clear of the nose.
- **Bore** opened from Ø16.0 to **Ø16.2** full length, giving a little clearance over the Ø15.87 spigot for print tolerance.
- **Retention: 3 × M3 grub screws in M3 heat-set inserts** (Ø4.0 holes at 0/120/240°), **20 mm above the face**.
  - That's 5 mm above the rib tops, so a hex key can get at them over the ribs.
  - It also means the spigot's groove position doesn't matter.
  - Grub length: **M3 × 8** sits just under the surface with a cup point on the spigot.
- The Scimitar's Ø4 pin holes at 12.4 mm are **plugged**, because at that height they'd face the ribs. A shallow witness mark is left.
- Mesh: closed apart from three microscopic slivers (≤0.01 mm) where two grub holes meet the bore; slicers ignore them.
- Drive: same Scimitar drive peg. The brass tip ends up ~27 mm below the motor-cavity roof, so cut the drive key to suit.

## To check on the first print
- Slide it on: the nose should drop to the floor between the ribs, clear of the bulb holder and the wiring loops.
- Grubs: snug them evenly so the spigot stays central in the bore.

## To tweak
- `scripts/rs2000/build_rs2000.py`: `BORE_D`, `GRUB_H`, `INSERT_D`.
- Run `python build_rs2000.py ../../reliant/sp_speedo_reliant-scimitar.stl`, then `python fixall.py sp_speedo_ford-escort-mk2-rs2000.stl`.
