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
   then goes. One habit beats every one of them: leave what is drawn by the side
   you are nearer to, and dash about when the aim stops. Your next dash takes you
   to its tail. That side is not always the one you are heading for: a lancer aims
   at where you are going, so there it means to turn back.
2. **One bar.** It is your body, your health, your fuel and the price of
   growing. Nothing else is counted: no score, no shop, no second currency.
3. **You become what you eat.** Every kind in the pool carries one part. What
   you have eaten is what you may grow.

## 2. Playing it

Swim with WASD or the arrow keys, or hold the left mouse button; the cell turns
by itself. You bite by swimming into things mouth first. SPACE or the right
button dashes, E or its button in the corner divides, ESC pauses. A dash asked
for a moment too soon is not lost, a run is never ended by a single press, and
the pool waits for whoever has gone away. While it is paused you can see where you
stopped, and it begins again slowly. Keys and buttons do the same on every screen.

A run is five waters. The first lasts a quarter of a minute if you divide as soon
as you may and half a minute if you wait until you are full, the last about a
minute, and a run that is won three to five minutes. (Those are the times of the
scripted players of section 10. Nobody else has played it yet.)

**It is learned by swimming; there is no tutorial.** One sentence at a time says
what matters at this moment, the urgent before the useful: a lane over you comes
before a meal beside you. It stays for as long as it takes to read, and comes up
only when there is time for that. Only what cannot wait pushes it aside, and then
it comes back later. Once you have read it, the next lane gets a few words instead
of the whole sentence. Whoever does it by themselves is not told again, and what
your daughter does teaches you nothing. The first lunges at you are shown in slow
motion until one has missed you, small arrows show the way out of a lane or a
ring, and the pause screen keeps the last two sentences and says who lives in
which water, where you are and what you have grown.

## 3. The bar

It starts at 50. At 0 you die. Your body is as big as your bar is full. The bar
has **four quarters**, marked on the screen:

- a bite costs one. The red line under the bar is as long as what the next bite
  takes, and when it would take everything the whole bar is red;
- with three you may divide, and grow a part;
- with all four that part grows double.

Living costs half a point a second, in every water. A dash costs two, but never
the last one. Green feeds 1, a grazer or anything small 6, a piece of meat 8.

A bite also buys a second in which nothing can bite you, and leaves scraps of
you in the water that you can win back.

**When to divide is yours to choose.** You split into two equal halves: one is you,
the other is your daughter. In that instant the world shrinks to half its size
around you, and whatever was chasing you becomes food, even with its mouth already
open. So dividing is the fast way down and a way out of any trouble. But with three
quarters it leaves you a bite and a half in a harsher water. Waiting for the fourth
leaves you two bites, a part that is twice as good, and a daughter who has it too:
that wins more often and takes a quarter longer (section 10, claim B). There is
no hurry, only less and less rest: the longer you stay in a water, the shorter the
calm between hunts, down to two fifths after two minutes.

**What you grow** is chosen right after, while the pool stands still: one card
for each of the last three kinds you ate whose part you do not have yet, and you
take one. Three small marks beside the bar show them as you eat, and what you did
not grow this time is still offered the next. If you ate fewer than two such kinds,
the hunters of the waters you have left offer theirs, so there are always two cards
at least. A run has four divisions and there are eight parts, so nobody ever has more
than half of them.

**A part is yours alone**, and it dies with you. The exception is one that grew
double: your daughter grew it single, so half of it is left. What you stand to lose
is the part you grew last.

## 4. The ladder

Dividing halves the world, so **what hunts you in one water is food in the next,
and gone in the one after.** In the first pool they come in this order:

| Water | What hunts you | What is new about it | Its part |
|---|---|---|---|
| 1 | Snapper | chases, opens its mouth along a lane, lunges | Jaw |
| 2 | Lancer | charges down a long lane from far away, at where you are going | Jet |
| | Angler | lies still, and lunges at what comes close | Spikes |
| 3 | Eel | lunges, turns, and lunges again | Coil |
| | Jelly | drifts from bloom to bloom, stings everything inside a ring | Poison |
| 4 | Sharks, two at a time | the next hunt begins while the last one still goes on | Hide |
| | the leviathan crosses | a wide lane you must leave | |
| 5 | the leviathan | your last meal | |

