# Print settings

Printer: Monoprice Select Mini (120 × 120 × 120 mm bed). The same settings as the 11" mount, see `../ipad-wall-mount/print-settings.md`.

## Orientation

Print each part with the wall face on the bed. The files in `parts/` are already in this orientation. The pockets open upward. Print all 5 parts in one job.

## Settings

| Setting | Value |
| --- | --- |
| Layer height | 0.2 mm |
| Walls | 3 lines |
| Top / bottom | 0.6 mm |
| Infill | 100 % |
| Supports | Off |
| Adhesion | Raft, 4 mm margin, 0.35 mm air gap |
| Bed temperature | 45 °C, also for the first layer |
| Hole compensation | none |

## Slicing

Run from the repo root:

```sh
for p in left/bottom left/middle left/top right/bottom right/top; do
  python3 -I tools/slice.py ipad-mini-wall-mount/parts/$p/ipad-mini-mount-${p/\//-}.stl --set wall_line_count=3 --set top_thickness=0.6 --set bottom_thickness=0.6 --set infill_sparse_density=100 --set material_bed_temperature=45 --set material_bed_temperature_layer_0=45 --set adhesion_type=raft --set raft_margin=4 --set raft_base_margin=4 --set raft_interface_margin=4 --set raft_surface_margin=4 --set raft_base_thickness=0.3 --set raft_interface_thickness=0.3 --set raft_surface_thickness=0.2 --set raft_airgap=0.35 --set layer_0_z_overlap=0.15
done
```

| Part | Time | Filament |
| --- | --- | --- |
| left/bottom | 19 min | 1.02 m |
| left/middle | 8 min | 0.41 m |
| left/top | 11 min | 0.60 m |
| right/bottom | 8 min | 0.44 m |
| right/top | 5 min | 0.25 m |

## Magnets

21 magnets of Ø 3 × 2 mm. Mark the N face of all magnets first, as described in `../ipad-wall-mount/print-settings.md`. Then insert them by the colors of the picture: red 'up' means marked face up, blue 'dn' means marked face down. A drop of CA glue goes into the pocket first.

![Magnet insertion](images/magnet-insertion.png)

Check each part on the back of the iPad. It must snap into one clear position. Then cover the iPad face with 0.5 mm self-adhesive rubber.

![Placement on the back of the iPad](images/placement-back-portrait.png)

The image shows the back of the iPad lying face down. Left and right are swapped against the view on the wall.

## Mounting

The same as the 11" mount: 3M VHB 4941F, about 15 cm for all 5 parts. Snap the parts onto the back of the iPad, pull off the liners, press the iPad against the wall for 30 seconds and lift it off. Wait 24 hours before you hang the iPad.
