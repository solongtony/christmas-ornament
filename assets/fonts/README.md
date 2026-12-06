# Font assets

Font source files live in `source/<family>/`. Keep each font's license and
attribution beside its source file. For families with multiple faces, place
each selected face in a subdirectory such as `regular/` or `italic/`. Generated,
monochrome MicroPython font modules live in
`graphics/fonts/generated/<family>/<face>/size_<pixel-height>/` (the face
directory is omitted for single-face families).

Install development dependencies, then regenerate all fonts currently used by
the app with:

```sh
.venv/bin/python -m pip install --cache-dir .venv/pip-cache -r requirements-dev.txt
.venv/bin/python tools/generate_fonts.py
```

This generates Lobster 18 and Cormorant Garamond Regular at 12 and 16. The
script uses Peter Hinch's `font_to_py` converter to produce horizontally mapped,
variable-width Python fonts for printable ASCII (code points 32–126). To make a
different font or size, use the single-font generator, for example:

```sh
.venv/bin/python tools/generate_font.py lobster 16
```

The source TTF/OTF files are the inputs of record. Generated modules are local
build artifacts and are ignored by Git; regenerate them before running the app
on a fresh checkout. The MCU uses the generated modules and does not need the
desktop converter.
