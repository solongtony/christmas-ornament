.PHONY: help test lint format desktop font fonts upload run repl reset clean

# Project configuration
PYTHON      ?= .venv/bin/python
MPREMOTE    ?= mpremote
PORT        ?= auto

# Directories
SRC_DIR     := src
BUILD_DIR   := build

# Default target
.DEFAULT_GOAL := help

help:
	@echo "Christmas Ornament - Development Commands"
	@echo
	@echo "Development:"
	@echo "  make test       Run automated tests"
	@echo "  make lint       Check code with Ruff"
	@echo "  make format     Format code with Ruff"
	@echo "  make desktop    Run desktop simulator"
	@echo "  make fonts      Regenerate all fonts used by the app"
	@echo "  make font       Generate one font (FONT_FAMILY=lobster FONT_SIZE=18)"
	@echo
	@echo "Hardware:"
	@echo "  make upload     Copy application files to RP2350"
	@echo "  make run        Execute application on RP2350"
	@echo "  make repl       Open MicroPython REPL"
	@echo "  make reset      Reset RP2350"
	@echo
	@echo "Maintenance:"
	@echo "  make clean      Remove generated files"

# Development

test: fonts
	$(PYTHON) -m pytest

lint:
	.venv/bin/ruff check --fix .

format:
	.venv/bin/ruff format .

DESKTOP_SCALE ?= 1

desktop: fonts
	$(PYTHON) -m desktop.simulator --scale $(DESKTOP_SCALE)

FONT_FAMILY ?= lobster
FONT_SIZE ?= 18
FONT_VARIANT ?=

font:
	$(PYTHON) tools/generate_font.py $(FONT_FAMILY) $(FONT_SIZE) $(if $(FONT_VARIANT),--variant $(FONT_VARIANT),)

fonts:
	$(PYTHON) tools/generate_fonts.py

# Hardware

# The list of needed files will be changing as the app is developed.
# Will figure out what to upload later. For now, use the mount command.
# upload:
# 	$(MPREMOTE) connect $(PORT) fs cp main.py :

mount:
	# Mount the project, then use `make run`
	$(MPREMOTE) mount .

run: fonts
	$(MPREMOTE) connect $(PORT) exec "import main"

repl:
	$(MPREMOTE) connect $(PORT) repl

reset:
	$(MPREMOTE) connect $(PORT) reset

# Maintenance

clean:
	rm -rf $(BUILD_DIR) .pytest_cache .ruff_cache
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
