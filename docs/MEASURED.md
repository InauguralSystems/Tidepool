# What was measured

Every claim in section 10 of [DESIGN.md](DESIGN.md) was written down before it was
counted (commit `dd87396`), and counted on pools that nobody had used to choose a
number. Scripts stand in for players. No person has played it yet, so nothing here says
that it is clear or fun.

Three words. A **run** is one dive through five **waters** with hunters of their own,
and it is won by eating the leviathan in the last. Whoever wins may go on to a deeper
**pool**: the same dive, made harder, so "the seventh pool" is the seventh in that
order. A number like 602001 is a pool's seed. It says where everything lies and who
swims in, so every run here can be played again.

| Claim | Result |
|---|---|
| A. A better player gets further, and every pool is harder | **fails in one of nine parts.** From the tenth pool to the thirteenth an expert loses 3.3 points; at least 5 were claimed |
| B. There is a pool for everybody | holds |
| C. When to divide is a choice | holds |
| D. No card is a trap and none is a must | holds |
| E. Every part is worth having | **fails in one of nine parts.** The fins gain 4.2 times as much as a middling part; at most four times was claimed |
| F. Bad habits do not pay | holds |
| G. The brain plays better than the best script, and with a script's own eyes and hand better than that script | holds |
| H. Your daughters do as you do | holds |
| I. She swims with you and feeds you, and what you teach her counts | holds |
| J. What the game says can be read | holds |

**What a trial changed.** Before the count all ten had been tried on pools that were no
longer new, with 400 runs for a row of A to F (C and E once more with 1,600) and fewer
for the others. (That trial had the first of the faults described below. Only the words
of the claims come from it, no number here does.) C then got 1,600 runs instead of 600,
because with fewer the differences it speaks of are lost in chance. And four claims were
worded anew:

- H had said that daughters take a share of the *tails* within 15 points of yours.
  Beside those who bite most of theirs they do not: in the count they stay 10 to 20
  points behind, and the old words would have failed in 8 of 16 cases. Of the *grazers*
  it now says 10 points instead of 15.
- I had said that no manner is a trap: of those who do more than graze nobody wins more
  than 15 points less often for what they teach. Two do. A gentle player's daughters
  spare the hunters as they do, and a beginner's leave the leviathan to the beginner.
  Now it speaks of the five who bite tired hunters, and of what the gentle player loses.
  What the beginner loses is not claimed any more, but it is told below, because it is a
  lot. The game keeps both: what you teach her has consequences.
- J had said nothing about each player alone. Now none of the three may fall below two
  sentences of three.
- G had only asked how much of the brain's lead is quicker eyes and a steadier hand. Now
  it claims that there is more to it.

## How it was counted

A to G and I need 207,400 whole runs and H another 6,400, and the real program needs
about two and a half seconds of one processor for each. So they were counted with a copy
of the rules in C++ that is not part of this repository, and the real program then
played the first twelve runs of each of the 162 rows. All 1,944 came out the same: the
water reached, who won and in how many seconds, how often they were bitten, what the
daughter did for a script and how many tails a mind bit. (How long the daughter was in
the picture may differ by one tick, because one of the two does not count the last.) So
did 192 runs of H and 300 lives of G. And one row it played whole, the 600 runs of the
steady player in the seventh pool: they are the same ones. J was counted with the real
program itself.

**Two counts were thrown away**, because their rows did not stand that comparison. Not a
word of the claims was changed between them.

- In the first, the option that names the file for the rows had the same name as a
  setting of the scripted players, and so every one of them went for the hunters it had
  outgrown before anything else, however near other food lay. That count had found a
  second miss in A (a casual player from the first pool to the fourth, 4.8 points) and
  none in E (3.4 times). The copy now refuses a setting that is no number, and the
  second count took other pools (602001 to 616000). H and the lives of G come from
  programs without that setting, so their rows were kept.
- In the second, one of 1,068 replayed runs came out otherwise. When you die and go on
  as your daughter, she takes what she was carrying and grows by it, at once; in the
  copy she grew a sixtieth of a second later. So all of it was counted a third time, on
  the same pools. Of its 244,200 rows 40 are not those of the second count, all of them
  flown by a mind; five of these runs end otherwise, and no verdict changed.

The commands below count the same rows with the real program; a row of 600 runs takes
six or seven minutes on four processors. Runs won are in percent, and the times are the
middle ones of the runs that were won. (The table that `tools/playtest.eigs` prints has
the middle of all runs; `--out FILE` writes down each.) An interval is one of 95%, and
differences are taken pool by pool. Where a claim names a number, as in "fewer than 10
in 100", that number alone is judged, and its interval stands beside it where it reaches
across. The pools count from 1: the fourth is `--depth 3`. In a deeper pool the
leviathan wears the parts that most winners have (`--below`), here each of them single:

