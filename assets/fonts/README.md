# Font assets

Font source files live in `source/<family>/`. Keep each font's license and
attribution beside its source file. For families with multiple faces, place
each selected face in a subdirectory such as `regular/` or `italic/`. Generated,
monochrome MicroPython font modules live in
`graphics/fonts/generated/<family>/<face>/size_<pixel-height>/` (the face
directory is omitted for single-face families).

Install development dependencies, then generate a font with:

```sh
.venv/bin/python -m pip install --cache-dir .venv/pip-cache -r requirements-dev.txt
.venv/bin/python tools/generate_font.py lobster 16
.venv/bin/python tools/generate_font.py cormorant_garamond 12 --variant regular
```

The script uses Peter Hinch's `font_to_py` converter to produce a horizontally
mapped, variable-width Python font for printable ASCII (code points 32–126).
Pass a family directory name and desired pixel height. Use `--variant` when the
source face is in a subdirectory. For another size, run the command again with
that size; generated files are independent per size.

The source TTF/OTF is retained as the input of record. Generated modules are
committed with the project so the MCU does not need the desktop converter.
