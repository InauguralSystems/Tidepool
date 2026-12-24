---
paths:
  - "src/draw.eigs"
  - "src/sprites.eigs"
  - "src/creatures.eigs"
  - "src/scene.eigs"
  - "src/view.eigs"
  - "src/widgets.eigs"
  - "src/hud.eigs"
  - "src/screens.eigs"
  - "tidepool.eigs"
  - "tools/bake_art.eigs"
  - "tools/moments*"
---

# Pictures, screens and the draw layer

- **Everything that is drawn goes through `src/draw.eigs`, never `gfx_*`
  directly.** Playing, each `draw_*` calls its `gfx_*` at once. After
  `draw_record_begin of null` it writes down `{op, a}` instead and needs no
  window, which is how `test_screens.eigs` reads whole screens. Only drawing is
  wrapped; `gfx_present`, `gfx_poll` and window control stay direct.
- **Creatures are pictures, not polygons.** On the pinned runtime a filled
  polygon costs about 1 us for every pixel row and an image under 1 us at any
  size and angle (EigenScript#3233). `tools/bake_art.eigs` paints them;
  `make art` repaints. Change the script, never a PNG.
- **Light means something or stays quiet.** What bites, feeds or warns glows; the
  light in the water is a net of thin threads, quieter than any lane that has turned
  white. The pixel oracle compares the two in every water (`tools/gfx_oracle.eigs`).
  Everything that hunts wears amber, and what cannot reach you has pale eyes. A body
  that was bitten is painted red as colour, not as light: added to a bright body red
  turns white. (Sparks and the glow behind the bar are light; they are small, or dark
  behind.)
- **What you see is what the rules use.** A lane is as long and as wide as the
  lunge that follows, a ring lies where the sting will be (`test_picture.eigs`),
  and a body is painted as big as it bites (`tools/gfx_oracle.eigs` measures it
  in the window). A prettier size that lies about the danger is a bug.
- **A frame is paid for twice**: the processor pays for every call, and whatever
  paints for every pixel, however often it is painted over. `test_screens.eigs`
  holds a budget for both. When a machine cannot paint in time, the water gives
  up its layers of light one by one (`LAYERS` in `src/scene.eigs`; when, says
  `src/pacing.eigs`). Only decoration may go like that, never what shows a rule.
- **The picture only reads.** Particles throw dice of their own, the camera and the
  story need none, and nobody touches the simulation's, so a watched run is the same
  run (`test_picture.eigs` compares the two).
- **A button is where it is drawn.** Drawing a button registers its rectangle
  and a click is tested against exactly that (`src/widgets.eigs`).
- Runtime facts that cost time to find: an image cannot be tinted or mirrored,
  so left and right, warm and cold are pictures of their own; a creature is
  several pictures that overlap, so it cannot be drawn faintly without showing its
  seams (lay a dark veil over it instead); the runtime sends
  `mousemove`, not `mousemotion`; a held key repeats `keydown` with no flag;
  smooth scaling needs `SDL_RENDER_SCALE_QUALITY=1` in the environment
  (`make run` sets it, EigenScript#3230).

## Seeing it without a monitor

```bash
make moments                      # every kind of moment on one sheet: moments.png
make moments MOMENTS="ring cards" # just these; one name gives the whole picture
make shot                         # the picture in the README
make cost COST="--window 1366x768"  # what a frame costs here
```

A new screen or state gets an entry in `tools/moments.eigs`: the sheet shows it
and `test_screens.eigs` then checks it in windows of every shape for text that leaves
the window, overlaps or is covered, and for the budget of draw calls and of paint
(how often a frame paints the whole window over). A test that plays looks at its
frames in the same way with `tools/look.eigs`: `test_watch.eigs` at whole runs of
the brain, because the dearest frames are not the staged ones.

To play the real program from a list of keys and clicks and keep pictures, use
`tools/drive.sh -b` of
[eigs-gfx-testkit](https://github.com/InauguralSystems/eigs-gfx-testkit).

The bar for the look is a picture: `docs/concept-2026-09-20.png`
(`docs/ORACLE.md`, section 3). A look change is judged against it on the
sheet, not from the code.