```bash
$EIG tools/playtest.eigs --pilot casual,steady --runs 600 --first 602001 --split 75 --depth 6 --below filter,fins,poison,hide
```

## A and B: skill

| divides at once | first pool | fourth | seventh | tenth | thirteenth | sixteenth |
|---|---|---|---|---|---|---|
| novice | 17.2 (683 s) | 3.5 (749 s) | 0.3 (707 s) | 0 | 0 | 0 |
| casual | 99.8 (168 s) | 90.5 (180 s) | 63.0 (176 s) | 32.8 (164 s) | 14.0 (154 s) | 5.3 (134 s) |
| steady | 99.8 (148 s) | 98.7 (156 s) | 92.3 (157 s) | 72.2 (154 s) | 44.5 (145 s) | 27.2 (142 s) |
| expert | 100 (137 s) | 100 (136 s) | 99.8 (135 s) | 97.3 (139 s) | 94.0 (143 s) | 82.8 (137 s) |

| a better player, in the tenth pool | points | | three pools deeper | points |
|---|---|---|---|---|
| casual over novice | 32.8 (29.1 to 36.6) | | casual, from the first | 9.3 (7.0 to 11.7) |
| steady over casual | 39.3 (34.1 to 44.5) | | casual, from the fourth | 27.5 (23.1 to 31.9) |
| expert over steady | 25.2 (21.4 to 29.0) | | steady, from the fourth | 6.3 (4.0 to 8.7) |
| | | | steady, from the seventh | 20.2 (16.0 to 24.3) |
| | | | expert, from the tenth | **3.3 (1.0 to 5.7)** |
| | | | expert, from the thirteenth | 11.2 (7.7 to 14.7) |

The one in bold fails. There the pools get harder too, but by less than was claimed: an
expert still wins 94 of 100 in the thirteenth pool.

The novice script never dashes and never goes for a tail; it bites one only when that
comes before its mouth. In the gentle pool it wins 99.8 of 100 runs (in 248 s). In the
first pool, dividing when it likes, it wins 14.2, and there the casual script wins 100.
So that row shows what the game is for somebody who swims and grazes, and not what it is
for every beginner. (Claim B says "never bites", and that is too much: in the first pool
nobody wins without a bite of their own, because the daughter bites the leviathan only
after them.)

```bash
$EIG tools/playtest.eigs --pilot novice --runs 600 --first 602701 --depth -6 --below none
```

## C: when to divide

1,600 runs in each field, from 604001.

| | at once | in the white light | when full |
|---|---|---|---|
| casual, fourth pool | 91.9 (176 s) | 94.4 (203 s) | 96.4 (257 s) |
| casual, seventh | 64.3 (174 s) | 70.1 (211 s) | 72.9 (276 s) |
| casual, tenth | 32.1 (166 s) | 33.4 (206 s) | 28.1 (272 s) |
| steady, fourth pool | 99.0 (154 s) | 99.5 (165 s) | 99.8 (214 s) |
| steady, seventh | 92.8 (155 s) | 95.1 (170 s) | 95.9 (227 s) |
| steady, tenth | 70.8 (157 s) | 76.4 (176 s) | 79.2 (239 s) |

The largest difference for waiting until full is 8.6 (5.5 to 11.7; casual, seventh pool,
against dividing at once), and the largest against it 5.3 (2.2 to 8.4; casual, tenth
pool, against the white light). In the 5,637 pools that were won in all three ways
waiting takes 45.3% more time than dividing at once, and the white light 11.5%.

```bash
$EIG tools/playtest.eigs --pilot casual-daring,daring --runs 1600 --first 604001 --split 75 --depth 6 --below filter,filter,fins,fins,poison,poison,hide,hide
$EIG tools/playtest.eigs --pilot casual,steady --runs 1600 --first 604001 --split 101 --depth 6 --below filter,filter,fins,fins,poison,poison,hide,hide
```

## D and E: the parts

A steady player, 1,600 runs in each field. On the left one who takes this part as soon
as a card offers it and the others in the usual order (from 606001), on the right one
who grows no other (from 608001; without any part 55.2 win). The first card can only
offer the filter, the fins and the part of the one hunter in the first water, a jaw or a
jet. The other four come later, and not in every run. So the last two columns say in how
many of 100 runs the player on the right got the part at all, and how many of just these
runs are won with it and without. (Until the part grows both are the same run.)

