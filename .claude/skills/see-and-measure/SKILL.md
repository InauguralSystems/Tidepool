---
name: see-and-measure
description: See, play and measure Tidepool without a monitor or a player. Use before judging or changing the look, a rule, a number, the hints or the brain, and whenever a claim about how the game plays needs evidence - screenshots of any moment, scripted players, what-if runs, paired comparisons, planted faults.
---

# See it, play it, measure it

Every tool explains its options at the top of its file. `EIG` is the runtime of
the version in `.devcontainer/Dockerfile`; with another one, numbers and even
pictures can differ. All commands run in the root of the repository.

| I want to | Do |
|---|---|
| see any moment | `make moments MOMENTS="ring cards"`: one name gives the whole picture, none gives the sheet of all |
| see the painted pictures | `make art-sheet`; repaint one with `make art ART="lane"` |
| know what a rule would do | `$EIG tools/what_if.eigs "BITE_COST is 34.0" -- tools/playtest.eigs --pilot steady --out $PWD/new.csv` |
| the same for a number inside a table | `$EIG tools/what_if.eigs 's@"tired": 132@"tired": 60' -- tools/dodge_window.eigs --kind eel` |
| know whether that is luck | the same run without the change, then `$EIG tools/compare_runs.eigs old.csv new.csv`: each player has a table of their own |
| know who wins and who dies of what | `make playtest PLAY="--pilot casual,expert --depth 3 --runs 100"`; a pilot can also be a mind, by its file. In the game the leviathan of a deeper pool wears what the last winner wore; here it is bare unless you say so: `--below filter,filter,fins,fins` (a part named twice is double). Give it whenever `--depth` is above 0 |
| know whether a lunge is fair | `$EIG tools/dodge_window.eigs --kind eel --depth 4` |
| know whether the hints can be read | `make hints HINTS="--pilot casual --runs 4"`: for every sentence how often it came and why it went; with `--each 1` also when it came and how long it stood |
| tidy up without changing the game | `$EIG tools/same_runs.eigs` before and after: the same lines |
| know what a frame costs | `make cost COST="--window 1366x768"` with nothing else running |
| hear the sounds | `make sounds` writes them to `sounds/` |
| judge a mind | `$EIG eval_policy.eigs --minds a.txt --first N` on pools nobody has used |
| know how much of its lead is only quick eyes and a steady hand | the same with `--against steady --hands steady`; whole runs: `make playtest PLAY="--pilot mind --hands steady"` |
| know what a line learns | `$EIG tools/lessons.eigs`, and `--beside 1` for daughters in whole runs; after breeding another mind first `--takes 1` |
| know whether the tests would notice | `make faults FAULTS="rules mind"` |
| play the real program from a list of keys and clicks | `tools/drive.sh -b` of [eigs-gfx-testkit](https://github.com/InauguralSystems/eigs-gfx-testkit) |

## Before you believe a number

- **Write down what you expect, how you will measure it and how many runs, then
  measure.** Whole runs vary a lot: with 100 of them a share of wins is only good
  to about ten points. Pairs of runs in the same pools need far fewer.
- **Do not judge on the pools you chose with.** `--first` takes any number.
  `docs/MEASURED.md` lists which pools have been used.
- **A script is not a person.** It ranks skills and finds broken rules. It does
  not say whether something is clear, fair or fun: look at the moments, and play.
- **Suspect the tool first.** An option that is misspelt, a player who presses a
  key twice, a camera that has not arrived yet: most surprises here were that.
- **Whoever counts with a faster copy of the rules lets the real program replay the
  first runs of every row before they read the results.** The first count of the claims
  in `docs/DESIGN.md` had to be thrown away: an option of the copy that only named a file
  had also switched off a habit of the scripted players.

## Before you believe a test

- Break what it checks and see it fail. Faults worth keeping go into
  `tools/faults/*.py`: a name, the file, the old text, the new text, the test.
- Numbers in a test come from the document or from geometry, never from the
  constant they check.
- Stage a moment with `tools/stage.eigs`. Its empty pool has a huge `calm`; a
  hunter that shall hunt has to be told (`start_hunt`), or it is called off.
- Press buttons with `tools/hands.eigs`, which clicks where they were drawn. A key
  that is held repeats, so it has to come up before it goes down again.
- `make test` and a long list of faults do not go together: with eight programs on
  four processors some run into their time limit. One after the other.
