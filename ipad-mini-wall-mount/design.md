# Design

## Device

| | iPad mini 6th gen (2021) | iPad mini A17 Pro (2024) |
| --- | --- | --- |
| Size | 195.4 × 134.8 × 6.3 mm | 195.4 × 134.8 × 6.3 mm |
| Weight | about 293 g | about 293 g |
| Back magnets | 23, groups BVA, BVB, BVC, BVE, BVF | the same 23, same positions and poles |
| Pencil edge | Pencil magnets PM-FH and PM-CH | Pencil Pro magnets, plus a magnet keep-out zone |

## Sources

| File | Content |
| --- | --- |
| `reference/apple-ipad-mini-6th-gen-2021.pdf` | [Apple dimensional drawing](https://developer.apple.com/download/files/accessories/dimensional-drawings/ipad-mini-6th-generation.pdf) of the mini 6, dated 2021-09-28. Sheet 3 has the magnets. |
| `reference/apple-ipad-mini-a17-pro-2024.pdf` | [Apple dimensional drawing](https://developer.apple.com/download/files/accessories/dimensional-drawings/ipad-mini-a17-pro.pdf) of the mini A17 Pro, dated 2024-10-21. Sheet 3 has the magnets and the keep-outs. |
| `reference/apple-ipad-mini-*-magnet-sheet.png` | The magnet sheets of both as images |
| `reference/magnets-mini-6th-gen.csv` | All 23 back magnets of the mini 6 with position, size and polarity, ready for CAD |

The polarity tables of both drawings are the same, row by row. The CSV is valid for both models.

## Coordinate system

- Origin (0, 0): bottom left corner of the enclosure in Apple's front view, portrait, USB-C at the bottom
- X: to the right, toward the Pencil edge. Y: up, toward the volume buttons and the top button.
- Apple draws the magnets as seen from the **front**, like on the 11" sheet. The title "system/enclosure side magnets" means the magnets near the back, not a back view.
- Apple's X applies **as is** on the wall. Mirror it (x → 134.8 − x) only when you look at the back of the iPad.

## Back magnets

| Group | Location (front view) | Count | Layout |
| --- | --- | --- | --- |
| BVA | Left edge, bottom | 7 | Column of 5 at x = 5.34, a bar at (11.92, 21.87), a triangle at (12.48, 27.04) |
| BVF | Left edge, middle | 3 | Column at x = 5.34, y = 80.13 to 97.72 |
| BVE | Left edge, top | 7 | Column of 3 at x = 5.34, a 2 × 2 cluster of small magnets at x = 5.80 / 9.77, y = 169.98 / 173.56 |
| BVB | Pencil edge, bottom | 3 | Column at x = 129.28, y = 45.25 to 64.10, in one shunt |
| BVC | Pencil edge, top | 3 | Column at x = 130.06, y = 130.45 to 138.46 |

- All positions are Apple's labels.
- Apple does not give the magnet sizes. They are measured from the drawing (±0.3 mm). Most are 3.7 mm squares. BVB-12 is a bar of 4.5 × 11 mm.
- `ipad_surface_pole` is the pole that faces out of the back, from Apple's column "polarity toward surface of enclosure". `mount_pole_toward_ipad` is the opposite pole.
- The Pencil magnets (PM) are in the edge for the Pencil. They are not in the CSV.

## Keep-outs

- **A17 Pro Pencil edge:** no magnets between y = 77.72 and 117.72 on the Pencil edge, max 0.25 mT there. The right plates end at y = 69.1 and start at y = 125.5. The script checks this.
- **A17 Pro Pencil flux lines:** at most 1.3 mT along the edge next to the Pencil magnets, at y = 63.4 to 66.2 and 129.2 to 132.0. The mount magnets BVB-13 (y = 64.10) and BVC-11 (y = 130.45) are close to these lines. If the Pencil Pro does not charge or pair while the iPad is on the wall, leave these two magnets out.
- **Hall effect sensors:** HES1 at (12.54, 45.62), inside the area of the left bottom plate. HES2 at (116.59, 40.35). If the screen turns off on the mount, take out BVA-14 and BVA-13 first.
- **Compass:** at (85.37, 173.36), far from all plates.
- **Rear camera:** top corner on the Pencil side (front view). No plate is near it.

## Magnets for the mount

The same magnets as the 11" mount: Ø 3 × 2 mm, axially magnetized, N48 to N52. 21 needed, buy at least 30.

- **Pocket:** Ø 3.2 mm, 2.1 mm deep, open toward the iPad, closed toward the wall by a 0.6 mm back with a 1.2 mm pin hole. A press fit on a raft, tested with IWM-5.
- **BVE cluster:** BVE-14 / BVE-15 and BVE-21 / BVE-22 are only 3.58 mm apart. Two 3.2 mm pockets would leave a wall of 0.38 mm. The mount keeps the diagonal pair BVE-14 and BVE-22 and leaves out BVE-15 and BVE-21. With Ø 2 mm magnets all four would fit.
- **Rubber layer:** 0.5 mm self-adhesive silicone or rubber over the iPad face, as on the 11" mount.

## Mount

![Layout](images/layout-front-portrait.png)

- **5 flat plates**, one per magnet group, 2.7 mm thick. The groups are far apart, so separate plates use less material and tape.
- **No shelf.** The mini weighs 293 g, less than the 11" (468 g), which held on the magnets alone with the flat parts.
- **Orientation:** the plates work in any orientation. The images show portrait, Pencil edge right.
- **Edges:** the plates stay 0.5 mm inside the iPad outline.
- **Wall:** 3M double-sided tape, no screws. See [print-settings.md](print-settings.md).

The model is `project/ipad-mini-wall-mount.py` (build123d). Run `uv run project/ipad-mini-wall-mount.py` to rebuild the files in `parts/` and the images.

## Decisions

| Decision | Why |
| --- | --- |
| Own project, not part of `ipad-wall-mount/` | Another device with its own magnet data, parts and prefix |
| One set of parts for the mini 6 and the mini A17 Pro | Both drawings have the same 23 back magnets at the same positions with the same poles |
| The CSV comes from the mini 6 drawing | It is valid for both. The A17 Pro drawing only adds keep-outs on the Pencil edge. |
| All positions from Apple's labels, sizes measured from the drawing (±0.3 mm) | Apple labels every magnet center but gives no sizes. The pockets do not depend on the sizes. |
| The Pencil magnets (PM) are not in the CSV | They hold the Pencil on the edge and are not for accessories on the back |
| One Ø 3 × 2 mm magnet per iPad magnet, also for long ones like BVB-12 | The same magnet and pocket as the 11" mount, already tested with IWM-5. One kind of magnet to buy. |
| BVE-15 and BVE-21 have no pocket | They are 3.58 mm from their neighbors. Two 3.2 mm pockets would leave a 0.38 mm wall. The diagonal pair BVE-14 and BVE-22 keeps both poles of the cluster. |
| 5 separate plates, one per magnet group | The groups are far apart. Long strips would cost material and tape and cross the A17 Pro keep-out. |
| Part groups `left/` and `right/` in `parts/`, named after the front view | The view on the wall, the same as the layout image |
| Flat plates, no shelf | The mini weighs 293 g. The 11" (468 g) already held on the magnets alone. |
| The plates stay 0.5 mm inside the iPad outline | They are not visible from the front |
| The right plates end below y = 77.72 and start above y = 117.72, checked by the script | The A17 Pro forbids magnets on the Pencil edge in this zone |
| BVB-13 and BVC-11 stay in the mount | They help hold the plates in place. If the Pencil Pro does not charge on the wall, take them out. |
| Pockets open toward the iPad, 0.6 mm back with a pin hole, rubber layer on top | The same build as the 11" mount, which works |
| Print settings of the 11" mount, with a raft | Tested on this printer |
| The images show portrait | The plates work in any orientation. Portrait matches Apple's drawing. |
