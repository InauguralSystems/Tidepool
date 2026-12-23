# What was measured

**All of this was counted with the rules before the bar had quarters** (up to commit
`9d904c1`): two parts for whoever divided full, a daughter who kept everything she
ate, and other prices. The claims have been written anew for the rules of today, with
other letters (section 10 of [DESIGN.md](DESIGN.md)), and will be counted on pools that
nobody has used. The letters below are the old ones.

Each claim was written down before it was measured, and measured on pools that nobody
had used to choose a number. Four of them failed in one part, and what replaced them
was written down and measured in the same way.

| Claim | Result |
|---|---|
| A. A better player gets further | holds |
| B. When to divide is a choice | holds |
| C. Every part is worth having, and none gains more than three times the middle one | **fails in its second half**: all eight help, but the fins help 4.9 times as much as the middle one |
| C2. No card is a trap and none is a must | holds |
| D. Bad habits do not pay | **fails in one part**: meeting lunges with spikes wins as often as dodging them |
| D2. Spikes are another way to play, not a better one | holds |
| E. The brain plays better than the scripts, and breeding it is not luck | holds |
| F. Your line learns from you | **fails in one part**: grazers and dashes are passed on, tails are not |
| F2. Your line does as you do | held at first; counted again, it **fails in one part**: a line takes about the share of tails its teacher takes, but it gets to fewer |
| F3. Your daughters do as you do in the run you swim | holds |
| G. Your daughter is as good a second life whatever your manners are | holds, after she was changed |

Everywhere scripts stand in for players. Nobody who had never seen the game has
played it yet, so nothing here says that it is clear or fun.

## How it was counted

The real program needs about two seconds for a run, and the claims needed about
260,000 of them. So the runs were counted with a copy of the rules in C++ that is not
part of this repository, and the real program then played the first 6 or 12 runs of
each of the 176 rows. All 1,500 ended alike: in the same water and the same second,
with the same bites, food, parts and daughters. So did a part of the lessons (264 rows
for F2 and F3). An earlier comparison had found two mistakes, one on each side. The
copy gave you a fresh mind when you became your daughter, and the game's own tally left
out the bite that killed you. Both were corrected and every row was counted again.

The commands below count the same rows with the real program. An interval is one of
95%, and differences are taken pool by pool. Pools are named by number, so every
row can be run again; `--depth 3` is the fourth pool.

## G: which daughters swim along

A to E were first counted with daughters who have all that was bred into the trained
mind. In the game they learn from you, and it turned out that the way they learned
made them a poorer second life. Runs won in percent, 2,000 in each field, from 63001:

| with a daughter who | has all that was bred | learned as she did then | learns as she does now |
|---|---|---|---|
| novice, first pool / fourth / seventh | 5.5 / 0.8 / 0.1 | 1.1 / 0.2 / 0.0 | 4.5 / 0.7 / 0.1 |
| casual | 86.8 / 45.7 / 16.1 | 77.0 / 28.4 / 6.5 | 89.5 / 52.0 / 19.8 |
| steady | 96.3 / 80.3 / 42.2 | 94.5 / 67.9 / 26.2 | 97.5 / 85.3 / 48.4 |
| expert | 99.5 / 98.2 / 82.5 | 99.8 / 97.3 / 77.9 | 100 / 99.2 / 87.6 |
| grazes-only | 6.7 / 1.4 / 0.6 | 5.8 / 1.0 / 0.2 | 7.0 / 2.0 / 0.4 |
| gentle | 81.2 / 45.3 / 13.9 | 61.9 / 15.3 / 1.6 | 81.0 / 43.2 / 13.7 |
| fierce | 99.2 / 83.8 / 43.0 | 98.0 / 72.0 / 27.1 | 99.3 / 86.1 / 48.0 |
| reckless | 69.1 / 24.7 / 7.3 | 55.3 / 13.0 / 3.3 | 71.7 / 25.1 / 7.2 |

