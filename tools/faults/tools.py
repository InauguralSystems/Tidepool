"""Faults in the tools themselves: a tool that breaks, or answers without looking.

make faults plants each in a copy and demands that test_tools.eigs goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

TOOLS = '"$EIGENSCRIPT" test_tools.eigs'

FAULTS = [
    ("a tool calls what the game no longer has", "src/pilots.eigs", "define new_pilot(", "define make_pilot(", TOOLS),
    ("what_if runs the game unchanged", "tools/what_if.eigs", "write_text of [path, r[0]]", "write_text of [path, text]", TOOLS),
    ("same_runs looks at nothing", "tools/same_runs.eigs", "if g.tick % 10 == 0:", "if g.tick < 0:", TOOLS),
    ("a misspelt option is taken", "tools/options.eigs", "not (has_key of [o, name]) or ", "", TOOLS),
    ("the bite that kills you is in no water", "tools/playtest.eigs", "you_in of [game.events, game]", "game.me.id", TOOLS),
    ("what your daughters do is called yours", "tools/lessons.eigs", "dict_set of [swim, id, notes[id]]", "dict_set of [swim, id, notes.player]", TOOLS),
    ("a script's daughters know everything from the start", "tools/playtest.eigs", '"kin": "taught"', '"kin": "on"', TOOLS),
    ("a mind has to teach daughters of its own kind", "tools/playtest.eigs", 'if o.kin == "taught" and (has_key of [SKILLS, name]):', 'if o.kin == "taught":', TOOLS),
    ("a new tool that nobody starts", "test_tools.eigs", '["bake_art", "icon_dash"], "1 pictures in"', '["sounds", "wavs", "bite"], "1 sounds in wavs"', TOOLS),
]
