# CLAUDE.md

Guidance for working in this repository.

## What this is

Tidepool is a game in the tradition of Spore's cell stage, written **entirely in
[EigenScript](https://github.com/InauguralSystems/EigenScript)** (`.eigs`
files), a custom interpreted language with a JIT. You swim a single cell: eat
to fill one bar, dodge what hunts you, divide to outgrow it, five waters down,
and finish by eating the leviathan. The repo doubles as a real-world stress
test for EigenScript — see `GAPS.md`.

The game, the renderer, the pictures, the sounds and the trainer are all
EigenScript. Python only appears in tools that look at it from outside: planted
faults and clashing names (`tools/plant.py`, `tools/faults/`,
`tools/shared_names.py`), pictures of the screen and sheets of pictures, and a
training run of the old network on another machine (`tools/hf_lane/`, pinned to
a commit that still has it).

**`docs/DESIGN.md` says what the game is and why.** Read it before changing a
rule. Section 9 is compared with the code by a test, and section 10 lists what
must stay true and the command that checks it.

## Design intent & priorities

The reference is **Spore's cell stage** (Maxis): start as the smallest thing in
the pool, eat, grow past what hunted you, live beneath giants. What was taken
over and what was left out on purpose (the DNA shop, the free-form editor,
calling a mate) is in `docs/DESIGN.md`, section 11, and compared line by line in
`docs/ORACLE.md`.

**The differentiator vs. Spore: the cells actually learn.** Spore's
creatures ran on scripted AI. Tidepool has a learned mind that senses the pool
the way a player sees it, and a line of daughters that picks up habits from
whoever plays. "Spore cell stage where you watch the cells evolve
their brains, written from scratch in a homemade language" is the pitch.

Current priority order (set by the maintainer):