She had lost her wish for grazers and tails, and wanted the green no more than a mind
that hunts. So she went hungry, and most of all beside gentle and casual players. Now
she wants plants six times as much as long as she does not hunt, and the next bloom
twice as much. (On pools from 24001 four times was too little and eight more than
needed.)

The claim was written before this count: at most 5 points less often in each case,
and 1 in the mean. It holds: 1.6 points *more* often in the mean, and at worst 2.1 less
(gentle, fourth pool; 5.1 less to 1.0 more). The way she learned before would have
failed it in 12 of the 24 cases, with 8.3 points less in the mean and 29.9 at worst.

After that everything but C was counted again on new pools, with daughters who learn.
The numbers for A, B, C2, D and D2 below are those of the second count. The first, from
31001 and 36001, had come to the same verdicts.

```bash
$EIG tools/playtest.eigs --pilot gentle --runs 2000 --first 63001 --split 68 --depth 3
$EIG tools/playtest.eigs --pilot gentle --runs 2000 --first 63001 --split 68 --depth 3 --kin on
```

## A and B: skill and patience

Runs won in percent, and in brackets the middle time of a win and the bites in a
run. 600 runs in each field, pools from 65001.

| divides as soon as possible | first pool | fourth pool | seventh pool |
|---|---|---|---|
| novice | 4.5 (213 s, 8.0) | 0.8 (171 s, 5.2) | 0.3 (144 s, 4.0) |
| casual | 88.8 (210 s, 4.5) | 53.0 (206 s, 5.3) | 21.2 (191 s, 4.6) |
| steady | 97.3 (194 s, 2.6) | 83.3 (206 s, 3.9) | 47.3 (192 s, 4.1) |
| expert | 100 (174 s, 0.7) | 99.3 (198 s, 1.2) | 87.3 (201 s, 1.9) |

In the fourth pool casual wins 52.2 points more often than novice (48.1 to 56.2),
steady 30.3 more than casual (25.4 to 35.2) and expert 16.0 more than steady (12.9
to 19.1). From the fourth pool to the seventh the share falls by 31.8 points for
casual (26.7 to 36.9), 36.0 for steady (31.0 to 41.0) and 12.0 for expert (9.2 to
14.8). The novice script never dashes and never bites, so its row shows what the
game is for somebody who only swims, and not what it is for every beginner.

| waits until full | fourth pool | seventh pool |
|---|---|---|
| casual | 66.7 (274 s) | 30.8 (258 s) |
| steady | 90.7 (275 s) | 64.2 (264 s) |
| expert | 99.3 (229 s) | 95.8 (247 s) |

Waiting wins 9.3 points more often (7.6 to 11.1). Of the 1,994 pairs in which both
ways win, the one who divides early needs 21.4% less time (20.1 to 22.6).

```bash
$EIG tools/playtest.eigs --pilot novice,casual,steady,expert --runs 600 --first 65001 --split 68 --depth 3
$EIG tools/playtest.eigs --pilot casual,steady,expert --runs 600 --first 65001 --split 101 --depth 3
```

## C and C2: the parts

A steady player, 1,600 runs in each field. On the left somebody who grows only this
part, in the fourth pool (from 33001, with `--kin on`; without any part 43.2% win). On
the right somebody who takes this part first and the others in the usual order (from
66001).

