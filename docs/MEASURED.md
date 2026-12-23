# What was measured

The claims are in section 10 of [DESIGN.md](DESIGN.md). Each was written down
before it was measured, and measured on pools that nobody had used to choose a
number. Three of them failed in one part. They stand there as they were, and what
replaced them was written down and measured in the same way.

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
| F2. Your line does as you do | holds, after the way it learns was rebuilt |

Everywhere scripts stand in for players. Nobody who had never seen the game has
played it yet, so nothing here says that it is clear or fun.

## How it was counted

The real program needs about two seconds for a run, and the claims need 64,600 of
them. So the runs were counted with a copy of the rules in C++ that is not part
of this repository, and the real program then played the first 12 runs of each of
the 74 rows. All 888 ended alike: in the same water and the same second, with the
same bites, food, parts and daughters. An earlier comparison had found two
mistakes, one on each side. The copy gave you a fresh mind when you became your
daughter, and the game's own tally left out the bite that killed you. Both were
corrected and every row was counted again.

The commands below count the same rows with the real program. An interval is one of
95%, and differences are taken pool by pool. Pools are named by number, so every
row can be run again; `--depth 3` is the fourth pool.

## A and B: skill and patience

Runs won in percent, and in brackets the middle time of a win and the bites in a
run. 600 runs in each field, pools from 31001.

| divides as soon as possible | first pool | fourth pool | seventh pool |
|---|---|---|---|
| novice | 5.7 (209 s, 7.9) | 1.0 (182 s, 5.3) | 0.0 (none, 3.9) |
| casual | 87.3 (216 s, 4.5) | 49.3 (208 s, 5.3) | 17.7 (195 s, 4.5) |
| steady | 96.8 (200 s, 2.8) | 76.2 (210 s, 3.9) | 39.5 (201 s, 4.0) |
| expert | 99.8 (167 s, 0.6) | 97.7 (195 s, 1.2) | 81.7 (206 s, 1.9) |

In the fourth pool casual wins 48.3 points more often than novice (44.2 to 52.4),
steady 26.8 more than casual (21.7 to 32.0) and expert 21.5 more than steady (17.9
to 25.1). From the fourth pool to the seventh the share falls by 31.7 points for
casual (26.6 to 36.7), 36.7 for steady (31.5 to 41.8) and 16.0 for expert (12.7 to
19.3). The novice script never dashes and never bites, so its row shows what the
game is for somebody who only swims, and not what it is for every beginner.

| waits until full | fourth pool | seventh pool |
|---|---|---|
| casual | 60.2 (295 s) | 28.2 (264 s) |
| steady | 90.3 (262 s) | 55.8 (261 s) |
| expert | 99.0 (221 s) | 96.3 (252 s) |

Waiting wins 11.3 points more often (9.5 to 13.1). Of the 1,814 pairs in which both
ways win, the one who divides early needs 19.2% less time (17.8 to 20.5).

```bash
$EIG tools/playtest.eigs --pilot novice,casual,steady,expert --runs 600 --first 31001 --split 68 --depth 3
$EIG tools/playtest.eigs --pilot casual,steady,expert --runs 600 --first 31001 --split 101 --depth 3
```

## C and C2: the parts

A steady player, 1,600 runs in each field. On the left somebody who grows only this
part, in the fourth pool (from 33001; without any part 43.2% win). On the right
somebody who takes this part first and the others in the usual order (from 36001).

| | only this one | first, fourth pool (usual: 79.7) | first, seventh pool (usual: 42.2) |
|---|---|---|---|
| filter | 62.6: +19.4 (16.1 to 22.7) | -0.5 (-3.2 to 2.2) | -2.2 (-5.6 to 1.1) |
| fins | 64.3: +21.1 (17.7 to 24.4) | the usual order | the usual order |
| jaw | 48.9: +5.6 (3.6 to 7.7) | -1.0 (-3.1 to 1.1) | +0.2 (-2.4 to 2.8) |
| jet | 47.9: +4.7 (2.4 to 7.0) | -2.0 (-4.2 to 0.2) | -3.3 (-5.8 to -0.8) |
| spikes | 44.2: +1.0 (0.3 to 1.7) | -1.9 (-3.2 to -0.6) | -0.4 (-1.9 to 1.1) |
| coil | 45.3: +2.1 (0.1 to 4.0) | -0.4 (-1.3 to 0.4) | -0.7 (-1.7 to 0.3) |
| poison | 47.2: +3.9 (2.3 to 5.6) | +0.1 (-0.5 to 0.7) | +0.4 (-0.3 to 1.1) |
| hide | 46.4: +3.1 (1.7 to 4.5) | +0.1 (-0.2 to 0.5) | 0.0 (-0.5 to 0.5) |

