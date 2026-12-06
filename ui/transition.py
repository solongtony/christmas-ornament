from ui.animation import Move
from ui.component import Component, DynamicComponent


class _Curtain(Component):
    def __init__(self, width, height, color=0):
        self.width = width
        self.height = height
        self.color = color
        self.progress = 0

    def render(self, canvas):
        curtain_width = round(self.width * self.progress)
        if curtain_width:
            canvas.rect(0, 0, curtain_width, self.height, self.color, fill=True)


class Transition(DynamicComponent):
    """Base contract for a scene transition rendered over the active scene."""

    def __init__(self):
        self.switch_scene = False
        self.finished = False


class CoverReveal(Transition):
    """Cover the outgoing scene, switch scenes, then uncover the new scene."""

    def __init__(self, width, height, duration_ms=500, color=0, easing="linear"):
        super().__init__()
        self.curtain = _Curtain(width, height, color)
        self.duration_ms = duration_ms
        self.easing = easing
        self.phase = "cover"
        self.motion = Move(to_x=1, duration_ms=duration_ms, easing=easing)

    def update(self, elapsed_ms):
        changed = self.motion.update(elapsed_ms)
        self.curtain.progress = self.motion.x

        if self.motion.finished:
            if self.phase == "cover":
                self.phase = "reveal"
                self.switch_scene = True
                self.motion = Move(
                    from_x=1,
                    to_x=0,
                    duration_ms=self.duration_ms,
                    easing=self.easing,
                )
            else:
                self.finished = True
        return changed

    def render(self, canvas):
        self.curtain.render(canvas)
