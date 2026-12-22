# Tidepool: the design

**Eat to fill your bar, divide to outgrow what hunts you, and finish by eating
the leviathan that has been swimming beneath you from the start. The daughters
you leave behind learn by watching you.**

The numbers live in `src/constants.eigs`; this file says what they are for.
Section 9 is the bar: what must be true, and the command that checks it.

Units: a world unit (u); a tick is 1/60 s; the bar runs from 0 to 100.

## 1. Three promises

1. **Nothing hurts you without showing you first.** Only an open mouth bites.
   It opens, draws the lane (or the ring) it will bite in, holds its aim, and
   only then goes. One dash beats every one of them.
2. **One bar.** It is your body, your health, your fuel and the price of
   growing. Nothing else is counted: no score, no shop, no second currency.
3. **You become what you eat.** Every kind in the pool carries one part. What
   you ate since you last divided is what you may grow.

## 2. The ladder

A run goes through five waters. Dividing halves the world around you, so
**what hunts you in one water is food in the next, and gone in the one after.**
No kind is ever both at once.

| Water | What hunts you | What is new about it | Its part |
|---|---|---|---|
| 1 | Snapper | chases, opens its mouth along a lane, lunges | Jaw: bite twice as hard |
| 2 | Lancer | charges down a long lane from far away | Jet: dash further, for nothing |
| | Angler | lies still among the green, lunges at what comes close | Spikes: face a lunge, and it breaks its teeth on you |
| 3 | Eel | lunges, turns, and lunges again | Coil: dash again twice as soon |
| | Jelly | drifts from bloom to bloom, stings everything inside a ring | Poison: your dash leaves a cloud that tires what hunts you |
| 4 | Shark, two of them | two hunt you at once | Hide: a bite costs you a third less |
| | the leviathan crosses | a wide lane you must leave | |
| 5 | the leviathan | your last meal | |

Green gives **Filter** (green feeds you double and drifts to your mouth) and a
grazer gives **Fins** (swim faster), in every water.

One leviathan lives through the whole run. In waters 1 to 3 it is a shadow far
below you. In water 4 it crosses, with two and a half seconds of warning, the
first time beside you and after that through where you are. In water 5 it is
three and a half times your size and hunts you like the others: when it tires,
its tail is soft. Eight bites, and it is smaller after each one. Then it flees,
and you swallow it.

Amber hunts you. Green is food. Teal is you, blue is your daughters. The whole
body carries the colour, and size says the same thing. A row of silhouettes
under the bar shows the whole ladder: green is food now, amber hunts you now,
dark is still to come.

## 3. The bar

It runs from 0 to 100 and starts at 50. At 0 you die. Your body is as big as
your bar is full.

| | |
|---|---|
| living | -0.6 a second |
| green / grazer / small hunter / hunter you have just outgrown / meat | +1 / +6 / +12 / +20 / +8 |
| a dash | -3 |
| a bite / the leviathan's bite / its crossing | -25 / -35 / -50 |
| dividing | -50, from 60 on |

A bite also buys a second in which nothing can bite you, and leaves scraps of
you in the water that you can win back.

**Dividing is the decision of the game.** From 60 on, E gives 50 of your bar to
a daughter and leaves you the rest: at 60 you go on with 10 and one bite from
death, at 100 with 50. In that instant whatever is chasing you becomes food. So
it can be done early to save your life or your time, and late to be safe. The
game suggests it only when you are full. The bar shows the price before you
pay: the 50 she would get are drawn in her blue, what you keep in your teal.

**What you grow** is offered right after: one card for each of the last three
kinds you ate in that water whose part you do not have yet. Three small marks
beside the bar show them as you eat. A part is grown once. Your daughters grow
it with you.

## 4. What a hunter does

`rove -> notice -> chase -> open -> lock -> lunge -> tired -> ...`

- **Open** (0.4 to 0.8 s): the lane is drawn in the water, as long and as wide
  as the bite will be. It still turns.
- **Lock** (the last 0.2 s): the lane turns pale and does not move any more.
- **Lunge**: straight down the lane. Whatever is in front of the mouth is
  bitten, grazers too.
- **Tired** (1.1 to 1.7 s): the mouth is shut and the tail glows. Bite it: the
  hunter loses a life, drops meat and bolts.

