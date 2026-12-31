# Design

## Measurements from the scan

The headphones lay folded on a cutting mat. The headband lay flat on its side, so a section through the scan shows its curve directly.

| Value | Scan | Used | How |
| --- | --- | --- | --- |
| Band inner radius | 57.7 mm | 58 mm | Circle fit to a section at half the band height (worst point 0.9 mm off) |
| Band width | 35.5 mm | 35 mm | Height of the band above the mat. Confirmed with a ruler. |
| Band thickness | about 20 mm | 20 mm | Width of the band in the top view, padding included |

- Scale check: the mat grid has 1 cm marks. The grid reads about 10 mm in the scan, so the scale is correct within a few percent.
- Accuracy: a phone scan is good to about 1 mm. The true band radius is probably between 55 and 61 mm.
- The scan came in metres with inverted normals. ScanRuler fixed the normals on an edited copy. No other cleanup was necessary.

## Design decisions

- **Mounting:** a flat plate with two countersunk holes for 4 mm wood screws. The holes are behind the arm, so a screwdriver can reach them from below.
- **Drop:** the band top rests 40 mm below the desk. This gives space to lift the band off.
- **Saddle:** convex, with the same radius as the band (58 mm). The weight spreads over the full width. A smaller radius puts all the weight on one line and can dent the padding. A larger radius puts it on the two edges.
- **Saddle length:** 45 mm, which is the band width plus 10 mm of play. 40 mm (5 mm play) is possible. Less than 3 mm of play can jam the band against the lip.
- **Lip:** 12 mm high at the front, so the headphones cannot slide off.
- **Width:** 30 mm. Narrower than about 25 mm can dent foam padding and lets the headphones tip sideways.
- **Profile:** one closed outline with no cut-outs. Each print layer is one continuous loop, so the nozzle does not stop or travel inside a layer.
- **Rounds:** R6 at the plate root, R4 where the saddle meets the arm and the lip, a full round on the lip top, R5 on the outer bottom corners and R2 on all side edges.

## Versions

| Version | Size | Volume | Change |
| --- | --- | --- | --- |
| v1 | 111 × 72 × 50 mm | 80.3 cm³ | First design. Screws one behind the other on a 50 mm plate. |
| v2 | 86 × 70 × 40 mm | 49.3 cm³ | Plate 25 mm with screws side by side, width 40 mm, arm 8 mm, saddle bar 10 mm |
| v3 (final) | 86 × 70 × 30 mm | 37.5 cm³ | Width 30 mm, screws 16 mm apart |

## Parameters in the ScanRuler project

Change these in the Reverse engineer workspace. The model follows.

| Parameter | Value | Sets |
| --- | --- | --- |
| `band_w` | 35 | Headband width (reference) |
| `band_t` | 20 | Headband thickness, sets the saddle height |
| `band_r` | 58 | Headband inner radius |
| `drop` | 40 | Band top below the desk |
| `holder_w` | 30 | Holder width across the band |
| `saddle_r` | `band_r` | Saddle crown radius |
| `edge_r` | 2.9 | Lip top round |
| `crown_edge_r` | 2 | Round on all side edges |

The side profile and the screw positions are fixed coordinates, not parameters.

The project has two placement features. **Print orientation** is on and lays the part on its side at the origin. **Place on scan** is off and puts the holder in the scanned headband to check the fit. Turn on only one of them at a time.

![Fit on the scan](images/holder-fit-on-scan-section.png)

## Ideas not built

- Side cheeks of 3 to 4 mm at the saddle edges, if the headphones slide sideways.
- A shorter saddle (40 mm) for a tighter fit.
