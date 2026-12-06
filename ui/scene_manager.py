from ui.scene import Scene
from ui.transition import Transition


class SceneManager:
    """Update and render the active scene and an optional transition."""

    def __init__(self, canvas, initial_scene):
        if not isinstance(initial_scene, Scene):
            raise TypeError("initial_scene must be a Scene")
        self.canvas = canvas
        self.current_scene = initial_scene
        self.next_scene = None
        self.transition = None

    def show(self, scene, transition=None):
        """Show a scene immediately or switch to it through a transition."""
        if not isinstance(scene, Scene):
            raise TypeError("scene must be a Scene")
        if transition is not None and not isinstance(transition, Transition):
            raise TypeError("transition must be a Transition")
        if self.transition is not None:
            raise RuntimeError("a scene transition is already in progress")
        if scene is self.current_scene:
            return
        if transition is None:
            self.current_scene = scene
            self.next_scene = None
            return

        self.next_scene = scene
        self.transition = transition

    def update(self, elapsed_ms):
        changed = False
        if self.transition is not None:
            if self.transition.update(elapsed_ms):
                changed = True
            if self.transition.switch_scene:
                self.current_scene = self.next_scene
                self.next_scene = None
                self.transition.switch_scene = False
                changed = True
            if self.current_scene.update(elapsed_ms):
                changed = True
            if self.transition.finished:
                self.transition = None
                changed = True
        elif self.current_scene.update(elapsed_ms):
            changed = True
        return changed

    def render(self):
        self.canvas.fill(0)
        self.current_scene.render(self.canvas)
        if self.transition is not None:
            self.transition.render(self.canvas)
        self.canvas.present()