| | only this one | first, fourth pool (usual: 84.7) | first, seventh pool (usual: 49.9) |
|---|---|---|---|
| filter | 62.6: +19.4 (16.1 to 22.7) | +0.2 (-2.2 to 2.6) | +3.9 (0.5 to 7.4) |
| fins | 64.3: +21.1 (17.7 to 24.4) | the usual order | the usual order |
| jaw | 48.9: +5.6 (3.6 to 7.7) | -2.0 (-3.9 to -0.1) | -1.8 (-4.5 to 1.0) |
| jet | 47.9: +4.7 (2.4 to 7.0) | -2.2 (-4.2 to -0.3) | -2.8 (-5.4 to -0.1) |
| spikes | 44.2: +1.0 (0.3 to 1.7) | -1.1 (-2.2 to 0.0) | -1.1 (-2.5 to 0.2) |
| coil | 45.3: +2.1 (0.1 to 4.0) | +0.1 (-0.6 to 0.9) | -0.6 (-1.6 to 0.4) |
| poison | 47.2: +3.9 (2.3 to 5.6) | -0.4 (-1.1 to 0.3) | -0.9 (-1.6 to -0.1) |
| hide | 46.4: +3.1 (1.7 to 4.5) | -0.1 (-0.6 to 0.4) | -0.2 (-0.8 to 0.3) |

Why C failed: a part can only be grown once its kind has been eaten. Filter and
fins come in the first water and serve for the whole run, and a hide comes from a
shark, with one water left. On pools that had been used before (from 24001, 600
runs) the same player with one part from the first tick and nothing else gains 13
to 27 points by it, and the most is 1.25 times the middle. So the parts are of one
size, and what differs is when they come. A player who is offered cards chooses
between them, which is what C2 asks.

```bash
$EIG tools/playtest.eigs --pilot steady --runs 1600 --first 33001 --split 68 --depth 3 --parts jaw --kin on
$EIG tools/playtest.eigs --pilot steady --runs 1600 --first 66001 --split 68 --depth 3 --parts jaw,on
```

## D and D2: bad habits

600 runs each in the fourth pool, from 65001. Dashing whenever you can wins 2.7%
against 83.3% for playing well (80.7 points fewer, 77.4 to 83.9), and only grazing
2.8%. In the first count the script that meets every lunge with its spikes won exactly
the runs that the steady one won. It takes its parts in the usual order and never
owned spikes, so that part of the claim had tested nothing.

D2 gives spikes to both of them first (1,600 runs, from 66001). Meeting lunges wins
0.2 points less often than dodging in the fourth pool (-1.4 to 0.9) and 1.5 more
often in the seventh (0.1 to 2.9).

```bash
$EIG tools/playtest.eigs --pilot spiky --runs 1600 --first 66001 --split 68 --depth 3 --parts spikes,on
```

## E: the brain

What a life is worth is defined in `src/lives.eigs`: mostly time spent alive with a
full bar, and waters risen. 400 pools in each water, from 600001, the first six
depths, two minutes at most; counted with the real program.

| against a steady player | water 1 | 2 | 3 | 4 | 5 | all | alive at the end | tails a minute |
|---|---|---|---|---|---|---|---|---|
| seed 21 | +124% | +126% | +84% | +30% | +7% | +74.3% (68.5 to 80.0) | 98% | 4.0 |
| **seed 22, which ships** | +116% | +123% | +82% | +31% | +7% | +71.8% (66.1 to 77.5) | 97% | 3.4 |
| seed 23 | +106% | +119% | +77% | +29% | +7% | +67.4% (61.8 to 73.0) | 96% | 3.3 |
| before its first life | -77% | -83% | -89% | -90% | -94% | -86.7% (-87.3 to -86.1) | 3% | 0.0 |
| steady itself | 3.93 | 3.72 | 4.15 | 5.20 | 5.51 | 4.50 | 68% | 2.7 |

Whole runs won, in percent, 200 in each field, from 35001:

| | first pool | fourth | seventh | tenth | all | a win takes | bites in a run |
|---|---|---|---|---|---|---|---|
| seed 21 | 100 | 100 | 96.0 | 86.0 | 95.5 | 119 s | 0.8 |
| **seed 22, which ships** | 100 | 99.5 | 93.0 | 83.5 | 94.0 | 133 s | 0.8 |
| seed 23 | 100 | 98.5 | 92.0 | 85.5 | 94.0 | 134 s | 1.2 |
| before its first life | 0 | 0 | 0 | 0 | 0 | none | 0.6 |
| expert, divides as soon as possible | 99.5 | 100 | 85.0 | 64.5 | 87.2 | 194 s | 1.4 |
| expert, waits until full | 100 | 99.5 | 95.0 | 86.0 | 95.1 | 231 s | 1.6 |
| steady, divides as soon as possible | 98.0 | 79.5 | 39.5 | 21.0 | 59.5 | 199 s | 3.7 |

