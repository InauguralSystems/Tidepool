# Tidepool: the design

**Eat to fill your bar, divide to outgrow what hunts you, and finish by eating
the leviathan that has been swimming beneath you from the start. The daughter
you leave behind has learned by watching you.**

This file says what the game is and why. The numbers live in
`src/constants.eigs` and in the table of hunters in `src/hunters.eigs`; the ones
repeated in section 9 are compared with the code by `test_design.eigs`. Section
10 lists what must be true and the command that checks it.

This is the first stage of a larger game, and it is built to be a whole game by itself.
What it hands on lies in `saves/record.json` after a win: the name of the cell you won
with, the parts she had, single or double, what she lived on, and your line, so that
what your daughters have learned from you goes along (`src/record.eigs`; `test_record`
checks that the file alone brings all of it back).

Units: a world unit (u) is about the length of a small cell; a tick is 1/60 s;
the bar runs from 0 to 100. Every window of a usual shape shows the same amount of
water, 25.6 u from side to side at 1024x640; a very flat or a very tall one shows less,
and none shows more.

## 1. Three promises

1. **Nothing hurts you without showing you first.** Only an open mouth bites. It
   opens, draws the lane (or the ring) it will bite in, takes aim, holds it, and
   only then goes. One habit beats every lane: **wait for the white light, then dash
   out by the side you are nearer to.** Until the light is white the lane follows you;
   from then on it stands still. Your next dash takes you to the hunter's tail. The
   nearer side is not always the one you are heading for: a lancer aims at where you
   are going, so there it means to turn back. A ring stands still from the start:
   leave it at once.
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

A run is five waters. In the first pool the first of them lasts a quarter of a minute if
you divide as soon as you may and a good half if you wait until you are full, the last
about one, and a run that is won two and a half to three and a half; in the deeper pools
it is up to nearly five. (Those are the means of a casual and a steady player who are
scripts, see section 10. Nobody else has played it yet.)

**It is learned by swimming; there is no tutorial.** One sentence at a time says
what matters at this moment, the urgent before the useful: a lane over you comes
before a meal beside you. It stays for as long as it takes to read, and longer while
nothing else has to be said; it comes up only when there is time for that. Only what
cannot wait pushes it aside, and then it comes back later. Once you have read it, the
next lane gets a word or two instead of the whole sentence. Whoever does it by
themselves is not told again, and what your daughter does teaches you nothing. What only
explains something waits until nothing is after you.

**The first lesson is when to dash**, and nobody has to learn it by being bitten. The
first mouths that open at you do so in slow motion, three at most, until a dash has saved
you from one. While the lane still follows you the sentence says to wait. The first time
it turns white with you in it the pool stands still until you dash, or for three
seconds: "Now!", small arrows show the way out, and that dash takes it whatever you hold
down. (It stands still once more if the first time did not help.) A hunter that aims
ahead of you is another lesson, and so is a ring: they come slowly at first as well, and
for the first one that aims ahead the pool stands still again, because there the way out
is another one. Then you are on your own.

The pause screen repeats what was said last and shows who lives in the waters you have
seen, where you are and what you have grown.

## 3. The bar

It starts at 50. At 0 you die. Your body is as big as your bar is full. The bar
has **four quarters**, marked on the screen:

- in the first pool a bite costs one, and the leviathan's a third of the bar; every
  deeper pool makes both a little dearer. The red line under the bar is as long as what
  the next bite takes, and when it would take everything the whole bar is red;
- with three you may divide, and grow a part. The offer then stands until the bar has
  fallen well below them, so nobody misses it for a point;
- with all four that part grows double.

Living costs half a point a second, in every water. A dash costs two, but never
the last one. Green feeds 1, a grazer 6, a piece of meat or a small one that swims fast
8, and a hunter you have just outgrown 10.

A bite also buys a second in which nothing can bite you, and leaves three scraps of
you in the water, worth four each. In the first pool whoever fetches them all has half
of a hunter's bite back; further down it is less, because the bites are dearer there.

**When to divide is yours to choose.** You split into two equal halves: one is you,
the other is your daughter. In that instant the world shrinks to half its size
around you, and whatever was chasing you becomes food, even with its mouth already
open. So dividing is the fast way down and a way out of any trouble. There are three
ways to do it:

- **At once**, with three quarters. It is the quickest. The part grows single, and you
  begin the next water with little more than a third of a bar.