| Part | From | What it does | Double |
|---|---|---|---|
| Filter | green, in every water | green comes to you from two units away on all sides | from three |
| Fins | grazers, in every water | you swim a tenth faster | a sixth |
| Jaw | snappers | your bite takes two lives of a hunter, and one more piece of meat | three lives, two more pieces |
| Jet | lancers | you dash half again as far | nearly twice |
| Spikes | anglers | face a lunge: it costs you a quarter of a bite, and the hunter a life and a piece of meat | a tenth of a bite |
| Coil | eels | your dash is back in half the time, for half the price | a third of the time, a quarter of the price |
| Poison | jellies | your dash leaves a cloud that tires the first hunter in it at once | a wider one that lasts longer |
| Hide | sharks | a bite costs you three fifths of itself | less than half |

**The leviathan is the one exception to the ladder.** It is one creature, in
the pool from the start, and it is half as big each time you meet it. In waters
1 to 3 it passes far below you now and then, a dark creature with cold eyes: it
cannot reach you yet, and it looks smaller each time because you have grown. In
water 4 it crosses the pool every fifteen to twenty-five seconds, with two and a
half seconds of warning: the first time it passes beside you, after that through
where you are. In water 5 it is three and a half times your size and hunts you
like the others, in turn like a snapper, a lancer and an eel, for it has eaten
them all. It has six lives, loses one with every bite, whatever your jaw, and is
smaller after each. Then it bolts, and tires: it still swims away from you, but
slower than you, and you swallow it. Only you can take that last bite; and it
carries no part, for there is nothing left to grow into.

Amber hunts you, the leviathan too once it has come up. Green is food. Teal is
you, blue is your daughter. The shape says the same as the colour: food is small
and round, hunters are long and show teeth, and every kind has its own outline. A
row of silhouettes in the corner shows the whole ladder: what is food now, what
hunts you now, what is to come. There, too, colour is not needed: food is
smaller, and what hunts you is underlined.

The light in the water is the only bright thing that means nothing, so it is wide,
soft and slow, and a lane stands out more than any of it from the moment it opens.

A machine that cannot paint all of this in time gives up layers of light in the
water, one after the other. What feeds you, bites you or warns you always stays.

## 5. What a hunter does

`rove -> notice -> chase -> open -> lock -> lunge -> tired -> chase or give up`

- **Notice** (0.4 s): it has seen you, and begins to glow amber.
- **Open** (0.5 to 0.9 s in all): the lane is drawn in the water, as long and as
  wide as the bite will be. It still turns, to where you are or to where you are
  going. The very first mouth that opens at you in the first pool waits half a
  second longer, whichever water you are in by then.
- **Lock** (the last quarter to half second of it): the lane lights up and turns
  no more.
- **Lunge**: straight down the lane. Whatever is in front of the mouth is
  bitten, grazers too.
- **Tired** (1.6 to 2.5 s): the mouth is shut and the tail glows. There is time
  to get there after a dash. Bite the tail: the hunter loses a life and drops
  meat, bolts for half a second, and then comes for you again. It has two lives,
  eels and sharks three. The last one leaves three pieces of meat.

The jelly does the same with a ring in place of a lane. The ring does not move
from the moment it is drawn. A second one grows inside it, and when the two meet
it stings; in the first pools that is slow enough to leave it by swimming. Spikes
are no help against it.

**One threat at a time.** Only one mouth is open in the whole pool, whoever owns
it, and no mouth opens whose aim would stop before a dash that met the last one
is back. No other hunter stands in your way while you get out of a lane: it is
pushed aside. Nobody opens a mouth from the moment the leviathan is announced until
it has crossed. After a hunt there is a calm in which nobody starts another on you:
graze, be hunted, breathe. The hunts are after you; only every third is after your
daughter, and only if she swims within twelve units of you, in the picture or just
outside it.

**An angler or a jelly is a place, not a hunt.** It waits, and in the calm it
opens too: keep away from it, or bring somebody there.

**You see it before it is meant for you.** In the calm hunters go for grazers.
The first hunter of every water drives one past you and opens its mouth where you
cannot miss it, and nobody is after you until five seconds after that lunge. A
tired hunter is there for whoever is brave. Bite one, and it comes for you.

Nothing that can hurt you ever appears on the screen: it swims in from outside.

## 6. Your daughter

One daughter swims with you, flown by the brain. She eats and hunts, and is hunted;
now and then one is killed.

