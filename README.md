# Christmas Ornament

A small MicroPython project for an RP2350-based Christmas ornament with an SSD1306 OLED display.

The project is also a learning exercise in building a reusable, hardware-independent graphics and UI architecture. The application is designed to run both on the microcontroller and in a desktop simulator, allowing most development to happen without connecting to the hardware.

## Project Goals

The immediate goal is a simple animated Christmas ornament. The broader goals are to:

- Develop a clean, maintainable application architecture for MicroPython.
- Separate application logic and UI composition from hardware-specific display code.
- Support desktop development and simulation alongside the physical device.
- Establish graphics and UI abstractions that could eventually be reused in other embedded projects.
- Keep the implementation small and understandable, adding abstractions only when they become useful.

This is intentionally not a general-purpose UI framework. The architecture should be capable of growing, but the project will implement only what the application currently needs.

## Architecture

The application is organized into several layers:

| Package | Responsibility |
|---|---|
| `app/` | Application logic and orchestration |
| `ui/` | Screens and UI composition |
| `graphics/` | Hardware-independent graphics interfaces and font support |
| `drivers/` | Microcontroller-specific hardware drivers |
| `desktop/` | Desktop implementations and simulator |
| `assets/` | Fonts and other application assets |
| `tools/` | Development utilities |
| `tests/` | Automated tests |

### Desktop and MCU environments

The application is designed to be independent of its execution environment.

The desktop simulator uses Pygame to provide a window and implement the graphics interface. The MCU environment will use an SSD1306 display driver to provide the corresponding hardware implementation.

Both environments supply a Canvas implementation to the application:

```text
       Desktop environment          MCU environment
               |                           |
          DesktopCanvas               SSD1306Canvas
               |                           |
               +-------------+-------------+
                             |
                           Canvas
                             |
                            UI
                             |
                         Application
```

The application and UI should not need to know whether drawing operations ultimately go to a Pygame window or a physical display.

The desktop implementation is currently working. The MCU entry point and hardware-specific Canvas integration are still under development.

## Development Setup

Development is intended to take place on a Linux desktop, with Python and a virtual environment.

### Prerequisites

- Python 3
- `venv` support
- GNU Make
- Git

Install the system dependencies if necessary. On Debian based distros (Ubuntu):

```bash
sudo apt install python3 python3-venv make git
```

