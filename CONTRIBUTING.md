# Contributing to Tidepool

Thanks for your interest. Tidepool is a Spore-style cell-stage game written
entirely in [EigenScript](https://github.com/InauguralSystems/EigenScript),
and it doubles as a real-world stress test for that language.

## Good first issues

Looking for a place to start? Issues labelled
[**good first issue**](https://github.com/InauguralSystems/Tidepool/labels/good%20first%20issue)
(also collected on the [contribute page](https://github.com/InauguralSystems/Tidepool/contribute))
are small and self-contained, each with the exact file and line, the change to
make, and acceptance criteria. Comment on one to claim it before opening a PR.

## Setup

EigenScript is not vendored here. Check it out alongside this repo and the
Makefile finds it automatically (override with `EIGS_DIR=`):

```
your-workspace/
├── EigenScript/      # the language toolchain (build with `make install`)
└── Tidepool/         # this repo
```

```bash
make build    # build the hosted EigenScript binary
make test     # run the headless test suite
make lint     # parse-check every source
make run      # play the game (needs SDL2 and a display)
```

Use the EigenScript revision pinned in `.devcontainer/Dockerfile`'s `EIGS_REF`
to match CI.

## Before you open a PR

- `make lint` is clean and `make test` passes (CI enforces both).
- A change of the rules comes with a test in `test_rules.eigs` (for lunges in
  `test_lunges.eigs`) that fails without it. Whole screens can be tested too,
  without a window (`test_screens.eigs`), and so can a whole session with keys
  and mouse (`test_hands.eigs`). A new test file enrols itself with a `# test:`
  line at its top.
- Not sure your test can fail? Add the fault to a list in `tools/faults/` and
  run `make faults`.
- `docs/DESIGN.md` says what the game promises its player. If your change breaks
  one of the promises in section 10, change that file first and say why.
- Keep the prevailing style: `snake_case`, 4-space indent, `UPPER_CASE`
  constants, sectioned files with header comments, plain words.
- Read [CLAUDE.md](CLAUDE.md) — it documents the architecture, the tools for
  judging a change, the design priority order (AI > physics > gameplay >
  graphics), performance rules for the `game_tick` hot path, and known gotchas.

## Is it better?

You can see a change without a monitor (`make moments`) and play it hundreds of
times without hands: `make playtest PLAY="--pilot novice,casual,steady,expert"`
lets scripted players of different skill play whole runs, and
`tools/compare_runs.eigs` says whether two sets of runs really differ. Say what
you expect before you measure it.

## Gameplay vs. the AI

Physics and gameplay changes alter the environment the mind learned in. Sequence
such work as **land the change → evaluate (`eval_policy.eigs`) → retrain if it no
longer passes → evaluate on fresh pools**, so each step has a clean
before/after. Don't bundle an unrelated environment change into an AI PR.

## Found a language limitation?

If something can't be expressed cleanly in EigenScript, that's usually a signal
to improve the language rather than work around it. Record it in
[GAPS.md](GAPS.md); these gaps get driven upstream into EigenScript.

## Reporting bugs

Open an issue with the steps to reproduce and whether it's headless or graphical.
If it has to do with one pool, give both of its numbers: how deep it was (what the
title calls "Pool: 3") and the small `#22` in the lower right corner of the pause and
of the last screen, and best of all your `saves/record.json`. With the same record
`eigenscript tidepool.eigs --seed 22` swims in the same pool again; with another one
the pool is as deep as that one says. For security concerns see
[SECURITY.md](SECURITY.md).
