import pygame

from graphics.canvas import Canvas


class DesktopCanvas(Canvas):

    def __init__(self, surface):
        self.surface = surface
        self.default_font = pygame.font.Font(None, 16)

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
        self.surface.set_at(
            (int(x), int(y)),
            self._color(color)
        )

    def line(self, x1, y1, x2, y2, color):
        pygame.draw.line(
            self.surface,
            self._color(color),
            (int(x1), int(y1)),
            (int(x2), int(y2))
        )

    def rect(self, x, y, width, height, color, fill=True):
        pygame.draw.rect(
            self.surface,
            self._color(color),
            (int(x), int(y), int(width), int(height)),
            0 if fill else 1
        )

    def text(self, text, x, y, font=None, color=1):
        if font is None:
            font = self.default_font

        rendered = font.render(
            str(text),
            True,
            self._color(color)
        )

        self.surface.blit(
            rendered,
            (int(x), int(y))
        )

    def present(self):
        pygame.display.flip()