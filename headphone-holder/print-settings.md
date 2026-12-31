# Print settings

Printer: Monoprice Select Mini (120 × 120 × 120 mm bed). Slicer: UltiMaker Cura with its Monoprice profile. Material: generic PLA.

## Orientation

Lay the part on its large side (86 × 70 mm on the bed, 30 mm high). The two screw holes are then one above the other on the plate face. `parts/headphone-holder/headphone-holder.3mf` is already in this orientation.

- No supports. Nothing overhangs more than the 2 mm edge rounds and the tops of the 4.5 mm screw holes.
- Cura's Model Assistant warns about missing support. Ignore it. Supports would fill the hook and the screw holes and mark the saddle.
- The layers run along the hook, which is the strong direction.

## Settings used for the first print

| Setting | Value |
| --- | --- |
| Profile | Fast, 0.22 mm |
| Infill | 20 %, Gyroid |
| Walls | 1.6 mm (4 lines) |
| Top / bottom | 0.8 mm |
| Supports | Off |
| Adhesion | Off (skirt only) |
| Cura estimate | 2 h 10 min, 27 g, 8.99 m |

## Settings for the next print

| Setting | Value | Why |
| --- | --- | --- |
| Walls | 1.2 mm (3 lines) | Enough for the load. The strip beside the screw holes still prints solid. |
| Infill pattern | Lines | Fastest on a simple printer. Gyroid has many short moves and can stutter. |
| Infill density | 15 % | The sections are 6 to 10 mm thick, so the walls carry most of the load. |

Do not use fewer than 3 walls. Do not use Fine (0.13 mm). It takes about a third longer and gives no benefit on this part.

## Slicing

`parts/headphone-holder/headphone-holder.gcode` uses the settings for the next print. To slice again, run from the repo root:

```sh
python3 -I tools/slice.py headphone-holder/parts/headphone-holder/headphone-holder.stl --set layer_height=0.22 --set wall_line_count=3 --set top_thickness=0.8 --set bottom_thickness=0.8 --set infill_sparse_density=15 --set infill_pattern=lines
```

Estimate: 109 min, 7.85 m of filament.

## Mounting

- Screws: 4 mm countersunk wood screws, about 16 mm long (6 mm plate plus about 10 mm into the desk).
- The screw length must be less than the desk thickness plus 6 mm, or the tips come through the top.
- Drill 2.5 mm pilot holes.
- Tighten gently. The wall beside each countersink is only about 2.5 mm.
- Test the fit by hand before you mount the holder.
