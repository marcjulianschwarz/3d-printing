# /// script
# requires-python = ">=3.11"
# dependencies = ["build123d==0.13.0", "matplotlib==3.10.7"]
# ///
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
from build123d import (
    Align,
    Cylinder,
    Mesher,
    Part,
    Plane,
    Polygon,
    Pos,
    Rectangle,
    export_step,
    export_stl,
    extrude,
    fillet,
)
from matplotlib.patches import Circle, FancyBboxPatch
from matplotlib.patches import Rectangle as MplRectangle

ROOT = Path(__file__).resolve().parent.parent
MAGNETS_CSV = ROOT / "reference" / "magnets-1st-gen.csv"
PARTS_DIR = ROOT / "parts"
IMAGES_DIR = ROOT / "images"

# Coordinates: Apple front view, origin at the middle Smart Connector contact, mm.
# z points out of the wall. The wall face is z = 0, the iPad face is z = PLATE_T.
IPAD_W = 178.5
IPAD_H = 247.6
IPAD_T = 5.95
IPAD_BOTTOM_Y = -12.0
EDGE_X = -IPAD_W / 2

# Back + 2 mm magnet + 0.1 mm recess. The pockets open toward the iPad, a rubber layer covers them.
PLATE_T = 2.7
BACK_T = 0.6
POCKET_D = 3.2
PIN_D = 1.2
PAD_MARGIN = 5.0
PAD_CORNER_R = 3.0

SHELF_CLEARANCE = 0.3
SHELF_T = 4.0
# Rubber layer on the iPad face of the plates
RUBBER_T = 0.5
SLOT_H = RUBBER_T + IPAD_T + 0.55
LIP_IN = 3.0
LIP_TOP = 1.5

# The rear camera bump starts at about x = 68.5 near BV3
CAMERA_KEEP_X = 66.0


@dataclass(frozen=True)
class Magnet:
    id: str
    group: str
    x: float
    y: float
    mount_pole: str


@dataclass(frozen=True)
class PartSpec:
    name: str
    group: str
    has_shelf: bool


PARTS: tuple[PartSpec, ...] = (
    PartSpec("lower-right", "BV1", True),
    PartSpec("lower-left", "BV4", True),
    PartSpec("upper-right", "BV2", False),
    PartSpec("upper-left", "BV3", False),
    PartSpec("lower-right-flat", "BV1", False),
    PartSpec("lower-left-flat", "BV4", False),
)

# The set the images show: the flat variant, the iPad hangs on the magnets alone
WALL_SET = ("upper-left", "upper-right", "lower-left-flat", "lower-right-flat")


def read_magnets() -> list[Magnet]:
    with MAGNETS_CSV.open(newline="") as f:
        return [
            Magnet(
                id=row["id"],
                group=row["group"],
                x=float(row["x_mm"]),
                y=float(row["y_mm"]),
                mount_pole=row["mount_pole_toward_ipad"],
            )
            for row in csv.DictReader(f)
        ]


def get_pad_bounds(
    magnets: list[Magnet], spec: PartSpec
) -> tuple[float, float, float, float]:
    xs = [m.x for m in magnets]
    ys = [m.y for m in magnets]
    x0 = min(xs) - PAD_MARGIN
    x1 = (
        min(max(xs) + PAD_MARGIN, CAMERA_KEEP_X)
        if spec.group == "BV3"
        else max(xs) + PAD_MARGIN
    )
    if spec.has_shelf:
        x0 = EDGE_X - SHELF_CLEARANCE - SHELF_T
    return x0, x1, min(ys) - PAD_MARGIN, max(ys) + PAD_MARGIN


