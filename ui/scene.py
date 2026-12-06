from ui.component import DynamicComponent


class Scene:
    """A composition of components rendered as one view."""

    def __init__(self):
        self.components = []
        self.dynamic_components = []

    def add(self, component):
        self.components.append(component)
        if isinstance(component, DynamicComponent):
            self.dynamic_components.append(component)

    def update(self, elapsed_ms):
        changed = False
        for component in self.dynamic_components:
            if component.update(elapsed_ms):
                changed = True
        return changed

    def render(self, canvas):
        for component in self.components:
            component.render(canvas)