### Create the virtual environment

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
.venv/bin/python -m pip install --cache-dir .venv/pip-cache --upgrade pip
.venv/bin/python -m pip install --cache-dir .venv/pip-cache -r requirements-dev.txt
```

The development requirements include the application dependencies and development tools.

The virtual environment is local to the development machine and should not be committed to the repository.

## Development Commands

The project uses Make to provide a consistent interface for common development tasks.

Run:

```bash
make help
```

to see the available commands.

### Linting

Check the code with Ruff:

```bash
make lint
```

The lint target automatically applies fixes for violations Ruff can safely correct, such as import ordering and unused imports.

Review the resulting changes before committing them.

### Formatting

Format the Python source with Ruff:

```bash
make format
```

Linting and formatting are separate operations: linting checks code quality and applies safe fixes, while formatting standardizes code layout.

### Testing

Run automated tests with pytest:

```bash
make test
```

The project currently has no automated unit tests. This command is provided as the standard test entry point as tests are added.

### Desktop Simulator

Run the desktop version:

```bash
make desktop
```

Set an integer scale factor to enlarge the simulator while keeping its logical
128×64 drawing coordinates. For example, scale 2 makes each logical pixel a
2×2 square in a 256×128 window:

```bash
make desktop DESKTOP_SCALE=2
```

The simulator can also be launched directly with `--scale 2`.

The simulator uses Pygame to display the application in a desktop window. It is intended to provide a convenient development and debugging environment without requiring the physical device.

The desktop simulator and MCU application use the same application and UI code.

### UI animations

`Scene` groups the components for one view. `SceneManager` owns an ordered list
of scenes, updates the active scene, and draws it to the Canvas. It loops the
list by default; set `loop=False` to stop after the last scene. Give each scene
a `duration_ms` to have the manager advance it automatically. It can also
switch immediately or coordinate a `Transition`:

```python
scene_manager.show(
    next_scene,
    transition=CoverReveal(width=128, height=64, duration_ms=500),
)
```

For example, initialize it with a looping list using
`SceneManager(canvas, [WelcomeScene(), CreditsScene()])`. To apply the same
transition automatically between each scene, provide a factory:

```python
SceneManager(
    canvas,
    [WelcomeScene(), CreditsScene()],
    transition_factory=lambda: CoverReveal(width=128, height=64),
)
```

Transitions render over the current scene and reuse the Canvas and its existing
framebuffer. The built-in `CoverReveal` covers the outgoing scene, switches
scenes, then retracts to reveal the incoming scene.

Any `Component` can be wrapped in `AnimatedComponent`; its Canvas drawing
operations are translated together. `Text` represents a text item, and
`Drawing` can wrap a callback containing any combination of Canvas primitives.
`Move` supports start/end offsets, duration, delay, easing, and repeat options.
The `easing` string selects a public function from `ui.animation` and applies it
to the normalized progress (0 to 1) before calculating each position. You can
also call `ease_in`, `ease_out`, or `ease_in_out` directly for custom
animations. Easing controls how movement progresses between its start and end
offsets over the animation duration:

- `linear` moves at a steady rate.
- `ease_in` starts slowly and speeds up.
- `ease_out` starts quickly and slows down near the end.
- `ease_in_out` starts and ends slowly, moving fastest around the midpoint.

For example, move an item upward and off the 64-pixel screen like this:

```python
AnimatedComponent(
    Text("Credits", 64, 40, align="center"),
    Move(to_y=-80, duration_ms=3000, easing="ease_in_out"),
)
```

Scenes combine Canvas components, per-element animations, and transitions.
`SceneManager` controls their timing and sequence. See `ui/scene.py`,
`ui/scene_manager.py`, `ui/transition.py`, `ui/animation.py`, `ui/text.py`, and
`ui/drawing.py` for these APIs.

### Bitmap fonts

Source font files and their licenses live in `assets/fonts/source/`. Generated
font modules are grouped by family and requested size under
`graphics/fonts/generated/`. Regenerate all app fonts with:

```bash
make fonts
```

Generate one custom family and size with:

```bash
make font FONT_FAMILY=<family> FONT_SIZE=<pixels>
```

The conversion tool generates printable ASCII and is only needed on the
development computer; the generated Python module is used by both the Pygame
and SSD1306 Canvas implementations. See
[`assets/fonts/README.md`](assets/fonts/README.md) for the workflow details.

## Microcontroller Development

The target hardware is an RP2350-based development board running MicroPython, with an SSD1306 OLED display.

The MCU entry point is `main.py`. MicroPython executes this file automatically when it starts, provided the file is located at the root of the device filesystem.

The intended startup sequence is:

1. Initialize the hardware display.
2. Create the hardware-specific Canvas implementation.
3. Construct the application using that Canvas.
4. Start the application.

The SSD1306 driver includes modified I2C transfer handling to send framebuffer data in chunks, avoiding transfer timeouts with the display.

The SSD1306 Canvas implementation is in place. The complete deployment workflow
is still in progress.

### Connecting to the device

The project uses `mpremote` for MicroPython device interaction. It is installed separately from the desktop Python virtual environment.

Open a REPL:

```bash
mpremote connect auto repl
```

If necessary, specify the serial port explicitly:

```bash
mpremote connect /dev/ttyACM0 repl
```

## Design Principles

A few principles guide the implementation:

**Separate application logic from hardware.** Application code should depend on graphics and UI abstractions, not directly on display drivers or hardware interfaces.

**Keep the desktop simulator useful.** The desktop environment should run the same application code as the MCU, making it possible to develop and debug without repeatedly flashing the device.

**Keep hardware details in drivers.** Display-specific details such as I2C communication, framebuffer storage, and transfer chunking belong in the hardware driver, not in the application or UI.

**Prefer small abstractions.** Interfaces should represent capabilities the application actually uses. Avoid building a framework before there is a need for one.

**Preserve room to grow.** Concepts such as widgets, layouts, input events, windows, and themes may become useful as the project evolves. They are not prerequisites for the initial ornament.

## License

This project is licensed under the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/).

PolyForm Noncommercial is a source-available software license that permits personal, educational, and other qualifying noncommercial use, modification, and redistribution. Commercial use requires separate permission from the copyright holder.

Unlike common open-source licenses such as MIT and Apache 2.0, PolyForm Noncommercial does not permit commercial use. It is not an OSI-approved open-source license.

See the [full license text](https://polyformproject.org/licenses/noncommercial/1.0.0/) for the complete terms.