**She feeds you.** She keeps two quarters of a bar for herself. What she eats beyond
that she carries, one quarter at most, and it is for you: when you have less than two
quarters left she comes and gives it to you, skin to skin. The leaf inside her shows
that she has something. She leaves you what lies before your mouth, and the further
away she is the more she wants to be back, so that seven tenths of the time she is in
the picture.

**When you die you go on as her**, with what she has and what she carries: about half
a bar, as at the start of a run. The part you grew last is gone, or half of
it if it was double. So dying costs you something and does not end the run. For two
seconds nothing can bite you, and for the first one and a half nothing comes into the
pool and you cannot divide: you are still finding yourself. The run is over when
neither of you is left. When you divide again she goes her own way and the new one
takes her place, so there is never more than one life in reserve.

**She has her skill from the trained mind (section 8) and her manners from you.** From
birth she finds green, reads a lane and gets out of the way. But she is born a
grazer: she has no appetite for the small ones that swim or for the tails of tired
hunters, and she dashes at no meal. While you swim, your line counts what was yours
to choose. Of the grazers near you in quiet water, how many did you eat? Of the
tails you could have reached, how many did you bite? She takes about as many of
hers. And if you dash for half of your meals or more, she dashes too. The line also
notes how full you are when you divide, and which parts you grow. What you did
lately counts most, and all of it is kept between runs.

She is nearly as good a second life whatever your manners are (section 10, claim G):
what she does not hunt she makes up for in the green. How to swim and what to flee is
not up for teaching. In the lane of an open mouth nothing is counted and the habits
are silent. And in the gentle pool she bites the leviathan's tail whatever you taught
her: somebody who comes there to learn may never do it.

She has a name, and the game tells you what she does when you can see it: "Mira bit
a lancer." "You are Mira now." What she does because of you is told as that: "Mira bit
a tail, as you showed her", and a thread of light runs from you to her. The game asks
the same mind twice, with what it has from you and without, and says so only when the
answers differ. On the cards, at the end of a run and under "Watch your line swim"
it says in words what your line does as you do, once it has seen enough of it. When
you have changed your ways, it says that once: "They no longer hunt grazers."

## 7. After a win, and before one

Win, and a deeper pool is open to you. **There the leviathan is the cell you won
with.** From the first water on you see her pass far below you, dimly, with the parts
you gave her; when you meet her you know her name, and she begins with the lunge of a
hunter whose part she took. What you grow is what you will have to face.

With each pool every aim is held a little shorter, a bite
costs a little more, and the calm is shorter. **The hunters change
places**: each may have swapped with its neighbour in the ladder, and so may the
angler and the jelly, in ten ways in all, so you find out by going down what will
be food and which parts come early. From the tenth pool on one more hunter may be
after you, at first only in its fourth water. So every pool is harder than the one
before, until one is too hard for you; for the best of the scripts, which is faster
than most people, that takes more than ten. An aim is never so short that a dash as
it stops is too late, and one bite never kills the cell you begin with.

**The gentle pool** is open from the first run on: longer aims, bites at half the
price, twice the calm. It is there for the first tries and for whoever wants a quiet swim.

Nothing you keep between runs makes you stronger: only where you may dive, what
your line has learned, and your record.

## 8. The brain

A mind looks in sixteen directions, senses the same few things in each (green,
prey, meat, soft tails, hunters, a lane there, a lane there after a dash ...),
and gives each direction a score for swimming and one for dashing. It goes to
the best. The weights are the same for every direction, so whatever it learns on
one side it knows on all of them. It is small enough to print as a table and
read.

It is bred, not taught. `train.eigs` begins with a mind that knows nothing, not
even that green is food. It changes the numbers at random, lets both versions
live in the same pools, and moves towards the better one. First come some six
thousand short lives, in which it finds out what is food, what bites and what a
soft tail is for; then four thousand of four minutes each, in which it learns
what it is worth to come through several waters and to beat the leviathan. What a
life is worth is mostly time spent alive with a full bar, plus every water risen
and the win. The dead hold nothing, so it never pays to die rich. Two numbers are
set by hand, because they mean nothing to a cell that lives alone: a daughter
gives way to you, and she wants to be near you.

"Watch the brain swim" puts the trained mind in your place. The petals round it
are what it feels in each of the sixteen directions: green pulls it, red scares
it, the white point is where it goes. The buttons above swap in its younger
selves, back to the one that knew nothing, in the same pool, so what training did
can be seen. Once your line has watched you for a minute, "Watch your line swim"
shows the same mind with what it has from you.

