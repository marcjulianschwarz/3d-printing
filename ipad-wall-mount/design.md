# Design

## Device

iPad Pro 11" 1st generation (2018), MTXQ2FD/A, Wi-Fi, model A1980.

- Size: 247.6 × 178.5 × 5.9 mm
- Weight: 468 g
- Same outer size as the 2nd gen (2020). The rear camera is different: small and round on the 1st gen.

## Sources

| File | Content |
| --- | --- |
| `reference/apple-ipad-pro-11-1st-gen-2019.pdf` | Apple Accessory Design Guidelines, June 2019, pages 158 to 160. The only Apple drawing for the 1st gen. Apple removed it from the current site. Taken from the [Wayback Machine copy](http://web.archive.org/web/20190610010722/https://developer.apple.com/accessories/Accessory-Design-Guidelines.pdf). |
| `reference/apple-ipad-pro-11-1st-gen-magnet-sheet.png` | Page 159 (magnets, Hall effect sensors, polarity) as an image |
| `reference/details/` | Crops of the magnet detail views AJ, AK, AH and AG (scale 4:1), the polarity map and the polarity table |
| `reference/apple-ipad-pro-11-3rd-gen-2021.pdf` | [Current Apple drawing](https://developer.apple.com/download/files/accessories/dimensional-drawings/ipad-pro-11-inch-3rd-generation.pdf) of the 3rd gen. For comparison only. |
| `reference/apple-ipad-pro-12.9-2nd-gen-2018.pdf` | Apple Accessory Design Guidelines, Nov 2018, pages 121 to 124: the iPad Pro 12.9" 2nd gen (2017), Wi-Fi, Wi-Fi + Cellular and the magnet sheet. Taken from the [Wayback Machine copy](https://web.archive.org/web/20181201000000/https://developer.apple.com/accessories/Accessory-Design-Guidelines.pdf). It has no back magnets, only the spine magnets in the Smart Connector edge and the cover flap magnets behind the display. |
| `reference/apple-ipad-pro-12.9-2nd-gen-magnet-sheet.png` | Page 123 (magnets, Hall effect sensors, polarity) as an image |
| `reference/magnets-1st-gen.csv` | All 45 back magnets of the 1st gen with position, size and polarity, ready for CAD |

The 3rd gen layout is **not** the same as the 1st gen. The corner groups BV1 and BV4 match. BV2 and BV3 are different. Use only the 1st gen data.

## Coordinate system

- Origin (0, 0): center of the middle Smart Connector contact on the back
- X: horizontal, positive toward the edge with the Apple Pencil magnets and the volume buttons
- Y: up, toward the edge with the front camera
- Apple draws the magnets as seen from the **front** (display side)
- The edges of the iPad: x = ±89.25. The bottom edge is about 12.0 mm below the origin (Apple detail H, "to enclosure"). Check this with calipers before the first print.

For the mount: Apple's X applies **as is** when you look at the wall with the iPad on it. Mirror X (x → −x) only when you look at the back of the iPad, for example when it lies face down.

## Back magnets

45 magnets in 4 groups. The magnets on the edges (Pencil, cover, Hall effect sensors) are not for accessories on the back. They are not part of this list.

| Group | Location (front view) | Count | Layout |
| --- | --- | --- | --- |
| BV1 | Bottom left | 11 | Pair at x = −61.48, 3 × 3 grid at x = −25.68 to −16.28 |
| BV2 | Bottom right | 10 | Two columns at x = 27.92 / 32.27 and two at 57.62 / 62.02 |
| BV3 | Top right | 13 | Column at x = 27.92, row of 6 at y = 220.95, column at x = 62.00 |
| BV4 | Top left | 11 | Pair at x = −61.47, 3 × 3 grid at x = −25.68 to −16.28 |

- The magnets are blocks of about 3.5 × 3.5 mm on a pitch of 4.70 mm. Some are longer (up to 6.5 mm), some are smaller (2.1 to 2.9 mm), two are triangles.
- Apple does not give the magnet sizes. They are measured from the 4:1 detail views (±0.2 mm).
- Most Y values come from Apple's labels. Six values in BV2 are measured from the drawing (±0.3 mm), see column `y_source` in the CSV.
- The polarity is **not** a simple checkerboard. Each magnet has its own pole. See the CSV.
- `ipad_surface_pole` is the pole that faces out of the back of the iPad. `mount_pole_toward_ipad` is the opposite pole. The mount magnet must show it toward the iPad so that the two attract.

## Keep-outs

- **Hall effect sensors:** one on the left edge (y ≈ 167 to 177) and one near the top right (x ≈ 69, y ≈ 200 to 213). A strong magnet there can turn the screen off. The BV3 column at x = 62 is close to sensor 2. If the screen turns off on the mount, remove the magnets BV3-81 to BV3-83.
- **Antennas:** Apple asks for no metal in bands at the top and bottom edge. The BV groups lie partly inside them. Test the Wi-Fi signal with the prototype.
- **Rear camera:** top left as seen from the back. Keep a recess or open space there.
- **Smart Connector:** the three contacts at the origin. Keep them free.

## Magnets for the mount

One disc magnet per iPad magnet, at the same position.

- **Size:** Ø 3 × 2 mm, axially magnetized, N48 to N52, nickel-plated
- **Why 3 mm:** the closest pair of centers (BV1-21 and BV1-22) is 4.32 mm apart. With 3.2 mm pockets this leaves a wall of 1.1 mm. 4 mm discs leave no wall.
- **Count:** 45 needed. Buy at least 60, because these small magnets break easily.
- **Pocket:** Ø 3.2 mm, 2.1 mm deep, open toward the iPad, closed toward the wall by a 0.6 mm back with a 1.2 mm pin hole. The magnet sits 0.1 mm below the surface.
- **Rubber layer:** 0.5 mm self-adhesive silicone or rubber over the iPad face. It holds the magnets in, protects the iPad and adds friction. The open pockets bring the magnets 0.6 mm closer to the iPad than a closed skin would.
- **Glue:** CA glue or 2-component epoxy
- **Weight:** a ledge under the bottom edge carries the weight. The magnets only hold the iPad against the wall.

### Polarity

With 45 magnets and mixed poles it is easy to put one in the wrong way round. Mark the N face of all magnets first, then insert them by the colors of the placement image. See [print-settings.md](print-settings.md#polarity).

The first version had the pockets open toward the wall and a skin toward the iPad. There the iPad could turn each magnet itself. With the pockets open toward the iPad this no longer works, but the hold is stronger.

### Prices for Ø 3 × 2 mm (15 Nov 2026)

| Shop | Product | Grade | Price | Per piece | Note |
| --- | --- | --- | --- | --- | --- |
| [supermagnete.de](https://www.supermagnete.de/scheibenmagnete-neodym/scheibenmagnet-durchmesser-3mm-hoehe-2mm-neodym-n45-vernickelt_S-03-02-N) | S-03-02-N, packs of 20 | N48, about 300 g | 60 pcs: 12.60 € · 140 pcs: 25.20 € | 0.24 / 0.21 / 0.18 / 0.16 € at 20 / 60 / 140 / 360 pcs | Minimum order value 20 €, plus shipping |
| [Amazon.de, MTS Magnete](https://www.amazon.de/s?k=MTS+Magnete+3x2) | 100 pcs | N48 | 18.86 € | 0.19 € | Price from a search snapshot. 5.0 stars from only 2 ratings. |
| [Amazon.de, supermagnete store](https://www.amazon.de/Neodym-Scheiben-Magnet-vernickelt-Supermagnete/dp/B008YGBVYQ) | 100 pcs | N48 | not read | | Same magnet as S-03-02-N. Amazon blocked the page read. |
| [Amazon.de, DGDUBRB](https://www.amazon.de/DGDUBRB-Magnete-Stark-6x2/dp/B0D9L86PWS) | 120 pcs | not given | not read | | Reviews report many broken magnets. Avoid. |
| [deinemagneten.de](https://deinemagneten.de/produkt/neodym-scheiben-minimagnete-o3x2mm-n52-runder-starkmagnet-mit-hoher-zugkraft/) | single pieces | N52, about 360 g | 100 pcs: 9.00 € | 0.17 / 0.13 / 0.09 € at 1 / 10 / 50+ pcs | Not on the requested list. Cheapest and strongest. Plus shipping. |
| [mtsmagnete.de](https://www.mtsmagnete.de/en/neodymium-disc-magnet-3x2mm-nickel-plated-grade-n48-magnetized-by-2-mm/a-2615) | 100 pcs minimum | N48 | 16.00 € | 0.16 € | Shop of the MTS seller on Amazon. Plus shipping. |

Recommendation: supermagnete.de with 140 pieces (25.20 €) is above the minimum order value and gives many spares. With 60 pieces you must add other items to reach 20 €. The Amazon MTS pack (100 pcs, 18.86 €) is the simplest if shipping is free for you. The prices of the Amazon offers come from search results and can be different on the page.

### Alternative: steel instead of magnets

Thin steel discs or a steel sheet in the plate attract every iPad magnet, whatever its pole. This needs no polarity work, and the positions are less critical. The hold is weaker than with matched magnets. Test it first if the magnet plate is too much work.

## Mount

![Layout](images/layout-front-landscape.png)

- **Orientation:** landscape, Pencil edge up. The front camera is on the left, the USB-C port on the right. The cable sticks out sideways for now, no cable channel.
- **4 parts:** the printer bed is 120 × 120 mm and the iPad is 248 mm long. So each magnet group gets its own part.
- **Lower parts** (BV1 right, BV4 left): 82.3 × 19.4 × 14.2 mm. A plate with 11 magnets, a shelf under the bottom edge of the iPad and a lip of 3 mm over the front bezel. They carry the weight.
- **Flat lower parts** (IWM-6 right, IWM-7 left): 55.2 × 19.4 × 2.7 mm, the same plates as the upper parts, without shelf. The magnets held the iPad well in the test with the upper parts, so the iPad can hang on the magnets alone, with the rubber layer for grip. This is the set the images show. The shelf parts stay as an alternative.
- **Upper parts** (BV2 right, BV3 left): flat plates of 2.7 mm with 10 and 13 magnets. They hold the top edge against the wall.
- **Plate:** 2.7 mm = 0.6 mm back + 2 mm magnet + 0.1 mm recess. The pockets open toward the iPad.
- **Shelf:** 4 mm thick. The slot is 7.0 mm for 0.5 mm rubber and the 5.95 mm iPad, with 0.3 mm play at the edge.
- **Lip:** a 45° underside, so it prints without supports.
- **Camera:** the upper left part ends at x = 66, before the camera bump.
- **Wall:** 3M double-sided tape, no screws. See [print-settings.md](print-settings.md).

The model is `project/ipad-wall-mount.py` (build123d). It reads the magnet positions from the CSV. Run `uv run project/ipad-wall-mount.py` to rebuild the files in `parts/` and the layout image. The headphone holder was modeled in ScanRuler. This part uses a script, because the 45 pockets come from the CSV.

## Other iPads

- **iPad Pro 12.9" 2nd gen (2017):** no back magnets. The drawing shows only the spine magnets in the Smart Connector edge, tilted 19° from the cover glass, and 12 cover flap magnets behind the display border. The 3rd gen sheet in the same 2018 edition shows back magnets, the 2nd gen sheet does not. A mount would need shelves that carry the weight. The flap magnets may keep the top against the wall, but only a test can show that. Not built.
- **iPad mini 6th gen and A17 Pro:** back magnets at the same positions in both models. See the project `ipad-mini-wall-mount/`.

## Ideas not built

- A cable channel along the bottom edge to the USB-C port
- Thin connecting bars between the parts, if the parts are hard to align