- **When you are full.** The part grows double, your daughter has the half of it, and you
  begin with half a bar. A run takes two fifths to two thirds longer that way, the more you
  are bitten the more, and it is the safest way, though in the tenth pool only for somebody
  who is seldom bitten.
- **In the white light.** Whoever divides inside a lane that has lit up for them grows
  the part double as well, full or not. A run takes up to a quarter longer than with the
  first, and it pays like the second, for whoever has the nerve to wait for the light with
  an open mouth in front of them. But you begin with as little as after the first.

There is no hurry, only less and less rest: the longer you stay in a water, the shorter
the calm between hunts, down to two fifths after two minutes.

**What you grow** is chosen right after, while the pool stands still: three cards, for
the last three kinds you ate whose part you do not have yet, and you take one. Three
small marks beside the bar show them as you eat. What you did not grow this time is
offered again, unless you have eaten three newer kinds since. If you ate fewer than
three such kinds, the hunters of the waters you have left offer theirs. A run has four
divisions and there are eight parts, so nobody ever has more than half of them.

**The part you grew last is yours alone**, and it dies with you. Your daughter was born
with the others, and of one that grew double she has the half.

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
| Filter | green, in every water | green comes to you from two units away on all sides | from two and a half |
| Fins | grazers, in every water | you swim a tenth faster | an eighth |
| Jaw | snappers | your bite in a tail takes two lives of a hunter | two rings of the leviathan as well, and tears off one more piece of meat |
| Jet | lancers | you dash half again as far | nearly twice |
| Spikes | anglers | face a lunge: it costs you a quarter of a bite, and the hunter a life and a piece of meat | a tenth of a bite |
| Coil | eels | your dash is back in half the time, and a lunge that misses you pays for the dash | in a third of the time, and pays twice |
| Poison | jellies | your dash leaves a cloud that tires the first hunter in it at once | a wider one that lasts longer |
| Hide | sharks | a bite costs you three fifths of itself | half |

**The leviathan is the one exception to the ladder.** It is one creature, in
the pool from the start. In waters 1 to 3 it passes far below you now and then, a dark
creature with pale eyes: it cannot reach you yet, and it looks smaller each time because
you have grown. In water 4 it crosses the pool with two and a half seconds of warning,
every 22 to 32 seconds: the first time it passes beside you, after that through where you
are. In water 5 it is about three times your
size and hunts you like the others, in turn like a snapper, a lancer and an eel, for it
has eaten them all.

It has six lives, a ring of its tail for each. It loses one with every bite, or two if
your jaw grew double, and hardly any of its size. **It gets angrier instead**: with every
ring it has lost, its aim stands still a little shorter. Its tail feeds nobody, so you
live on what you find in between. After the last bite it bolts, and tires: it still swims
away from you, but slower than you, and you swallow it. Only you can take that last
bite; and it carries no part, for there is nothing left to grow into.

What hunts you is orange, amber or crimson, and the leviathan, once it has come up,
violet with a rim of coral. Green is food. Teal is you, blue is your daughter. Nobody has
to tell the colours apart: food is smaller than you, what hunts you is bigger, and every
kind has an outline of its own. A row of silhouettes in the corner shows the whole ladder
of this pool: what is food now, what hunts you now, what is to come. There food is
smaller as well, and what hunts you is underlined.

The light in the water is the only bright thing that means nothing, so it is wide,
soft and slow, and a lane stands out more than any of it from the moment it opens.

A machine that cannot paint all of this in time gives up layers of light in the
water, one after the other. What feeds you, bites you or warns you always stays.

## 5. What a hunter does

`rove -> notice -> chase -> open -> lock -> lunge -> tired -> chase or give up`

- **Notice** (0.4 s, the leviathan 0.6): it has seen you, and begins to glow amber.
- **Chase**: whatever hunts is faster than you, whatever fins you have, and comes faster
  still from far away. Swimming away buys seconds. It brakes for what is close and not
  in front of its mouth, so it does not run in circles round you, and it brakes again to
  take aim.
- **Open** (0.65 to 1 s in all): the lane is drawn in the water, as long and as
  wide as the bite will be. It is amber and still turns, to where you are or to where you
  are going. The very first mouth that opens at you in the first pool waits half a
  second longer, whichever water you are in by then.
- **Lock** (the last 0.4 to 0.6 s of it): the lane turns white and stands still. This is
  the moment. Whoever dashes much too soon is followed.
- **Lunge**: straight down the lane. Whatever is in front of the mouth is
  bitten, grazers too.
