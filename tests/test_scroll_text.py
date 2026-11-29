import unittest

from src.scroll_text import ScrollText


class TestScrollText(unittest.TestCase):
    def setUp(self):
        self.d_width = 128
        self.d_height = 64
    
    def test_initial_position(self):
        scroll = ScrollText("Hello", self.d_width, 28)

        self.assertEqual(scroll.x, self.d_width)
        self.assertEqual(scroll.y, 28)
        self.assertEqual(scroll.width, 40)
        self.assertFalse(scroll.finished)

    def test_moves_left(self):
        scroll = ScrollText("Hello", self.d_width, 28)

        scroll.update(self.d_width, self.d_height)

        self.assertEqual(scroll.x, self.d_width - 1)

    def test_enter_callback(self):
        events = []

        def on_enter(scroll):
            events.append(scroll)

        scroll = ScrollText(
            "Hello",
            self.d_width,
            28,
            on_last_char_enter=on_enter
        )

        # Move until the last character enters.
        for _ in range(100):
            scroll.update(self.d_width, self.d_height)

        self.assertEqual(len(events), 1)
        self.assertTrue(scroll.last_char_entered)

        # Further updates must not trigger it again.
        for _ in range(100):
            scroll.update(self.d_width, self.d_height)

        self.assertEqual(len(events), 1)

    def test_exit_callback(self):
        events = []

        def on_exit(scroll):
            events.append(scroll)

        scroll = ScrollText(
            "Hello",
            128,
            28,
            on_last_char_exit=on_exit
        )

        for _ in range(200):
            scroll.update(self.d_width, self.d_height)

        self.assertTrue(scroll.finished)
        self.assertEqual(len(events), 1)

    def test_speed(self):
        scroll = ScrollText("Hello", 128, 28, speed=3)

        scroll.update(self.d_width, self.d_height)

        self.assertEqual(scroll.x, 125)


if __name__ == "__main__":
    unittest.main()