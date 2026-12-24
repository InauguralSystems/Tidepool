# Tidepool assets

## Music

- `music/tidepool_background.mp3` — original composition by the Tidepool author,
  © InauguralSystems. Released under this repository's MIT license (see
  [../LICENSE](../LICENSE)); you may reuse it under those terms.

The game degrades gracefully if this file is missing (no music, no crash), and
background music additionally requires EigenScript's `audio_music_*` builtins
(v0.18.0+) and `libsdl2-mixer-2.0-0` at runtime.

## Font

`fonts/Quicksand-Bold.ttf` is Quicksand Bold 3.000, © 2011 The Quicksand
Project Authors, unmodified, under the SIL Open Font License 1.1
([fonts/OFL.txt](fonts/OFL.txt)). It is the only file here that somebody else
made. Drawing with it needs SDL2_ttf; without that the game writes in the
runtime's built-in letters. `EIGS_GFX_FONT=/path/to/another.ttf` uses another
face.

## Sprites

Everything in `sprites/` is painted by `tools/bake_art.eigs`, an EigenScript
program: the creatures and their parts, food, light, icons, the water and the
title. `make art` repaints them all. To change a picture, change the script.
They are released under the repository's MIT license.
