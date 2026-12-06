"""Regenerate every bitmap font size used by the ornament application.

Run with ``.venv/bin/python tools/generate_fonts.py`` or ``make fonts``.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONT_SPECS = (
    ("lobster", 18, None),
    ("cormorant_garamond", 12, "regular"),
    ("cormorant_garamond", 16, "regular"),
)


def main():
    """Run the single-font generator for each font used by the application."""
    generator = ROOT / "tools" / "generate_font.py"
    for family, size, variant in FONT_SPECS:
        command = [sys.executable, str(generator), family, str(size)]
        if variant is not None:
            command.extend(("--variant", variant))
        subprocess.run(command, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