- **Tired** (1.6 to 2.5 s): it hangs there with a slack mouth that bites nobody, and
  its tail glows. There is time to get there after a dash. Bite the tail: the hunter
  loses a life and drops meat, bolts for not quite half a second, and then comes for you
  again. (An angler or a jelly goes back to lying in wait.) It has two lives, eels and
  sharks three. The last one leaves four pieces of meat.

The jelly does the same with a ring in place of a lane. The ring does not move
from the moment it is drawn. A second one grows inside it, and when the two meet
it stings. Whoever leaves at once is out of it by swimming alone, in every pool. Spikes
are no help against it.

**One threat at a time.** Only one mouth is open in the whole pool, whoever owns
it, and no mouth opens whose aim would stop before a dash that met the last one
is back. While one is open no other hunter holds you in its lane: it is pushed aside.
Nobody opens a mouth from the moment the leviathan is announced until its head is through:
the body that swims after it bites nobody.
After a hunt there is a calm in which nobody starts another on you: graze, be hunted,
breathe. The hunts are after you; only every third is after your daughter, and only if
she swims within twelve units of you, in the picture or just outside it.

**An angler or a jelly is a place, not a hunt.** It waits, and in the calm it
opens too: keep away from it. (Another hunter comes to no harm there, so it is no use to
lead one in.)

**You see it before it is meant for you.** In the calm hunters go for grazers.
The first hunter of the first four waters drives one past you and opens its mouth where
you cannot miss it, and nobody is after you until two seconds after that lunge, five in
the first water. If you have seen none within ten seconds, that calm begins all the same.
A tired hunter is there for whoever is brave. Bite one, and most of them come for you. In
the last water there is only the leviathan, and nobody to show it to you.

Nothing that can hurt you ever appears on the screen: it swims in from outside.

## 6. Your daughter

One daughter swims with you, flown by the brain. She eats and hunts, and is hunted;
now and then one is killed.

**She feeds you.** She keeps two quarters of a bar for herself. What she eats beyond
that she carries, one quarter at most, and it is for you: when you have less than two
quarters left she comes and gives it to you, skin to skin. The leaf inside her shows
that she has something. What lies within five units of you is yours: she neither goes for
it nor eats it. The further away she is the more she wants to be back, so that nearly
two thirds of the time she is in the picture.

**When you die you go on as her**, with what she has and what she carries: about half
a bar, as at the start of a run. The part you grew last is gone, or half of
it if it was double. So dying costs you something and does not end the run. For two
seconds nothing can bite you, and for the first one and a half nothing comes into the
pool and you cannot divide: you are still finding yourself. The run is over when
neither of you is left. When you divide again she goes her own way and the new one
takes her place, so there is never more than one life in reserve.

**She has her skill from the trained mind (section 8) and her manners from you.** From
birth she finds green, reads a lane and gets out of the way. But she is born a grazer:
she has no appetite for the small ones that swim or for the tails of tired hunters, and
she dashes at no meal. While you swim, your line counts what was yours to choose. Of the
grazers near you in quiet water, how many did you eat? Of the tails you could have
reached, how many did you bite? She takes about as many of hers, though of the tails seven
of ten at most, because you are the one who is near them; and if you take none she
turns away from them. And if you dash for half of your meals or more, she dashes too.
The line also notes how full you are when you divide, and which parts you grow; that
shows when it swims by itself. All of it is kept between runs. But what you did lately
counts most, and when a new run begins all the earlier ones together count for no more
than five chances: whoever plays in another way today, or sits down after somebody else,
soon has daughters who play that way.

She feeds you whatever your manners are: what she does not hunt she makes up for in the
green, and when you die the bar you go on with is as full. But what you show her changes
what she does for you. **A hunter that she bites gives you up**: its hunt is over, and
the calm begins. The leviathan's tail she takes only after you have, one bite for each
of yours: she helps you to win, and does not do it for you. A daughter who learned
nothing of the sort leaves it all to you, and that costs runs: a beginner in the first
pool, a gentle player in the deeper ones (section 10, claim I). How to swim and what to
flee is not up for teaching. In a lane that has turned white her habits are silent, and
while it still follows her they count half; and what you leave alone in the lane of an
open mouth is not taken for a habit of yours. In the gentle pool she bites the
leviathan's tail whatever you taught her: somebody who comes there to learn may never do
it.

