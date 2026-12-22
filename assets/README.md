# Tidepool assets

## Music

- `music/tidepool_background.mp3` — original composition by the Tidepool author,
  © InauguralSystems. Released under this repository's MIT license (see
  [../LICENSE](../LICENSE)); you may reuse it under those terms.

The game degrades gracefully if this file is missing (no music, no crash), and
background music additionally requires EigenScript's `audio_music_*` builtins
(v0.18.0+) and `libsdl2-mixer-2.0-0` at runtime.

## Water

`ocean-light.png` is an original RGBA texture of refracted light. A
cosine wave with a varying phase sets its opacity, which decays with depth.
It is released under the repository's MIT license.

## Sprites

Everything in `sprites/` is painted by `tools/bake_art.eigs`, an EigenScript
program: the creatures and their parts, food, light, icons, the water and the
title. `make art` repaints them all. To change a picture, change the script.
They are released under the repository's MIT license.
