# Tidepool

[![tests](https://github.com/InauguralSystems/Tidepool/actions/workflows/tests.yml/badge.svg)](https://github.com/InauguralSystems/Tidepool/actions/workflows/tests.yml)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/InauguralSystems/Tidepool/badge)](https://securityscorecards.dev/viewer/?uri=github.com/InauguralSystems/Tidepool)
[![release](https://img.shields.io/github/v/release/InauguralSystems/Tidepool)](https://github.com/InauguralSystems/Tidepool/releases/latest)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A game about being small. You are one cell in a pool, and whatever hunts you there
is bigger than you. Eat until you can divide; with every division you grow, and
what hunted you a minute ago fits into your mouth. At the bottom, five waters
down, lives the leviathan, and there is only one way to end this: eat it.

It is in the tradition of Spore's cell stage, a run takes a few minutes, and the
cells **learned to play it themselves**. It is the first stage of a larger game, and
a whole game by itself.

![Tidepool](docs/screenshot.png)

## How to play

| | |
|---|---|
| WASD, the arrows, or hold the left mouse button | swim |
| Space or the right mouse button | dash |
| E | divide, once three of the four quarters of your bar are full |
| Esc | pause |
| M | sound on or off |

- **One bar is everything.** It empties slowly, a bite costs a quarter of it, in
  deeper pools more, and when it is gone you are too. Green things fill it.
- **Nothing bites without a warning.** An open mouth shows its lane, and the lane
  follows you until it turns white. Dash out of it then, by the side you are nearer
  to. (A ring does not follow you: leave it at once.) The hunter that missed is tired
  for a moment, an eel after its second try, with its tail alight: bite that.
- **Divide early or wait?** With three quarters you may divide and grow one of three
  parts, as a rule from what you ate: a lancer's jet, an eel's coil, a shark's hide.
  Wait until the bar is full, and the part grows double. So it does for whoever dares to
  divide inside a white lane.
- **Your daughter swims with you.** She learns from the way you play, and she brings
  you food when you have little left. When you die, you go on as her.
- Win, and a deeper pool opens. At its bottom waits the cell you won with, and she
  fights with every part that you had grown double.

[docs/DESIGN.md](docs/DESIGN.md) says why each rule is there.

## The cells learned

Spore's creatures followed scripts. Here a mind looks round itself in sixteen directions
and swims where it feels best. In each it senses what lies there, the same few things a
player sees, and whether a stroke or a dash that way gets it out of an open mouth's lane
in time. What each of these is worth to it nobody told it: that was bred over thousands
of lives. (Set by hand is only what it feels for its family, because it was bred alone,
and the order in which it grows its parts.) In pools it has never seen it does better
than every scripted player it was compared with, also with the same slow eyes and the
same unsteady hand ([docs/MEASURED.md](docs/MEASURED.md)). "Watch the brain swim" on the
title, or "Watch your line swim" once your line has learned enough from you, shows it at
work: the petals round it are what it feels, and the buttons above swap in its younger
selves, back to the one that knew nothing at all.

Your daughters have their skill from that mind and their manners from you: hunt,
and they hunt; spare the tired, and so will they. When one of them does something
because of you, the game tells you.

The game, its renderer, its pictures, its sounds, the brain and the program that
trains it are written in
[EigenScript](https://github.com/InauguralSystems/EigenScript), a language made
from scratch by the same people.

## Run it

You need the EigenScript runtime beside this folder, and SDL2, SDL2_ttf and
libpng (SDL2_mixer for the music):

```bash
git clone https://github.com/InauguralSystems/EigenScript.git
git clone https://github.com/InauguralSystems/Tidepool.git
cd Tidepool
make run      # builds the runtime if it has to, and starts the game
```

`.devcontainer/Dockerfile` names the version of the runtime the game is tested
with (`EIGS_REF`); a newer one should do. `EIGS_DIR=` points at a checkout
somewhere else. The repository also opens in a
[GitHub Codespace](https://codespaces.new/InauguralSystems/Tidepool), where the
tests and the pictures work without any setup.

## Change it

```bash
make test        # every check, side by side: a few minutes
make lint        # parse-check every source
make moments     # every kind of moment in the game on one sheet: moments.png
make playtest    # scripted players play whole runs: who wins, who dies of what
make faults      # break the rules one by one: do the tests notice?
make help        # the rest
```

Each tool explains its options at the top of its file in `tools/`.
[CLAUDE.md](CLAUDE.md) is the guide to the code, for people as well.

To train a mind and to judge it (no window needed; on four processors the first takes
an hour and the second a quarter of one):

```bash
EIG=../EigenScript/src/eigenscript
$EIG train.eigs --out my_mind.txt --log training.csv
$EIG eval_policy.eigs --minds my_mind.txt     # against a scripted player, in pools it never saw
```

## Contributing

New here? The [**good first issues**](https://github.com/InauguralSystems/Tidepool/contribute)
are small, self-contained tasks with the exact file, the fix, and acceptance
criteria spelled out. Build and test with `make acceptance`, which is what CI
runs. The repository doubles as a real-world stress test for EigenScript: gaps in
the language found here are in [GAPS.md](GAPS.md) and go upstream. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT, see [LICENSE](LICENSE). The font is Quicksand, under the SIL Open Font
License ([assets/README.md](assets/README.md)).
