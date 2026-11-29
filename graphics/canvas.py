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

    def text(self, text, x, y, font=None, color=1):
        """Draw text with its upper-left corner at (x, y)."""
        raise NotImplementedError

    def present(self):
        """Make the completed drawing visible on the display."""
        raise NotImplementedError