She has a name, and the game tells you what she does when you can see it: "Mira bit
a lancer." "You are Mira now." What she does because of you is told as that: "Mira bit
a tail, as you showed her", and a thread of light runs from you to her. The game asks
the same mind twice, with what it has from you and without, and says so only when the
answers differ. On the cards, at the end of a run and under "Watch your line swim"
it says in words what your line does as you do, once it has seen enough of it. When
you have changed your ways, it says that once: "They no longer hunt grazers."

## 7. After a win, and before one

Win, and a deeper pool is open to you; win without having died, and two are. **There the
leviathan is the cell you won with.** From the first water on you see her pass far below
you, dimly, with the parts you gave her; when you meet her you know her name, and if she
has a Jaw, a Jet or a Coil she begins with the lunge of the hunter it came from. **What she
had grown double she fights with:**

| Double | What the leviathan does with it |
|---|---|
| Filter | what she bites off you feeds her: a ring grows back |
| Fins | she comes faster |
| Jaw | her bite costs a fifth more |
| Jet | she lunges farther |
| Spikes | her tail stings whoever bites it |
| Coil | she rests for a shorter time |
| Poison | what she bites off you nobody can eat |
| Hide | she has one ring more |

So what you grow double is what you will have to face. None of it decides the last fight:
all four parts of a cell that always waited until she was full make it a quarter to half a
minute longer and cost the scripts a few wins in a hundred at the most
([MEASURED.md](MEASURED.md)). What waited for you full costs you some of what it gave.

**The hunters change places**: each may have swapped with its neighbour in the ladder,
and so may the angler and the jelly, in ten ways in all. So it differs from pool to pool
what will be food and which parts come early, and the row in the corner tells whoever
knows the outlines from the first moment. **Deeper pools are denser before they are
faster**: from the second pool on two hunters at a time are after you in the third water
too, from the third pool on in the second, and from the fourth in every water before the
last. With each pool every aim is a sixtieth of a second shorter, a bite costs two points
more, and the calm is shorter. From the tenth pool on a third hunter joins them, at first
only in the fourth water.

The aims stop getting shorter in the seventeenth pool, where a dash just as the light
turns white still saves you. The bites do not stop: down to the thirteenth pool one bite
never kills the cell you begin with, and below that it does. So there is a pool
that is too deep for anybody; for the best of the scripts, which is faster than most
people, it lies below the twentieth.

**The gentle pool** is open from the first run on: longer aims, bites at half the
price and the leviathan's at two thirds, a calm two thirds longer, and a leviathan that
does not get angry and never won anything. It is there for the first tries and for
whoever wants a quiet swim.

What is kept between runs is where you may dive, what your line has learned, your record,
which sentences you know by now, and whether you want sound. None of it makes the cell
you begin with stronger.

## 8. The brain

A mind looks in sixteen directions, senses the same few things in each (green,
prey, meat, soft tails, hunters, a lane there, a lane there after a dash ...),
and gives each direction a score for swimming and one for dashing. It goes to
the best. The weights are the same for every direction, so whatever it learns on
one side it knows on all of them. It is small enough to print as a table and
read.

So what it feels is given and what that is worth is not. It feels in every direction
whether a stroke or a dash that way gets it out of an open mouth's lane in time; that a
lane is to be feared, and by how much, it found out by itself.

It is bred, not taught. `train.eigs` begins with a mind that knows nothing, not even
that green is food. It changes the numbers at random, lets both versions live in the
same pools, and moves towards the better one. First come some six thousand short lives,
in which it finds out what is food, what bites and what a soft tail is for. How good a
mind becomes is mostly decided there, so three litters do that, each on its own, and
only the best goes on. Then come four thousand lives of four minutes each, in which it
learns what it is worth to come through several waters and to beat the leviathan. All of
them are spread over the first twenty pools: in the deep ones there is less time to get
out of a lane, and a mind that has never swum there is caught. A life is paid for the
time it is alive, up to twice as much with a full bar. Whoever is alive at the end is
paid for that, for the bar they hold and for every water they have risen, and most of all
for a win; whoever does not win still gets something for every ring they bit off the
leviathan. The dead hold nothing, so it never pays to die rich. Three things are set
by hand, because they mean nothing to a cell that lives alone or are a choice of taste:
a daughter gives way to you, she wants to be near you, and the order in which the brain
grows its parts.

What came of it was not planned. The mind that ships mostly keeps a division until a
mouth opens at it, and is gone before the lunge. That a part grows double in the white
light it has not found out.