| | first, fourth pool (mean 98.2) | first, seventh pool (mean 90.4) | only this one, seventh pool | got it | of those won with it, without |
|---|---|---|---|---|---|
| filter | 97.9: -0.3 (-1.1 to 0.4) | 88.1: -2.4 (-4.0 to -0.7) | 71.9: +16.8 (13.5 to 20.0) | 100 | 72, 55 |
| fins | 98.4: +0.2 (-0.1 to 0.4) | 91.4: +1.0 (0.4 to 1.5) | 81.2: +26.0 (22.9 to 29.1) | 100 | 81, 55 |
| jaw | 97.5: -0.7 (-1.5 to 0.1) | 90.2: -0.2 (-1.7 to 1.3) | 61.6: +6.4 (3.5 to 9.4) | 93 | 62, 55 |
| jet | 98.4: +0.2 (-0.3 to 0.8) | 88.2: -2.2 (-3.5 to -1.0) | 61.2: +6.1 (3.2 to 8.9) | 79 | 68, 60 |
| spikes | 98.5: +0.3 (0.0 to 0.6) | 91.8: +1.3 (0.7 to 2.0) | 57.2: +2.0 (1.3 to 2.7) | 20 | 82, 72 |
| the same, and meets lunges with them | | | 58.9: +3.7 (2.5 to 4.9) | | |
| coil | 98.1: -0.1 (-0.4 to 0.3) | 91.1: +0.6 (0.0 to 1.3) | 59.3: +4.1 (2.2 to 6.0) | 53 | 82, 74 |
| poison | 98.4: +0.2 (-0.1 to 0.4) | 91.2: +0.8 (0.3 to 1.4) | 60.1: +4.9 (3.4 to 6.4) | 30 | 86, 70 |
| hide | 98.4: +0.2 (-0.1 to 0.4) | 91.4: +1.0 (0.5 to 1.6) | 64.9: +9.7 (8.1 to 11.3) | 50 | 96, 77 |

Fins gain the most, 4.2 times the mean of the fourth and the fifth (6.2), with an
interval of 3.2 to 5.5. Four times was the limit, so this part of the claim fails. They
come in the first water and serve to the end, and so does the filter, which is the
second. The late ones look small beside them partly because so many runs never get them;
where the hide and the poison do grow they are worth as much as the filter. And nobody
chooses between fins and nothing: a run grows up to four parts, and whichever of the
eight is taken as soon as it comes, about as many runs are won (D).

```bash
$EIG tools/playtest.eigs --pilot steady --runs 1600 --first 606001 --split 75 --depth 6 --below filter,fins,poison,hide --parts jaw,on
$EIG tools/playtest.eigs --pilot steady --runs 1600 --first 608001 --split 75 --depth 6 --below filter,fins,poison,hide --parts jaw
```

## F: bad habits

600 runs in each field, from 610001, in the seventh pool unless it says otherwise.

| | runs won | against the same hand playing properly |
|---|---|---|
| steady | 90.2 (157 s) | |
| swims away from everything | 76.0 | -14.2 (-18.4 to -9.9) |
| dashes whenever they can | 8.0 | -82.2 (-85.4 to -79.0) |
| leaves the leviathan to the daughter | 8.7 | -81.5 (-84.6 to -78.4) |
| casual | 64.2 (174 s) | |
| swims away from everything | 44.7 | -19.5 (-25.2 to -13.8) |
| grazes, and bites a tail only by chance, first pool and fourth | 13.7 and 6.8 | |

Two of these stay below their limit by the number and not with the whole interval:
whoever leaves the leviathan to the daughter (6.4 to 10.9, fewer than 10 claimed), and
grazing in the first pool (10.9 to 16.4, fewer than 15 claimed).

Whoever takes the spikes as soon as a card offers them (1,600 runs, from 611001) wins
99.1 in the fourth pool by meeting every lunge with them and 98.6 by dodging, and 91.5
and 91.7 in the seventh. In 39 and 45 of 100 of these pools the two runs are the very
same, as a rule because no card had offered any.

```bash
$EIG tools/playtest.eigs --pilot steady,runner,masher,bystander,casual,casual-runner --runs 600 --first 610001 --split 75 --depth 6 --below filter,fins,poison,hide
$EIG tools/playtest.eigs --pilot spiky --runs 1600 --first 611001 --split 75 --depth 6 --below filter,fins,poison,hide --parts spikes,on
```

## G: the brain

What a life is worth is defined in `src/lives.eigs`: mostly time spent alive with a full
bar, and waters risen. 400 lives in each water, from 112001, spread over the first
twenty pools, two minutes at most. ("All" is the mean of the five waters. Here the
scripts divide when they like, in the whole runs below with three quarters, as
everywhere else.)

