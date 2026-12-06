class Component:
    def render(self, canvas):
        """Draw the component using the supplied Canvas."""
        raise NotImplementedError


class DynamicComponent(Component):
    def update(self, elapsed_ms):
        raise NotImplementedError