1. **AI** — make the learned policy genuinely good (it's the unique asset).
2. **Physics** — deepen the movement/energy/combat simulation.
3. **Gameplay** — tighten the eat → grow → evolve loop and progression.
4. **Graphics** — the primitive look was the price of bootstrapping the
   language; the language has grown and the look is now a ceiling. The bar
   is a picture: `docs/concept-2026-09-20.png` (see `docs/ORACLE.md` §3).
   Keep the identity (translucent, glowing, dark pool).

When physics/gameplay change, the AI must be judged again and usually retrained
— those edits alter the environment the policy learned in. Sequence work as:
land a physics/gameplay change → evaluate → retrain → evaluate, so each step has
a clean before/after.

## Toolchain

EigenScript is **not** vendored in this repo; it lives in the sibling
`../EigenScript` repo (override with `EIGS_DIR=`). Build the revision in
`.devcontainer/Dockerfile`'s `EIGS_REF` to match CI.

The **Makefile** wraps the toolchain so you don't hand-manage the binary
path. In the root of the repository (from elsewhere `make -C PATH test`):

```bash
make build    # build the hosted EigenScript binary (no SDL2 needed)
make test     # every headless check, side by side
make lint     # parse-check every .eigs source; no name with two meanings; every planted fault still lands
make run      # play the game (needs a display)
make help     # everything else
```

Tools for working on the game, each with its options at the top of its file:

```bash
make moments                          # every kind of moment on one sheet: moments.png
make playtest PLAY="--pilot steady"   # scripted players play whole runs; who wins, who dies of what
make faults FAULTS="rules mind"       # plant faults one by one: do the tests notice?
make hints HINTS="--pilot novice"     # whole runs: could what the game says be read? (--each 1: when it came, how long it stood)
make cost COST="--window 1366x768"    # what a tick and a frame cost on this machine
make sounds                           # every sound as a WAV file in sounds/
make art ART="lane"                   # paint the pictures again, or just some

$EIG tools/what_if.eigs "BITE_COST is 34.0" -- tools/playtest.eigs --pilot steady   # try another rule in a copy
$EIG tools/compare_runs.eigs a.csv b.csv      # two sets of runs, pool by pool, with an interval
$EIG tools/dodge_window.eigs                  # when a dash saves you, lunge by lunge
$EIG tools/same_runs.eigs                     # a fingerprint of whole runs: did a clean-up change the game?
```

Headless is enough for every test, `train.eigs` and `eval_policy.eigs`. SDL2 is
needed for `tidepool.eigs` itself, `make moments`, `make shot`, `make cost` with a
window, and the graphics oracle (`make gfx-oracle`).

**A change of the rules needs a test in `test_rules.eigs` that fails without
it** (for lunges in `test_lunges.eigs`). `make lint` and `make test` before every
commit.

## Layout — the non-obvious parts

(`ls src/` for the rest; the file names say what they hold.)

- `src/all.eigs` loads every module in order; whatever plays the game, a test
  too, starts with it.
- `src/hunters.eigs` is the heart: one table with a row for each kind, one state
  machine for all of them.
- `src/lives.eigs` says what a life is worth, for the trainer and the
  evaluation alike.
- `src/app.eigs` is the program without a window: `app_event` and `app_tick`, with
  `app_draw` in `src/screens.eigs`. A test can play a whole session with it.
- Nothing is painted with `gfx_*` directly; it goes through `src/draw.eigs`
  so frames are headless-inspectable. Details: `.claude/rules/rendering.md`.
  The mind: `.claude/rules/neural-training.md`.

## Architecture notes

- **World is a torus.** All distance/direction math must wrap. Use
  `torus_delta` / `torus_dist` (or the inlined dx/dy wrap pattern you'll
  see in hot loops). Never use raw Euclidean deltas on world coordinates.
- **The `game` dict is the single source of truth.** `new_game of [seed, depth]`
  builds it; `game_tick of game` advances one step. Whoever flies a cell writes
  its wishes into the cell before the tick (`wx`, `wy` and `thr`, which `steer`
  sets, `dash` and `divide`); what happened is in `game.events` after it. Sound,
  particles, hints and the tally read that list and the pool, and change neither.
- **A seed and the same wishes give the same run.** Nothing outside the rules
  may draw from their random numbers: `random_*` belongs to the simulation, and
  the particles and the scripted players have dice of their own.
- **One threat at a time**, and every bite is drawn before it comes: these are
  promises to the player, not tuning. `docs/DESIGN.md`, section 10.
- **Tests enrol themselves** in `make test` with a `# test:` line at their top
  (`tools/test.sh`).

## EigenScript conventions

Writing `.eigs` here? → the **`write-eigenscript`** skill (call syntax, the
single-element-list spread trap, the outward-mutable scope model and when to
use `local`). What has bitten here besides:

- Keep what changes while the game runs in a dictionary. A function that
  assigns to a bare name another file defined writes to nowhere (GAP-013), and a
  function replaces another of the same name in any file, also for code that was
  using it (GAP-018). `make lint` finds both (`tools/shared_names.py`).
- Never call a function `observe`, `classify`, `eval` or `state_at`, and never write
  `x.who is` or `local how is` (nor with `what`, `when`, `where`, `why`) in a file that
  is loaded: the runtime then records every assignment of the whole program, and the
  game takes two to three times as long. It is `x["who"] is`. `make test` fails when it
  happens (GAP-011).

## Performance

This project targets slow hardware; `game_tick`, the minds and the number of
pictures drawn are what a frame costs the processor. How often the window is
painted over is what it costs the graphics chip, or the processor again where
there is none.
- Hoist module globals into function locals in hot loops so the JIT's inline
  caches fire (see `benchmarks/BASELINE.md` "hoist sweep").
- Compare on distance-squared where it is enough, and use `nearest_in_range`
  for searches.
- `unobserved:` around a hot loop saves the walk over every dictionary that is
  assigned to a name.
- Measure with `make cost`; it prints the machine. Only compare runs on the
  same one, with nothing else running.

## Gotchas

- `saves/`, `sounds/`, `moments.png` and `*.log` are generated and ignored by
  git. `assets/minds/` and `assets/sprites/` are generated too, but they ship:
  change them through `train.eigs` and `tools/bake_art.eigs`.
- macOS Intel has the JIT live since EigenScript v0.15.2; Apple Silicon
  (arm64) is interpreter-only until the ARM64 JIT exists — performance work
  won't reproduce on Apple Silicon.

## Versioning & releasing

SemVer; `VERSION` is the single source of truth. Cutting a release → the
**`release`** skill (`.claude/skills/release/`).

## This design is pre-v1 and mostly written by older models — question it

**90% or more of this repo, and of EigenScript and the AOT it runs on, was
designed by Claude sessions running models many generations old.** Newer
models keep arriving that are substantially stronger, the ecosystem is
**pre-v1**, and there are no external consumers to break. A decision you
find in the tree — here or upstream — carries **no authority from
seniority**.

That applies in both directions, and the second one is the point of a
consumer repo. When you hit a rough edge in the runtime, the standing rule
is already to surface it as an upstream issue rather than work around it
silently. Add to that: ask whether the thing you hit is a **law** of the
language or an **earlier decision**. The tell is writing, or thinking,
*"X must be true because the runtime does Y."*

Bought 2026-08-28 (ouroboros#127 / DMG). The AOT then compiled a program's
main file but emitted `load_file` as a runtime call, so loaded modules were
interpreted by the linked VM (since fixed, ouroboros#129 — the reasoning is
the lesson, not the state). A real bug in that seam was found, minimised,
fixed and verified — and reported as "unlocking the AOT multiplier for
DMG". Measured on being challenged: DMG is 3,288 lines, 818 compiled and
2,470 interpreted, including the 128-function opcode dispatch. Every
emulated instruction ran interpreted, so the fix made it *run* and could not
make it *faster*. A whole investigation cycle had treated that design as
terrain, and the capability to do it the other way already existed upstream
for another purpose.
