"""Faults in the tools themselves: a tool that breaks, or answers without looking.

make faults plants each in a copy and demands that test_tools.eigs goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

START = '"$EIGENSCRIPT" test_tools.eigs start'
ANSWERS = '"$EIGENSCRIPT" test_tools.eigs answers'
BESIDE = '"$EIGENSCRIPT" test_tools.eigs beside'
WISHES = '"$EIGENSCRIPT" test_tools.eigs wishes'
READING = '"$EIGENSCRIPT" test_reading.eigs novice 97101'

FAULTS = [
    ("a tool calls what the game no longer has", "src/pilots.eigs", "define new_pilot(", "define make_pilot(", START),
    ("what_if runs the game unchanged", "tools/what_if.eigs", "write_text of [path, r[0]]", "write_text of [path, text]", ANSWERS),
    ("what_if copies the game to wherever it may", "tools/what_if.eigs", "if made[0] != 0 or not (file_exists of dir):", "if false:", ANSWERS),
    ("same_runs looks at nothing", "tools/same_runs.eigs", "if g.tick % 10 == 0:", "if g.tick < 0:", ANSWERS),
    ("a misspelt option is taken", "tools/options.eigs", "not (has_key of [o, name]) or ", "", ANSWERS),
    ("the bite that kills you is in no water", "tools/playtest.eigs", "you_in of [game.events, game]", "game.me.id", ANSWERS),
    ("what your daughters do is called yours", "tools/lessons.eigs", "dict_set of [swim, id, notes[id]]", "dict_set of [swim, id, notes.player]", BESIDE),
    ("a script's daughters know everything from the start", "tools/playtest.eigs", '"kin": "taught"', '"kin": "on"', ANSWERS),
    ("a mind has to teach daughters of its own kind", "tools/playtest.eigs", 'if o.kin == "taught" and (has_key of [SKILLS, name]):', 'if o.kin == "taught":', ANSWERS),
    ("a new tool that nobody starts", "test_tools.eigs", '["bake_art", "icon_dash"], "1 pictures in"', '["sounds", "wavs", "bite"], "1 sounds in wavs"', START),
    ("the table of wishes is measured alone, whatever was asked for", "tools/lessons.eigs", "                if beside == 1:\n", "                if false:\n", WISHES),
    ("every hint counts as read", "tools/reader.eigs", "                elif up.pictures >= up.needs:\n", "                elif true:\n", READING),
    ("whoever takes over has the bar of before", "tools/playtest.eigs", 'append of [by.heirs, f"{round of game.me.bar}"]', 'append of [by.heirs, "100"]', ANSWERS),
    ("the gifts of a daughter are not counted", "tools/playtest.eigs", 'by.gifts is by.gifts + 1', 'by.gifts is by.gifts', ANSWERS),
    ("the tails that you bite are counted for her as well", "tools/playtest.eigs", 'elif e.what == "tail_bitten" and e.who != you:', 'elif e.what == "tail_bitten":', ANSWERS),
    ("the tails that she bites are not counted", "tools/playtest.eigs", 'by.kin_bites is by.kin_bites + 1', 'by.kin_bites is by.kin_bites', ANSWERS),
    ("a daughter counts as seen wherever she is", "tools/playtest.eigs", 'by.kin_seen is by.kin_seen + (_you_see of [game, k])', 'by.kin_seen is by.kin_seen + 1', ANSWERS),
]