Hunters stay scripted, on purpose. A warning is a promise, and a promise needs a
rule, not a habit. So the cells are the only thing in the water that surprises.

## 9. The numbers

| Name | Value | What it is |
|---|---|---|
| `BAR_START` | 50.0 | the bar at the start |
| `BITE_COST` | 25.0 | a bite: a quarter of the bar |
| `DIVIDE_FROM` | 75.0 | three quarters: from here on you may divide |
| `BAR_DRAIN` | 0.5 | what living costs a second |
| `FULL_UNTIL` | 90.0 | whoever was full still counts as full down to here |
| `OFFER_LEAST` | 2 | cards at every division, while there are parts left |
| `OFFER_MOST` | 3 | and at most |
| `FILTER_PULL` | [0.35, 2.0, 3.0] | from how far green comes to you: without the part, with it, and when it grew double |
| `FIN_SPEED` | [1.0, 1.10, 1.16] | how many times as fast you swim |
| `JAW_BITES` | [1, 2, 3] | lives a bite takes; from the leviathan always one |
| `JAW_MEAT` | [0, 1, 2] | pieces of meat more |
| `JET_SPEED` | [DASH_SPEED, 16.0, 19.0] | how hard a dash pushes; without the part 10 |
| `SPIKE_SHARE` | [1.0, 0.25, 0.10] | the share of a bite that a lunge costs whoever faces it |
| `COIL_WAIT` | [DASH_WAIT, 24, 16] | ticks until you can dash again |
| `COIL_SHARE` | [1.0, 0.5, 0.25] | the share of its price that a dash costs |
| `CLOUD_R` | [0.0, 1.3, 1.8] | how wide a cloud of poison is |
| `CLOUD_LIFE` | [0, 180, 300] | and for how many ticks it is there |
| `HIDE_SHARE` | [1.0, 0.60, 0.45] | the share of a bite that comes through |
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
| `SHOWN_CALM` | 300 | ticks from the first hunt you saw in a water until one may be after you |
| `SHOW_LATEST` | 900 | after so many ticks in a water they come even if you saw none |
| `KIN_EVERY` | 3 | every so many hunts one is after your daughter |
| `KIN_HUNTED` | 12.0 | if she swims this near to you |
| `FIRST_LONGER` | 30 | ticks more for the first mouth that opens at you |
| `RETURN_HOLDS` | 90 | ticks after you became your daughter in which nothing comes and you cannot divide |
| `LEVI_COST` | 37.5 | the leviathan's bite, or being in its way: a quarter and a half |
| `SWEEP_WARNING` | 150 | ticks of warning before it crosses |
| `SWEEP_GAP_MIN` | 900 | ticks from one crossing to the next, at least |
| `SWEEP_GAP_MAX` | 1500 | and at most |
| `BOSS_HP` | 6 | its lives |
| `BOSS_BOLTS` | 36 | ticks it bolts for when it has none left; then you can swallow it |
| `FAMILY_MOST` | 1 | daughters with you at a time |
| `KIN_KEEPS` | 50.0 | what she keeps for herself |
| `GIFT_MOST` | 25.0 | what she carries for you, at most |
| `GIFT_LEAST` | 10.0 | she comes with no less than that |
| `GIFT_BELOW` | 50.0 | and when you have less than this |
| `KIN_LEAVES` | 4.0 | food this near to you, and nearer to you than to her, she leaves to you |
| `HOME_NEAR` | 6.0 | from this far on she begins to want to be back |
| `DEEP_QUICKER` | 1 | tick less for every aim, for each pool deeper |
| `DEEP_QUICKEST` | 8 | and at most |
| `DEEP_BITE` | 1.5 | what a bite costs more, for each pool deeper |
| `DEEP_BITE_MOST` | 20.0 | and at most |
| `DEEP_CALM` | 0.92 | what is left of the calm, for each pool deeper |
| `DEEP_STEP` | 12 | waters and pools down until one more may hunt you |
| `GENTLE_DEPTH` | -8 | how deep the gentle pool lies |

## 10. The checks

**Promises.** Each is a test that runs on every change, and each was seen to
fail when the promise was broken on purpose.

