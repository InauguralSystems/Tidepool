"""Faults in the sounds and in who hears them.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

AUDIO = '"$EIGENSCRIPT" test_audio.eigs'

SYNTH = "src/synth.eigs"
AUDIO_SRC = "src/audio.eigs"

FAULTS = [
    ("sounds end in a click", SYNTH,
     '            out[i + j] is wave[floor of p] * e\n        i is i + 32\n    snd_close of [out, n]\n',
     '            out[i + j] is wave[floor of p] * e\n        i is i + 32\n', AUDIO),
    ("noise from the dice of the game", SYNTH, '        local r is 20261222\n', '        local r is random_int of [1, 20261222]\n', AUDIO),
    ("a warning is quiet", SYNTH, "[breath, 0, 0.7]]]), 3.0]), 0.26]", "[breath, 0, 0.7]]]), 3.0]), 0.06]", AUDIO),
    ("everything is heard", AUDIO_SRC,
     "        return (torus_dist of [game.me.px, game.me.py, e.x, e.y]) < HEARD_FROM",
     "        return true", AUDIO),
    ("your daughter is heard too", AUDIO_SRC, '            if e.n == you:\n', '            if e.n > 0:\n', AUDIO),
    ("a streak never ends", AUDIO_SRC,
     '                if tick - _audio.streak_t > 90 or tick < _audio.streak_t:\n                    _audio.streak is 0\n',
     "", AUDIO),
    ("a sting sounds like a lunge", AUDIO_SRC, 'e.what == "lunge" and e.kind == JELLY', 'e.what == "lunge" and e.kind == 99', AUDIO),
    ("no pause between two of the same", AUDIO_SRC, "if before == null or tick < before or tick - before >= s[1]:", "if true:", AUDIO),
    ("the heart beats for a grazer", AUDIO_SRC, "h.state <= LUNGE and h.small == 0:", "h.state <= LUNGE:", AUDIO),
    ("the heart beats the same near and far", AUDIO_SRC, "local level is 1.0 - (d - 2.0) / 9.0", "local level is 0.5", AUDIO),
    ("an event asks for a sound that is not there", AUDIO_SRC, '"poisoned": ["poison"', '"poisoned": ["posion"', AUDIO),
    ('a rescue sounds like any bite', AUDIO_SRC, 'e.what == "tail_bitten" and e.saved == 1:', 'e.what == "tail_bitten" and e.saved == 9:', AUDIO),
    ('every tail she bites sounds like a rescue', AUDIO_SRC, 'e.what == "tail_bitten" and e.saved == 1:', 'e.what == "tail_bitten":', AUDIO),
    ('a ring that grows back is not heard', AUDIO_SRC, '"ring_back": ["mend", 60, ""]', '"ring_back": ["mend", 60, "me"]', AUDIO),
    ('she is stung and you hear it', AUDIO_SRC, '"stung": ["zap", 10, "me"]', '"stung": ["zap", 10, "near"]', AUDIO),
]
