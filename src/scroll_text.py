class ScrollText:

    def __init__(
        self,
        text,
        x=0,
        y=0,
        speed=1,
        on_last_char_enter=None,
        on_last_char_exit=None
    ):
        self.text = text
        self.x = x
        self.y = y
        self.speed = speed
        self.width = len(text) * 8

        self.on_last_char_enter = on_last_char_enter
        self.on_last_char_exit = on_last_char_exit

        self.last_char_entered = False
        self.last_char_exited = False
        self.initialized = False
        self.finished = False


    # Return a string representation of the object for debug logging.
    def __repr__(self):
        return (
            f"ScrollText("
            f"text={self.text!r}, "
            f"x={self.x}, "
            f"y={self.y}, "
            f"speed={self.speed}, "
            f"initialized={self.initialized})"
            f"finished={self.finished})"
        )
    

    def update(self, display_width, _):
        """Update the horizontally scrolling text, ignoring the display height."""
        # Special case: the last character is visible when the text is first written.
        if not self.initialized:
            self.initialized = True

            if self.x + self.width - 8 < display_width:
                self.last_char_entered = True
                if self.on_last_char_enter:
                    self.on_last_char_enter(self)

        # Scroll the text.
        old_x = self.x
        self.x -= self.speed

        # Check for event cases.
        if (
            not self.last_char_entered
            and old_x + self.width - 8 >= display_width
            and self.x + self.width - 8 < display_width
        ):
            self.last_char_entered = True

            if self.on_last_char_enter:
                self.on_last_char_enter(self)

        if (
            old_x + self.width > 0
            and self.x + self.width <= 0
        ):
            self.last_char_exited = True
            self.finished = True

            if self.on_last_char_exit:
                self.on_last_char_exit(self)

    def draw(self, oled):
        oled.text(self.text, self.x, self.y)