It plays better than the best of the scripted players, and part of that is quicker eyes
and a steadier hand: it looks ten times a second, overlooks no mouth and steers exactly.
With the eyes and the hand of a script it still does better than that script, and that
is judgement. (In the last water nothing of it is left with the two weaker hands.)
[MEASURED.md](MEASURED.md) has all of it.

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
| `BITE_COST` | 25.0 | a bite in the first pool: a quarter of the bar |
| `DIVIDE_FROM` | 75.0 | three quarters: from here on you may divide |
| `DIVIDE_UNTIL` | 65.0 | and once you could, you still can down to here |
| `BAR_DRAIN` | 0.5 | what living costs a second |
| `FULL_UNTIL` | 90.0 | whoever was full still counts as full down to here |
| `OFFER_LEAST` | 3 | cards at every division, while there are parts left |
| `OFFER_MOST` | 3 | and at most |
| `FILTER_PULL` | [0.35, 2.0, 2.5] | from how far green comes to you: without the part, with it, and when it grew double |
| `FIN_SPEED` | [1.0, 1.10, 1.13] | how many times as fast you swim |
| `JAW_BITES` | [1, 2, 2] | lives of a hunter that a bite in its tail takes |
| `JAW_RINGS` | [1, 1, 2] | rings that it takes from the leviathan |
| `JAW_MEAT` | [0, 0, 1] | pieces of meat more |
| `JET_SPEED` | [DASH_SPEED, 16.0, 19.0] | how hard a dash pushes; without the part 10 |
| `SPIKE_SHARE` | [1.0, 0.25, 0.10] | the share of a bite that a lunge costs whoever faces it |
| `COIL_WAIT` | [DASH_WAIT, 24, 16] | ticks until you can dash again; without the part 48 |
| `COIL_BACK` | [0.0, 2.0, 4.0] | what you get back for every lunge that misses you |
| `CLOUD_R` | [0.0, 1.3, 1.8] | how far a cloud of poison reaches from its middle |
| `CLOUD_LIFE` | [0, 180, 300] | and for how many ticks it is there |
| `HIDE_SHARE` | [1.0, 0.60, 0.50] | the share of a bite that comes through |
| `DASH_COST` | 2.0 | a dash |
| `DASH_WAIT` | 48 | ticks until you can dash again |
| `PLANT_WORTH` | 1.0 | green |
| `GRAZER_WORTH` | 6.0 | a grazer |
| `SMALL_WORTH` | 8.0 | a small one of a kind that hunted you in the last water |
| `OUTGROWN_WORTH` | 10.0 | the very hunter that you have just outgrown |
| `MEAT_WORTH` | 8.0 | a piece of meat |
| `OWN_WORTH` | 4.0 | each of the three scraps a bite tears out of you |
| `SAFE_AFTER_BITE` | 60 | ticks in which nothing can bite you again |
| `COMES_AT` | 9.0 | how fast a hunter comes from afar; you swim at 6 |
| `LOCK_TICKS` | 30 | how long the lane of a snapper or an angler is white before the lunge; the others 26 to 38 |
| `SECOND_LOCK` | 22 | the same for an eel's second lunge |
| `RING_SEEN` | 20 | whoever starts this late still gets out of a ring |
| `FIRST_LONGER` | 30 | ticks more for the first mouth that opens at you |
| `CALM_TICKS` | [360, 300, 240, 150, 60] | the calm after a hunt, in each water |
| `CALM_LEAST` | 0.4 | what is left of it when you stay for long |
| `CALM_SHRINKS` | 7200 | how long it takes to shrink to that, in ticks |
| `FIRST_CALM` | 300 | ticks from the first hunt you saw in the first water until one may be after you |
| `SHOWN_CALM` | 120 | the same in the later waters; in the last one from the moment you are there |
| `SHOW_LATEST` | 600 | after so many ticks in a water that calm begins even if you saw none |
| `HUNTING_AT_ONCE` | [1, 1, 1, 2, 1] | how many may be after you at once |
| `TWO_FROM` | [3, 2, 1] | pools won until there is one more of them in the first, second and third water |
| `DEEP_STEP` | 12 | waters and pools down until there is one more in the later waters as well |
| `KIN_EVERY` | 3 | every so many hunts one is after your daughter |
| `KIN_HUNTED` | 12.0 | if she swims this near to you |
| `RETURN_HOLDS` | 90 | ticks after you became your daughter in which nothing comes and you cannot divide |
| `SWEEP_WARNING` | 150 | ticks of warning before the leviathan crosses |
| `SWEEP_GAP_MIN` | 900 | ticks from the end of one crossing to the next warning, at least |
| `SWEEP_GAP_MAX` | 1500 | and at most |
| `LEVI_COST` | 33.0 | the leviathan's bite, or being in its way: a third of the bar |
| `BOSS_HP` | 6 | its lives |
| `BOSS_GIRTH` | 1.75 | how big it is without any rings: half of how wide it is, in units |
| `BOSS_RING_R` | 0.05 | and what each ring adds |
| `BOSS_ANGER` | 2 | ticks its lane is white for less, for each ring it has lost |
| `BOSS_BOLTS` | 36 | ticks it bolts for when it has none left; then you can swallow it |
| `WORN_FINS` | 1.15 | how many times as fast it comes if its fins are double |
| `WORN_JAW` | 1.2 | how many times as much its bite costs with a double jaw |
| `WORN_JET` | 1.2 | how many times as far it lunges with a double jet |
| `WORN_COIL` | 0.85 | the share of its rest that is left with a double coil |
| `WORN_SPIKES` | 4.0 | what a bite in its tail costs you if its spikes are double |
| `FAMILY_MOST` | 1 | daughters with you at a time |
| `KIN_KEEPS` | 50.0 | what she keeps for herself |
| `GIFT_MOST` | 25.0 | what she carries for you, at most |
| `GIFT_LEAST` | 10.0 | she comes with no less than that |
| `GIFT_BELOW` | 50.0 | and when you have less than this |
| `KIN_LEAVES` | 5.0 | food this near to you is yours |
| `HOME_NEAR` | 6.0 | from this far on she begins to want to be back |
| `DEEP_QUICKER` | 1 | tick less for every aim, for each pool deeper |
| `DEEP_QUICKEST` | 16 | and at most |
| `DEEP_BITE` | 2.0 | what a bite costs more, for each pool deeper |
| `DEEP_CALM` | 0.92 | what is left of the calm, for each pool deeper |
| `GENTLE_DEPTH` | -6 | how deep the gentle pool lies |

