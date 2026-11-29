class WrappedScrollText:
    """Text is written, wrapping at the end of the line.
    On each update the text scrolls vertically."""

    def __init__(self, text, width, y):
        self.text = text
        self.y = y
        self.char_width = 8
        self.line_height = 8

        self.max_chars = width // self.char_width
        self.lines = self._wrap_text(text)
        self.height = len(self.lines) * self.line_height

        self.finished = not self.lines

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

    def update(self, display_height):
        self.y -= 1

        if self.y + self.height <= 0:
            self.finished = True

    def draw(self, oled):
        for index, line in enumerate(self.lines):
            oled.text(
                line,
                0,
                self.y + index * self.line_height
            )