| against the expert script | water 1 | 2 | 3 | 4 | 5 | all | alive at the end | bitten a minute |
|---|---|---|---|---|---|---|---|---|
| **seed 11, which ships** | +44% | +44% | +28% | +19% | +11% | +29.2% (26.6 to 31.8) | 99% | 0.13 |
| seed 21 | +44% | +40% | +25% | +15% | +11% | +27.1% (24.5 to 29.6) | 97% | 0.14 |
| seed 22 | +33% | +36% | +24% | +15% | +10% | +23.6% (21.1 to 26.1) | 96% | 0.18 |
| seed 23 | +39% | +36% | +25% | +15% | +9% | +24.9% (22.4 to 27.4) | 96% | 0.28 |
| the expert script | | | | | | | 83% | 0.63 |
| the steady one | -38% | -39% | -33% | -22% | -14% | -29.0% (-31.2 to -26.8) | 59% | 1.57 |

Whole runs, 400 in each field, from 613001:

| | tenth pool | thirteenth | sixteenth | all three | against the expert script | a win takes | bites in a run |
|---|---|---|---|---|---|---|---|
| **seed 11, which ships** | 100 | 99.5 | 99.2 | 99.6 | +10.1 (8.3 to 11.8) | 122 s | 0.2 |
| seed 21 | 99.8 | 97.8 | 94.8 | 97.4 | +7.9 (6.0 to 9.8) | 116 s | 0.3 |
| seed 22 | 100 | 97.0 | 91.2 | 96.1 | +6.6 (4.6 to 8.6) | 123 s | 0.5 |
| seed 23 | 99.8 | 97.8 | 94.2 | 97.2 | +7.8 (5.8 to 9.7) | 119 s | 0.6 |
| the expert script | 98.2 | 93.0 | 77.2 | 89.5 | | 140 s | 1.5 |

**With a script's own eyes and hand.** The mind looks ten times a second, overlooks no
mouth and steers exactly; a casual player sees a mouth late or not at all, and steers
past what they aim at. `--hands` gives the shipped mind the eyes and the hand of a
script. What is left of its lead over that same script is judgement:

| eyes and hand of | a life is worth, against that script | runs won in the three pools: the mind | the script | |
|---|---|---|---|---|
| casual | +20.5% (14.6 to 26.3) | 61.5, 35.8, 16.8 | 32.2, 13.2, 5.2 | +21.1 (17.8 to 24.3) |
| steady | +20.2% (15.7 to 24.6) | 88.5, 68.8, 49.0 | 68.0, 45.5, 27.2 | +21.8 (18.2 to 25.5) |
| expert | +22.4% (20.0 to 24.9) | 100, 99.0, 91.5 | 98.2, 93.0, 77.2 | +7.3 (5.4 to 9.3) |

That lead is made in the upper waters. In the last one nothing is left of it with the
hands of the casual script, -3.4% (-10.5 to +3.7), or of the steady one, -3.8% (-9.0 to
+1.4), and with those of the casual one there is none to be seen in the fourth either,
+2.7% (-6.7 to +12.1).

```bash
$EIG eval_policy.eigs --pools 400 --first 112001                   # --minds FILE judges another
$EIG eval_policy.eigs --pools 400 --first 112001 --hands steady --against steady
$EIG tools/playtest.eigs --pilot mind --runs 400 --first 613001 --depth 12 --below filter,fins,poison,hide --hands steady
```

The other three minds are not in the repository; `train.eigs --seed 21` and so on breed
them.

### What it knew at which age

No claims, on pools for looking: 200 lives in each of the five waters, from 1601001, and
200 runs in each field, from 1650201.

| | a life is worth, against the steady script | alive after two minutes | tails bitten a minute | runs won in the first, fourth, seventh and tenth pool |
|---|---|---|---|---|
| before its first life | −91.1% | 2% | 0 | 0, 0, 0, 0 |
| after 144 lives | −65.4% | 27% | 0.05 | 0, 0, 0, 0 |
| after 480 | −8.9% | 81% | 0.19 | 0, 0, 0, 0 |
| **after 9,600, which ships** | +95.9% | 99% | 3.99 | 100, 100, 100, 100 |
| numbers set by hand | +69.9% | 89% | 3.72 | 100, 99.5, 100, 99.5 |
| the expert script | +53.1% | 85% | 4.59 | |
| the steady one | | 56% | 3.92 | |

After 480 lives it has learned to stay out of the way: 198 of its 200 runs in the first
pool last the full fifteen minutes. But it leaves the tails alone, and so it never wins.

**How much of it is only the senses?** A lot. A mind has 34 numbers, and breeding may
change 22 of them. Before the mind that ships was bred, a reviewer had set nine by hand,
in round figures and from what each sense means (a plant 1, prey 6, meat and a soft tail
8, a hunter −2, a lane −10, and so on), and left the rest at nothing. That mind beats
the expert script as well. What the senses say is worked out for it: which way a lane
lies, how far a dash goes. Breeding found better weights for that than the reviewer did,
and it found them alone.

