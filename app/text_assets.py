"""Helpers for loading line based text assets used by themed scenes."""

from graphics.font_renderer import text_width
from ui.text import choose_random


def read_lines(filename):
    """Read a text asset as non-empty, stripped lines."""
    with open(filename) as text_file:
        lines = [line.strip() for line in text_file if line.strip()]
    if not lines:
        raise ValueError("text file must contain at least one non-empty line")
    return lines


def choose_message(filename, getrandbits=None):
    """Load a non-empty line from a message file and choose one at random."""
    return choose_random(read_lines(filename), getrandbits)


def wrap_text(message, font, max_width):
    """Wrap words so a message fits inside the display's horizontal margin."""
    lines = []
    current = ""
    for word in message.split():
        candidate = word if not current else current + " " + word
        if current and text_width(candidate, font) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines
