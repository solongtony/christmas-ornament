from ui.scene import Scene
from ui.transition import Transition


class SceneManager:
    """Update a scene sequence and render its current scene and transition."""

    def __init__(self, canvas, scenes, loop=True, transition_factory=None):
        if isinstance(scenes, Scene):
            scenes = [scenes]
        else:
            try:
                scenes = list(scenes)
            except TypeError as exc:
                raise TypeError("scenes must be a Scene or iterable of Scenes") from exc
        if not scenes:
            raise ValueError("at least one scene is required")
        if any(not isinstance(scene, Scene) for scene in scenes):
            raise TypeError("every item in scenes must be a Scene")
        if transition_factory is not None and not callable(transition_factory):
            raise TypeError("transition_factory must be callable")

        self.canvas = canvas
        self.scenes = scenes
        self.loop = loop
        self.transition_factory = transition_factory
        self.current_index = 0
        self.current_scene = scenes[0]
        self.next_scene = None
        self.next_index = None
        self.transition = None
        self.finished = False

    def show(self, scene, transition=None):
        """Show a scene immediately or switch to it through a transition."""
        if not isinstance(scene, Scene):
            raise TypeError("scene must be a Scene")
        if transition is not None and not isinstance(transition, Transition):
            raise TypeError("transition must be a Transition")
        if self.transition is not None:
            raise RuntimeError("a scene transition is already in progress")

        scene_index = self._index_of(scene)
        if scene_index is None:
            self.scenes.append(scene)
            scene_index = len(self.scenes) - 1
        if transition is None:
            scene.restart()
            self.current_scene = scene
            self.current_index = scene_index
            self.next_scene = None
            self.next_index = None
            self.finished = False
            return

        self.next_scene = scene
        self.next_index = scene_index
        self.transition = transition
        self.finished = False

    def _index_of(self, scene):
        for index, candidate in enumerate(self.scenes):
            if candidate is scene:
                return index
        return None

    def _advance(self):
        next_index = self.current_index + 1
        if next_index >= len(self.scenes):
            if not self.loop:
                self.finished = True
                return
            next_index = 0

        next_scene = self.scenes[next_index]
        if self.transition_factory is None:
            next_scene.restart()
            self.current_scene = next_scene
            self.current_index = next_index
            return

        transition = self.transition_factory()
        if not isinstance(transition, Transition):
            raise TypeError("transition_factory must return a Transition")
        self.next_scene = next_scene
        self.next_index = next_index
        self.transition = transition

    def update(self, elapsed_ms):
        if self.finished:
            return False

        changed = False
        if self.transition is not None:
            if self.transition.update(elapsed_ms):
                changed = True

            if self.transition.switch_scene:
                self.next_scene.restart()
                self.current_scene = self.next_scene
                self.current_index = self.next_index
                self.next_scene = None
                self.next_index = None
                self.transition.switch_scene = False
                changed = True

            if self.transition.finished:
                self.transition = None
                changed = True
            return changed

        changed = self.current_scene.update(elapsed_ms)
        if self.current_scene.finished:
            self._advance()
            changed = True
        return changed

    def render(self):
        self.canvas.fill(0)
        self.current_scene.render(self.canvas)
        if self.transition is not None:
            self.transition.render(self.canvas)
        self.canvas.present()
