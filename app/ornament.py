"""Assemble themed scenes into the ornament's looping playback sequence."""

from app.christmas import (
    ChristmasFamilyScene,
    ChristmasMessageScene,
    ChristmasTreeScene,
)
from app.dedication import DedicationDateScene, DedicationMessageScene
from app.hanukkah import HanukkahScene, StarOfDavidScene
from ui.component import DynamicComponent
from ui.scene_manager import SceneManager


class Ornament(DynamicComponent):
    def __init__(self, canvas):
        self.scene_manager = SceneManager(
            canvas,
            [
                DedicationDateScene(),
                DedicationMessageScene(),
                ChristmasMessageScene(),
                ChristmasTreeScene(),
                ChristmasFamilyScene(),
                StarOfDavidScene(),
                HanukkahScene(),
            ],
            loop=True,
        )

    def update(self, elapsed_ms):
        return self.scene_manager.update(elapsed_ms)

    def render(self):
        self.scene_manager.render()

    def show_scene(self, scene, transition=None):
        self.scene_manager.show(scene, transition)
