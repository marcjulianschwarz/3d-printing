# /// script
# requires-python = ">=3.11"
# dependencies = ["build123d==0.13.0"]
# ///
from pathlib import Path

from build123d import Align, Box, Cylinder, Pos, export_stl

ROOT = Path(__file__).resolve().parent.parent
PART_DIR = ROOT / "parts" / "pocket-test"

# Same stack as the mount plates: back on the bed, pocket open on top
PLATE_T = 2.7
BACK_T = 0.6
POCKET_DS = (3.2, 3.4, 3.6, 3.8)
POCKET_PITCH = 5.6
PIN_D = 1.2
NOTCH = 1.5
WIDTH = 7.0


def main() -> None:
    length = POCKET_PITCH * len(POCKET_DS)
    part = Box(length, WIDTH, PLATE_T, align=(Align.MIN, Align.MIN, Align.MIN))
    bottom = (Align.CENTER, Align.CENTER, Align.MIN)
    for i, d in enumerate(POCKET_DS):
        x = POCKET_PITCH * (i + 0.5)
        part -= Pos(x, WIDTH / 2, BACK_T) * Cylinder(
            d / 2, PLATE_T - BACK_T, align=bottom
        )
        # Pin hole through the back to push a magnet out
        part -= Pos(x, WIDTH / 2, 0) * Cylinder(PIN_D / 2, BACK_T, align=bottom)
    # Corner notch marks the end with the smallest pocket
    part -= Box(NOTCH, NOTCH, PLATE_T, align=(Align.MIN, Align.MIN, Align.MIN))

    PART_DIR.mkdir(parents=True, exist_ok=True)
    export_stl(part, PART_DIR / "ipad-mount-pocket-test.stl")
    bb = part.bounding_box()
    print(f"pocket-test: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm")


if __name__ == "__main__":
    main()
