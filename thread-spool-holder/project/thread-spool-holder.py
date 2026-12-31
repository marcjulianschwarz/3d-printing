# /// script
# requires-python = ">=3.11"
# dependencies = ["build123d==0.13.0", "matplotlib==3.10.7"]
# ///
import math
from pathlib import Path

import matplotlib.pyplot as plt
from build123d import (
    Align,
    Box,
    Cone,
    Cylinder,
    GeomType,
    Mesher,
    Part,
    Plane,
    Pos,
    Rectangle,
    Rot,
    Sphere,
    Vector,
    export_step,
    export_stl,
    extrude,
    fillet,
)
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

ROOT = Path(__file__).resolve().parent.parent
PARTS_DIR = ROOT / "parts"
IMAGES_DIR = ROOT / "images"

# Guetermann Allesnaeher 100 m spool. The hole depth is not measured yet.
# Measured: circumference 62 mm, so 19.7 mm. Rounded up for the flanges.
SPOOL_D = 20.0
SPOOL_L = 55.0
SPOOL_HOLE_D = 7.0
SPOOL_HOLE_DEPTH = 15.0

COLS = 4
ROWS = 2
GAP = 2.5
PLATE_T = 3.0
MARGIN = 3.0

# Pin rack: the spools lean back by TILT from vertical, so the side shows from the front
TILT = 45.0
PIN_D = SPOOL_HOLE_D - 0.6
PIN_L = min(12.0, SPOOL_HOLE_DEPTH - 2.0)
# The bosses taper from the plate to the seat and blend into the plate
BOSS_D = 12.0
BOSS_BASE_D = 17.0
BOSS_FILLET = 2.5
SEAT_FILLET = 1.5
PIN_FILLET = 1.0
PLATE_CORNER_R = 14.0
PLATE_EDGE_FILLET = 1.5

# Tray: the spools lie in half-round grooves
GROOVE_CLEARANCE = 0.75
GROOVE_DEPTH = 0.45  # of the groove diameter
TRAY_L = 40.0


def build_pin_rack() -> tuple[Part, list[tuple[Vector, Vector]]]:
    t = math.radians(TILT)
    axis = Vector(0, math.sin(t), math.cos(t))
    # The lowest point of the spool end is behind the seat. Keep it 1.5 mm above the plate.
    seat_z = PLATE_T + SPOOL_D / 2 * math.sin(t) + 1.5
    pitch_x = SPOOL_D + GAP
    pitch_y = SPOOL_L * math.sin(t) + SPOOL_D / 2 * math.cos(t) + GAP

    bosses = Part()
    spools: list[tuple[Vector, Vector]] = []
    for row in range(ROWS):
        for col in range(COLS):
            seat = Vector(col * pitch_x, row * pitch_y, seat_z)
            plane = Plane(origin=seat, z_dir=axis)
            # Long enough to reach below the plate along the tilted axis
            boss_l = seat_z / math.cos(t) + BOSS_BASE_D / 2
            boss = plane * Cone(
                BOSS_BASE_D / 2,
                BOSS_D / 2,
                boss_l,
                align=(Align.CENTER, Align.CENTER, Align.MAX),
            )
            boss = fillet(boss.edges().sort_by(lambda e: e.center().dot(axis))[-1:], SEAT_FILLET)
            # Pin with a round tip, blended into the seat
            pin_shaft = PIN_L - PIN_D / 2
            boss = boss + plane * (
                Cylinder(PIN_D / 2, pin_shaft, align=(Align.CENTER, Align.CENTER, Align.MIN))
                + Pos(0, 0, pin_shaft) * Sphere(PIN_D / 2)
            )
            boss = fillet(
                boss.edges()
                .filter_by(GeomType.CIRCLE)
                .filter_by(lambda e: abs(e.radius - PIN_D / 2) < 0.01)
                .filter_by(lambda e: (e.arc_center - seat).length < 0.01),
                PIN_FILLET,
            )
            bosses = bosses + boss
            spools.append((seat, axis))

    bb = bosses.bounding_box()
    x0, x1 = bb.min.X - MARGIN, bb.max.X + MARGIN
    # The top row spools reach back past their bosses
    y0 = bb.min.Y - MARGIN
    y1 = max(bb.max.Y, (ROWS - 1) * pitch_y + SPOOL_D / 2 * math.cos(t)) + MARGIN
    clip = Pos(x0, y0, 0) * Box(
        x1 - x0, y1 - y0, seat_z + PIN_L, align=(Align.MIN, Align.MIN, Align.MIN)
    )
    plate = extrude(
        Pos((x0 + x1) / 2, (y0 + y1) / 2)
        * fillet(Rectangle(x1 - x0, y1 - y0).vertices(), PLATE_CORNER_R),
        PLATE_T,
    )
    plate = fillet(plate.edges().group_by()[-1], PLATE_EDGE_FILLET)

    # Blend the bosses into the plate
    body = plate + (bosses & clip)
    body = fillet(
        body.edges()
        .filter_by(GeomType.ELLIPSE)
        .filter_by(lambda e: abs(e.center().Z - PLATE_T) < 0.01),
        BOSS_FILLET,
    )
    return Part(body.wrapped), spools