The three win 8.2 (5.8 to 10.7), 6.8 (4.1 to 9.4) and 6.8 points (4.0 to 9.5) more
often than the expert script, which is what the claim said. Against an expert who
waits until full they win no more often (+0.4, -1.1 and -1.1, all within three
points), and need about a hundred seconds less.

In that count the daughters of the scripts had all that was bred. Counted again from
68001, with daughters who learn, the expert script wins 88.0% and the three minds
96.4, 95.5 and 94.0: 8.4 (5.9 to 10.8), 7.5 (5.0 to 10.0) and 6.0 points (3.5 to 8.5)
more often.

```bash
$EIG eval_policy.eigs --minds a.txt,b.txt,c.txt --pools 400 --first 600001
$EIG tools/playtest.eigs --pilot assets/minds/mind.txt --runs 200 --first 68001 --depth 6
```

## F: what a line learned from you, and why tails were missing

Five scripted players taught a line for two minutes each, 24 times over, from pool
530001. The numbers are deeds a minute, of the teacher and of the line, in pools that
neither had seen. Tails include the leviathan's.

| | grazers | tails | dashes | bitten |
|---|---|---|---|---|
| a line that nobody taught | 14.0 | 1.1 | 4.1 | 0.0 |
| gentle, and its line | 1.6, 6.1 | 0.1, 0.4 | 3.9, 4.5 | 0.5, 0.1 |
| grazes-only, and its line | 8.3, 14.3 | 0.3, 0.3 | 0.0, 3.8 | 2.1, 0.1 |
| steady, and its line | 7.0, 13.9 | 1.3, 0.7 | 4.7, 5.2 | 0.5, 0.1 |
| fierce, and its line | 12.2, 15.6 | 1.1, 0.6 | 15.6, 15.1 | 0.3, 0.0 |
| reckless, and its line | 11.9, 15.9 | 1.1, 0.8 | 18.5, 18.6 | 1.3, 0.2 |

| most against least | teachers apart | lines apart | |
|---|---|---|---|
| grazers: fierce, gentle | 10.6 | 9.5 (8.4 to 10.6) | 89%, holds |
| tails: steady, gentle | 1.1 | 0.3 (-0.1 to 0.6) | 22%, **fails**: a third was claimed |
| dashes: reckless, grazes-only | 18.4 | 14.9 (11.7 to 18.2) | 81%, holds |

No line was bitten more than 0.2 times a minute more than the untaught one, which
holds too.

This line watched which way you swam, ten times a second, and moved its weights
towards it. For tails that is hopeless. The trained wish for them is so strong that
one contrary step looks like a slip; the mind smells tails farther off than any
player goes for them; and in the first moments after a lunge a player is still
getting away. So the line now counts what you had a chance to take and what you took,
and a daughter is born without the two wishes and gets back as much as you show.

## F2 and F3: your line does as you do

The same five players teach a line for five minutes each, as long as a run takes,
48 times over, from pool 545001. The last water is left out, because everybody bites
the leviathan. What each took of what was there to take, teacher and line:

| | grazers near by | tails within reach | meals dashed for |
|---|---|---|---|
| gentle, and its line | 35%, 40% | 9%, 13% | 0%, 2% |
| grazes-only, and its line | 71%, 72% | 8%, 17% | 0%, 1% |
| steady, and its line | 67%, 66% | 57%, 44% | 17%, 1% |
| fierce, and its line | 97%, 94% | 56%, 57% | 88%, 99% |
| reckless, and its line | 94%, 91% | 63%, 51% | 93%, 99% |
| a line that saw nobody | 37% | 15% | 2% |
| the trained mind with all its wishes | 86% | 76% | 1% |

