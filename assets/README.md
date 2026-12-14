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
