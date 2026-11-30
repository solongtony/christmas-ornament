class Component:
    def render(self):
        """The component should have a Canvas on which to render"""
        raise NotImplementedError


class DynamicComponent(Component):
    def update(self, elapsed_ms):
        raise NotImplementedError
