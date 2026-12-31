---
kind: print.project
schema: 1
prefix: IMM
status: design
---

# iPad mini wall mount

A magnetic wall mount for the iPad mini 6th gen (2021) and the iPad mini A17 Pro (2024). Both have the same 23 back magnets at the same positions with the same poles, so one set of parts fits both. Disc magnets in the mount sit at the same points as the magnets in the back of the iPad. The iPad hangs on the magnets alone. The parts stick to the wall with 3M tape, no screws.

![Layout](images/layout-front-portrait.png)

Status: modeled, not printed yet.

## Files

| Folder | Content |
| --- | --- |
| `reference/` | Apple dimensional drawings of both models, the magnet sheets as images and `magnets-mini-6th-gen.csv` with all 23 back magnets |
| `project/` | `ipad-mini-wall-mount.py`: the parametric model (build123d). It reads the CSV and writes the files of each part into `parts/` and the images. |
| `parts/` | The parts in two groups, `left/` and `right/` (front view), each with `.3mf`, `.stl`, `.step` and `.gcode`, wall face down |
| `images/` | The layout on the wall (front view), the placement on the back of the iPad and the magnet insertion map |

## Parts

| Part | Folder | Size | Magnets |
| --- | --- | --- | --- |
| [[IMM-1]] | `parts/left/bottom/` | 17.0 × 42.0 × 2.7 mm | 7 |
| [[IMM-2]] | `parts/left/middle/` | 9.8 × 27.6 × 2.7 mm | 3 |
| [[IMM-3]] | `parts/left/top/` | 14.3 × 28.9 × 2.7 mm | 5 |
| [[IMM-4]] | `parts/right/bottom/` | 10.0 × 28.8 × 2.7 mm | 3 |
| [[IMM-5]] | `parts/right/top/` | 9.2 × 18.0 × 2.7 mm | 3 |

21 magnets of Ø 3 × 2 mm in all.

## More

- [design.md](design.md): coordinate system, magnet layout, keep-outs, the mount
- [print-settings.md](print-settings.md): slicer settings, magnet gluing and mounting with tape
