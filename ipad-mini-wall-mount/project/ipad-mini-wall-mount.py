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
MAGNETS_CSV = ROOT / "reference" / "magnets-mini-6th-gen.csv"
PARTS_DIR = ROOT / "parts"
IMAGES_DIR = ROOT / "images"

# Coordinates: Apple front view, portrait, origin at the bottom left corner of the enclosure, mm.
# z points out of the wall. The wall face is z = 0, the iPad face is z = PLATE_T.
IPAD_W = 134.8
IPAD_H = 195.4
IPAD_CORNER_R = 18.0

# Back + 2 mm magnet + 0.1 mm recess. The pockets open toward the iPad, a rubber layer covers them.
PLATE_T = 2.7
BACK_T = 0.6
POCKET_D = 3.2
PIN_D = 1.2
PAD_MARGIN = 5.0
PAD_CORNER_R = 3.0
# Keep the plates inside the iPad outline
EDGE_INSET = 0.5

# BVE-14/15 and BVE-21/22 are 3.58 mm apart, too close for two 3.2 mm pockets.
# The mount keeps one diagonal pair of the 2 x 2 cluster.
SKIPPED = ("BVE-15", "BVE-21")

# The A17 Pro forbids magnets on the Pencil edge between these heights
A17_KEEP_OUT_Y = (77.72, 117.72)


@dataclass(frozen=True)
class Magnet:
    id: str
    group: str
    x: float
    y: float
    mount_pole: str


@dataclass(frozen=True)
class PartSpec:
    folder: str
    group: str


PARTS: tuple[PartSpec, ...] = (
    PartSpec("left/bottom", "BVA"),
    PartSpec("left/middle", "BVF"),
    PartSpec("left/top", "BVE"),
    PartSpec("right/bottom", "BVB"),
    PartSpec("right/top", "BVC"),
)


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
            if row["id"] not in SKIPPED
        ]


def get_pad_bounds(magnets: list[Magnet]) -> tuple[float, float, float, float]:
    xs = [m.x for m in magnets]
    ys = [m.y for m in magnets]
    return (
        max(min(xs) - PAD_MARGIN, EDGE_INSET),
        min(max(xs) + PAD_MARGIN, IPAD_W - EDGE_INSET),
        min(ys) - PAD_MARGIN,
        max(ys) + PAD_MARGIN,
    )


def build_part(magnets: list[Magnet]) -> Part:
    x0, x1, y0, y1 = get_pad_bounds(magnets)
    plate = extrude(
        Pos((x0 + x1) / 2, (y0 + y1) / 2)
        * fillet(Rectangle(x1 - x0, y1 - y0).vertices(), PAD_CORNER_R),
        PLATE_T,
    )
    part = Part(plate.wrapped)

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
        raise ValueError(f"{spec.folder} does not fit the 120 mm bed: {bb.size}")
    if not part.is_valid:
        raise ValueError(f"{spec.folder} is not a valid solid")
    on_pencil_edge = bb.max.X > IPAD_W / 2
    if on_pencil_edge and bb.max.Y > A17_KEEP_OUT_Y[0] and bb.min.Y < A17_KEEP_OUT_Y[1]:
        raise ValueError(f"{spec.folder} reaches into the A17 Pro magnet keep-out")


def add_ipad_outline(ax: plt.Axes, fc: str) -> None:
    ax.add_patch(
        FancyBboxPatch(
            (0, 0),
            IPAD_W,
            IPAD_H,
            boxstyle=f"round,pad=0,rounding_size={IPAD_CORNER_R}",
            fc=fc,
            ec="#333",
            lw=1.5,
        )
    )


def plot_layout(magnets: list[Magnet], parts: list[tuple[PartSpec, Part]]) -> None:
    # Front view, portrait, as on the wall: Apple coordinates as is
    fig, ax = plt.subplots(figsize=(7, 9))
    add_ipad_outline(ax, "none")
    ax.add_patch(
        MplRectangle(
            (IPAD_W - 4, A17_KEEP_OUT_Y[0]),
            4,
            A17_KEEP_OUT_Y[1] - A17_KEEP_OUT_Y[0],
            fc="none",
            ec="#c80",
            hatch="///",
        )
    )
    ax.text(IPAD_W - 6, sum(A17_KEEP_OUT_Y) / 2, "A17 Pro\nkeep-out", ha="right", va="center", fontsize=7, color="#a60")
    for spec, part in parts:
        bb = part.bounding_box()
        ax.add_patch(
            MplRectangle((bb.min.X, bb.min.Y), bb.size.X, bb.size.Y, fc="#bcd", ec="#345", alpha=0.6)
        )
        on_left = bb.min.X < IPAD_W / 2
        ax.text(
            bb.max.X + 2 if on_left else bb.min.X - 2,
            (bb.min.Y + bb.max.Y) / 2,
            spec.folder,
            ha="left" if on_left else "right",
            va="center",
            fontsize=9,
        )
    for m in magnets:
        ax.add_patch(Circle((m.x, m.y), POCKET_D / 2, fc="#d33" if m.mount_pole == "N" else "#36c", ec="none"))
    ax.text(IPAD_W / 2, IPAD_H + 3, "volume buttons, top button", ha="center", fontsize=8)
    ax.text(IPAD_W + 2, IPAD_H / 2, "Pencil edge", rotation=90, va="center", fontsize=8)
    ax.text(IPAD_W / 2, -5, "USB-C", ha="center", fontsize=8)
    ax.set_title("Front view, portrait. Red: N toward iPad, blue: S toward iPad.", fontsize=10)
    ax.set_aspect("equal")
    ax.set_xlim(-12, IPAD_W + 12)
    ax.set_ylim(-12, IPAD_H + 10)
    ax.set_xlabel("mm")
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "layout-front-portrait.png", dpi=150)