No line is more than 13 points away from its teacher in the first two; 25 were
allowed. Dashing at a meal is a switch, which is on for whoever does it for half of
their meals. In deeds a minute one part fails:

| most against least | teachers apart | lines apart | |
|---|---|---|---|
| grazers: reckless, gentle | 10.1 | 10.0 (8.9 to 11.1) | 99%, holds |
| tails: steady, grazes-only | 1.3 | 0.4 (0.2 to 0.5) | 28%, **fails**: half was claimed |
| dashes: reckless, grazes-only | 18.1 | 21.2 (19.9 to 22.5) | 117%, holds |

The first count, from 540001 and with the way a line learned then, had given 58% for
the tails. In the pools of this count it would have given 34%. The steady teacher
had 2.6 tails a minute within reach and its line 1.3, so deeds a minute say more about
who gets a chance than about manners. F3 leaves them out, and asks about the runs you
swim and not about lessons.

**F3.** Eight players, each with a line that has seen one run of theirs, 200 runs in the
first pool and 200 in the fourth, from 21001. Shares of the player and of the
daughters who swam beside them:

| | grazers: first pool, fourth | tails: first pool, fourth | meals dashed for |
|---|---|---|---|
| novice | 50, 49 / 50, 47 | 5, 10 / 4, 11 | 0, 1 / 0, 1 |
| casual | 64, 61 / 61, 58 | 57, 58 / 52, 49 | 22, 1 / 19, 1 |
| steady | 70, 70 / 69, 67 | 60, 63 / 57, 54 | 24, 1 / 24, 1 |
| expert | 77, 75 / 75, 73 | 51, 54 / 57, 59 | 21, 1 / 26, 1 |
| grazes-only | 71, 64 / 72, 63 | 10, 12 / 10, 10 | 0, 1 / 0, 1 |
| gentle | 37, 48 / 36, 47 | 8, 11 / 7, 10 | 0, 2 / 0, 1 |
| fierce | 96, 94 / 96, 94 | 60, 67 / 63, 67 | 85, 98 / 86, 98 |
| reckless | 92, 87 / 93, 88 | 66, 66 / 63, 57 | 90, 97 / 91, 97 |

At most 11.1 points apart where 15 were allowed. In your very first run, when the line
still finds out, a daughter bites fewer tails: about 42 of 100 beside a steady
player who bites 57 (pools that had been used before).

The teachers of F2 were bitten 0.6 to 3.1 times a minute, their lines at most 0.12, as
often as a line that nobody taught. What you teach her is what she eats, and not how
to stay alive.

```bash
$EIG tools/lessons.eigs --times 48 --secs 75 --first 545001
$EIG tools/lessons.eigs --beside 1 --times 200 --first 21001 --depth 3
$EIG tools/lessons.eigs --takes 1 --times 400 --secs 75    # the table in src/habits.eigs, from 510001
```

## Breeding a mind from nothing

Whether a breeding succeeds hangs on one discovery: that the tail of a tired hunter
is worth biting. Without it a mind neither leaves a water quickly nor beats the
leviathan, and at first about half of the breedings missed it. Three changes were
tried alone and together, with twelve seeds each, 120 steps, and then 60 whole runs
in each of the fourth, seventh and tenth pools (from 840001).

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

This table chose the recipe, so it flatters it. Twelve new seeds gave 57.4% for
nothing changed (7 seeds below 80%, 5 found the tails) and 83.0% for all three (2
below 80%, all 12 found them). After the second school, of fewer and longer lives,
these were 65.0% (6 below 80%) and 92.0% (1 below 80%, at 71%).

**Which seed ships.** Seeds 21, 22 and 23 were bred for claim E. A mind that fails a
check of the game is out, and of the others the one that wins most in pools used only
for this choice (from 842001) ships. Seed 23 was hit by 12 of 72 staged lunges where
`test_mind` allows 7. Of the other two seed 22 won 94.5% and seed 21 93.8%.
`train.eigs --seed 22` makes the shipped mind again, in about 25 minutes on four
processors.

