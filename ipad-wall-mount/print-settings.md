# Print settings

Printer: Monoprice Select Mini (120 × 120 × 120 mm bed). Slicer: UltiMaker Cura with its Monoprice profile.

## Material

PETG is better in a kitchen (heat, steam). PLA works away from the stove and out of direct sun.

## Orientation

Print each part with the wall face on the bed. The files in `parts/` are already in this orientation.

- The 0.6 mm back lies on the bed. The pockets open upward, toward the iPad. Nothing bridges.
- The lip of the lower parts has a 45° underside. No supports.
- Print all 4 parts in one job. They fit on the bed together.

## Settings

| Setting | Value | Why |
| --- | --- | --- |
| Layer height | 0.2 mm | Gives a back of 3 layers |
| Walls | 1.2 mm (3 lines) | |
| Top / bottom | 0.6 mm | The back is the bottom. It must be solid. |
| Infill | 100 % | The parts are thin. Solid is stronger and adds almost no time. |
| Supports | Off | |
| Adhesion | Raft, 4 mm margin, 0.35 mm air gap | The first parts printed directly on the bed were very hard to remove and came out 0.6 to 0.8 mm too large at the bottom. The raft peels off cleanly. |
| Bed temperature | 45 °C, also for the first layer | |
| Hole compensation | none | The pocket test IWM-5 on a raft gave a press fit with the 3.2 mm model pocket. `hole_xy_offset=0.5` had made all pockets too loose. |

Removing a part: peel the raft off the part after the print.

The first raft prints fused with the part. The command-line slicer had pressed the first part layer 0.02 mm into the raft, because it does not evaluate Cura's raft formulas. The slice command now sets the raft layer thicknesses, the air gap and the Z overlap explicitly.

## Slicing

The G-code of each part is in its folder in `parts/`. To slice again after a model change, run from the repo root:

```sh
for p in upper-left upper-right lower-left-flat lower-right-flat lower-left lower-right; do
  python3 -I tools/slice.py ipad-wall-mount/parts/$p/ipad-mount-$p.stl --set wall_line_count=3 --set top_thickness=0.6 --set bottom_thickness=0.6 --set infill_sparse_density=100 --set material_bed_temperature=45 --set material_bed_temperature_layer_0=45 --set adhesion_type=raft --set raft_margin=4 --set raft_base_margin=4 --set raft_interface_margin=4 --set raft_surface_margin=4 --set raft_base_thickness=0.3 --set raft_interface_thickness=0.3 --set raft_surface_thickness=0.2 --set raft_airgap=0.35 --set layer_0_z_overlap=0.15
done
```

| Part | Time | Filament |
| --- | --- | --- |
| upper-left | 25 min | 1.33 m |
| upper-right | 24 min | 1.26 m |
| lower-left | 48 min | 2.55 m |
| lower-right | 47 min | 2.55 m |
| lower-left-flat | 28 min | 1.50 m |
| lower-right-flat | 28 min | 1.50 m |

## Magnets

You need 45 magnets of Ø 3 × 2 mm. See [design.md](design.md#magnets-for-the-mount).

![Placement on the back of the iPad](images/placement-back-landscape.png)

The image shows the back of the iPad lying face down. Left and right are swapped against the view on the wall: the upper-right part lies on the left, next to the Smart Connector. The camera is top right.

### Polarity

The pockets open toward the iPad. The open face of each magnet must be the pole that attracts the iPad magnet below it. The colors on the image show it, from Apple's polarity table: red means N toward the iPad, blue means S toward the iPad.

1. **Mark all N faces at once:** stack the magnets into one column. In a stack all magnets point the same way. Find the pole of the top face with a compass: the north end of the needle points at a south pole. Turn the stack so N is on top and mark the top face of every magnet with a marker as you take them off one by one.
2. **Insert:** lay the part with the pocket openings up, turned as it hangs on the wall. On the lower parts the shelf is at the bottom. On the upper parts, match the pocket pattern to the picture. The upper-right pattern looks almost the same turned by 180°, so check the colors twice. Follow the picture below: red 'up' means marked face up, blue 'dn' means marked face down. Put a drop of CA glue into the pocket first. The pin hole in the back lets you push a wrong magnet out before the glue cures.
   ![Magnet insertion](images/magnet-insertion.png)

3. **Check on the iPad:** lay the iPad face down and put the part on its back at its position on the image, openings toward the iPad. It must snap into one clear position. A wrong magnet pushes the part away at that point.
4. **Rubber layer:** stick a 0.5 mm self-adhesive silicone or rubber sheet over the iPad face of the part and cut it to shape. It holds the magnets in, protects the iPad and gives grip.

Without the rubber layer the bare magnets touch the iPad and can scratch it.

## Mounting

| Tape | Size | Price | Link |
| --- | --- | --- | --- |
| 3M VHB 4941F, grey foam | 19 mm × 3 m × 1.1 mm | 11.62 € (15 Nov 2026) | [Amazon.de](https://www.amazon.de/dp/B00EDLCS9S) |

- 4941F is 4941 with a film liner. The tape is the same.
- The 4 parts need about 25 cm: 2 × 82 mm for the lower parts and 2 × 44 mm for the upper parts.
- The tape adds 1.1 mm between the wall and the parts.
- Alternative: 3M Command strips or tesa Powerstrips, if you want to remove the mount later without damage. They are weaker. With the flat lower parts the tape carries the whole weight, so prefer VHB. With the shelf parts the shelves carry the weight and strips are enough.

1. Clean the wall and the part backs with isopropyl alcohol.
2. Put tape on the wall face of each part. Cover the whole face of the lower parts.
3. Snap all 4 parts onto the back of the iPad. The iPad is the alignment jig.
4. Pull off the liners and press the iPad with the parts against the wall, level. Press firmly for 30 seconds.
5. Lift the iPad off carefully. The parts stay on the wall.
6. VHB reaches full strength after about 24 hours. Do not hang the iPad before.

Notes:

- The mount goes on a normal painted wall. The paint must be at least 4 weeks old. Kitchen walls often carry a grease film, so wipe with isopropyl alcohol, quickly so the paint does not soften.
- Test first: stick 2 cm of tape at a hidden spot, wait a day and pull it off. If paint comes off easily, use tesa Powerstrips or Command strips instead.
- VHB often bonds to the paint more strongly than the paint bonds to the wall. To remove a part, warm it with a hair dryer and cut through the tape with dental floss or fishing line. Expect to touch up the paint.
- When you take the iPad off, tilt it away from the top. Do not pull it straight off. This keeps the load on the tape low.