def plot_back_view(magnets: list[Magnet], parts: list[tuple[PartSpec, Part]]) -> None:
    # Back view, iPad face down, top edge up: the front view mirrored, X = W - x
    fig, ax = plt.subplots(figsize=(8, 9.5))
    add_ipad_outline(ax, "#e6e6e6")
    ax.add_patch(Circle((13.0, IPAD_H - 13.0), 5.5, fc="#555", ec="#222"))
    ax.text(21, IPAD_H - 13, "camera", ha="left", va="center", fontsize=8)
    ax.text(IPAD_W / 2, IPAD_H / 2, "Apple logo", ha="center", va="center", color="#999")
    ax.text(-2, IPAD_H / 2, "Pencil edge", rotation=90, ha="right", va="center", fontsize=8)
    ax.text(IPAD_W / 2, -5, "USB-C", ha="center", fontsize=8)
    for spec, part in parts:
        bb = part.bounding_box()
        x0 = IPAD_W - bb.max.X
        ax.add_patch(MplRectangle((x0, bb.min.Y), bb.size.X, bb.size.Y, fc="#bcd", ec="#234", lw=1.2, alpha=0.85))
        from_side = min(x0, IPAD_W - (x0 + bb.size.X))
        from_top = IPAD_H - bb.max.Y
        from_edge = (
            f"{from_top:.0f} mm from top edge"
            if from_top < bb.min.Y
            else f"{bb.min.Y:.0f} mm from bottom edge"
        )
        on_left = x0 < IPAD_W / 2
        ax.text(
            x0 + bb.size.X + 3 if on_left else x0 - 3,
            (bb.min.Y + bb.max.Y) / 2,
            f"{spec.folder}\n{from_edge}\n{from_side:.0f} mm from side",
            ha="left" if on_left else "right",
            va="center",
            fontsize=8,
        )
    for m in magnets:
        ax.add_patch(Circle((IPAD_W - m.x, m.y), POCKET_D / 2, fc="#d33" if m.mount_pole == "N" else "#36c", ec="none"))
    ax.set_title(
        "Back of the iPad, face down. Left and right are swapped against the wall view.\n"
        "Pocket openings face the iPad. Red: N toward the iPad, blue: S toward the iPad.",
        fontsize=10,
    )
    ax.set_aspect("equal")
    ax.set_xlim(-12, IPAD_W + 10)
    ax.set_ylim(-12, IPAD_H + 8)
    ax.set_xlabel("mm")
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "placement-back-portrait.png", dpi=150)


def plot_insertion_map(magnets: list[Magnet], parts: list[tuple[PartSpec, Part]]) -> None:
    # Each part with the pocket openings up, turned as on the wall
    fig, axes = plt.subplots(1, len(parts), figsize=(13, 6))
    for ax, (spec, part) in zip(axes, parts):
        bb = part.bounding_box()
        ax.add_patch(MplRectangle((bb.min.X, bb.min.Y), bb.size.X, bb.size.Y, fc="#dde3ea", ec="#234", lw=1.5))
        group = [m for m in magnets if m.group == spec.group]
        for m in group:
            up = m.mount_pole == "N"
            ax.add_patch(Circle((m.x, m.y), POCKET_D / 2, fc="#d33" if up else "#36c", ec="none"))
            ax.text(m.x, m.y, "up" if up else "dn", ha="center", va="center", fontsize=6, color="white")
        ax.set_title(f"{spec.folder}\n{len(group)} magnets", fontsize=10)
        ax.set_aspect("equal")
        ax.set_xlim(bb.min.X - 3, bb.max.X + 3)
        ax.set_ylim(bb.min.Y - 3, bb.max.Y + 5)
        ax.annotate(
            "top",
            xy=(bb.max.X + 1.5, bb.max.Y + 4),
            xytext=(bb.max.X + 1.5, bb.max.Y - 2),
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
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.savefig(IMAGES_DIR / "magnet-insertion.png", dpi=150)


def main() -> None:
    magnets = read_magnets()
    IMAGES_DIR.mkdir(exist_ok=True)
    built: list[tuple[PartSpec, Part]] = []
    for spec in PARTS:
        group = [m for m in magnets if m.group == spec.group]
        part = build_part(group)
        check_part(spec, part)
        built.append((spec, part))

        # Print orientation: wall face on the bed, moved to the origin
        bb = part.bounding_box()
        printable = Pos(-bb.min.X, -bb.min.Y, 0) * part
        name = "ipad-mini-mount-" + spec.folder.replace("/", "-")
        # Each part has its folder with its part note, see formats/print in dev-kit
        part_dir = PARTS_DIR / spec.folder
        part_dir.mkdir(parents=True, exist_ok=True)
        export_step(printable, part_dir / f"{name}.step")
        export_stl(printable, part_dir / f"{name}.stl")
        mesher = Mesher()
        mesher.add_shape(printable)
        mesher.write(part_dir / f"{name}.3mf")
        print(
            f"{name}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, {part.volume / 1000:.1f} cm3, {len(group)} magnets"
        )

    plot_layout(magnets, built)
    plot_back_view(magnets, built)
    plot_insertion_map(magnets, built)


if __name__ == "__main__":
    main()
