# Tidepool — build / test / run via the EigenScript toolchain.
#
# EigenScript is NOT vendored in this repo. Point EIGS_DIR at its checkout
# (defaults to the sibling repo). Every target builds and runs against the
# right binary regardless of the current directory — no manual EIG=… paths.
#
#   make build   build the hosted EigenScript binary (tests/lint)
#   make test     run the headless checks (TESTS="test_rules" for a few)
#   make lint     parse-check every .eigs source
#   make run      play the game (needs the hosted binary + a display)
#   make shot     capture a screenshot headless (needs xvfb + python3-PIL)
#   make art      repaint every picture in assets/sprites (ART="snap title" for a few)
#   make clean    remove saves/, *.log and what the tools below left
#
# To judge a change (what each prints is explained at the top of its tool):
#   make moments  a picture of each moment of the game (MOMENTS="ring cards" for a few)
#   make art-sheet  the painted pictures side by side (ART="snap title" for a few)
#   make playtest scripted players play whole runs (PLAY="--pilot casual --depth 3")
#   make hints    can a player read what the game says? (HINTS="--pilot steady")
#   make cost     how long a frame takes on this machine (COST="--window 1366x768")
#   make sounds   every sound as a WAV file, to listen to
#   make faults   can the tests fail? Plants a fault at a time (FAULTS="rules mind")

EIGS_DIR ?= ../EigenScript
EIG      := $(EIGS_DIR)/src/eigenscript

# Overridable for `make shot`. Defaults regenerate the README screenshot.
HARNESS ?= tools/gameplay_shot.eigs
OUT     ?= docs/screenshot.png

MOMENTS ?=
PLAY    ?= --pilot steady --runs 40
HINTS   ?=
COST    ?=
FAULTS  ?= $(basename $(notdir $(wildcard tools/faults/*.py)))

.PHONY: all build test lint run shot art art-sheet gfx-oracle acceptance clean help moments playtest hints cost sounds faults
.DEFAULT_GOAL := help

# Always (re)build the hosted EigenScript binary.
build:
	$(MAKE) -C $(EIGS_DIR) build

# All acceptance checks use the same binary. The default EigenScript build
# includes graphics, so a missing binary only needs one bootstrap.
$(EIG):
	$(MAKE) -C $(EIGS_DIR) build

# Headless checks, one process each, side by side. A test enrols itself with a
# "# test:" line near its top (see tools/test.sh); TESTS= runs a few by name.
test: | $(EIG)
	@tools/test.sh "$(EIG)" $(TESTS)

# Parse-check every source, side by side.
lint: | $(EIG)
	@tools/lint.sh "$(EIG)"

# Play the game (graphical; needs a display). The variable asks SDL to smooth
# pictures it turns or scales; a script cannot ask for that (EigenScript#3230).
run: build
	SDL_RENDER_SCALE_QUALITY=1 "$(EIG)" tidepool.eigs

# Headless screenshot via Xvfb + xwd + PIL. Override HARNESS=… OUT=… .
shot: build
	tools/screenshot.sh "$(EIG)" "$(HARNESS)" "$(OUT)"

# The pictures the game draws are painted by tools/bake_art.eigs. No window.
art: | $(EIG)
	@mkdir -p assets/sprites
	"$(EIG)" tools/bake_art.eigs $(ART)

# The same pictures side by side, each over its name. Needs python3-PIL.
art-sheet:
	python3 tools/art_sheet.py art.png $(ART)

moments: | $(EIG)
	tools/moments.sh "$(EIG)" moments.png $(MOMENTS)

playtest: | $(EIG)
	"$(EIG)" tools/playtest.eigs $(PLAY)

hints: | $(EIG)
	"$(EIG)" tools/hints.eigs $(HINTS)

cost: | $(EIG)
	"$(EIG)" tools/cost.eigs $(COST)

sounds: | $(EIG)
	"$(EIG)" tools/sounds.eigs sounds

# Goes through every list, then fails if one of them did.
faults: | $(EIG)
	@bad=0; for f in $(FAULTS); do \
	    EIGENSCRIPT="$(abspath $(EIG))" python3 tools/plant.py tools/faults/$$f.py || bad=1; done; exit $$bad

# Use the selected runtime for both draw-list checks and the real Xvfb frame.
gfx-oracle: | $(EIG)
	tools/gfx_oracle.sh "$(EIG)"

# Documented consumer/release-wave acceptance command.
acceptance: lint test gfx-oracle

clean:
	rm -f *.log moments.png art.png
	rm -rf saves sounds

help:
	@echo "Tidepool targets (EIGS_DIR=$(EIGS_DIR)):"
	@echo "  make build   build the hosted EigenScript binary"
	@echo "  make test    run the headless test suite"
	@echo "  make lint    parse-check every source"
	@echo "  make run     play the game (needs gfx + a display)"
	@echo "  make shot    headless screenshot (needs xvfb + python3-PIL); HARNESS=, OUT="
	@echo "  make art     repaint the pictures in assets/sprites (ART=\"snap title\" for a few)"
	@echo "  make -f Makefile gfx-oracle  verify renderer structure and a real Xvfb frame"
	@echo "  make acceptance lint + headless tests + gfx oracle (CI contract)"
	@echo "  make moments make art-sheet make playtest make hints make cost make sounds make faults"
	@echo "               to judge a change; see the top of the Makefile"
	@echo "  make clean   remove saves/ and *.log"