The jelly does the same with a ring in place of a lane. The ring does not move
from the moment it is drawn: be out of it when it closes.

One mouth is open at a time in the whole pool, whoever owns it. After a hunt
there is a calm in which nobody starts another on you: graze, be hunted,
breathe. In the calm hunters go for grazers, so you see how each of them lunges
before one lunges at you, and a tired hunter is there for whoever is brave.
Bite one, and it turns on you.

Nothing that can hurt you ever appears on the screen: it swims in from outside.

## 5. Your daughters

Each division leaves a daughter in the pool, two at most. The brain flies her.
She eats, hunts, is hunted and can die. **When you die you go on as her.** The
run is over when none of you is left. Divide with two daughters alive and they
share the 50.

She begins with the trained mind (section 7) and with what your line has learned
from you. Ten times a second, while you swim, the line looks at what you see and
where you go, and moves five habits: how much it cares for grazers, for small
hunters and for soft tails, how near it dares to swim to danger, and how readily
it dashes. A player who hunts grazers has daughters who hunt grazers. What the
line has learned is kept between runs, and the game says it in words. The words
come from asking the finished mind test questions, not from the numbers.

She has a name, and the game tells you what she does: "Mira bit a lancer."
"You are Mira now."

Nothing you keep between runs makes you stronger. Win, and your last cell is the
leviathan of the next run, under her own name.

## 6. Watching the brain

"Watch the brain swim" puts the trained mind in your place. The petals round it
are what it feels in each of sixteen directions: green pulls it, red scares it,
the white point is where it goes. The buttons above swap in younger minds, from
the first guess on, in the same pool, so what training did can be seen.

## 7. The brain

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

Hunters stay scripted, on purpose. A warning is a promise, and a promise needs a
rule, not a habit. So the cells are the only thing in the water that surprises.

## 8. What was left out, and why

- **DNA, the parts shop and the free-form editor.** Parts were free and nearly
  without limit, so choosing them decided nothing. Now one part a division, from
  what you hunted.
- **Choosing a diet from a menu.** You are what you ate, and the last card says
  which you were: grazer, hunter or both.
- **Calling a mate.** Nothing came of it. Dividing does its job.
- **The deep Q-network.** It never produced a policy good enough to ship, and
  its senses did not contain the leviathan. It is in the history at `53410e7`,
  which is what the baseline of #79 is pinned to.
- **Tank controls.** You point, the cell turns.
- **Dark water, random drops, contact bites.** Anything that can kill you must
  be readable.

## 9. The bar

Scripts stand in for players: they rank skills and find broken rules. They do
not measure fun.

| | Must be true | Checked by |
|---|---|---|
| 1 | No bite without at least 22 ticks of an open mouth; its aim still for the last 8; never two mouths open | `test_rules` |
| 2 | A dash across the lane at the lock (out of the ring as it is drawn, for the jelly) beats every hunter from every range it opens at; standing still never does | `test_rules` |
| 3 | No hunter appears inside the view | `test_rules` |
| 4 | A kind hunts in one water, is food in the next and is absent after | `test_rules` |
| 5 | Every part offered comes from something eaten since the last division, and is one you do not have | `test_rules` |
| 6 | The same seed and the same keys give the same run, drawn or not | `test_rules` |
| 7 | The ladder of skill holds: over 40 runs each, expert wins more than steady, steady more than novice; novice reaches the second water in three runs of four; nobody wins by grazing only | `tools/playtest.eigs` |
| 8 | Dividing at 60, 80 and 100 are three ways to play: earlier is faster, and no setting is both fastest and safest | `tools/playtest.eigs` |
| 9 | Every part makes a steady pilot get further than none | `tools/playtest.eigs` |
| 10 | On pools never used in training, the shipped mind lives at least as long and is worth at least as much as the steady script in every water; the same for three training seeds | `eval_policy.eigs` |
| 11 | A teacher that is not built like the mind: after a minute of lessons the line agrees with it more than before if it differs from the trained mind, and never clearly less | `test_mind` |
| 12 | Every screen fits, nothing overlaps, at six window sizes; no frame needs more than 250 draw calls | `test_screens` |
| 13 | A whole session can be played with the keys alone, and with the mouse alone | `test_app` |
| 14 | A new player sees a hunter lunge at a grazer, in view, before one lunges at them: within 12 seconds in nine pools of ten | `test_rules` |
