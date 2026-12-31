# Print settings

Printer: Monoprice Select Mini V1. PLA.

## Orientation

Both parts print as modeled, plate on the bed. No supports.

## Settings

The spools weigh about 10 g each. The settings are for speed, not strength.

| Setting | Value | Why |
| --- | --- | --- |
| Layer height | 0.2 mm | 0.28 mm saves only about 10 % more |
| Walls | 2 lines | |
| Top / bottom | 0.6 mm (3 layers) | |
| Infill | 10 % grid | |
| Speeds | print 50, infill 60, outer wall 40, inner wall 50, top/bottom 45 mm/s | Cura's defaults are 30 mm/s for walls and skin |
| Supports | Off | |
| Adhesion | Skirt | |

## Slicing

From the repo root:

```sh
for p in pin-rack tray; do
  python3 -I tools/slice.py thread-spool-holder/parts/$p/spool-$p.stl --set wall_line_count=2 --set infill_sparse_density=10 --set top_thickness=0.6 --set bottom_thickness=0.6 --set speed_print=50 --set speed_infill=60 --set speed_wall_0=40 --set speed_wall_x=50 --set speed_topbottom=45
done
```

| Part | Time | Filament |
| --- | --- | --- |
| pin-rack | 142 min | 8.8 m |
| tray | 187 min | 12.4 m |

## Use

Push a spool onto a pin with its bottom hole. If the pin is too tight, sand it lightly or set `SPOOL_HOLE_D` higher in the script.