| | Must be true | Checked by |
|---|---|---|
| 1 | Before every bite the mouth was open for half a second or more, and its aim stood still for the last 14 ticks or more (8 less each in the deepest pools) | `test_whole_runs`, `test_rules` |
| 2 | Whoever swims out of the lane by the side they are nearer to (from its middle, by the one they are swimming to), and dashes between 10 ticks before the aim stops and 9 after, is missed by every lunge of every kind, from every range it opens at. In the deepest pools: between 5 ticks before and the moment it stops. Doing nothing is not enough, and neither is swimming on, except from a snapper. A lancer catches whoever always leaves by the side they are swimming to | `test_rules` |
| 3 | The next dash after that takes you to its tail while it is still soft, with a sixth of a second to spare | `test_rules` |
| 4 | Whoever starts within a third of a second of a ring being drawn is out of it in time: by swimming in the first pool and the gentle one, with a dash in the deepest | `test_rules` |
| 5 | Never two mouths open; never two aims that stop closer together than a dash takes to come back; none opens from the moment the leviathan is announced until it has crossed; and while one is open no other hunter holds you in its lane | `test_whole_runs`, `test_rules` |
| 6 | No hunter comes in inside the picture, nor does its tail, whatever the shape of the window | `test_whole_runs`, `test_screens` |
| 7 | What hunts in one water is food in the next and gone in the one after | `test_whole_runs` |
| 8 | There are two cards or three for as long as that many parts are left, each for a part you do not have, and you grow one. Whoever was full grows it double, and her daughter grows it single. A death costs the part grown last, or half of it if it was double, and no other | `test_whole_runs`, `test_rules` |
| 9 | The same seed and the same keys give the same run | `test_runs` |
| 10 | Nobody is after you before you have seen a hunter at work in this water, or fifteen seconds have gone by; and in more than nine waters of ten you have | `test_whole_runs`, `test_rules` |
| 11 | What is drawn is what bites, and a run that is watched is the same run. In every water a lane stands out more than the light does, from the first tick on. The display steps back for an open mouth or a lane behind it, and whether you may dash can be seen all the same | `test_picture`, `make gfx-oracle` |
| 12 | Nobody opens a mouth at a grazer through you or your daughter, and a mouth that waits for a grazer never turns to you, nor does the second lunge of an eel | `test_rules` |
| 13 | Every screen and every kind of moment fits at seven window sizes: no text leaves the window or meets another, no button covers another, no frame needs more than 250 draw calls or paints the window over more than ten times | `test_screens`; `test_watch` and `test_hands` in whole runs |
| 14 | A run can be won from the title to the last card with the keys alone and with the mouse alone; whoever presses anything at all breaks nothing; the pool waits for whoever has gone away, and a run that is left early is remembered | `test_hands`, `test_app` |
| 15 | Every sentence comes when it helps, one at a time, and only if there is time to read it; what was cut short comes back; and it does not come again once you have done what it says. In whole runs of three kinds of player at least six of ten are read to their end or done at once, and none is pushed aside by one that can wait | `test_guide`, `test_reading` |
| 16 | What is written over the pool is what the rules do: the red line is as long as the next bite, the bar is red when that bite kills, "divide" and "double" are lit when that is what you would get, your daughter's gauges show what she has and carries, and a sentence stands where it hides no open mouth | `test_display` |
| 17 | A daughter who carries something comes when you have less than half a bar and gives it to you, and leaves you the food before your mouth | `test_rules`, `test_mind` |
| 18 | The numbers in section 9 are the ones the game uses | `test_design` |

**Measurements.** (These claims were made and counted when the bar had no quarters
yet and whoever divided full grew two parts. They are being written anew.) Scripts
stand in for players. They rank skills and find broken rules; they do not measure
fun, and no newcomer has played this yet. A claim is
made here before it is measured, on pools that were never used for choosing a
number; `docs/MEASURED.md` has the results, good or bad. The pools count from 1,
so the fourth is `--depth 3`. Unless it says otherwise everybody takes parts in
the same order and divides as soon as possible (`--split 68`), so that the scripts
differ in nothing but skill. "More often" means that the whole 95% interval of
the difference lies above zero. C, D, F and F2 each failed in one part. They stand
here as they were; C2, D2, F2 and F3 were written after that and measured on new
pools. G was written when A to E had been counted with daughters who have all that
was bred, and those of the game turned out to be a poorer second life. They were
changed, and everything but C was counted again on new pools with them.

