from graphics.font_renderer import draw_text


class Canvas:
    def fill(self, color):
        """Fill the entire drawing surface."""
        raise NotImplementedError

    def pixel(self, x, y, color):
        """Draw a single pixel."""
        raise NotImplementedError

    def line(self, x1, y1, x2, y2, color):
        """Draw a line between two points."""
        raise NotImplementedError

    def rect(self, x, y, width, height, color, fill=True):
        """Draw a rectangle."""
        raise NotImplementedError

    def text(self, text, x, y, font=None, color=1, align="left"):
        """Draw text at y and align it to x: left, center, or right."""
        raise NotImplementedError

    def bitmap_text(self, text, x, y, font, color=1, align="left"):
        """Draw a font_to_py bitmap font aligned to x at vertical position y."""
        draw_text(self, text, x, y, font, color, align)

    def present(self):
        """Make the completed drawing visible on the display."""
        raise NotImplementedError