## 10. The checks

**Promises.** Each is a test that runs on every change. For each there are faults in
`tools/faults`, changes to the game that break it, and the test has to notice every one
of them.

| | Must be true | Checked by |
|---|---|---|
| 1 | Before every bite the mouth was open for 38 ticks or more, and the lane was white and still for the last 22 or more. With every pool both are a tick less, and at most 16 | `test_whole_runs`, `test_rules` |
| 2 | Whoever leaves the lane by the side they are nearer to (from its middle, by the one they are swimming to) and dashes when the light turns white is missed by every lunge of every kind, from every range it opens at: in the first pool from 5 ticks before until a third of a second after, in the ninth until 9 ticks after, in the deepest at that very moment. Whoever does nothing until the light is white, and then turns and dashes in one, has 18 ticks for it in the first pool and 9 in the ninth; in the deepest it has to be at once, and even then one time in twenty-four may be too late. Whoever stands still and does nothing is bitten every time. A dash much too soon saves nobody from a lancer, one in five from a shark and two in three from an eel; and of those who dash a little too soon by the side they are swimming to, a lancer catches half | `test_lunges` |
| 3 | The next dash after that takes you to its tail while it is still soft, with a sixth of a second to spare | `test_lunges` |
| 4 | Whoever starts within a third of a second of a ring being drawn is out of it in time by swimming alone, in every pool from the gentle one to the deepest | `test_rules` |
| 5 | Never two mouths open; never two aims that stop closer together than a dash takes to come back; none opens from the moment the leviathan is announced until its head is through; and while one is open no other hunter holds you in its lane | `test_whole_runs`, `test_rules` |
| 6 | No hunter comes in inside the picture, nor does its tail, whatever the shape of the window | `test_whole_runs`, `test_screens` |
| 7 | What hunts in one water is food in the next and gone in the one after | `test_whole_runs` |
| 8 | There are three cards for as long as that many parts are left, each for a part you do not have, and you grow one. Whoever was full, or divided in a lane that had lit up for them, grows it double, and her daughter grows it single. A death costs the part grown last, or half of it if it was double, and no other | `test_whole_runs`, `test_rules` |
| 9 | The same seed and the same keys give the same run, whatever the window and however many pictures of it are painted, for a player with the same record and the same line | `test_runs`, `test_hands` |
| 10 | Nobody is after you before you have seen a hunter at work in this water, or ten seconds have gone by, and in at least five waters of six you have. (In the last water there is only the leviathan. It is not shown, and leaves you two seconds) | `test_whole_runs`, `test_rules` |
| 11 | What is drawn is what bites, and a run that is watched is the same run. In every water a lane stands out more than the light does, from the first tick on. The display steps back for an open mouth or a lane behind it, and whether you may dash can be seen all the same | `test_picture`, `make gfx-oracle` |
| 12 | Nobody opens a mouth at a grazer through you or your daughter, and a mouth that waits for a grazer never turns to you, nor does the second lunge of an eel | `test_rules` |
| 13 | Every screen and every kind of moment fits into windows of every shape from 2:3 to 32:9, the smallest 640x480 and 480x720: no text leaves the window or meets another, no button covers another, no frame needs more than 250 draw calls or paints the window over more than ten times | `test_screens`; `test_watch` and `test_hands` in whole runs |
| 14 | A run can be won from the title to the last card with the keys alone and with the mouse alone; whoever presses anything at all breaks nothing; the pool waits for whoever has gone away, and a run that is left early is remembered | `test_hands`, `test_app` |
| 15 | Every sentence comes when it helps, one at a time, and only if there is time to read it; what was cut short comes back; and it does not come again once you have done what it says. The pool never stands still without a word. In whole runs of three kinds of player at least six of ten are read to their end or done at once, and none is pushed aside by one that can wait | `test_guide`, `test_reading` |
| 16 | What is written over the pool is what the rules do: the red line is as long as the next bite, the bar is red when that bite kills, "divide" and "double" are lit when that is what you would get, your daughter's gauges show what she has and carries, a sentence stands where it hides no open mouth, and what is told of your deeds and of your daughter's happened | `test_display`, `test_story` |
| 17 | A daughter who carries something comes when you have less than half a bar and gives it to you; what lies within five units of you she leaves to you; and a hunter that she has bitten gives you up | `test_rules`, `test_mind` |
| 18 | The numbers in section 9 are the ones the game uses | `test_design` |

