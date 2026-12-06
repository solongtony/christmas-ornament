import pygame

from desktop.canvas import DesktopCanvas
from graphics.ssd1306_canvas import SSD1306Canvas


class FakeDisplay:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.pixels = set()

    def pixel(self, x, y, color):
        if color:
            self.pixels.add((x, y))
        else:
            self.pixels.discard((x, y))


def white_pixels(surface):
    return {
        (x, y)
        for y in range(surface.get_height())
        for x in range(surface.get_width())
        if surface.get_at((x, y))[:3] == (255, 255, 255)
    }


def test_desktop_and_ssd1306_canvas_render_same_aligned_glyphs(tiny_font):
    width, height = 12, 4
    surface = pygame.Surface((width, height))
    surface.fill((0, 0, 0))
    desktop = DesktopCanvas(surface)
    display = FakeDisplay(width, height)
    ssd1306 = SSD1306Canvas(display)

    desktop.text("AB", 5, 0, font=tiny_font, align="center")
    ssd1306.text("AB", 5, 0, font=tiny_font, align="center")

    assert (
        white_pixels(surface)
        == display.pixels
        == {
            (4, 0),
            (5, 1),
            (6, 0),
        }
    )


def test_text_outside_canvas_is_clipped_by_both_backends(tiny_font):
    width, height = 4, 3
    surface = pygame.Surface((width, height))
    surface.fill((0, 0, 0))
    desktop = DesktopCanvas(surface)
    display = FakeDisplay(width, height)
    ssd1306 = SSD1306Canvas(display)

    desktop.text("AB", 0, 0, font=tiny_font, align="right")
    ssd1306.text("AB", 0, 0, font=tiny_font, align="right")

    assert white_pixels(surface) == display.pixels
    assert all(0 <= x < width and 0 <= y < height for x, y in display.pixels)
