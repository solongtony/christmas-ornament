import unittest

from src.wrapped_scroll_text import WrappedScrollText


class MockOLED:

    def __init__(self):
        self.drawn_text = []

    def text(self, text, x, y):
        self.drawn_text.append((text, x, y))


class TestWrappedScrollText(unittest.TestCase):

    def test_initial_state(self):
        scroll = WrappedScrollText(
            "Hello world",
            width=128,
            y=64
        )

        self.assertEqual(scroll.y, 64)
        self.assertEqual(scroll.lines, ["Hello world"])
        self.assertEqual(scroll.height, 8)
        self.assertFalse(scroll.finished)

    def test_wraps_at_word_boundaries(self):
        scroll = WrappedScrollText(
            "one two three",
            width=32,
            y=0
        )

        self.assertEqual(
            scroll.lines,
            ["one", "two", "thre", "e"]
        )

    def test_splits_long_words(self):
        scroll = WrappedScrollText(
            "abcdefghij",
            width=32,
            y=0
        )

        self.assertEqual(
            scroll.lines,
            ["abcd", "efgh", "ij"]
        )

    def test_respects_newlines(self):
        scroll = WrappedScrollText(
            "first\nsecond\nthird",
            width=128,
            y=0
        )

        self.assertEqual(
            scroll.lines,
            ["first", "second", "third"]
        )

    def test_calculates_height(self):
        scroll = WrappedScrollText(
            "one two three",
            width=32,
            y=0
        )

        self.assertEqual(scroll.height, 32)

    def test_moves_up_one_pixel(self):
        scroll = WrappedScrollText(
            "Hello",
            width=128,
            y=64
        )

        scroll.update(64)

        self.assertEqual(scroll.y, 63)

    def test_finishes_when_text_leaves_screen(self):
        scroll = WrappedScrollText(
            "Hello",
            width=128,
            y=0
        )

        for _ in range(7):
            scroll.update(64)

        self.assertFalse(scroll.finished)

        scroll.update(64)

        self.assertTrue(scroll.finished)
        self.assertEqual(scroll.y, -8)

    def test_long_text_finishes(self):
        scroll = WrappedScrollText(
            "one two three four five six seven eight",
            width=32,
            y=64
        )

        self.assertGreater(scroll.height, 64)

        updates = 0

        while not scroll.finished:
            scroll.update(64)
            updates += 1

        self.assertEqual(scroll.y, -scroll.height)
        self.assertEqual(updates, 64 + scroll.height)

    def test_draw(self):
        scroll = WrappedScrollText(
            "one two three",
            width=32,
            y=10
        )

        oled = MockOLED()
        scroll.draw(oled)

        self.assertEqual(
            oled.drawn_text,
            [
                ("one", 0, 10),
                ("two", 0, 18),
                ("thre", 0, 26),
                ("e", 0, 34)
            ]
        )

    def test_draw_after_update(self):
        scroll = WrappedScrollText(
            "Hello",
            width=128,
            y=10
        )

        scroll.update(64)

        oled = MockOLED()
        scroll.draw(oled)

        self.assertEqual(
            oled.drawn_text,
            [("Hello", 0, 9)]
        )


if __name__ == "__main__":
    unittest.main()