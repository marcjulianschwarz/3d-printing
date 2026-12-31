---
kind: print.project
schema: 1
prefix: IWM
status: printing
---

# iPad wall mount

A magnetic wall mount for the kitchen, for an iPad Pro 11" 1st gen (2018), in landscape. Disc magnets in the mount sit at the same points as the magnets in the back of the iPad. Two shelves under the bottom edge carry the weight. The parts stick to the wall with 3M tape, no screws.

![Layout](images/layout-front-landscape.png)

Status: first version modeled, not printed yet.

## Files

| Folder | Content |
| --- | --- |
| `reference/` | Apple dimensional drawings (1st gen from 2019, 3rd gen for comparison, 12.9" 2nd gen from 2018), the magnet sheet as an image and `magnets-1st-gen.csv` with all 45 back magnets |
| `reference/details/` | Crops of Apple's magnet detail views, the polarity map and the polarity table |
| `project/` | `ipad-wall-mount.py`: the parametric model (build123d). It reads the CSV and writes the files of each part into `parts/` and the layout image. |
| `parts/` | The parts, each in its folder with `.3mf`, `.stl`, `.step` and `.gcode`, wall face down |
| `images/` | The layout on the wall (front view), the placement on the back of the iPad (`placement-back-landscape.png`) and the magnet insertion map (`magnet-insertion.png`) |

## Parts

| Part | Folder | Size | Magnets |
| --- | --- | --- | --- |
| [[IWM-1]] | `parts/lower-right/` | 82.3 × 19.4 × 14.2 mm | 11 |
| [[IWM-2]] | `parts/lower-left/` | 82.3 × 19.4 × 14.2 mm | 11 |
| [[IWM-3]] | `parts/upper-right/` | 44.1 × 20.5 × 2.7 mm | 10 |
| [[IWM-4]] | `parts/upper-left/` | 43.1 × 22.5 × 2.7 mm | 13 |
| [[IWM-6]] | `parts/lower-right-flat/` | 55.2 × 19.4 × 2.7 mm | 11 |
| [[IWM-7]] | `parts/lower-left-flat/` | 55.2 × 19.4 × 2.7 mm | 11 |

## More

- [design.md](design.md): coordinate system, magnet layout, keep-outs, the mount, magnets to buy and prices
- [print-settings.md](print-settings.md): slicer settings, magnet gluing and mounting with tape