def build_tray() -> tuple[Part, list[tuple[Vector, Vector]]]:
    groove_r = SPOOL_D / 2 + GROOVE_CLEARANCE
    pitch_x = 2 * groove_r + GAP
    # The spool ends stick out of the tray rows. Keep them apart.
    pitch_y = SPOOL_L + GAP
    width = COLS * pitch_x - GAP + 2 * MARGIN
    length = (ROWS - 1) * pitch_y + TRAY_L
    center_z = PLATE_T + groove_r
    top_z = center_z - groove_r + 2 * groove_r * GROOVE_DEPTH

    tray = Box(width, length, top_z, align=(Align.MIN, Align.MIN, Align.MIN))
    spools: list[tuple[Vector, Vector]] = []
    for col in range(COLS):
        x = MARGIN + groove_r + col * pitch_x
        tray = tray - Pos(x, length / 2, center_z) * Rot(90, 0, 0) * Cylinder(
            groove_r, length + 2
        )
        for row in range(ROWS):
            y = TRAY_L / 2 + row * pitch_y
            start = Vector(x, y - SPOOL_L / 2, PLATE_T + GROOVE_CLEARANCE + SPOOL_D / 2)
            spools.append((start, Vector(0, 1, 0)))
    return Part(tray.wrapped), spools


def render(name: str, part: Part, spools: list[tuple[Vector, Vector]]) -> None:
    vertices, triangles = part.tessellate(0.2, 0.3)
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(projection="3d")
    faces = [[tuple(vertices[i]) for i in tri] for tri in triangles]
    _ = ax.add_collection3d(
        Poly3DCollection(faces, facecolors="#c9ccd2", shade=True, alpha=1.0)
    )

    # Spools as transparent cylinders
    colors = ["#5b5a48", "#b03a2e", "#2e5fa3", "#e2b33c", "#3f8f5a", "#7a4ca0"]
    for i, (start, axis) in enumerate(spools):
        u = axis.cross(Vector(1, 0, 0) if abs(axis.X) < 0.9 else Vector(0, 1, 0))
        u = u.normalized()
        v = axis.cross(u).normalized()
        ring: list[Vector] = [
            u * (SPOOL_D / 2 * math.cos(a)) + v * (SPOOL_D / 2 * math.sin(a))
            for a in [2 * math.pi * k / 24 for k in range(25)]
        ]
        side = [
            [
                tuple(start + ring[k]),
                tuple(start + ring[k + 1]),
                tuple(start + ring[k + 1] + axis * SPOOL_L),
                tuple(start + ring[k] + axis * SPOOL_L),
            ]
            for k in range(24)
        ]
        _ = ax.add_collection3d(
            Poly3DCollection(side, fc=colors[i % len(colors)], ec="none", alpha=0.55)
        )

    bb = part.bounding_box()
    size = max(bb.size.X, bb.size.Y, 70)
    ax.set_xlim(bb.min.X, bb.min.X + size)
    ax.set_ylim(bb.min.Y, bb.min.Y + size)
    ax.set_zlim(0, size)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=25, azim=-60)
    ax.set_title(f"{name}, {bb.size.X:.0f} x {bb.size.Y:.0f} x {bb.size.Z:.0f} mm")
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / f"{name}.png", dpi=150)
    plt.close(fig)


def main() -> None:
    IMAGES_DIR.mkdir(exist_ok=True)
    for name, (part, spools) in (
        ("pin-rack", build_pin_rack()),
        ("tray", build_tray()),
    ):
        if not part.is_valid:
            raise ValueError(f"{name} is not a valid solid")
        bb = part.bounding_box()
        if max(bb.size.X, bb.size.Y) > 115:
            raise ValueError(f"{name} does not fit the 120 mm bed: {bb.size}")

        # Print orientation: as modeled, moved to the origin
        printable = Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * part
        part_dir = PARTS_DIR / name
        part_dir.mkdir(parents=True, exist_ok=True)
        export_step(printable, part_dir / f"spool-{name}.step")
        export_stl(printable, part_dir / f"spool-{name}.stl")
        mesher = Mesher()
        mesher.add_shape(printable)
        mesher.write(part_dir / f"spool-{name}.3mf")
        render(name, part, spools)
        print(
            f"{name}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, {part.volume / 1000:.1f} cm3"
        )


if __name__ == "__main__":
    main()
