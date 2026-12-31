---
kind: print.project
schema: 1
prefix: HH
status: done
---

# Headphone holder

An under-desk hook for over-ear headphones. Designed from a phone scan of the headphones in ScanRuler, printed on a Monoprice Select Mini.

![Final holder](images/holder-final-30mm.png)

## Files

| Folder | Content |
| --- | --- |
| `scan/` | The original Scaniverse export (`.zip`) and the unpacked scan (`headphones-scan.obj` with `.mtl` and texture `.jpg`) |
| `project/` | `headphone-holder.scanruler`: the ScanRuler project with the scan, the measurements and the parametric model |
| `parts/headphone-holder/` | [[HH-1]]: `headphone-holder.3mf`, `.stl`, `.step` and `.gcode`, the final version, lying on its side |
| `images/` | Renders of each version and of the fit on the scan |
| `parts/headphone-holder/archive/v1-111mm/` | The first version (111 mm long, 50 mm wide). Not for printing. |

## Final part

- Size: 86 × 70 × 30 mm
- Volume: 37.5 cm³ (27 g of PLA with the print settings used)
- Fits headbands up to 35 mm wide and about 20 mm thick
- The band top rests 40 mm below the desk

## More

- [design.md](design.md): scan measurements, design decisions and the versions
- [print-settings.md](print-settings.md): slicer settings and mounting
- [workflow.md](workflow.md): from phone scan to printed part, for the next project
