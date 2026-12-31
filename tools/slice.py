import argparse
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

CURA_RESOURCES = Path(
    "/Applications/UltiMaker Cura.app/Contents/Resources/share/cura/resources"
)
CURA_ENGINE = Path("/Applications/UltiMaker Cura.app/Contents/Frameworks/CuraEngine")
DEFAULT_PRINTER = "monoprice_select_mini_v1"

# Defaults for every print. Per-part settings come from --set.
BASE_SETTINGS: dict[str, str] = {
    "layer_height": "0.2",
    "material_print_temperature": "205",
    "material_bed_temperature": "60",
    "support_enable": "false",
    "adhesion_type": "skirt",
    "center_object": "true",
}

# CuraEngine does not evaluate Cura's setting formulas, so some settings arrive empty
MAX_FILLED_SETTINGS = 200

# From the infill_line_distance formula in fdmprinter.def.json
INFILL_PATTERN_FACTORS: dict[str, float] = {
    "grid": 2.0,
    "triangles": 3.0,
    "trihexagon": 3.0,
    "cubic": 3.0,
    "cubicsubdiv": 3.0,
    "tetrahedral": 2.0,
    "quarter_cubic": 2.0,
    "cross": 1.0,
    "cross_3d": 1.0,
    "lightning": 1.6,
}


class SliceError(Exception):
    pass


def read_fdmprinter_defaults() -> dict[str, str]:
    defaults: dict[str, str] = {}

    def walk(settings: dict[str, dict[str, object]]) -> None:
        for key, spec in settings.items():
            if "default_value" in spec:
                value = spec["default_value"]
                defaults[key] = (
                    str(value).lower()
                    if isinstance(value, bool)
                    else json.dumps(value)
                    if isinstance(value, (list, dict))
                    else str(value)
                )
            children = spec.get("children")
            if isinstance(children, dict):
                walk(children)  # pyright: ignore[reportUnknownArgumentType] JSON content is untyped

    with (CURA_RESOURCES / "definitions" / "fdmprinter.def.json").open() as f:
        walk(json.load(f)["settings"])
    return defaults


def slice_model(stl: Path, gcode: Path, printer: str, settings: dict[str, str]) -> str:
    """RAISES SliceError"""
    if not CURA_ENGINE.exists():
        raise SliceError(f"CuraEngine not found at {CURA_ENGINE}")
    definition = CURA_RESOURCES / "definitions" / f"{printer}.def.json"
    if not definition.exists():
        raise SliceError(f"Printer definition not found: {definition}")
    if stl.suffix.lower() != ".stl" or not stl.exists():
        raise SliceError(f"Input must be an existing .stl file: {stl}")

    env = dict(
        os.environ,
        CURA_ENGINE_SEARCH_PATH=f"{CURA_RESOURCES / 'definitions'}:{CURA_RESOURCES / 'extruders'}",
    )
    defaults = read_fdmprinter_defaults()
    merged = BASE_SETTINGS | settings

    # Cura formulas for the settings that CuraEngine reads instead of thickness and density
    layer_height = float(merged["layer_height"])
    for thickness_key, layers_key in (
        ("top_thickness", "top_layers"),
        ("bottom_thickness", "bottom_layers"),
    ):
        if thickness_key in merged and layers_key not in merged:
            merged[layers_key] = str(
                math.ceil(round(float(merged[thickness_key]) / layer_height, 4))
            )
    if "infill_sparse_density" in merged and "infill_line_distance" not in merged:
        density = float(merged["infill_sparse_density"])
        pattern = merged.get("infill_pattern", defaults["infill_pattern"])
        factor = INFILL_PATTERN_FACTORS.get(pattern, 1.0)
        if pattern in ("honeycomb", "octagon"):
            factor = 4 / 3 - density / 300
        line_width = float(merged.get("infill_line_width", defaults["line_width"]))
        merged["infill_line_distance"] = (
            "0" if density == 0 else str(line_width * 100 / density * factor)
        )

    for _ in range(MAX_FILLED_SETTINGS):
        args = [str(CURA_ENGINE), "slice", "-j", str(definition)]
        for key, value in merged.items():
            args += ["-s", f"{key}={value}"]
        args += ["-e0", "-l", str(stl), "-o", str(gcode)]
        result = subprocess.run(
            args, check=False, capture_output=True, text=True, env=env
        )
        log = result.stdout + result.stderr
        if result.returncode == 0:
            return log
        missing = re.search(r"no value given: (\w+)", log)
        if missing is None or missing.group(1) not in defaults:
            raise SliceError(f"CuraEngine failed:\n{log[-2000:]}")
        merged[missing.group(1)] = defaults[missing.group(1)]
    raise SliceError(f"More than {MAX_FILLED_SETTINGS} settings were missing")


def read_summary(gcode: Path) -> str:
    keys = (";TIME:", ";Filament used:", ";LAYER_COUNT:")
    values: dict[str, str] = {}
    with gcode.open() as f:
        for line in f:
            for key in keys:
                if line.startswith(key) and key not in values:
                    values[key] = line[len(key) :].strip()
            if len(values) == len(keys):
                break
    minutes = round(int(values.get(";TIME:", "0")) / 60)
    return f"{minutes} min, {values.get(';Filament used:', '?')}, {values.get(';LAYER_COUNT:', '?')} layers"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Slice an STL with the CuraEngine of UltiMaker Cura."
    )
    _ = parser.add_argument("stl", type=Path)
    _ = parser.add_argument(
        "-o", "--output", type=Path, help="G-code path, default: next to the STL"
    )
    _ = parser.add_argument("--printer", default=DEFAULT_PRINTER)
    _ = parser.add_argument(
        "--set",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="Cura setting, repeatable",
    )
    args = parser.parse_args()

    stl: Path = args.stl
    output: Path | None = args.output
    gcode = output if output is not None else stl.with_suffix(".gcode")
    settings: dict[str, str] = {}
    for item in args.set:  # pyright: ignore[reportAny] argparse values are untyped
        key, sep, value = str(item).partition("=")  # pyright: ignore[reportAny] argparse values are untyped
        if not sep or not key:
            parser.error(f"--set needs KEY=VALUE, got {item!r}")
        settings[key] = value

    try:
        _ = slice_model(stl, gcode, str(args.printer), settings)  # pyright: ignore[reportAny] argparse values are untyped
    except SliceError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    print(f"{gcode}: {read_summary(gcode)}")


if __name__ == "__main__":
    main()
