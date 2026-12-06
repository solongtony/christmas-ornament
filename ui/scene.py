from ui.component import DynamicComponent


class Scene:
    """A composition of components rendered as one view."""

    def __init__(self, duration_ms=None):
        if duration_ms is not None and duration_ms <= 0:
            raise ValueError("duration_ms must be positive or None")
        self.components = []
        self.dynamic_components = []
        self.duration_ms = duration_ms
        self.elapsed_ms = 0
        self.finished = False

    def add(self, component):
        self.components.append(component)
        if isinstance(component, DynamicComponent):
            self.dynamic_components.append(component)

    def update(self, elapsed_ms):
        if self.finished:
            return False
        changed = False
        for component in self.dynamic_components:
            if component.update(elapsed_ms):
                changed = True
        if self.duration_ms is not None:
            self.elapsed_ms += elapsed_ms
            if self.elapsed_ms >= self.duration_ms:
                self.finished = True
                changed = True
        return changed

    def render(self, canvas):
        for component in self.components:
            component.render(canvas)

    def restart(self):
        self.elapsed_ms = 0
        self.finished = False
        for component in self.components:
            if hasattr(component, "restart"):
                component.restart()
