import pytest

from graphics.fonts.generated.cormorant_garamond.regular.size_12 import (
    font as cormorant_12,
)
from graphics.fonts.generated.cormorant_garamond.regular.size_16 import (
    font as cormorant_16,
)
from graphics.fonts.generated.lobster.size_16 import font as lobster_16
from graphics.fonts.generated.lobster.size_18 import font as lobster_18


@pytest.mark.parametrize(
    ("font", "expected_height"),
    [
        (lobster_16, 15),
        (lobster_18, 18),
        (cormorant_12, 12),
        (cormorant_16, 15),
    ],
)
def test_generated_fonts_cover_printable_ascii(font, expected_height):
    assert font.height() == expected_height
    assert font.min_ch() == 32
    assert font.max_ch() == 126

    for codepoint in range(32, 127):
        bitmap, height, width = font.get_ch(chr(codepoint))
        assert height == expected_height
        assert width >= 0
        assert len(bitmap) == ((width + 7) // 8) * height