| | Claim | Measured with |
|---|---|---|
| A | A better player gets further: in the fourth pool each step from novice to casual to steady to expert wins at least 10 points more often. In the first pool a casual player wins at least 80 of 100 and a novice at most 50. For everybody but the novice the share falls by at least 5 points from the fourth pool to the seventh | `tools/playtest.eigs`, 600 runs each |
| B | When to divide is a choice: over casual, steady and expert players in the fourth and the seventh pool, whoever waits until full (`--split 101`) wins at least 5 points more often, and whoever divides as soon as possible needs at least a tenth less time for a win | `tools/playtest.eigs`, 600 runs each |
| C | Every part is worth having: a steady player who grows only that one wins more often than one who grows none, in the fourth pool, and no part gains more than three times what the middle one gains | `tools/playtest.eigs`, 1,600 runs each |
| C2 | No card is a trap and none is a must: a steady player who always takes one certain part first and the others in the usual order wins at most 10 points less often and at most 10 points more often than with the usual order, in the fourth and in the seventh pool | `tools/playtest.eigs --parts jaw,on`, 1,600 runs each |
| D | Bad habits do not pay: in the fourth pool neither dashing whenever you can nor meeting every lunge with spikes wins as often as playing well, and of those who only graze fewer than 5 in 100 win | `tools/playtest.eigs`, 600 runs each |
| D2 | Spikes are another way to play, not a better one: a steady player who takes them first and then meets every lunge with them wins as often, give or take 5 points, as one who takes them first and dodges, in the fourth and in the seventh pool | `tools/playtest.eigs --pilot spiky --parts spikes,on`, 1,600 runs each |
| E | The brain plays better than the scripts, and breeding it is not luck: for each of three seeds, on pools it never saw, its lives are worth at least 30% more than those of the steady script over the five waters, at the lower end of a 95% interval, and in no water more than 5% less; and over the first, fourth, seventh and tenth pool it wins whole runs more often than even the expert script | `eval_policy.eigs`, 400 pools in each water; `tools/playtest.eigs`, 200 runs in each pool |
| F | Your line learns from you: five players of different temperament teach a line for two minutes each. Take the one who catches the most grazers and the one who catches the fewest: their lines differ the same way, by at least a third as much. The same holds for tails bitten and for dashes. And no line is bitten more than 0.3 times a minute more often than one that was taught nothing | `tools/lessons.eigs --times 24` |
| F2 | Your line does as you do, after as much play as a run takes: five players of different temperament teach a line for five minutes each. Of the grazers near them and of the tails within their reach, each line takes a share within 25 points of its teacher's. In grazers, tails and dashes a minute the lines of whoever does it most and of whoever does it least differ the same way, by at least half as much. And no line is bitten more than 0.3 times a minute more often than one that was taught nothing | `tools/lessons.eigs --times 48 --secs 75` |
| F3 | Your daughters do as you do in the run you swim: eight kinds of player, each with a line that has seen one run of theirs, in the first and the fourth pool. Of the grazers near them and of the tails within their reach the daughters take a share within 15 points of the player's. They dash for more than 80 of 100 meals beside a player who dashes for more than half of them, and for fewer than 10 beside everybody else | `tools/lessons.eigs --beside 1`, 200 runs each |
| G | Your daughter is as good a second life as the trained mind itself, whatever your manners are: eight kinds of player in the first, the fourth and the seventh pool win at most 5 points less often with daughters who learn from them than with daughters who have all that was bred, in each of the 24 cases, and at most 1 point less often in the mean | `tools/playtest.eigs --kin taught` and `--kin on`, 2,000 runs each |

## 11. What was left out, and why

- **DNA, the parts shop and the free-form editor.** Parts were free and nearly
  without limit, so choosing them decided nothing. Now it is one part for a
  division, from what you ate, and never more than four of the eight.
- **Choosing a diet from a menu.** You are what you ate, and the last card says
  which you were: grazer, hunter or both.
- **Calling a mate.** Nothing came of it. Dividing does its job.
- **The deep Q-network.** It never produced a policy good enough to ship, and
  its senses did not contain the leviathan. It is in the history at `53410e7`,
  which is what the baseline of #79 is pinned to.
- **Tank controls.** You point, the cell turns.
- **Dark water, random drops, contact bites.** Anything that can kill you must
  be readable.
