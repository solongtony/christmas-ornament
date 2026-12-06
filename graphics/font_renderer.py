"""Render font_to_py bitmap fonts through the hardware-independent Canvas API."""


def text_width(text, font):
    """Return the rendered width in pixels, including the widest line."""
    widest = 0
    for line in str(text).split("\n"):
        line_width = sum(font.get_ch(character)[2] for character in line)
        widest = max(widest, line_width)
    return widest


def draw_text(canvas, text, x, y, font, color=1, align="left"):
    """Draw generated glyphs using x as the left, center, or right anchor.

    Font is a font_to_py generated module. Its horizontal, MSB-first glyph maps
    are drawn pixel-by-pixel so Pygame and the SSD1306 use identical bitmaps.
    """
    origin_x = int(x)
    cursor_y = int(y)
    line_height = font.height()
    if align not in ("left", "center", "right"):
        raise ValueError("align must be 'left', 'center', or 'right'")

    for line in str(text).split("\n"):
        line_width = text_width(line, font)
        if align == "center":
            cursor_x = origin_x - line_width // 2
        elif align == "right":
            cursor_x = origin_x - line_width
        else:
            cursor_x = origin_x

        for character in line:
            glyph, glyph_height, glyph_width = font.get_ch(character)
            bytes_per_row = (glyph_width + 7) // 8
            for row in range(glyph_height):
                row_offset = row * bytes_per_row
                for column in range(glyph_width):
                    byte = glyph[row_offset + column // 8]
                    if byte & (0x80 >> (column % 8)):
                        canvas.pixel(cursor_x + column, cursor_y + row, color)
            cursor_x += glyph_width
        cursor_y += line_height
