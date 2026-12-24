# Tidepool's external oracles — Spore Cell Stage and Thrive Microbe Stage

Tidepool is "Spore's cell stage where the cells learn their own brains". Two
shipped games are the yardstick for *what a cell stage is*: Spore's Cell
Stage (2008, the original) and Thrive's Microbe Stage (open source, the
scientific one). This file is the diff — what each has, what Tidepool has,
what Tidepool lacks — so a roadmap item can be judged against something that
already sells rather than against taste, and so the screenshot oracle (#59)
knows what a frame must show. Sources: the Spore wiki `Cell_Stage` page and
the Thrive wiki `Thrive` / `Microbe_Stage` pages (MediaWiki API, fetched
2026-09-20); Tidepool facts from `src/constants.eigs` and
[DESIGN.md](DESIGN.md). Re-diff when either side moves; the Tidepool side was
last redone for the redesign of December 2026. What a gap says is a fact, not
a promise to close it: section 11 of the design says what was left out and why.

## 1. Mechanics — Spore Cell Stage vs Tidepool

| Spore Cell Stage | Tidepool today | Gap |
|---|---|---|
| Diet choice: Filter Mouth (herbivore), Jaw (carnivore), Proboscis (omnivore, harvested mid-stage); what you eat moves a herb↔carn meter and decides the trait card | no choice in a menu: the parts of what you ate are offered first, and the last card says "She ate mostly green.", "She ate mostly meat." or "She ate green and meat alike." | no meter on the screen; the diet has no consequence after the run |
| Movement parts: Flagella (15 DNA), Cilia (15, fast turns, lvl 3), Jet (25, 2× speed in bursts, lvl 2) | Fins (faster), Jet (a dash goes further), Coil (dash again sooner, and a lunge that misses you pays for it) | no currency, so no price: one part for every division, double if the bar was full or if you dared to divide in a white lane |
| Weapons: Spike (10, ram; spike-vs-spike cancels, spike beats jaw), Poison (15, trailing cloud, immunity to poison), Electric (25, periodic shock 5–10 s recharge, immunity, the only epic-killer) | Jaw (bites harder), Spikes (face a lunge: most of the damage is gone, and the hunter is wounded), Poison (a dash leaves a cloud that tires a hunter), Hide (bites cost less) | no electric part; no immunities |
| Sight: Beady/Stalk/Button eyes (5 DNA each); without eyes vision is a small radius, meteors still visible | none, on purpose: whatever can kill you must be readable | eyes as parts |
| 4 size classes: prey (one-hit), peer (3 meat), predator (immune to mouths; spikes/poison/electric hurt it), epic (only electric; each epic has a named weakness) | prey (swallowed whole), hunters (bite the soft tail while they rest, two or three times), the leviathan (six times) | — |
| Growth: ~10 levels, 5 denoted by dividers on the progress bar; each spurt zooms out — peers become prey, background giants enter play; player turns opaque at level 4 | five waters; dividing halves the world around you, what hunted you is food, the shadow from below comes up | opacity-by-tier |
| Kills explode into 1–4 meat chunks (poison/electric kills flip over instead and must be bitten); meat too big must be cut with spikes | one piece for a bitten tail, four for the last bite | the "flip over" state |
| Parts arrive by meteor shard (swim over) or by killing a cell that has the part (golden shield marks it) | every kind carries one part, and what you have eaten is offered first | meteor shards as objects |
| 28 named NPC cells (Minno … Bloato), each level introduces named ones; Maa/Paa lay eggs → Junior swarms | seven hunters with a silhouette and a way of lunging of their own, one or two new ones in each water | eggs and swarms; four times as many kinds |
| World objects: small plants, large plant flakes, seaweed with obstacles, crystals/debris/shells as barriers, bubbles, currents (ripples; with/against flow), poison clouds, sparks | green in blooms and strays, an eddy round every bloom, clouds, scraps, bubbles, a net of light | plants as structures, barriers, streams |
| Health 6 HP for every cell; damage tables per part | one bar is body, health, fuel and the price of growing; it runs down by living | starvation is Tidepool-only (Spore has no hunger death) — keep |
| Missions (top-left instructions): eat 5, collect all parts (Completist) | one sentence at a time, when it is needed, until you have shown that you can do it | — |
| Mate call → Cell Editor (stackable parts, placement matters) | dividing → three cards, each a part, first of all of what you ate | placement-as-strategy; see §6 |
| Cutscene: comet → brain → trait card → Creature Stage | the end card: who your line was, what it learned from you, what it did | a cutscene |
| Difficulty settings alter NPC aggression | a gentle pool, and after every win a deeper one, or two if you did not die | — |
| Scripted NPC AI | **a learned mind flies your daughters; it can be watched and compared with its younger selves; your line takes over how you hunt, dash and divide** | Tidepool's moat; Spore has nothing here |

## 2. Mechanics — Thrive Microbe Stage vs Tidepool

Thrive is the other axis: simulation over arcade.

| Thrive Microbe Stage | Tidepool today | Gap / note |
|---|---|---|
| Compounds: glucose (and others) → ATP; osmoregulation, movement, engulfing and organelles all cost ATP; ammonia + phosphate to reproduce | one bar: living and dashing cost some of it, dividing halves it | an energy economy with a running cost (osmoregulation) is the single mechanic that makes idling lethal — Tidepool has the arcade version of it |
| Organelle editor on reproduce; species (yours and NPC) speciate each generation; auto-evo of NPC species | a card on dividing; NPC species fixed, but the leviathan of the next pool is the cell you won with, and it fights with what she had grown double | NPC evolution across a run — Tidepool already breeds a mind; evolving NPC *bodies* is the same machinery pointed outward |
| Patches/biomes map (volcanic vents …), compound clouds coloured by type | five waters, each darker, with hunters of its own | — |
| Engulfing (G, flash blue, slower), pili puncture, toxins (E) with Oxytoxisome; membrane types change damage | what you have outgrown is swallowed whole; spikes, poison, hide | — |
| Colonies via binding agents → multicellular | none (out of scope: Tidepool is one stage) | — |
| Population/extinction: species dies at 0 pop; win at ≥300 pop over 20 generations | a line: you and one daughter, the run ends when neither is left | — |
| Death → take over another cell of your species with default reserves | you go on as your daughter, with what she has | — |

## 3. What a screenshot must show — the oracle for #59

The visual bar is a picture, not an adjective: `docs/concept-2026-09-20.png`
(generated 2026-09-20 from the brief in this section's terms — same identity as
today's `screenshot.png`, rendered as a modern game). Every renderer change is
judged as a diff toward it.

![Tidepool visual bar](concept-2026-09-20.png)


A frame from the middle of a run (`make shot` takes one in the fourth water) should
contain:

1. Top-down pool with a depth gradient, caustics and drifting plankton. The
   caustics are a net of thin branching threads that lies across the picture, and the
   edges of the window are darker than its middle. A lane that has turned white is
   always brighter than the threads.
2. The player cell, translucent, with its parts visible where they are
   grown — and as big as its bar is full.
3. Food (green, meat) and at least one hunter with a solid body: its face is lit
   and its back lies in the dark. Now and then in the first three waters the
   leviathan far below, dark, but whole: its head and its eyes say that it is a
   creature.
4. HUD: the bar with its **four quarters** and the sign that you may divide, the
   dash, what you may grow, your daughter and what she carries, and the ladder of
   what hunts and what is food.
5. Visible hazards: the lane or the ring of an open mouth, a poison cloud.

Who checks it: `test_display.eigs` and `test_picture.eigs` on the list of what is drawn
(a frame can be inspected without a window) that the bar, the ladder, a lane and a
cloud are there and say what the rules do; `tools/gfx_oracle.sh` on pixels that a lane
is brighter than the light in the water and that a body is as large as it bites, and
that the window of the real program is not empty. `make moments` shows frames of every
kind of moment on one sheet, and `test_screens.eigs` checks them all in windows of
every shape. Pixel goldens drift; draw-list structure does not.

**What is still missing towards the picture** (344 pictures out of three whole runs
of scripts, without the display, measured on 2026-12-24). The first water has the
picture's light: half of its pixels are darker than L* 31 there and here, and the net
of threads and the dark edges have come from it. The deeper ones are darker on purpose.
But there is less to see: 5 pixels in 100 lie on an edge, against 7 in the picture
(before the threads it was between 3 and 4), and 1 in 100 is warm, against 4, because
the picture shows a hunter with its lane, and in a run there is often none near you.
Its water also has violet corners round a teal middle, so that half of its coloured
pixels lie within the same 40 degrees of hue; in ours it is two thirds in the first two
waters and nine tenths in the others, because each water keeps to a colour of its own.

## 4. Where Tidepool is ahead

- The learned brain (no oracle has it). The "brain" cutscene in Spore is a
  *story* about what Tidepool actually *does* — that is the pitch, and the
  frame that shows it (the brain swims, with what it feels drawn round it) is
  the screenshot to lead with.
- Dividing as a deliberate risk decision (Spore's is automatic on the bar).
- Every bite is drawn in the water before it comes, and one habit beats every lane.
  (The jelly's ring wants another: leave it at once.) Contact kills in Spore.
- Starvation as a live cost (Thrive's osmoregulation, arcade-sized).
- Everything is one language and headless-testable, and a seed with the same wishes
  gives the same run. The runtime's tape replays a run without a window byte for byte.
  (Keys and mouse are not on that tape, so a run that somebody plays is not kept.)
- **The floor is a potato, so every player is above it.** Tidepool is
  developed and gated on an ASUS X540NA — Intel Celeron N3350 @ 1.10 GHz,
  2 cores, 3 GB usable RAM, integrated HD Graphics 500. (`benchmarks/BASELINE.md`
  is older: another small laptop, and the game before the redesign.) The Bibites'
  *minimum* is a Core i3 with 4 GB and it recommends an i5 with 8 GB; Thrive
  is a Godot 3D game. Whatever "modern" look M9 buys must keep running on
  this box at full speed — that constraint is the distribution advantage,
  not a limitation to apologise for (maintainer, 2026-09-20). The min-spec
  claim in any README must be derived from a run of
  `make cost COST="--window 1366x768"` on this machine, never typed. **The
  redesigned game has not been measured there yet.** And the pressure flows
  upstream: a frame
  Tidepool cannot afford here is an EigenScript issue, not a Tidepool
  workaround — `GAPS.md` GAP-004 (inner-loop call cost, found on this box)
  is what forced the bytecode VM + JIT (v0.12.0) and the `nearest_in_range`
  builtins. The potato makes the game work; the game makes the language
  better (maintainer, 2026-09-20).

## 5. The order suggested in September, and what became of it

1. Zoom-out on tier change + opacity-by-tier (§1 row 6) — the zoom-out is what
   dividing does now; opacity is not.
2. Prey/peer/predator/epic size classes with the "predator is immune to
   mouths" rule — done, as food, hunters with a soft tail, and the leviathan.
3. A diet meter and an end-of-run card — the card is there, the meter is not.
4. Named species per tier with one part each that only they carry — done.
5. Eyes as parts with a vision radius — left out: darkness would hide the
   danger.

## 6. The editor — Spore's Cell Editor and Thrive's Multicellular editor as references

Two reference frames (shared by the maintainer 2026-09-20; described here,
not committed — EA's and Revolutionary Games' images stay theirs; see the
Spore wiki `Cell_Editor` and Thrive's `Multicellular_Stage` concept art):

**Spore Cell Editor** (screenshot, "Karlets", Carnivore, 191 DNA): a
three-column parts palette on the left (12 parts as icons: flagella, jaw,
filter, proboscis, eyes ×3, spike, cilia, poison sac, electric, jet); the
cell in the centre, top-down, on a lit concentric-ring petri dish over a
blurred microscope backdrop; parts are placed **on the body** with mirrored
symmetry (two eyes, two flagella, a claw at the front); build/paint tool tabs
at the top; diet label with icon top-right; view/camera toggles right; name
field, DNA counter, undo/redo, cancel/accept along the bottom. Everything is
a picture; the only text is the name, the diet and the number.

**Thrive Multicellular editor** (concept art): tabs Report / Patch Map /
Editor; sub-tabs Structure / Membrane / Behaviour / …; parts placed on a
**hex grid**; an **Organism Statistics** panel on the right (speed, HP,
size, mass, ATP production vs consumption per process — every part has a
cost the panel shows live); cells translucent with organelles visible; the
progression frames show single cell → two joined → a colony with a
"strategic shape" → cells sorted into coloured categories → a 3D organism
with organs → parts added — captioned "still translucent". That last caption
is Tidepool's identity too.

**Tidepool has no editor since the redesign.** Its parts were free and nearly
without limit, so choosing them decided nothing and only stopped the game. Now
you choose one of three cards when you divide, as a rule from what you ate:
each card shows your own cell wearing the part, what it does, and who carries
it. The table below is about the editor of September; it stays because it says
what an editor would have to have if one comes back.

| Reference | Tidepool's editor, September 2026 | Gap |
|---|---|---|
| Parts are icons in a grid | text buttons in a column | needs an icon per part (the image path, EigenScript #1216, or procedural glyphs drawn with the part's own renderer) |
| Parts placed by dragging onto the body, mirrored | toggle on/off per socket pair | placement as a spatial act — click a socket on the preview; mirror by default |
| Live cost: DNA counter changes as you place; Thrive shows every stat live | properties apply on Done | a live stats strip (speed, sense, defence, DNA left) updated per change |
| Cell drawn large, lit, on a dish; organelles visible | small preview | the preview IS the screen; light it; draw the inside |
| Undo / redo | none | one-step undo at minimum |
| Diet shown as a label + icon | Mouth dropdown | diet as an outcome of the mouth choice, shown, not selected |
| Name field | none | a name is what makes it *your* cell |
| Tabs for build vs paint (Spore) / Structure vs Membrane vs Behaviour (Thrive) | one page | paint (palette/pattern) separated from build |

Order (smallest visible win first): live stats strip → click-to-place on
the preview with mirroring → parts as glyphs → undo → name + diet badge →
build/paint tabs.

## 7. The modern oracles (2025–26) — Spore is 2008; the bar is what sells now

Maintainer, 2026-09-20: "even Spore is outdated" — and "thrive". So the
oracle set is re-ranked:

**Primary — Thrive 1.0 (Revolutionary Games, Microbe Stage *complete*,
December 2025; open source, GPL, Godot/C#, `github.com/Revolutionary-Games/Thrive`).**
The look and the mechanics bar. It is readable source, not just
screenshots: membrane rendering (shader-based, per membrane type), organelle
placement on a hex grid, compound clouds coloured by type, patch map with
population dots, terrain chunks with baked ambient occlusion, a live
Organism Statistics panel, auto-evo that scores speed / turning / toxins /
health / compound budgets, patch events (runoff, upwelling, dilution),
sound tied to movement speed, graphics presets. Nine stages planned;
Multicellular next (they estimate a year). §2 and §6 above are diffed
against this game.

**Pitch competitor — The Bibites: Digital Life (Steam Early Access since
2025-03-04, $9.99, 96% positive of 218 reviews, one developer since 2017).**
This is Tidepool's own pitch, on sale: creatures with **neural-network
brains**, procedural appearance from genes, energy-conserving physics and
metabolism, pheromones, natural selection in real time, an editor to
engineer brains and genes by hand, family trees and population graphs,
challenge levels against bosses with community leaderboards. Art is
retro/pixel — *not* the visual bar. The diffs that matter:

| The Bibites | Tidepool | Who wins |
|---|---|---|
| brains **evolve** (custom evolutionary algorithm, population-scale) | one mind **bred** off-screen by evolution strategies, and a line that learns from its player as they play | different claims; Tidepool's is playable, theirs is watchable |
| analysis tools: family tree, population stats, brain inspector | "Watch": what the mind feels in each direction, and its younger selves in the same pool; `eval_policy.eigs`, `tools/playtest.eigs` off-screen | a family tree |
| sandbox: tune physics/biology parameters | `tools/what_if.eigs`, for developers | in-game sliders |
| challenge levels + leaderboards | a boss; every win opens a deeper pool; every pool has a number, and with the same record it can be swum again (`--seed`) | leaderboards |
| deterministic replay | **a run without a window replays byte for byte**, and two minds can be compared in the same pool; what somebody plays in the window is not recorded | Tidepool, for its developers; nobody can watch their own run again |

**Also current, not oracles:** *Cell to Singularity* (idle/clicker, big
2025 rework — different genre), *Species: ALRE* (observation-only sim),
*Sporigins* (itch, Spore-cell homage, small). *Osmos* (2009) remains the
reference for ambient minimalism in a cell game; *Ori* / *Hollow Knight* /
*Abzû* for painterly bioluminescent light — the concept frame in §3 is in
that register.

Rule for this file: a look reference must be a game people are buying
today; a mechanics reference may be older. Re-rank when Thrive's
Multicellular ships.