Why C failed: a part can only be grown once its kind has been eaten. Filter and
fins come in the first water and serve for the whole run, and a hide comes from a
shark, with one water left. On pools that had been used before (from 24001, 600
runs) the same player with one part from the first tick and nothing else gains 13
to 27 points by it, and the most is 1.25 times the middle. So the parts are of one
size, and what differs is when they come. A player who is offered cards chooses
between them, which is what C2 asks.

```bash
$EIG tools/playtest.eigs --pilot steady --runs 1600 --first 33001 --split 68 --depth 3 --parts jaw
$EIG tools/playtest.eigs --pilot steady --runs 1600 --first 36001 --split 68 --depth 3 --parts jaw,on
```

## D and D2: bad habits

600 runs each in the fourth pool, from 31001. Dashing whenever you can wins 1.7%
against 76.2% for playing well (74.5 points fewer, 70.9 to 78.1), and only grazing
2.2%. The script that meets every lunge with its spikes won exactly the runs that
the steady one won. It takes its parts in the usual order and never owned spikes, so
that part of the claim had tested nothing.

D2 gives spikes to both of them first (1,600 runs, from 36001). Meeting lunges wins
0.9 points more often than dodging in the fourth pool (-0.5 to 2.4) and 0.4 less
often in the seventh (-1.9 to 1.1).

```bash
$EIG tools/playtest.eigs --pilot spiky --runs 1600 --first 36001 --split 68 --depth 3 --parts spikes,on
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

```bash
$EIG eval_policy.eigs --minds a.txt,b.txt,c.txt --pools 400 --first 600001
$EIG tools/playtest.eigs --pilot assets/minds/mind.txt --runs 200 --first 35001 --depth 6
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

## F2: your line does as you do

The same five players teach a line for five minutes each, as long as a run takes,
48 times over, from pool 540001. The last water is left out, because everybody bites
the leviathan. What each took of what was there to take, teacher and line:

| | grazers near by | tails within reach | meals dashed for |
|---|---|---|---|
| gentle, and its line | 34%, 40% | 7%, 8% | 0%, 1% |
| grazes-only, and its line | 71%, 72% | 11%, 14% | 0%, 1% |
| steady, and its line | 69%, 67% | 53%, 46% | 17%, 1% |
| fierce, and its line | 97%, 94% | 56%, 45% | 88%, 99% |
| reckless, and its line | 93%, 92% | 55%, 49% | 92%, 99% |
| a line that saw nobody | 40% | 7% | 1% |
| the trained mind with all its wishes | 84% | 71% | 1% |

No line is more than 11 points away from its teacher in the first two; 25 were
allowed. Dashing at a meal is a switch, which is on for whoever does it for half of
their meals. And in deeds a minute:

| most against least | teachers apart | lines apart | |
|---|---|---|---|
| grazers: reckless, gentle | 9.8 | 9.0 (8.2 to 9.8) | 92%, holds |
| tails: steady, gentle | 1.2 | 0.7 (0.5 to 0.9) | 58%, holds |
| dashes: reckless, grazes-only | 17.8 | 18.9 (17.9 to 19.8) | 106%, holds |

The teachers are bitten 0.6 to 2.9 times a minute, their lines at most 0.1 times, as
often as a line that nobody taught: what you teach her is what she eats, and not how
to stay alive.

There are only one or two tails a minute to be had. After two minutes of lessons, as
in F, a line knows its teacher's way with grazers and hardly anything about tails.

```bash
$EIG tools/lessons.eigs --times 48 --secs 75 --first 540001
$EIG tools/lessons.eigs --takes 1 --times 96          # the table in src/habits.eigs, from 510001
```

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
