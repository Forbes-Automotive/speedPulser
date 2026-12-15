# SpeedPulser housing – Smiths 5/8" UNF, lamp clearance

`sp_speedo_smiths_5-8in-unf_lamp.stl` is for a Smiths speedo with the usual 5/8"-18 UNF drive, but with a panel lamp right next to the drive. Measurements came from the customer's sketch and photos.

## The speedo
- Case Ø84.
- Drive boss: plain Ø14.5 for the first 10 mm off the case, then 5/8"-18 UNF thread up to 24 mm, then the brass tip (about Ø10) out to 32 mm.
- Inside the tip: wide for about 8 mm, then the 2.5 mm square.
- Lamp: Ø8 bulb holder. Its near edge is 11.75 from the drive centre (19 from the far side of the boss), and it stands 10 proud of the case. So it's level with where the thread starts.

## Why not the standard Smiths 5/8" UNF housing
- Same thread, but the narrow version has a Ø38 nose. The face lands right on top of the lamp, with no room for its wire.

## What's changed from `sp_speedo_smiths_5-8in-unf_narrow.stl`
- The last **12 mm** of the nose is slimmed to **Ø20**. The lamp sits 1.75 clear of it, and the shoulder is about 12 mm above the top of the lamp, so the wire has room.
- Because the nose is round, it doesn't matter where the housing ends up when it's screwed tight. No notch needed.
- The three motor-screw counterbores are filled in inside the slim nose, so the thread keeps a solid ~2 mm wall all round. They're still open from the shoulder down, so the screws drop in from the shoulder (sit the head to the outside of the hole as it goes past the nose).
- Everything else (motor cavity, coupler bore, tip pocket, clip slot) is the same as the narrow housing.
- Mesh: closed apart from a couple of tiny slivers. Slicers repair them automatically.

## To check
- The tip pocket tapers from Ø10.3 to Ø9.7, so a Ø10 tip should stop the housing about 1 mm before the end of the thread. That gives a touch more clearance over the lamp.
- The speedo's square is 2.5 mm. Use the same drive key as the standard Smiths kit, cut so it reaches about 10 mm into the tip.
- Print the nose solid (or 100% infill near the thread), as it's a thinner wall than the standard one.

## To tweak
- `scripts/smiths-lamp/build_smiths_lamp.py`: `NOSE_R` (slim nose radius) and `NOSE_L` (slim length).
- Run `python build_smiths_lamp.py ../../smiths/sp_speedo_smiths_5-8in-unf_narrow.stl`, then `python fixall.py sp_speedo_smiths_5-8in-unf_lamp.stl`.
