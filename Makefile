# Tidepool — build / test / run via the EigenScript toolchain.
#
# EigenScript is NOT vendored in this repo. Point EIGS_DIR at its checkout
# (defaults to the sibling repo). Every target builds and runs against the
# right binary regardless of the current directory — no manual EIG=… paths.
#
#   make build   build the hosted EigenScript binary (tests/lint)
#   make test     run the headless test suite (marker-gated, like CI)
#   make lint     parse-check every .eigs source
#   make run      play the game (needs the hosted binary + a display)
#   make shot     capture a screenshot headless (needs xvfb + python3-PIL)
#   make clean    remove generated models/, saves/, *.log

EIGS_DIR ?= ../EigenScript
EIG      := $(EIGS_DIR)/src/eigenscript

# Overridable for `make shot`. Defaults regenerate the README screenshot.
HARNESS ?= tools/gameplay_shot.eigs
OUT     ?= docs/screenshot.png

.PHONY: all build test lint run shot gfx-oracle acceptance clean help
.DEFAULT_GOAL := help

# Always (re)build the hosted EigenScript binary.
build:
	$(MAKE) -C $(EIGS_DIR) build

# All acceptance checks use the same binary. The default EigenScript build
# includes graphics, so a missing binary only needs one bootstrap.
$(EIG):
	$(MAKE) -C $(EIGS_DIR) build

# Headless test suite — exit non-zero if any test misses its success marker.
test: | $(EIG)
	@fail=0; \
	check() { out=$$("$(EIG)" "$$1" </dev/null 2>&1); \
	  if printf '%s' "$$out" | grep -q "$$2"; then echo "  ok: $$1"; \
	  else echo "  FAIL: $$1"; printf '%s\n' "$$out" | tail -3; fail=1; fi; }; \
	check test_regressions.eigs "All regressions passed"; \
	check test_ui_hit.eigs      "All ui hit tests passed"; \
	asave=$$(mktemp -d); cp -r test_atomic_save.eigs src eigs.json "$$asave"/; \
	out=$$(cd "$$asave" && "$(abspath $(EIG))" test_atomic_save.eigs </dev/null 2>&1); rm -rf "$$asave"; \
	if printf '%s' "$$out" | grep -q "All atomic save tests passed"; then echo "  ok: test_atomic_save.eigs"; \
	else echo "  FAIL: test_atomic_save.eigs"; printf '%s\n' "$$out" | tail -3; fail=1; fi; \
	check test_obs_stack.eigs   "All observation stacking tests passed"; \
	check test_game.eigs        "Test complete"; \
	check test_pacing.eigs      "All pacing tests passed"; \
	smoke=$$(mktemp -d); cp -r train.eigs src eigs.json "$$smoke"/ && mkdir -p "$$smoke/models"; \
	out=$$(cd "$$smoke" && "$(abspath $(EIG))" train.eigs --training-check --episodes 1 --seed 80 --ticks 31 --batch 8 --buffer 128 </dev/null 2>&1); \
	rm -rf "$$smoke"; \
	if printf '%s' "$$out" | grep -q "Training smoke passed"; then echo "  ok: training smoke"; \
	else echo "  FAIL: training smoke"; printf '%s\n' "$$out" | tail -8; fail=1; fi; \
	if [ $$fail -eq 0 ]; then echo "all headless tests passed"; else exit 1; fi

# Parse-check every source.
lint: | $(EIG)
	@fail=0; \
	for f in *.eigs src/*.eigs; do \
	  if "$(EIG)" --lint "$$f" 2>&1 | grep -iqE "error"; then \
	    echo "  LINT FAIL: $$f"; "$(EIG)" --lint "$$f" 2>&1 | grep -iE "error"; fail=1; \
	  fi; \
	done; \
	if [ $$fail -eq 0 ]; then echo "lint clean"; else exit 1; fi

# Play the game (graphical; needs a display).
run: build
	"$(EIG)" tidepool.eigs

# Headless screenshot via Xvfb + xwd + PIL. Override HARNESS=… OUT=… .
shot: build
	tools/screenshot.sh "$(EIG)" "$(HARNESS)" "$(OUT)"

# Use the selected runtime for both draw-list checks and the real Xvfb frame.
gfx-oracle: | $(EIG)
	tools/gfx_oracle.sh "$(EIG)"

# Documented consumer/release-wave acceptance command.
acceptance: lint test gfx-oracle

clean:
	rm -f *.log
	rm -rf models saves

help:
	@echo "Tidepool targets (EIGS_DIR=$(EIGS_DIR)):"
	@echo "  make build   build the hosted EigenScript binary"
	@echo "  make test    run the headless test suite"
	@echo "  make lint    parse-check every source"
	@echo "  make run     play the game (needs gfx + a display)"
	@echo "  make shot    headless screenshot (needs xvfb + python3-PIL); HARNESS=, OUT="
	@echo "  make -f Makefile gfx-oracle  verify renderer structure and a real Xvfb frame"
	@echo "  make acceptance lint + headless tests + gfx oracle (CI contract)"
	@echo "  make clean   remove generated models/, saves/, *.log"
