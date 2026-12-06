from ui.component import DynamicComponent


class Screen:
    """For now Screen is the only Component container"""

    def __init__(self, canvas):
        self.canvas = canvas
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

    def render(self):
        self.canvas.fill(0)

        for component in self.components:
            component.render(self.canvas)