def build_part(magnets: list[Magnet], spec: PartSpec) -> Part:
    x0, x1, y0, y1 = get_pad_bounds(magnets, spec)
    plate = extrude(
        Pos((x0 + x1) / 2, (y0 + y1) / 2)
        * fillet(Rectangle(x1 - x0, y1 - y0).vertices(), PAD_CORNER_R),
        PLATE_T,
    )
    part = Part(plate.wrapped)

    if spec.has_shelf:
        # Shelf and lip profile in the x-z plane, extruded along y
        shelf_x = EDGE_X - SHELF_CLEARANCE
        top = PLATE_T + SLOT_H
        profile = Polygon(
            (shelf_x - SHELF_T, 0),
            (shelf_x, 0),
            (shelf_x, top),
            (shelf_x + LIP_IN, top + LIP_IN),
            (shelf_x + LIP_IN, top + LIP_IN + LIP_TOP),
            (shelf_x - SHELF_T, top + LIP_IN + LIP_TOP),
            align=None,
        )
        shelf = extrude(Plane.XZ * profile, amount=y1 - y0 - 2 * PAD_CORNER_R)
        shelf = Pos(0, y0 + PAD_CORNER_R - shelf.bounding_box().min.Y) * shelf
        part = part + shelf

    # Magnet pockets, open on the iPad side, closed by the back on the wall side
    for m in magnets:
        part = part - Pos(m.x, m.y, BACK_T) * Cylinder(
            POCKET_D / 2,
            PLATE_T - BACK_T,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        # Pin hole through the back to push a magnet out
        part = part - Pos(m.x, m.y, 0) * Cylinder(
            PIN_D / 2, BACK_T, align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
    return part


def check_part(spec: PartSpec, part: Part) -> None:
    bb = part.bounding_box()
    if max(bb.size.X, bb.size.Y) > 115:
        raise ValueError(f"{spec.name} does not fit the 120 mm bed: {bb.size}")


def plot_layout(magnets: list[Magnet], parts: list[tuple[PartSpec, Part]]) -> None:
    # Landscape front view: rotate Apple coordinates 90 degrees counterclockwise, X = -y, Y = x
    fig, ax = plt.subplots(figsize=(11, 8))
    ax.add_patch(
        FancyBboxPatch(
            (-(IPAD_BOTTOM_Y + IPAD_H), EDGE_X),
            IPAD_H,
            IPAD_W,
            boxstyle="round,pad=0,rounding_size=12",
            fill=False,
            lw=1.5,
        )
    )
    for spec, part in parts:
        bb = part.bounding_box()
        ax.add_patch(
            MplRectangle(
                (-bb.max.Y, bb.min.X),
                bb.size.Y,
                bb.size.X,
                fc="#9ab" if spec.has_shelf else "#bcd",
                ec="#345",
                alpha=0.6,
            )
        )
        ax.text(
            -(bb.min.Y + bb.max.Y) / 2, bb.max.X + 3, spec.name, ha="center", fontsize=9
        )
    for m in magnets:
        ax.add_patch(
            Circle(
                (-m.y, m.x),
                POCKET_D / 2,
                fc="#d33" if m.mount_pole == "N" else "#36c",
                ec="none",
            )
        )
    ax.plot([0], [0], "k+")
    ax.text(3, 2, "Smart Connector", fontsize=7)
    ax.text(-IPAD_BOTTOM_Y + 3, 0, "USB-C", fontsize=8, va="center")
    ax.set_title(
        "Front view, landscape. Red: N toward iPad, blue: S toward iPad.",
        fontsize=10,
    )
    ax.set_aspect("equal")
    ax.set_xlim(-IPAD_H - IPAD_BOTTOM_Y - 8, -IPAD_BOTTOM_Y + 20)
    ax.set_ylim(EDGE_X - 10, -EDGE_X + 10)
    ax.set_xlabel("mm")
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "layout-front-landscape.png", dpi=150)


def plot_back_view(magnets: list[Magnet], parts: list[tuple[PartSpec, Part]]) -> None:
    # Back view, landscape, iPad face down: the front view mirrored, X = y, Y = x
    top_y = -EDGE_X
    right_x = IPAD_BOTTOM_Y + IPAD_H
    fig, ax = plt.subplots(figsize=(12, 8.5))
    ax.add_patch(
        FancyBboxPatch(
            (IPAD_BOTTOM_Y, EDGE_X),
            IPAD_H,
            IPAD_W,
            boxstyle="round,pad=0,rounding_size=12",
            fc="#e6e6e6",
            ec="#333",
            lw=1.5,
        )
    )
    # Rear camera, Apple logo and Smart Connector as landmarks
    ax.add_patch(Circle((222.9, 76.5), 8.0, fc="#555", ec="#222"))
    ax.text(212, 80, "camera", ha="right", fontsize=8)
    ax.text(
        IPAD_BOTTOM_Y + IPAD_H / 2,
        0,
        "Apple logo",
        ha="center",
        va="center",
        color="#999",
    )
    for dy in (-4.97, 0.0, 4.97):
        ax.add_patch(Circle((0.0, dy), 1.7, fc="#333"))
    ax.text(5, 0, "Smart Connector", fontsize=7, va="center")
    ax.text(IPAD_BOTTOM_Y - 3, 0, "USB-C", fontsize=8, va="center", ha="right")
    ax.text(
        IPAD_BOTTOM_Y + IPAD_H / 2,
        top_y + 4,
        "Pencil edge (top on the wall)",
        ha="center",
        fontsize=9,
    )

    for spec, part in parts:
        bb = part.bounding_box()
        ax.add_patch(
            MplRectangle(
                (bb.min.Y, bb.min.X),
                bb.size.Y,
                bb.size.X,
                fc="#9ab" if spec.has_shelf else "#bcd",
                ec="#234",
                lw=1.2,
                alpha=0.85,
            )
        )
        # Distances from the nearest iPad edges, for placing the part by eye
        from_side = min(bb.min.Y - IPAD_BOTTOM_Y, right_x - bb.max.Y)
        from_top = top_y - bb.max.X
        from_bottom = bb.min.X - EDGE_X
        from_edge = (
            "shelf under the bottom edge"
            if spec.has_shelf
            else f"{from_top:.0f} mm from top edge"
            if from_top < from_bottom
            else f"{from_bottom:.0f} mm from bottom edge"
        )
        # Label on the side of the part that faces the middle of the iPad
        on_left = bb.min.Y < IPAD_BOTTOM_Y + IPAD_H / 2
        ax.text(
            bb.max.Y + 4 if on_left else bb.min.Y - 4,
            (bb.min.X + bb.max.X) / 2,
            f"{spec.name}\n{from_edge}\n{from_side:.0f} mm from side",
            ha="left" if on_left else "right",
            va="center",
            fontsize=8,
        )
    for m in magnets:
        ax.add_patch(
            Circle(
                (m.y, m.x),
                POCKET_D / 2,
                fc="#d33" if m.mount_pole == "N" else "#36c",
                ec="none",
            )
        )
    ax.set_title(
        "Back of the iPad, face down, landscape. Left and right are swapped against the wall view.\n"
        "Pocket openings face the iPad. Red: N toward the iPad, blue: S toward the iPad.",
        fontsize=10,
    )
    ax.set_aspect("equal")
    ax.set_xlim(IPAD_BOTTOM_Y - 25, right_x + 10)
    ax.set_ylim(EDGE_X - 12, top_y + 12)
    ax.set_xlabel("mm")
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "placement-back-landscape.png", dpi=150)