### Where it divides

Six whole runs in each of the first, the fourth, the tenth and the sixteenth pool (from
117019, 117022, 117028 and 117034). In them it divides 96 times, and never while nothing
goes on: 58 times at the very moment when a mouth opened at it, 21 times while one was
open somewhere else, 16 times while the leviathan crossed the fourth water, once during
a lunge. It could have done so 1.7 to 4.5 seconds earlier (the middle one of each pool).
So it keeps the offer as a way out, for in that instant whatever was about to bite
becomes food. Nobody told it that. What it has not found out is what grows a part
double: it divided once in a lane that had turned white, and ten times with a full bar.

## H and I: your daughter

**H.** Eight players, each with a line that has seen one run of theirs, 200 runs in the
first pool and 200 in the fourth, from 564801. What share they took of what was there to
take, in percent, always the player before the comma and the daughters who swam beside
them behind it; before the stroke in the first pool, behind it in the fourth. The tails
of the last fight are among them, so even the gentle player has a third of theirs in the
first pool:

| player, daughters | grazers: first pool / fourth | tails: first pool / fourth | meals dashed for: first pool / fourth |
|---|---|---|---|
| novice | 73, 74 / 71, 70 | 8, 5 / 9, 6 | 0, 0 / 0, 0 |
| casual | 77, 73 / 76, 74 | 78, 62 / 73, 58 | 32, 0 / 34, 1 |
| steady | 81, 77 / 81, 77 | 83, 64 / 78, 63 | 32, 0 / 35, 1 |
| expert | 84, 80 / 85, 79 | 84, 65 / 80, 63 | 32, 0 / 36, 1 |
| grazes-only | 89, 85 / 88, 85 | 8, 4 / 10, 6 | 0, 0 / 0, 0 |
| gentle | 50, 52 / 53, 55 | 33, 23 / 21, 15 | 32, 0 / 21, 0 |
| fierce | 99, 94 / 98, 94 | 83, 68 / 78, 68 | 87, 98 / 89, 98 |
| reckless | 98, 94 / 98, 94 | 81, 63 / 74, 62 | 93, 98 / 92, 98 |

```bash
$EIG tools/lessons.eigs --beside 1 --times 200 --first 564801 --depth 3
```

**I.** 2,000 runs in each field, from 614001. How much of the time she is in the
picture, what whoever goes on as her has in the bar in the mean (in brackets where fewer
than fifty did, which is no part of the claim), and how many runs are won with daughters
who learn from the player as the run goes on, then with daughters who have all that was
bred:

| beside | in the picture | bar of the heir | first pool | fourth | seventh |
|---|---|---|---|---|---|
| novice | 64, 64, 64% | 50, 47, 47 | 17.6, 33.8: -16.1 (-18.7 to -13.5) | 5.0, 11.4: -6.4 (-8.0 to -4.8) | 0.4, 1.1: -0.8 (-1.3 to -0.2) |
| casual | 65, 65, 65% | 50, 48, 48 | 99.7, 99.7: +0.1 (-0.3 to 0.4) | 91.3, 93.1: -1.8 (-3.4 to -0.1) | 66.2, 68.5: -2.4 (-5.2 to 0.4) |
| steady | 65, 65, 65% | (50), 50, 48 | 100, 100: 0.0 (-0.1 to 0.1) | 99.0, 99.3: -0.4 (-0.9 to 0.2) | 91.1, 92.3: -1.2 (-2.9 to 0.5) |
| expert | 65, 65, 64% | (51), (49), 49 | 100, 100: 0.0 | 99.9, 100: -0.1 (-0.2 to 0.0) | 99.8, 99.8: 0.0 (-0.3 to 0.3) |
| grazes-only | 63, 63, 63% | 54, 49, 48 | 12.7, 22.1: -9.4 (-11.8 to -7.0) | 7.6, 13.8: -6.2 (-8.0 to -4.3) | 1.4, 2.0: -0.7 (-1.5 to 0.2) |
| gentle | 60, 60, 61% | 49, 45, 45 | 99.0, 99.8: -0.9 (-1.4 to -0.4) | 59.0, 88.5: **-29.4** (-31.9 to -26.9) | 31.9, 67.5: **-35.5** (-38.3 to -32.8) |
| fierce | 67, 67, 67% | (50), 46, 46 | 100, 100: 0.0 | 99.2, 99.8: -0.6 (-1.0 to -0.2) | 93.5, 95.5: -2.1 (-3.5 to -0.6) |
| reckless | 67, 67, 67% | 49, 46, 46 | 97.9, 98.0: -0.1 (-1.0 to 0.7) | 72.5, 76.8: -4.3 (-6.9 to -1.7) | 37.5, 44.5: -7.1 (-10.0 to -4.2) |

