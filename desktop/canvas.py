import pygame

from graphics.canvas import Canvas
from graphics.fonts.generated.lobster.size_16 import font as default_font


class DesktopCanvas(Canvas):
    def __init__(self, surface, display_surface=None):
        self.surface = surface
        self.display_surface = (
            surface if display_surface is None else display_surface
        )
        self.default_font = default_font

    def _color(self, color):
        """
        Convert logical display colors to Pygame colors.

        Integer colors follow the monochrome convention:
            0 = black
            1 = white

        RGB tuples are also accepted.
        """
        if isinstance(color, (tuple, list)):
            return tuple(color)

        return (255, 255, 255) if color else (0, 0, 0)

    def fill(self, color):
        self.surface.fill(self._color(color))

    def pixel(self, x, y, color):
        x = int(x)
        y = int(y)
        if 0 <= x < self.surface.get_width() and 0 <= y < self.surface.get_height():
            self.surface.set_at((x, y), self._color(color))

    def line(self, x1, y1, x2, y2, color):
        pygame.draw.line(
            self.surface, self._color(color), (int(x1), int(y1)), (int(x2), int(y2))
        )

    def rect(self, x, y, width, height, color, fill=True):
        pygame.draw.rect(
            self.surface,
            self._color(color),
            (int(x), int(y), int(width), int(height)),
            0 if fill else 1,
        )

    def text(self, text, x, y, font=None, color=1, align="left"):
        if font is None:
            font = self.default_font

        self.bitmap_text(text, x, y, font, color, align)

    def present(self):
        if self.display_surface is not self.surface:
            pygame.transform.scale(
                self.surface,
                self.display_surface.get_size(),
                self.display_surface,
            )
        pygame.display.flip()
