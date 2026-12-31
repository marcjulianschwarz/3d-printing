---
kind: print.project
schema: 1
prefix: TSH
status: design
---

# Thread spool holder

Holders for Gütermann 100 m sewing thread spools. Two variants, 8 spools each:

- Pin rack: a pin goes into the hole at the bottom of each spool. The spools lean back by 45°, so the color shows from the front.
- Tray: the spools lie in half-round grooves.

Status: modeled from a measured spool, sliced, not printed yet.

![Pin rack](images/pin-rack.png)
![Tray](images/tray.png)

## Files

| Folder | Content |
| --- | --- |
| `project/` | `thread-spool-holder.py`: the parametric model (build123d). Writes both parts and their renders. |
| `parts/` | `pin-rack/` and `tray/` with `.3mf`, `.stl`, `.step` and `.gcode` |
| `images/` | Renders with the spools |

## Parts

| Part | Folder | Size |
| --- | --- | --- |
| [[TSH-1]] | `parts/pin-rack/` | 90.5 × 87.5 × 21.0 mm |
| [[TSH-2]] | `parts/tray/` | 99.5 × 97.5 × 12.7 mm |

## More

- [design.md](design.md): spool sizes and design decisions
- [print-settings.md](print-settings.md): slicer settings and the slice command
