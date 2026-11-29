class WrappedScrollText:

    def __init__(
        self,
        text,
        width,
        y=0,
        speed=1,
        on_last_line_enter=None,
        on_last_line_exit=None
    ):
        self.text = text
        self.y = y
        self.speed = speed
        self.char_width = 8
        self.line_height = 8

        self.max_chars = width // self.char_width
        self.lines = self._wrap_text(text)
        self.height = len(self.lines) * self.line_height

        self.on_last_line_enter = on_last_line_enter
        self.on_last_line_exit = on_last_line_exit

        self.last_line_entered = False
        self.last_line_exited = False
        self.initialized = False
        self.finished = not self.lines


    # Return a string representation of the object for debug logging.
    def __repr__(self):
        return (
            f"WrappedScrollText("
            f"text={self.text!r}, "
            f"y={self.y}, "
            f"speed={self.speed}, "
            f"max_chars={self.max_chars}, "
            f"height={self.height}, "
            f"lines={self.lines!r}, "
            f"finished={self.finished})"
        )


    def _wrap_text(self, text):
        lines = []

        for paragraph in text.split("\n"):
            words = paragraph.split()
            line = ""

            if not words:
                lines.append("")
                continue

            for word in words:
                while len(word) > self.max_chars:
                    if line:
                        lines.append(line)
                        line = ""

                    lines.append(word[:self.max_chars])
                    word = word[self.max_chars:]

                if not word:
                    continue

                if not line:
                    line = word
                elif len(line) + 1 + len(word) <= self.max_chars:
                    line += " " + word
                else:
                    lines.append(line)
                    line = word

            if line:
                lines.append(line)

        return lines


    def update(self, _, display_height):
        """Update the wrapped vertically scrolling text, ignoring the display width."""
        # Special case, the last line is visible when first written.
        if not self.initialized:
            self.initialized = True

            if self.y + self.height - self.line_height < display_height:
                self.last_line_entered = True
                if self.on_last_line_enter:
                    self.on_last_line_enter(self)

        # Scroll the text.
        old_y = self.y
        self.y -= self.speed

        # Check for event cases.
        if (
            not self.last_line_entered
            and old_y + self.height - self.line_height >= display_height
            and self.y + self.height - self.line_height < display_height
        ):
            # The last (bottommost) line just entered the display.
            self.last_line_entered = True

            if self.on_last_line_enter:
                self.on_last_line_enter(self)

        if (
            not self.last_line_exited
            and old_y + self.height > 0
            and self.y + self.height <= 0
        ):
            # The last line just left the display.
            self.last_line_exited = True
            self.finished = True

            if self.on_last_line_exit:
                self.on_last_line_exit(self)


    def draw(self, oled):
        for index, line in enumerate(self.lines):
            oled.text(
                line,
                0,
                self.y + index * self.line_height
            )