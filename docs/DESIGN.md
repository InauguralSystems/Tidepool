# Tidepool: the design

**Eat to fill your bar, divide to outgrow what hunts you, and finish by eating
the leviathan that has been swimming beneath you from the start. The daughter
you leave behind has learned by watching you.**

This file says what the game is and why. The numbers live in
`src/constants.eigs` and in the table of hunters in `src/hunters.eigs`; the ones
repeated in section 9 are compared with the code by `test_design.eigs`. Section
10 lists what must be true and the command that checks it.

Units: a world unit (u) is about the length of a small cell; a tick is 1/60 s;
the bar runs from 0 to 100. The view is 30 u wide.

## 1. Three promises

1. **Nothing hurts you without showing you first.** Only an open mouth bites. It
   opens, draws the lane (or the ring) it will bite in, holds its aim, and only
   then goes. One habit beats every one of them: leave the lane by the nearer
   side, and dash about when the aim stops.
2. **One bar.** It is your body, your health, your fuel and the price of
   growing. Nothing else is counted: no score, no shop, no second currency.
3. **You become what you eat.** Every kind in the pool carries one part. What
   you ate since you last divided is what you may grow.

## 2. Playing it

Swim with WASD, the arrow keys or the mouse; the cell turns by itself. You bite
by swimming into things mouth first. SPACE (or the right button) dashes, E
divides, ESC pauses. Keys and buttons do the same on every screen.

A run is five waters. A water lasts from a quarter of a minute for the first to
about a minute and a half for the last, a run four to six minutes.

## 3. The bar

It starts at 50. At 0 you die. Your body is as big as your bar is full. It has
**three thirds**, marked on the screen:

- a bite costs one third;
- from two thirds on you may divide;
- whoever waits until all three are full may grow two parts instead of one.

Living costs half a point a second in the first water and nearly a whole one in
the last, a dash costs two (but never the last one). Green feeds 1, a grazer or anything small 6, a piece of meat 8.

A bite also buys a second in which nothing can bite you, and leaves scraps of
you in the water that you can win back.

**Dividing is the decision of the game.** You split into two equal halves: one
is you, the other is your daughter. In that instant the world shrinks to half
its size around you, and whatever was chasing you becomes food, even with its
mouth already open. So dividing early is the fast way down and a way out of
trouble, but it leaves you a third of a bar in a harsher water, one bite from
death. Dividing full is slower, and leaves you half a bar and two new parts.
Staying is no way out either: the longer you stay in a water, the shorter the
calm between hunts, down to two fifths.

**What you grow** is chosen right after, while the pool stands still: one card
for each of the last three kinds you ate yourself in that water whose part you
do not have yet. Three small marks beside the bar show them as you eat. A part is
grown once, and your daughter grows it with you.

## 4. The ladder

Dividing halves the world, so **what hunts you in one water is food in the next,
and gone in the one after.**

| Water | What hunts you | What is new about it | Its part |
|---|---|---|---|
| 1 | Snapper | chases, opens its mouth along a lane, lunges | Jaw: bite twice as hard |
| 2 | Lancer | charges down a long lane from far away | Jet: dash half again as far |
| | Angler | lies still, and lunges at what comes close | Spikes: face a lunge; it costs you half and wounds the hunter |
| 3 | Eel | lunges, turns, and lunges again | Coil: dash again twice as soon |
| | Jelly | drifts from bloom to bloom, stings everything inside a ring | Poison: your dash leaves a cloud that tires a hunter at once |
| 4 | Sharks, two at a time | the next hunt begins while the last one still goes on | Hide: a bite costs you a third less |
| | the leviathan crosses | a wide lane you must leave | |
| 5 | the leviathan | your last meal | |

Green gives **Filter** (green feeds you double and drifts to your mouth), and a
grazer gives **Fins** (swim a tenth faster), in every water.

**The leviathan is the one exception to the ladder.** It is one creature, in
the pool from the start, and it is half as big each time you meet it. In waters
1 to 3 it is a shadow far below you. In water 4 it crosses the pool every half
minute or so, with two and a half seconds of warning: the first time it passes beside
you, after that through where you are. In water 5 it is three and a half times
your size and hunts you like the others, in turn like a snapper, a lancer and an
eel, for it has eaten them all. It has eight lives and is smaller after each
bite. Then it flees, slower than you swim, and you swallow it. Only you can take
that last bite; and it carries no part, for there is nothing left to grow into.

Amber hunts you. Green is food. Teal is you, blue is your daughter. The shape
says the same as the colour: food is small and round, hunters are long and show
teeth, and every kind has its own outline. A row of silhouettes beside the bar
shows the whole ladder: what is food now, what hunts you now, what is to come.

## 5. What a hunter does

`rove -> notice -> chase -> open -> lock -> lunge -> tired -> chase or give up`

- **Notice** (0.4 s): it has seen you, and begins to glow amber.
- **Open** (0.5 to 1.0 s in all): the lane is drawn in the water, as long and as
  wide as the bite will be. It still turns, to where you are or to where you are
  going.