**Measurements.** Scripts stand in for players. They rank skills and find broken
rules; they do not measure fun, and no newcomer has played this yet. A claim is made
here before it is counted, on pools that were never used for choosing a number, and
`docs/MEASURED.md` has the results, good or bad, with what was claimed of earlier
rules and did not hold. The pools count from 1, so the fourth is `--depth 3`. Unless
it says otherwise everybody takes parts in the same order, divides as soon as
possible (`--split 75`) and swims with daughters who learn from them, so that the
scripts differ in nothing but skill. Below the first pool the leviathan is a cell with
filter, fins, poison and hide, the parts most winners have: single after somebody who
divided at once, and double after somebody who waited (`--below`).

How the words are judged: "more often" and "worth more" mean that the whole 95% interval
of the difference, taken pool by pool, lies above zero; "at least 5 points" that the
difference is 5 or more, and its interval on the right side of zero; "at most 10 points"
that the whole interval lies within them. A fixed number, as in "fewer than 10 in 100"
or "four times", is compared as it is.

**Eight of the ten hold. A and E each failed in one part:** from the tenth pool to the
thirteenth an expert loses about 3 points and not 5, and the fins gain a little more than
four times as much as a middling part. The claims stand below as they were made, though
two words in them say more than was counted. In B somebody who "never bites" is a script
that never goes for a tail, but bites one that comes before its mouth. And in D "first"
means as soon as a card offers the part, because the first card can only offer the filter,
the fins and the part of the one hunter in the first water.