def plot_insertion_map(
    magnets: list[Magnet], parts: list[tuple[PartSpec, Part]]
) -> None:
    # Each part with the pocket openings up, turned as on the wall: X = -y, Y = x
    by_name = {spec.name: (spec, part) for spec, part in parts}
    grid = (("upper-left", "upper-right"), ("lower-left-flat", "lower-right-flat"))
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    for row, names in enumerate(grid):
        for col, name in enumerate(names):
            ax = axes[row][col]
            spec, part = by_name[name]
            bb = part.bounding_box()
            ax.add_patch(
                MplRectangle(
                    (-bb.max.Y, bb.min.X),
                    bb.size.Y,
                    bb.size.X,
                    fc="#dde3ea",
                    ec="#234",
                    lw=1.5,
                )
            )
            if spec.has_shelf:
                shelf_top = EDGE_X - SHELF_CLEARANCE
                ax.add_patch(
                    MplRectangle(
                        (-bb.max.Y, bb.min.X),
                        bb.size.Y,
                        shelf_top - bb.min.X,
                        fc="#8a97a6",
                        ec="#234",
                        lw=1.5,
                    )
                )
                ax.text(
                    -(bb.min.Y + bb.max.Y) / 2,
                    bb.min.X - 1.5,
                    "shelf (bottom)",
                    ha="center",
                    va="top",
                    fontsize=8,
                )
            group = [m for m in magnets if m.group == spec.group]
            for m in group:
                up = m.mount_pole == "N"
                ax.add_patch(
                    Circle(
                        (-m.y, m.x),
                        POCKET_D / 2,
                        fc="#d33" if up else "#36c",
                        ec="none",
                    )
                )
                ax.text(
                    -m.y,
                    m.x,
                    "up" if up else "dn",
                    ha="center",
                    va="center",
                    fontsize=6,
                    color="white",
                )
            ax.set_title(f"{name}, {len(group)} magnets", fontsize=11)
            ax.set_aspect("equal")
            ax.set_xlim(-bb.max.Y - 4, -bb.min.Y + 4)
            ax.set_ylim(bb.min.X - 7, bb.max.X + 6)
            ax.annotate(
                "top",
                xy=(-bb.min.Y + 2, bb.max.X + 4),
                xytext=(-bb.min.Y + 2, bb.max.X - 4),
                ha="center",
                fontsize=8,
                arrowprops={"arrowstyle": "->"},
            )
            ax.set_xticks([])
            ax.set_yticks([])
    fig.suptitle(
        "Inserting the magnets: pocket openings up, part turned as it hangs on the wall.\n"
        "Mark the N face of every magnet. Red 'up': marked face up. Blue 'dn': marked face down.",
        fontsize=11,
    )
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "magnet-insertion.png", dpi=150)


def main() -> None:
    magnets = read_magnets()
    IMAGES_DIR.mkdir(exist_ok=True)
    built: list[tuple[PartSpec, Part]] = []
    for spec in PARTS:
        group = [m for m in magnets if m.group == spec.group]
        part = build_part(group, spec)
        check_part(spec, part)
        built.append((spec, part))

        # Print orientation: wall face on the bed, moved to the origin
        bb = part.bounding_box()
        printable = Pos(-bb.min.X, -bb.min.Y, 0) * part
        name = f"ipad-mount-{spec.name}"
        # Each part has its folder with its part note, see formats/print in dev-kit
        part_dir = PARTS_DIR / spec.name
        part_dir.mkdir(parents=True, exist_ok=True)
        export_step(printable, part_dir / f"{name}.step")
        export_stl(printable, part_dir / f"{name}.stl")
        mesher = Mesher()
        mesher.add_shape(printable)
        mesher.write(part_dir / f"{name}.3mf")
        print(
            f"{name}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, {part.volume / 1000:.1f} cm3, {len(group)} magnets"
        )

    shown = [(spec, part) for spec, part in built if spec.name in WALL_SET]
    plot_layout(magnets, shown)
    plot_back_view(magnets, shown)
    plot_insertion_map(magnets, shown)


if __name__ == "__main__":
    main()