- **Lock** (the last quarter to half second of it): the lane turns pale and does not move
  any more.
- **Lunge**: straight down the lane. Whatever is in front of the mouth is
  bitten, grazers too.
- **Tired** (1.6 to 2.1 s): the mouth is shut and the tail glows. There is time
  to get there after a dash. Bite the tail: the hunter loses a life and drops
  meat, bolts for half a second, and then comes for you again. It has two lives,
  eels and sharks three. The last one leaves three pieces of meat.

The jelly does the same with a ring in place of a lane. The ring does not move
from the moment it is drawn: swim straight out of it.

**One threat at a time.** Only one mouth is open in the whole pool, whoever owns
it, and no mouth opens whose aim would stop before a dash that met the last one
is back. Nobody opens a mouth while the leviathan crosses. After a hunt there is
a calm in which nobody starts another on you: graze, be hunted, breathe.

**In the calm hunters go for grazers**, so you see how each of them lunges before
one lunges at you, and a tired hunter is there for whoever is brave. Bite one,
and it comes for you.

Nothing that can hurt you ever appears on the screen: it swims in from outside.

## 6. Your daughter

One daughter swims with you, flown by the brain. She eats, hunts, is hunted and
can die. **When you die you go on as her**, with what she has in her bar, and
two seconds in which nothing can bite you. The run is over when neither of you
is left. When you divide again she goes her own way and the new one takes her
place, so there is never more than one life in reserve.

She begins with the trained mind (section 8) and with what your line has learned
from you. Ten times a second, while you swim, the line looks at what you see and
where you go, and moves five habits: how much it cares for grazers, for small
hunters and for soft tails, how near it dares to swim to danger, and how readily
it dashes. A player who hunts grazers has daughters who hunt grazers. No player
can breed daughters who cannot live: in the lane of an open mouth the habits are
silent and only the trained mind speaks, and daring can at most halve her fear of
a hunter whose mouth is still shut. What the line has learned is kept between
runs, and the game says it in words. The words come from asking the finished mind
test questions, not from the numbers.

She has a name, and the game tells you what she does: "Mira bit a lancer." "You
are Mira now."

## 7. After a win, and before one

Win, and a deeper pool is open to you. There your last cell is the leviathan,
under her own name. With each pool every aim is held a little shorter, a bite
and living cost more, and the calm is shorter; with every fourth, one more
hunter may be after you. So the game finds the place where it is hard for you.
An aim is never so short that a dash as it stops is too late, and one bite never
kills the cell you begin with.

**The gentle pool** is open from the first run on: longer aims, cheaper bites, a
long calm. It is there for the first tries and for whoever wants a quiet swim.

Nothing you keep between runs makes you stronger: only where you may dive, what
your line has learned, and your record.

## 8. The brain

A mind looks in sixteen directions, senses the same few things in each (green,
prey, meat, soft tails, hunters, a lane there, a lane there after a dash ...),
and gives each direction a score for swimming and one for dashing. It goes to
the best. The weights are the same for every direction, so whatever it learns on
one side it knows on all of them. It is small enough to print as a table and
read.

It is bred, not taught: `train.eigs` changes the numbers at random, lets both
versions live in the same pools, and moves towards the better one. What a life
is worth is mostly time spent alive with a full bar, plus every water risen. The
dead hold nothing, so it never pays to die rich.

"Watch the brain swim" puts the trained mind in your place. The petals round it
are what it feels in each of the sixteen directions: green pulls it, red scares
it, the white point is where it goes. The buttons above swap in younger minds,
from the first guess on, in the same pool, so what training did can be seen.

Hunters stay scripted, on purpose. A warning is a promise, and a promise needs a
rule, not a habit. So the cells are the only thing in the water that surprises.

## 9. The numbers

| Name | Value | What it is |
|---|---|---|
| `BAR_START` | 50.0 | the bar at the start |
| `BITE_COST` | 34.0 | a bite: a third of the bar |
| `DIVIDE_FROM` | 68.0 | two thirds: from here on you may divide |
| `BAR_DRAIN` | [0.5, 0.6, 0.7, 0.8, 0.9] | what living costs a second, in each water |
| `DASH_COST` | 2.0 | a dash |
| `DASH_WAIT` | 48 | ticks until you can dash again |
| `PLANT_WORTH` | 1.0 | green |
| `GRAZER_WORTH` | 6.0 | a grazer |
| `SMALL_WORTH` | 6.0 | a small hunter, or one you have just outgrown |
| `MEAT_WORTH` | 8.0 | a piece of meat |
| `OWN_WORTH` | 2.0 | each of the three scraps a bite tears out of you |
| `SAFE_AFTER_BITE` | 60 | ticks in which nothing can bite you again |
| `LOCK_TICKS` | 22 | how long most aims stand still before the lunge |
| `SECOND_LOCK` | 14 | the same for an eel's second lunge |
| `RING_SEEN` | 20 | whoever starts this late still gets out of a ring |
| `CALM_TICKS` | [240, 180, 120, 90, 60] | the calm after a hunt, in each water |
| `CALM_LEAST` | 0.4 | what is left of it when you stay for long |
| `CALM_SHRINKS` | 7200 | how long it takes to shrink to that, in ticks |
| `HUNTING_AT_ONCE` | [1, 1, 1, 2, 1] | how many may be after you at once |
| `LEVI_COST` | 45.0 | the leviathan's bite, or being in its way |
| `SWEEP_WARNING` | 150 | ticks of warning before it crosses |
| `BOSS_HP` | 8 | its lives |
| `FAMILY_MOST` | 1 | daughters with you at a time |
| `DEEP_QUICKER` | 2 | ticks less for every aim, for each pool deeper |
| `DEEP_QUICKEST` | 8 | and at most |
| `DEEP_BITE` | 2.0 | what a bite costs more, for each pool deeper |
| `DEEP_BITE_MOST` | 10.0 | and at most |
| `GENTLE_DEPTH` | -4 | how deep the gentle pool lies |