| | Claim | Measured with |
|---|---|---|
| A | A better player gets further: in the tenth pool each step from novice to casual to steady to expert wins at least 10 points more often. And the pools get harder for everybody: three pools deeper a casual player wins at least 5 points less often, from the first pool and from the fourth; so does a steady one, from the fourth and from the seventh; and an expert, from the tenth and from the thirteenth | `tools/playtest.eigs`, 600 runs each |
| B | There is a pool for everybody: in the gentle one somebody who never dashes and never bites wins at least 90 of 100, and in the first one a casual player does. But the first pool has to be learned: somebody who never dashes and never bites wins fewer than half of the runs there | the same, each dividing when they like |
| C | When to divide is a choice. For casual and for steady players, in the fourth, the seventh and the tenth pool, none of the three ways (at once; in the white light, `--pilot daring` and `casual-daring`; when full, `--split 101`) wins more than 15 points more often than another. What they cost differs: over these six rows whoever waits until full needs at least a quarter more time for a win than whoever divides at once, and whoever divides in the light at most half as much more | `tools/playtest.eigs`, 1,600 runs each |
| D | No card is a trap and none is a must: of the eight steady players who always take one certain part first, and the others in the usual order, none wins more than 10 points more or less often than the mean of the eight, in the fourth and in the seventh pool | `tools/playtest.eigs --parts jaw,on`, 1,600 runs each |
| E | Every part is worth having: in the seventh pool a steady player who grows only that one wins more often than one who grows none, or, for the spikes, one who meets lunges with them does; and none gains more than four times the mean of the fourth and the fifth of the eight gains | `tools/playtest.eigs --parts jaw`, 1,600 runs each |
| F | Bad habits do not pay. In the seventh pool, with the hands of a steady player: whoever swims away from everything wins at least 10 points less often than the steady player does, whoever dashes whenever they can wins fewer than 20 in 100, and whoever leaves the leviathan to their daughter fewer than 10. With the hands of a casual player running away costs at least 5 points too. Of those who only graze fewer than 15 in 100 win the first pool and fewer than 10 the fourth. Spikes are another way to play and not a better one: whoever takes them first and meets every lunge with them wins as often, give or take 8 points, as whoever takes them first and dodges, in the fourth and in the seventh pool | `tools/playtest.eigs --pilot runner`, `masher`, `bystander`, `casual-runner` and `grazes-only`, 600 runs each; `--pilot spiky --parts spikes,on`, 1,600 |
| G | The brain plays better than the best of the scripts, and breeding it is not luck: for each of three seeds, on pools it never saw, its lives are worth more than those of the expert script over the five waters, and in no water more than 5% less; and over the tenth, the thirteenth and the sixteenth pool together it wins whole runs more often. And not all of that is quicker eyes and a steadier hand: with the eyes and the hand of the casual, the steady or the expert script the mind that ships still beats that script, in what its lives are worth over the five waters and in whole runs over the same three pools | `eval_policy.eigs`, 400 pools in each water of the first twenty pools (there the scripts divide when they like); `tools/playtest.eigs`, 400 runs in each pool; `--hands` in both |
| H | Your daughters do as you do: eight kinds of player, each with a line that has seen one run of theirs, in the first and the fourth pool. Of the grazers near them the daughters take a share within 10 points of the player's. Of the tails within their reach they take at least half beside a player who takes more than 70 of 100, and a share within 15 points of the player's beside everybody else. They dash for more than 80 of 100 meals beside a player who dashes for more than half of them, and for fewer than 10 beside everybody else | `tools/lessons.eigs --beside 1`, 200 runs each |
| I | She swims with you and feeds you whatever your manners are, and what you teach her counts: beside each of the eight, in the first, the fourth and the seventh pool, she is in the picture at least 55% of the time, and whoever goes on as her has between 35 and 60 in the bar in the mean (wherever at least fifty did). Of the five who bite tired hunters none wins more than 15 points less often than with daughters who have all that was bred. A gentle player, who spares them, has daughters who spare them too, and wins at least 15 points less often for it in the fourth and in the seventh pool | `tools/playtest.eigs --kin taught` and `--kin on`, 2,000 runs each |
| J | What the game says can be read: in the first run of a novice, a casual and a steady player, from the first sentence on, at least three sentences of four are up for as long as it takes to read them at 180 words a minute, or have been obeyed before; and for none of the three is it fewer than two of three | `tools/hints.eigs`, 6 runs each |

## 11. What was left out, and why

- **DNA, the parts shop and the free-form editor.** The editor's parts were free
  and nearly without limit, so choosing them decided nothing. Now it is one part for a
  division, first of all from what you ate, and never more than four of the eight.
- **Choosing a diet from a menu.** You are what you ate, and the last card says
  so: mostly green, mostly meat, or both alike.
- **Calling a mate.** Nothing came of it. Dividing does its job.
- **The deep Q-network.** It never produced a policy good enough to ship, and
  its senses did not contain the leviathan. It is in the history at `53410e7`,
  which is what the baseline of #79 is pinned to. With it goes the plan to move this
  repository's network into a package and to use it from there (EigenScript#1410, #81):
  a mind that is bred has no gradient, so whoever takes that up finds the network there.
- **The language's toolkit (`lib/ui`).** Editor, menus and display were built with it. What
  is left is a handful of buttons that must fit every shape of window and be drawn through
  `src/draw.eigs`, where the tests can see them; `src/widgets.eigs` does that.
- **Tank controls.** You point, the cell turns.
- **Dark water, random drops, contact bites.** Anything that can kill you must
  be readable.