What the shipped mind could do at which age, on pools that had been used before:

| lives it had seen | a life is worth, against steady | wins in the first pool | in the fourth |
|---|---|---|---|
| 0 | -86% | 0 | 0 |
| 144 | -68% | 2% | 0 |
| 480 | +12% | 72%, in 516 s | 45% |
| 1,440 | +66% | 100% | 98% |
| 9,600 | +76% | 100% | 100%, in about two minutes |

## Does it pay to read the lane?

A question and not a claim, asked on pools that had been used before (400 runs in
each field, from 24301, so a number is good to about five points). Everybody here
presses E when they are full or when a mouth opens on them. Runs won, in percent, in
the first, fourth, seventh and tenth pool:

| when a mouth opens | casual hand | steady hand | expert hand |
|---|---|---|---|
| leaves the lane to the side, and bites the tail | 87 / 35 / 11 / 6 | 99 / 76 / 42 / 28 | 100 / 99 / 87 / 73 |
| dashes on, wherever they were going, and bites tails | 87 / 38 / 12 / 7 | 94 / 67 / 36 / 24 | 98 / 89 / 72 / 57 |
| dashes on, and leaves tails alone | 80 / 29 / 6 / 5 | 90 / 58 / 29 / 17 | 99 / 84 / 66 / 44 |
| dashes straight away from the mouth | 72 / 19 / 5 / 2 | 81 / 46 / 18 / 11 | 91 / 66 / 41 / 24 |

With a steady or an expert hand reading the lane is worth 2 to 15 points. A casual
hand gets as far by dashing on, as long as it bites the tail afterwards.

## What a frame costs

On four Xeon processors of 2.3 GHz without a graphics chip, where SDL paints in
software. The laptop this game is meant for (a Celeron N3350 at 1366×768) has a
graphics chip, and **nobody has measured there**. Middle times in milliseconds of a
tick with its picture:

| | 1366×768 | 800×600 |
|---|---|---|
| the game as it was | 12.4 to 13.1 | 6.1 to 7.7 |
| the game now, all of its light | 32.4 to 40.4 | 17.6 to 18.7 |
| and after giving up all it may (`src/pacing.eigs`) | about 14 | not measured |

So without a graphics chip it paints about three times as long as before. When
that takes longer than a picture may, it gives up its layers of light one after
the other, and never what bites or feeds you. What the program itself does in a
picture has not grown: about 1.7 ms now and 2.2 ms before.

```bash
make cost COST="--window 1366x768"      # and with --less 3
```

## Pools that have been used

A pool that was used to choose a number, or only looked at, cannot be used to check
it. For the next claim take others.

- **Claims:** 21001 to 21200 (F3, and 121001 to 121200 for the runs before), 31001 to
  31600 (A, B, D, first count), 33001 to 34600 (C), 35001 to 35200 (E, whole runs),
  36001 to 37600 (C2, D2, first count), 63001 to 65000 (G), 65001 to 65600 (A, B, D),
  66001 to 67600 (C2, D2), 68001 to 68200 (E again), 530001 to 532400 (F), 540001 to
  549800 (F2), 600001 to 602000 (E, lives).
- **Choosing and looking:** everything up to 20300, 22001 to 22300, 24001 to 24700,
  25001 to 25012, 26001 to 28253, 30001 to 30012, 40001 to 62000, 71001 to 73300,
  74001 to 102800, 121201 to 124300, 197901 to 197960, 224001 to 224200, 324001 to
  324200, 500001 to 529000, 549801 to 564800, 700001 and up to 850000, 900101 to
  900132, and the training itself above 1,000,000.
- **Seeds of the trainer:** 1 to 12 and 101 to 112 for the recipe, 21 to 23 for
  claim E.
