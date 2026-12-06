"""Generate a MicroPython bitmap font from a bundled TTF or OTF source.

Example: .venv/bin/python tools/generate_font.py lobster 16
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "assets" / "fonts" / "source"
OUTPUT_ROOT = ROOT / "graphics" / "fonts" / "generated"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "family", help="Font family directory under assets/fonts/source"
    )
    parser.add_argument("size", type=int, help="Requested glyph height in pixels")
    parser.add_argument(
        "--variant",
        help="Optional face subdirectory, such as regular or italic",
    )
    args = parser.parse_args()

    family_dir = SOURCE_ROOT / args.family
    source_dir = family_dir / args.variant if args.variant else family_dir
    font_files = sorted((*source_dir.glob("*.ttf"), *source_dir.glob("*.otf")))
    if not font_files:
        parser.error(f"no .ttf or .otf font found in {source_dir}")
    if len(font_files) > 1:
        parser.error(
            f"multiple font files found in {source_dir}; "
            "keep one source face per family/variant"
        )
    if args.size <= 0:
        parser.error("size must be a positive pixel height")

    output_dir = OUTPUT_ROOT / args.family
    if args.variant:
        output_dir /= args.variant
    output_dir /= f"size_{args.size}"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "font.py"
    converter = Path(sys.executable).with_name("font_to_py")
    if not converter.is_file():
        found_converter = shutil.which("font_to_py")
        if found_converter is None:
            parser.error("font_to_py is missing; install requirements-dev.txt first")
        converter = Path(found_converter)
    command = [
        str(converter),
        str(font_files[0].relative_to(ROOT)),
        str(args.size),
        str(output_file.relative_to(ROOT)),
        "--xmap",
        "--smallest",
        "32",
        "--largest",
        "126",
    ]
    subprocess.run(command, cwd=ROOT, check=True)
    print(f"Generated {output_file.relative_to(ROOT)} (ASCII 32–126).")


if __name__ == "__main__":
    main()
