"""Faults in the tools themselves: a tool that breaks, or answers without looking.

make faults plants each in a copy and demands that test_tools.eigs goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

START = '"$EIGENSCRIPT" test_tools.eigs start'
ANSWERS = '"$EIGENSCRIPT" test_tools.eigs answers'
BESIDE = '"$EIGENSCRIPT" test_tools.eigs beside'
WISHES = '"$EIGENSCRIPT" test_tools.eigs wishes'
JUDGE = '"$EIGENSCRIPT" test_tools.eigs judge'
TRAINER = '"$EIGENSCRIPT" test_tools.eigs trainer'
EVOLVE = '"$EIGENSCRIPT" test_evolve.eigs'
READING = '"$EIGENSCRIPT" test_reading.eigs novice 97101'
GATES = '"$EIGENSCRIPT" test_tools.eigs gates'
PROGRAM = '"$EIGENSCRIPT" test_tools.eigs program'
COMMANDS = '"$EIGENSCRIPT" test_commands.eigs'

FAULTS = [
    ("a tool calls what the game no longer has", "src/pilots.eigs", "define new_pilot(", "define make_pilot(", START),
    ("same_runs looks at nothing", "tools/same_runs.eigs", "if g.tick % 10 == 0:", "if g.tick < 0:", ANSWERS),
    ("a misspelt option is taken", "tools/options.eigs", "not (has_key of [o, name]) or ", "", ANSWERS),
    ("the bite that kills you is in no water", "tools/playtest.eigs", "you_in of [game.events, game]", "game.me.id", ANSWERS),
    ("what your daughters do is called yours", "tools/lessons.eigs", "dict_set of [swim, id, notes[id]]", "dict_set of [swim, id, notes.player]", BESIDE),
    ("a script's daughters know everything from the start", "tools/playtest.eigs", '"kin": "taught"', '"kin": "on"', ANSWERS),
    ("a mind has to teach daughters of its own kind", "tools/playtest.eigs", 'if o.kin == "taught" and (has_key of [SKILLS, name]):', 'if o.kin == "taught":', ANSWERS),
    ("a new tool that nobody starts", "test_tools.eigs", '["bake_art", "icon_dash"], "1 pictures in"', '["sounds", "wavs", "bite"], "1 sounds in wavs"', START),
    ("every hint counts as read", "tools/reader.eigs", "                elif up.pictures >= up.needs:\n", "                elif true:\n", READING),
    ("whoever takes over has the bar of before", "tools/playtest.eigs", 'append of [by.heirs, f"{round of game.me.bar}"]', 'append of [by.heirs, "100"]', ANSWERS),
    ("the gifts of a daughter are not counted", "tools/playtest.eigs", 'by.gifts is by.gifts + 1', 'by.gifts is by.gifts', ANSWERS),
    ("the tails that you bite are counted for her as well", "tools/playtest.eigs", 'elif e.what == "tail_bitten" and e.who != you:', 'elif e.what == "tail_bitten":', ANSWERS),
    ("the tails that she bites are not counted", "tools/playtest.eigs", 'by.kin_bites is by.kin_bites + 1', 'by.kin_bites is by.kin_bites', ANSWERS),
    ("a daughter counts as seen wherever she is", "tools/playtest.eigs", 'by.kin_seen is by.kin_seen + (_you_see of [game, k])', 'by.kin_seen is by.kin_seen + 1', ANSWERS),
    ("any mind passes", "eval_policy.eigs", 'if total - off > ALL_LEAST and worst >= ONE_LEAST and rate >= TAILS_LEAST:', 'if total - off >= -1000.0:', JUDGE),
    ("one good mind of two is enough", "eval_policy.eigs", 'return passed == (len of names)', 'return passed > 0', JUDGE),
    ("the mind is judged against itself", "eval_policy.eigs", '                    fly is (game, c) => script_pilot of [game, c, p]\n', '                    local m is new_mind_of of minds[0]\n                    fly is (game, c) => mind_pilot of [game, c, m]\n', JUDGE),
    ('the trainer climbs downhill', "tools/evolve.eigs", 'c.at[j] is c.at[j] + c.rate', 'c.at[j] is c.at[j] - c.rate', EVOLVE),
    ('backwards is not the mirror of forwards', "tools/evolve.eigs", 'out[j] is at[j] + by * stride[j] * change[j]', 'out[j] is at[j] + (abs of by) * stride[j] * change[j]', EVOLVE),
    ('one lucky life counts more than all the others', "tools/evolve.eigs", 'out[i] is 1.73 * place / n\n', 'out[i] is abs of gains[i]\n', EVOLVE),
    ('a stride lengthens the tries and not the steps', "tools/evolve.eigs", 'c.rate * c.stride[j] *', 'c.rate *', EVOLVE),
    ('whoever counts takes another change than whoever tried', "tools/evolve.eigs", 'change_of of [floor of rows[i][0], n]', 'change_of of [(floor of rows[i][0]) + 1, n]', EVOLVE),
    ('the first litter always goes on', "train.eigs", 'if litter == 0 or grown.worth > best.worth:', 'if litter == 0:', TRAINER),
    ('all litters are the same one', "train.eigs", 'born.litter * LITTER_APART + born.steps + step', 'born.steps + step', TRAINER),
    ('the numbers of a mind never move', "train.eigs", '        w is mind_with of [w, free, c.at]\n', '', TRAINER),
    ('a bred mind cannot go on without a first school', "train.eigs", 'elif o.steps < 0 or', 'elif o.steps < 1 or', TRAINER),
    ('same_runs does not hear what happens', "tools/same_runs.eigs", 'mark.n is mixed of [mark.n, json_encode of e]', 'mark.n is mixed of [mark.n, ""]', ANSWERS),
    ('a fraction is cut to a whole number', "tools/options.eigs", 'if v != (floor of v):', 'if false:', ANSWERS),
    ('a missing folder is found out after the work', "tools/options.eigs", 'WRITTEN is ["out", "log"]', 'WRITTEN is []', ANSWERS),
    ('a limit for frames that nobody paints', "tools/cost.eigs", 'if o.limit != "" and o.window == "":', 'if false:', ANSWERS),
    ('hints does not say how many were too short', "tools/hints.eigs", 'too short: {len of [r for r in rows if r.pictures < r.needs]}', 'too short: {0}', ANSWERS),
    ('dodge_window names the lock instead of the aim', "tools/dodge_window.eigs", 'f"{s.windup - s.lock}"', 'f"{s.lock}"', START),
    ('without a screen the game plays unseen', "src/draw.eigs", 'define no_screen() as:\n', 'define no_screen() as:\n    return 0\n', PROGRAM),
    ('--batch alone opens a window', "tidepool.eigs", 'if cli.batch > 0 and cli.demo == 0:', 'if false:', PROGRAM),
    ('lint is content with a linter that says nothing', "tools/lint.sh", '[ $left -gt 1 ] || [ -z "$said" ]', '[ $left -gt 1 ]', GATES),
    ('a test may make the runtime record every assignment', "tools/test.sh", "grep -q '^obs-gate: observed ' <<<\"$gate\"", "false", GATES),
    ('lint is content with a linter that dies', "tools/lint.sh", '[ $left -gt 1 ] || [ -z "$said" ]', '[ -z "$said" ]', GATES),
    ('a dump always has four bytes a pixel', "tools/xwd2png.py", 'size = bits // 8', 'size = 4', GATES),
    ('some of the programs of the judge have nothing to do', "eval_policy.eigs", 'range of (min of [o.procs, o.pools * WATERS])', 'range of o.procs', JUDGE),
    ('a document shows an option that is gone', "CLAUDE.md", 'make hints HINTS="--pilot novice"', 'make hints HINTS="--player novice"', COMMANDS),
    ('an example of what_if finds no such number', ".claude/skills/see-and-measure/SKILL.md", '\'s@"tired": 132@', '\'s@"tired": 106@', COMMANDS),
    ('a tool does not say what it takes', "tools/hints.eigs", '{"pilot": "novice", ', '{"pilot": "novice", "depth": 0, ', COMMANDS),
    ('a mind is judged with better hands than it is said to have', "eval_policy.eigs", '                    if o.hands != "":\n', '                    if o.hands == "nobody":\n', JUDGE),
    ('and plays with them', "tools/playtest.eigs", '        if o.hands != "":\n            fly is', '        if o.hands == "nobody":\n            fly is', ANSWERS),
    ('every wish is measured as the same one', "tools/lessons.eigs", '                line_wants of [line, habit, q[0]]\n', '                line_wants of [line, habit, MIDDLE]\n', WISHES),
    ('daughters learn while a wish is measured', "tools/lessons.eigs", 'depth, seconds, line, 0])[1]', 'depth, seconds, line, 1])[1]', WISHES),
]