## 10. The checks

**Promises.** Each is a test that runs on every change, and each was seen to
fail when the promise was broken on purpose.

| | Must be true | Checked by |
|---|---|---|
| 1 | Before every bite the mouth was open for half a second or more, and its aim stood still for the last 14 ticks or more (8 less each in the deepest pools) | `test_runs`, `test_rules` |
| 2 | Leaving the lane and dashing, from 10 ticks before the aim stops to 9 after, beats every lunge of every kind from every range it opens at, whether you stood still, swam across or swam away; doing nothing does not. In the deepest pools: from 5 ticks before until it stops | `test_rules` |
| 3 | After such a dash there is time to reach the soft tail | `test_rules` |
| 4 | Whoever starts swimming a third of a second after a ring was drawn is out of it in time | `test_rules` |
| 5 | Never two mouths open; never two aims that stop closer together than a dash takes to come back; none opens while the leviathan crosses | `test_runs` |
| 6 | No hunter appears inside the view | `test_runs` |
| 7 | The six hunters hunt in one water, are food in the next, and are gone after | `test_runs` |
| 8 | Every part offered comes from something you ate since you last divided, and is one you do not have; whoever was full grows two | `test_runs`, `test_rules` |
| 9 | The same seed and the same keys give the same run | `test_runs` |
| 10 | In every water a hunter lunges at a grazer in your view before one is after you, or fifteen seconds have gone by | `test_runs` |
| 11 | Every screen and every kind of moment fits at six window sizes: no text leaves the window or meets another, no button covers another, no frame needs more than 250 draw calls | `test_screens` |
| 12 | A whole session can be played with the keys alone and with the mouse alone, and by somebody who presses anything | `test_app` |
| 13 | The numbers in section 9 are the ones the game uses | `test_design` |

**Measurements.** Scripts stand in for players. They rank skills and find broken
rules; they do not measure fun, and no newcomer has played this yet. A claim is
made here before it is measured, on pools that were never used for choosing a
number; `docs/MEASURED.md` has the results, good or bad. B, C and D are measured
with the steady player in the fourth pool, 200 runs for each setting.

| | Claim | Measured with |
|---|---|---|
| A | A better player gets further: in the fourth pool each step from novice to casual to steady to expert wins at least 10 points more. In the first pool a casual player wins at least 80 of 100 and a novice at most 50. For everybody but the novice the share falls by at least 10 points from the fourth pool to the seventh | `tools/playtest.eigs` |
| B | When to divide is a choice: dividing at two thirds gets a winner through at least a tenth faster than waiting until full, and waiting until full wins at least 5 points more often | `tools/playtest.eigs` |
| C | Every part is worth having: with any one of them a steady player wins no less often than with none, and no part gains more than three times what the middle one gains | `tools/playtest.eigs` |
| D | Bad habits do not pay: neither dashing whenever you can nor meeting every lunge with spikes wins more often than playing well, and nobody wins by grazing only | `tools/playtest.eigs` |
| E | The brain is as good as the steady script: over the five waters, on pools it never saw, its lives are worth at most 5% less at the lower end of a 95% interval, and at most 15% less in any one water, for each of three training seeds | `eval_policy.eigs` |
| F | Your line learns from you: after a minute of lessons it agrees with a teacher who plays differently at least 10 points more often than before | `test_mind`, `eval_policy.eigs` |

## 11. What was left out, and why

- **DNA, the parts shop and the free-form editor.** Parts were free and nearly
  without limit, so choosing them decided nothing. Now it is one part for a
  division, two for a full one, from what you hunted.
- **Choosing a diet from a menu.** You are what you ate, and the last card says
  which you were: grazer, hunter or both.
- **Calling a mate.** Nothing came of it. Dividing does its job.
- **The deep Q-network.** It never produced a policy good enough to ship, and
  its senses did not contain the leviathan. It is in the history at `53410e7`,
  which is what the baseline of #79 is pinned to.
- **Tank controls.** You point, the cell turns.
- **Dark water, random drops, contact bites.** Anything that can kill you must
  be readable.
