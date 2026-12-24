# EigenScript Language Gaps Found During Tidepool Port

Discovered while porting sporelike-c to EigenScript. Active gaps belong in
**Open**; shipped upstream capabilities are retained under **Resolved** as a
historical adoption ledger.

## Open

Each has an upstream issue with a small program that shows it. What the game
does meanwhile is written down here, so it can be taken out again.

### GAP-009: A scaled picture has hard pixel edges

[EigenScript#3230](https://github.com/InauguralSystems/EigenScript/issues/3230).
`gfx_image_draw` scales and turns at almost no cost, but with the nearest
pixel, and a script cannot ask for more. SDL reads `SDL_RENDER_SCALE_QUALITY`
from the environment, so `make run`, `tools/screenshot.sh` and
`tools/moments.sh` set it to 1. Whoever starts the program by hand has to.

### GAP-010: A script cannot make a picture with transparent pixels

[EigenScript#3231](https://github.com/InauguralSystems/EigenScript/issues/3231).
There is no way from a buffer of bytes to an image with alpha, so
`tools/bake_art.eigs` writes PNG files (`tools/gfx_png.eigs`) and the game
loads them.

### GAP-011: One word can make the whole program slow

[EigenScript#3232](https://github.com/InauguralSystems/EigenScript/issues/3232) and
[EigenScript#3309](https://github.com/InauguralSystems/EigenScript/issues/3309).
A function called `observe`, `classify`, `eval` or `state_at` makes the runtime record
every assignment of the program, and so does a line like `e.who is c.id` or
`local how is 3` (with any of the six question words) in a file that is loaded. A loop
over dictionaries then takes up to 16 times as long, and the whole game two to three
times. Nine such lines stood in ours until somebody looked. It is `e["who"] is c.id`
here, and `tools/test.sh` fails a check whose program was recorded.

### GAP-012: Filled polygons cost by the row

[EigenScript#3233](https://github.com/InauguralSystems/EigenScript/issues/3233).
`gfx_polygon` takes about 1 us for every pixel row, nearly all of it exact
arithmetic, and an image under 1 us at any size. So creatures are pictures.

### GAP-013: An assignment to a loaded file's name can be lost

[EigenScript#3234](https://github.com/InauguralSystems/EigenScript/issues/3234).
A function that assigns to a name which a `load_file`d file defined writes to
nowhere, without a word, unless its own file assigns that name too. Everything
that changes while the game runs is kept in dictionaries (`_cam`, `_view`,
`_ui`), and `make lint` looks for the rest (`tools/shared_names.py`).

### GAP-014: "No event" can mean that one was not understood

[EigenScript#3235](https://github.com/InauguralSystems/EigenScript/issues/3235).
`gfx_poll` answers null for an event it does not decode, such as the text that
every letter key sends along, so the usual loop stops with events still
waiting. `app_listen` asks on until it has heard nothing four times in a row
(`QUIET`).

### GAP-015: The program is not told that nobody looks

[EigenScript#3236](https://github.com/InauguralSystems/EigenScript/issues/3236).
No event says that the window lost the focus or was minimised. The pool stops
when no key and no mouse has moved for five seconds (`AWAY_AFTER`).

### GAP-016: A program cannot find the files beside it

[EigenScript#3237](https://github.com/InauguralSystems/EigenScript/issues/3237).
Code is found next to the file that loads it, pictures and sounds only from the
working directory, and nothing says where the program lies. So the game has to
be started in its own folder, as `make run` does.

### GAP-017: Text is there or it is not

[EigenScript#3238](https://github.com/InauguralSystems/EigenScript/issues/3238).
`gfx_text` takes no alpha. What fades in or out is done with its colour, which
only works on a dark ground.

### GAP-018: Two functions of one name

[EigenScript#3239](https://github.com/InauguralSystems/EigenScript/issues/3239).
All files share one scope, and the later definition replaces the earlier one
without a word, also for code that was using it. `make lint` finds them
(`tools/shared_names.py`); a line that means it says so with `# replaces: why`.

### GAP-019: No index straight after a list comprehension

[EigenScript#3261](https://github.com/InauguralSystems/EigenScript/issues/3261).
`[x for x in xs][0]` does not parse, though the grammar calls a comprehension a
list literal, and `[1, 2][0]` is fine. Give the list a name first.

## Resolved

### GAP-001: Frequency sweep

Resolved by EigenScript's `audio_sweep` builtin (shipped by 2026-06-11).
Tidepool has not needed it since its sounds are made in `src/synth.eigs`.

### GAP-002: Infinite audio loop

Resolved by [EigenScript PR #375](https://github.com/InauguralSystems/EigenScript/pull/375)
(2026-07-03). Tidepool uses `audio_play_loop of [samples, -1]` and retains the
returned channel id.

### GAP-003: Per-channel volume control

Resolved by [EigenScript PR #375](https://github.com/InauguralSystems/EigenScript/pull/375)
(2026-07-03). Tidepool keeps the channel of the heartbeat, makes it louder with
`audio_volume` the nearer a hunter that is after somebody comes, and louder still when
its mouth is open, and stops it with `audio_stop`.

### GAP-004: Inner-loop function-call performance

Resolved upstream by the bytecode/copy-and-patch JIT in EigenScript v0.12.0
and the `nearest_in_range` / `nearest_in_range_all` builtins. In the game before the
redesign the modernization audit compared one place that called a function with the same
place written out by hand: over 550 ticks the call was cheaper by 0.24 percent of all
instructions. The hunters that lie in wait look for prey with `nearest_in_range`.

### GAP-005: Non-blocking channel receive

Resolved by EigenScript commit `082f833`, which added `try_recv` and
`recv_timeout`. Tidepool has no remaining channel or file-poll training UI
workaround.

### GAP-006: Spawn arguments

Resolved by EigenScript commit `5a857d0`. `spawn of [fn, args...]` passes
positional arguments; the trainer, the evaluation and the playtests share out
their pools with it.

### GAP-007: Streamed music playback

Resolved in EigenScript v0.18.0 by `audio_music_play`,
`audio_music_volume`, and `audio_music_stop`. Tidepool uses these builtins for
`assets/music/tidepool_background.mp3`.

### GAP-008: Question-word assignment lint

Resolved by [EigenScript issue #583](https://github.com/InauguralSystems/EigenScript/issues/583)
(2026-07-13), which documents W019/E004. (Such a name still costs something in a file
that is loaded: GAP-011.)