Whoever bites tired hunters loses nothing by teaching or a little, seven points at the
most. A gentle player, who spares them, loses a lot in the deeper pools, as claimed. The
two who never dash and never go for a tail lose most where they win at all, in the first
pool. That is no part of the claim any more, and worth knowing: the novice script wins
18 of 100 first pools with daughters who learned from it, and 34 with those who have all
that was bred. The last fight takes six bites, and a daughter who has hardly ever seen
you bite leaves them to you. (In the gentle pool she does not ask, and there that script
wins nearly always.)

```bash
$EIG tools/playtest.eigs --pilot gentle --runs 2000 --first 614001 --split 75 --depth 3 --below filter,fins,poison,hide --kin taught
$EIG tools/playtest.eigs --pilot gentle --runs 2000 --first 614001 --split 75 --depth 3 --below filter,fins,poison,hide --kin on
```

## J: can it be read?

The first seven minutes of six first runs each, with the real program. (Only the
novice's runs last longer than that, about two of three.) They were counted twice,
because some hints were mended after the first count: that one has the program of commit
`b21c1ca` and the pools from 117001, 117007 and 117013, the second that of `4eb201b` and
the pools from 118701, 118707 and 118713. The claim holds in both.

| | sentences that came up | up long enough to be read, or obeyed before | up long enough |
|---|---|---|---|
| novice | 280 | 232 (83%) | 177 (63%) |
| casual | 160 | 128 (80%) | 98 (61%) |
| steady | 174 | 149 (86%) | 110 (63%) |
| **together** | 614 | 509 (83%) | 385 (63%) |
| in the first count: novice | 226 | 194 (86%) | 165 (73%) |
| casual | 179 | 156 (87%) | 117 (65%) |
| steady | 143 | 119 (83%) | 92 (64%) |
| together | 548 | 469 (86%) | 374 (68%) |

The last column is no claim. It says what to expect for somebody who reads everything
and does nothing by chance: a script swims off before anybody could have read how.

```bash
$EIG tools/hints.eigs --pilot casual --runs 6 --first 118707 --each 1
```

## Breeding a mind

A mind that is bred from nothing (`train.eigs`) can go wrong in two ways, and each has
been measured with a dozen seeds or more. These numbers chose the recipe, so they
flatter it.

**It never finds out that a tired hunter's tail is good to bite.** Then it neither
leaves a water quickly nor beats the leviathan. With the rules up to commit `9d904c1`
about half of the breedings missed it. Three changes were tried alone and together
(twelve seeds each, 120 steps, then 60 whole runs in each of the fourth, seventh and
tenth pools):

| what was changed | runs won, mean of twelve seeds | seeds below 80% | seeds that found the tails |
|---|---|---|---|
| nothing | 66.6% | 5 | 6 |
| two lives of six in the last water | 71.7% | 5 | 7 |
| three times larger steps for the two numbers for tails | 63.6% | 4 | 8 |
| only the order of the gains counts, not their size | 73.2% | 6 | 6 |
| last water and larger steps | 85.9% | 1 | 11 |
| last water and order | 67.5% | 5 | 7 |
| larger steps and order | 82.7% | 1 | 11 |
| **all three, which is what `train.eigs` does** | 90.9% | 0 | 12 |

**Its first school goes wrong.** Even so, 6 of 24 minds came out of the first school
worth at most 9% more than a steady script, and the other 18 worth 27 to 40% more. After
the second school the same six were still the last, three of them below the expert
script. So three litters begin, and only the best goes on. 51 minds have been bred that
way since, and on 500 lives each, from 1601001, every one of them does better than the
expert script: the best by 24.8%, the last by 4.6% (0.6 to 8.5).

**Where it practises** decides how it does in deep pools. Twelve seeds each, three
litters for each seed, and 200 whole runs of each of the twelve minds in every field:

| lives spread over | a life is worth, against the expert | seventh pool | thirteenth | nineteenth |
|---|---|---|---|---|
| the first six pools | +18.9% | 99.6% | 94.0% | 67.5% |
| the first twelve | +19.8% | 100% | 97.3% | 80.2% |
| **the first twenty, as now** | +20.5% | 100% | 98.7% | 86.2% |

A mind could also look at the pool in another way. Three were tried with eight seeds
each: the next bloom counts three times as much while nothing else is near; a lane it
would only leave with a dash counts as one it cannot leave while it has no dash; beside
a lane its own course and the next bloom count for less. The lives were worth 0.1 to 1.4
percent more with an interval of about 4 to each side. More than one, with the whole
interval above nothing, had been the condition, so none was taken.

### Which mind ships

Fifteen seeds were bred with the recipe as it is now (1 to 12 and 21 to 23). On pools
for looking, spread over the first twenty (1,500 lives each, from 1500001), their lives
were worth 18.7 to 26.3% more than those of the expert script. Seed 11 was taken because
it did best in the deepest of them: it won 99 of 100 runs in the twentieth pool, the
others 84 to 96, the expert script 46. It was chosen by that, so that number flatters
it; those under G are from other pools.

They were bred with the copy of the rules in C++, which has the same trainer and draws
the same dice. The real one was then started with `train.eigs --seed 11`, and after 55
minutes on four processors it had bred the very same mind, to the last digit, and the
same two of its younger selves that the title screen shows.

## Questions, and no claims

400 runs in each field, on pools for looking (from 1650201), with daughters who learn.

**Can you get around the game?** Runs won in the first, the fourth, the seventh and the
tenth pool, and in brackets how long a run that is won takes in the first:

| | with the hand of the casual script | of the steady one | of the expert |
|---|---|---|---|
| plays properly | 100, 92, 68, 32 (169 s) | 100, 98, 92, 71 (149 s) | 100, 100, 100, 99 (134 s) |
| looks at no hunter before it is tired; when a lane turns white, SPACE, whichever way they are swimming | 97, 87, 56, 20 | 99, 94, 79, 54 | 100, 98, 89, 78 |
| the same, and with the first coil SPACE without end | 85, 73, 45, 16 | 88, 81, 61, 45 | 90, 85, 74, 58 |
| plays properly until there is a coil, grown first, and then that | 73, 63, 42, 20 | 87, 78, 63, 42 | 93, 90, 87, 72 |
| plays properly, but in the last water never swims for the tail | 96, 86, 59, 22 (461 s) | 99, 97, 90, 64 (364 s) | 99, 100, 99, 98 (351 s) |

Each of them costs runs, the last one mostly time: six bites still come, one by one,
when the tail happens to pass in front of their mouth. Of the others the one button
costs least. It is what the game teaches (wait for white, dash, bite what is tired)
without looking or aiming, and in the first pool that is almost enough. Nothing was done
about it: that pool is where this is learned, and in the seventh it costs a casual hand
one win in six.

**How much happens?** 200 runs in each field. For how much of the time nothing is after
you, in all five waters and (in brackets) in each; how many rests there are in a run,
that is ten seconds or more of this without a break, and how long the longest is in the
mean; and how many lunges a minute go at you.

| | nothing is after you | rests in a run, the longest | lunges a minute |
|---|---|---|---|
| casual, first pool | 53% (72, 70, 65, 41, 41) | 2.3, 19 s | 6.9 (3.2, 5.8, 7.7, 5.4, 8.5) |
| casual, second pool | 51% (76, 68, 52, 38, 41) | 2.1, 18 s | 7.5 (3.8, 6.4, 10.3, 6.6, 8.1) |
| casual, fourth pool | 47% (75, 51, 47, 36, 43) | 1.8, 17 s | 9.0 (4.2, 11.5, 11.6, 7.3, 8.0) |
| casual, seventh pool | 47% (74, 49, 45, 34, 43) | 1.4, 15 s | 9.5 (4.1, 12.4, 12.2, 7.4, 8.2) |
| steady, first pool | 54% (77, 70, 66, 44, 40) | 2.2, 19 s | 6.6 (2.5, 5.5, 7.4, 4.4, 8.3) |
| steady, second pool | 53% (78, 69, 60, 41, 41) | 2.0, 18 s | 6.8 (3.3, 6.0, 8.5, 5.1, 8.1) |
| steady, fourth pool | 49% (78, 53, 55, 40, 43) | 1.9, 16 s | 8.1 (3.2, 10.7, 9.8, 5.9, 7.9) |
| steady, seventh pool | 48% (78, 49, 51, 40, 41) | 1.5, 15 s | 8.9 (3.4, 12.3, 11.0, 5.7, 8.3) |

The first waters are the quiet ones. Whether half of the time is too much of it, only
somebody who plays can tell.

**What does the winner cost whom you meet again?** The leviathan wears the parts of the
cell you last won with and fights with those that were double. 1,600 runs in each field,
from 1650201: below somebody who always divided at once, with the four parts most
winners have, all of them single; and below somebody who always waited, with the same
four double.

| | single | double | difference | a win takes longer by |
|---|---|---|---|---|
| steady, divides at once, seventh pool | 92.1 | 87.9 | -4.2 (-5.3 to -3.1) | 18 s |
| steady, waits until full, seventh pool | 97.0 | 96.8 | -0.2 (-0.5 to 0.0) | 16 s |
| casual, waits until full, seventh pool | 73.7 | 72.0 | -1.7 (-2.5 to -0.9) | 26 s |
| steady, waits until full, tenth pool | 78.0 | 77.1 | -0.9 (-1.6 to -0.1) | 16 s |
| casual, waits until full, tenth pool | 32.2 | 28.9 | -3.2 (-4.4 to -2.1) | 30 s |

One double part alone costs the steady script that divides at once two wins of 100 at
the most: the jaw -1.8 (-2.6 to -1.0), the poison -1.5 (-2.3 to -0.7), the spikes -0.7
(-1.2 to -0.2). Of the coil, the jet, the filter and the hide one sees only that a win
takes about ten seconds longer, and of the fins nothing.

## What a frame costs

On four Xeon processors of 2.1 GHz without a graphics chip, where SDL paints in
software. The laptop this game is meant for (a Celeron N3350 at 1366×768) has a graphics
chip, and **nobody has measured there**. Middle times in milliseconds of a tick with its
picture:

| | 1366×768 | 800×600 |
|---|---|---|
| the game as it was before (`20c3ddd`), three scenes | 13.4 to 18.4 | 8.7 to 13.6 |
| now, with all its light, the five waters | 14.2 to 19.1 | 10.3 to 11.1 |
| now, when it has given up all the light it may | 8.9 to 11.9 | 6.2 to 8.3 |

Each was measured three times, in turns, with nothing else running. At 60 pictures a
second there are 16.7 ms for each. Three to five of them are the program's own, the rest
is painting, which a graphics chip takes over. A machine that is too slow gives up
layers of light by itself, and never anything that has a meaning.

```bash
make cost COST="--window 1366x768"      # and with --less 3
```

## How long it takes to count all this again

With the real program nearly forty hours on four processors, most of it for the 162 rows
of whole runs. The 600 runs of one field in the tables of A and F take six or seven
minutes, the 1,600 of one in C, D or E a good quarter of an hour, and a line in the
table of I more than two hours.

## Pools that have been used

A pool that was used to choose a number, or only looked at, cannot be used to check it.
For the next claim take others: 118801 to 120000, 581201 to 589999 and 616001 to 664800
are new.

- **Claims, with the rules as they are:** 602001 to 602600 (A), 602701 to 603300 (B),
  604001 to 605600 (C), 606001 to 607600 (D), 608001 to 609600 (E), 610001 to 610600 and
  611001 to 612600 (F), 112001 to 114000 and 613001 to 613400 (G), 564801 to 565000 and
  664801 to 665000 (H), 614001 to 616000 (I), 117001 to 117018 and 118701 to 118718 (J).
  The first of the counts that were thrown away had used 103001 to 111600, 114001 to
  117000 and 117101 to 118700.
- **Claims, with earlier rules:** 21001 to 21200, 31001 to 31600, 33001 to 34600, 35001
  to 35200, 36001 to 37600, 63001 to 65600, 66001 to 67600, 68001 to 68200, 121001 to
  121200, 530001 to 532400, 540001 to 549800, 600001 to 602000.
- **Choosing and looking:** everything up to 20300, 22001 to 22300, 24001 to 24700,
  25001 to 25012, 26001 to 28253, 30001 to 30012, 40001 to 62000, 71001 to 102800,
  117019 to 117039, 121201 to 124300, 197901 to 197960, 224001 to 224200, 300001 to
  300150, 324001 to 324200, 400001 to 529000, 549801 to 564800, 575001 to 581200, 590001
  to 596600, 675500 to 675610, 692001 to 692080, 700001 to 850000, 900001 to 900150, and
  everything above 1,000,000, where the training itself takes its own.
- **Seeds of the trainer:** 1 to 12 and 101 to 112 for the recipe, 21 to 23 for claim G.

## What was claimed of earlier rules

Eleven claims had been counted for the rules up to commit `9d904c1`. Four of them failed
in one part: no part gains more than three times what the middle one gains (the fins
gained 4.9 times as much), meeting lunges with spikes wins less often than dodging them
(it won as often), your line learns from you (grazers and dashes were passed on, tails
were not), and your line does as you do (it took the same share of tails, but got to
fewer). What was written in their place held.

Then the rules changed, and so did the claims. **Two limits are wider now than they
were.** "No part gains more than three times" became four times in E, and that was not
enough either. And "your daughter is as good a second life whatever your manners are"
had allowed 5 points and held. Since daughters feed you, bite hunters off you and help
with the leviathan, what they have learned makes more of a difference: the limit in I
became 15 points, and then the beginner and the gentle player had to be taken out of it,
as told at the top.

The tables of that time stay in the history of pull request #109, however it is merged:

```bash
git fetch origin refs/pull/109/head
git show 96417ee:docs/MEASURED.md
```
