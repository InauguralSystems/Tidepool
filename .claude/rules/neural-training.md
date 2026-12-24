---
paths:
  - "src/mind.eigs"
  - "src/habits.eigs"
  - "src/lives.eigs"
  - "train.eigs"
  - "eval_policy.eigs"
  - "test_mind.eigs"
  - "test_habits.eigs"
  - "tools/lessons.eigs"
  - "assets/minds/**"
---

# The mind: senses, breeding it, judging it

- **What it is** (`src/mind.eigs`): ten times a second a cell looks in sixteen
  directions, senses the same few things in each (`S_*`, `SENSE_NAMES`), and
  gives every direction one score for swimming there and one for dashing there.
  It goes to the best. One layer, the same weights for all directions: a table
  of `SENSES` rows and two columns. Turning the pool turns its wishes with it
  (`test_mind.eigs`).
- **What it feels is given, what that is worth is bred.** In every direction it
  feels what lies there, and whether a stroke or a dash that way gets it out of an
  open mouth's lane in time. The lane comes from the same `lane_of` the picture is
  drawn from. A new danger needs a sense here and a picture in `src/view.eigs`, or
  one of them is blind to it.
- **How it is bred** (`train.eigs`): evolution strategies, from `blank_mind`,
  which knows nothing. Change all free numbers (`mind_free`) at random, let the
  change and its mirror image live in the same pool, move towards what lived
  better. No replay buffer, no gradient through the game, and no reward on the way: a
  life is paid once, when it is over, by a sum that was made by hand (below). Two
  schools: many short lives with large changes, then fewer long ones with small
  changes. Three litters go to the first, and the one whose last lives were worth
  most goes to the second. Workers are programs of their own; the numbers of a pool
  are above 1,000,000. The arithmetic is in `tools/evolve.eigs`, and `test_evolve`
  lets it climb a hill whose top is known.
- **What decides whether a breeding succeeds is one number**: whether the mind
  finds out that a tired hunter's tail is worth biting. Without it, it neither
  gets out of a water quickly nor beats the leviathan. Half of the breedings
  missed it until three things came together: the two numbers for tails change by
  larger steps (`TAIL_STRIDE`, which is missed most when it is left out, but does nothing
  alone), only the order of the gains counts (`ranked`), and the last water gets two lives
  of six (`water_of`). One litter in four still leaves the first school far behind the
  others and has not caught up after the second: that is what the other litters are for.
  Change one of these things and breed at least a dozen seeds before you believe the
  result; `docs/MEASURED.md` has the tables.
- **What a life is worth** (`src/lives.eigs`) is one definition for the trainer
  and the evaluation. The dead hold nothing, so it never pays to die rich
  (#88). Change it and every earlier number is void: say so where you publish
  one.
- **How it is judged** (`eval_policy.eigs`): one cell alone, in all five waters
  and the first `DEPTHS_LIVED` pools, against a script from `SKILLS` in the
  same pools; the gain in percent with a 95% interval. The program exits 1 if a
  mind does not pass. Judge on pools below 1,000,000 that nobody chose a number
  on, and give more than one training seed.
- **Its lead is partly quicker eyes and a steadier hand**: it looks ten times a
  second, overlooks no mouth and steers exactly, and no script does. With `--hands
  steady --against steady` both have the same (`tools/clumsy.eigs`), and what is left
  is judgement. Publish both numbers.
- **What a line learns from you** (`src/habits.eigs`): skill is bred, manners are
  learned. A daughter has the weights of the trained mind without two of them, the
  wish for grazers and the wish for tails. The line counts how many of the grazers
  near you and of the tails in your reach you took, and gives her as much of the
  wish back as she needs to take the same share. How much that is was measured
  (`TAKES`), on daughters who swim beside a player and leave them what is near them:
  **after breeding another mind, measure it again** with `tools/lessons.eigs --takes 1`,
  in the first pool and in the fourth; `test_habits.eigs` fails when the two do not
  belong together. It also learns whether to dash at a meal, how full to be when
  dividing, and what to grow. When a run of yours begins, all it saw of the first three
  (grazers, tails, dashes) counts for no more than `BEFORE` chances (`line_begins`), so
  she follows whoever plays now. The other two fade with every division instead.
- **She feeds you whatever your manners are**: what she does not hunt she wants more
  green for (`GREEN_MORE`, `BLOOM_MORE`), so the bar you go on with after a death is as
  full. Her other manners are worth something: a daughter who bites tails keeps the
  hunters off you. Changed one of them, the table or the mind? Then compare
  `tools/playtest.eigs --kin taught` with `--kin on` for the gentle and the casual
  script in the fourth pool (the columns `heirs`, `gifts` and `kin_bites` say what she
  brings), and measure the table again: she eats differently now. `--beside 1` shows
  what she does in whole runs.
- **What nobody can teach her**: in the lane of an open mouth nothing is counted and
  the habits are silent. In the gentle pool she bites the leviathan's tail even if you
  never showed her how. "As you do" is only said when the
  same mind without them would have done something else (`_note_yours`,
  `deeds_of_yours`).
- **Which daughters a script plays with** matters for a number. They learn from it,
  as in the game, unless you ask for daughters with all that was bred (`--kin on`).
- **What ships** is `assets/minds/`: `mind.txt` and three younger ones that the
  "Watch" screen swaps in. They are text: how many lives it took, then a line
  for each sense. Results are in `docs/MEASURED.md`, never in a comment.

## Commands

```bash
EIG=../EigenScript/src/eigenscript

$EIG train.eigs --seed 1 --out mind.txt --log curve.csv --keep DIR
$EIG train.eigs --from mind.txt --steps 0 --later 40 --out more.txt   # go on from a mind
$EIG eval_policy.eigs --minds a.txt,b.txt,c.txt     # judge several at once
$EIG eval_policy.eigs --minds a.txt --against steady --pools 100   # another yardstick
$EIG eval_policy.eigs --against steady --hands steady --pools 100  # with the eyes and the hand of that script
$EIG tools/lessons.eigs                             # does a line learn from its player?
$EIG tools/lessons.eigs --beside 1 --depth 3        # what do daughters do beside you, in whole runs?
$EIG tools/lessons.eigs --takes 1 --times 96        # what daughters take at each strength of a wish
make faults FAULTS=mind                             # can the tests of the mind fail?
```

## When you change something

- **A rule changed**: the mind lives in another world now. Land the rule, run
  `eval_policy.eigs`, breed again if it no longer passes, evaluate on fresh
  pools, and only then publish a number.
- **A sense was added or removed**: old minds do not load (the reader compares
  the names), so breed all of them again.
- Looking for why it plays badly, count first what it was offered and what it
  took (`tools/what_if.eigs`, `tools/playtest.eigs`): a life too short to
  contain a win cannot teach winning, whatever the learning does.
- The deep Q-network that was here before is in the history at `53410e7`. The
  baseline of #79 is pinned to that commit and does not use this trainer.
