"""Faults in what a mind sees and does, in learning from the player, and in breeding.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

MIND = '"$EIGENSCRIPT" test_mind.eigs'
HABITS = '"$EIGENSCRIPT" test_habits.eigs'
RECORD_TEST = '"$EIGENSCRIPT" test_record.eigs'

MIND_SRC = "src/mind.eigs"
LINE = "src/habits.eigs"

FAULTS = [
    ("straight on forgets one axis", MIND_SRC, "WAY_X[k] * ca + WAY_Y[k] * sa", "WAY_X[k] * ca", MIND),
    ("behind is beside", MIND_SRC, "x[((k + 8) % WAYS) * SENSES + S_HUNTER]", "x[((k + 4) % 7) * SENSES + S_HUNTER]", MIND),
    ("the lane is read mirrored", MIND_SRC, "local aside is py * fx - px * fy", "local aside is py * fx + px * fy", MIND),
    ("names are not checked", MIND_SRC, 'if (len of words) < 3 or (join of [words[2:], " "]) != SENSE_NAMES[i]:', "if (len of words) < 3:", MIND),
    ("dash column lost in text", MIND_SRC, "w[i * 2 + 1] is num of words[1]", "w[i * 2 + 1] is 0.0", MIND),
    ("it goes the other way", MIND_SRC, "c.wx is cos of (a * WAY_ARC)", "c.wx is 0.0 - (cos of (a * WAY_ARC))", MIND),
    ("the tail is sensed when it is too late", MIND_SRC, "            if can_reach_tail of [h, far]:\n", "            if true:\n", MIND),
    ("a grazer eaten is not counted", LINE, "            _chance of [line, HUNTS, 1]\n", "", HABITS),
    ("a grazer left alone is not counted", LINE, "GRAZER_LEFT is 120", "GRAZER_LEFT is 100000", HABITS),
    ("a tail bitten is not counted", LINE, "                _chance of [line, BITES, 1]\n", "", HABITS),
    ("a tail left alone is not counted", LINE, "            _chance of [line, BITES, 0]\n", "", HABITS),
    ("a tail that somebody else bit was left by you", LINE, '                dict_remove of [now.tails, f"{e.n}"]\n', "                now.near is now.near\n", HABITS),
    ("a tail too far off was left by you", LINE, "if far < TAIL_NEAR and (can_reach_tail of [h, far]):", "if far < 99.0:", HABITS),
    ("whoever fights the leviathan teaches", LINE, "    if c.active == 0 or game.water == BOSS_WATER:\n", "    if c.active == 0:\n", HABITS),
    ("grazers count while a tail is in reach", LINE, "    if (len of (keys of now.tails)) == 0:\n", "    if true:\n", HABITS),
    ("it learns in a fright", LINE, "        if calm:\n            _saw_chances", "        if true:\n            _saw_chances", HABITS),
    ("whoever lies still teaches", LINE, "    if c.thr <= 0.0 or (game", "    if (game", HABITS),
    ("a daughter who takes over is blamed for you", LINE, "    if line.now.id != c.id or line", "    if line", HABITS),
    ("it never forgets", LINE, "KEEP is 0.95", "KEEP is 1.0", HABITS),
    ("a glimpse is a habit", LINE, "SEEN_ENOUGH is 3.0", "SEEN_ENOUGH is 0.5", HABITS),
    ("a dash is only seen in one tick of six", LINE,
     "    local dashes is c.dash == 1 and (can_dash of c) == 1\n", "    local dashes is c.dash == 1 and game.tick % THINK_EVERY == 0\n", HABITS),
    ("a flight is a dash at food", LINE, "    if dashes and calm:\n", "    if dashes:\n", HABITS),
    ("whoever cannot dash saves her dashes", LINE, "            elif (can_dash of c) == 1:\n", "            else:\n", HABITS),
    ("whoever was bred to dash always will", LINE, "            line.own[q[0] * 2 + 1] is (min of [bred, back]) - bred\n", "            line.own[q[0] * 2 + 1] is 0.0\n", HABITS),
    ("she dashes only when it is too late to matter", LINE, "DASH_FROM is 2.0", "DASH_FROM is 0.5", HABITS),
    ("she dashes at whatever she sees", LINE, "DASH_FROM is 2.0", "DASH_FROM is 5.0", HABITS),
    ("one dash in five is a habit", LINE, "DASH_HALF is 0.5", "DASH_HALF is 0.2", HABITS),
    ("she is born wanting grazers", LINE, "    born[S_PREY * 2] is 0.0\n", "", HABITS),
    ("she is born wanting tails", LINE, "    born[S_TAIL * 2] is 0.0\n", "", HABITS),
    ("she never wants more than she was born with", LINE, "    line.own[q * 2] is wish * line.w[q * 2]\n", "    line.own[q * 2] is 0.0\n", HABITS),
    ("whoever takes half of them wants them all", LINE, "            return t[i][0] + (t[i + 1][0] - t[i][0]) *", "            return 1.0 + 0.0 *", HABITS),
    ("the table is not that of the mind that ships", LINE, "        [[0.0, 0.35], [0.1, 0.39]", "        [[0.0, 0.11], [0.1, 0.39]", HABITS),
    ("the daughter of a gentle player goes hungry", LINE, "GREEN_MORE is 6.0", "GREEN_MORE is 1.0", HABITS),
    ("and does not find the next bloom", LINE, "BLOOM_MORE is 2.0", "BLOOM_MORE is 1.0", HABITS),
    ("whoever hunts is as hungry for green", LINE, "(GREEN_MORE - 1.0) * (1.0 - wish)", "(GREEN_MORE - 1.0)", HABITS),
    ("and for the next bloom", LINE, "(BLOOM_MORE - 1.0) * (1.0 - wish)", "(BLOOM_MORE - 1.0)", HABITS),
    ("what green she eats is called yours", MIND_SRC, "matmul of [x, add of [w, multiply of [mind.young, calm]]]", "matmul of [x, w]", HABITS),
    ("it says the opposite of what it saw", LINE, "            if much < TRAITS_FROM[i][0]:\n", "            if much > 0.75:\n", HABITS),
    ("it tells how far you moved her, not what you did", LINE, "            local much is line.took[i] / line.had[i]\n", "            local much is line.took[i] / line.had[i]\n            if i < DASHES:\n                local t is TAKES[0][i]\n                much is (much - t[0][1]) / (t[(len of t) - 1][1] - t[0][1])\n", HABITS),
    ("nobody is ever in a hurry", LINE, "        elif line.filled[0] < HURRIED:\n", "        elif line.filled[0] < 0.1:\n", HABITS),
    ("a line with odd numbers is believed", LINE, "        if v < 0.0 or v > 1e9:\n            return false\n", "", RECORD_TEST),
    ("the leviathan's tail is a matter of taste", MIND_SRC, "    if game.water == BOSS_WATER:\n", "    if game.water > BOSS_WATER:\n", HABITS),
    ("a meal draws her along a lane", MIND_SRC, "mind.felt is add of [w, multiply of [own, calm]]", "mind.felt is add of [w, own]", HABITS),
    ("the brain that was bred has to learn it all again", LINE, "    line.born is w\n    line.own is null\n", "    line.own is null\n", HABITS),
    ("it divides whenever it was born to", LINE, "            line.own[S_DIVIDE * 2 + i] is waits - line.w[S_DIVIDE * 2 + i]\n", "            line.own[S_DIVIDE * 2 + i] is 0.0\n", HABITS),
    ("a line that waits divides just before it is full", LINE, "            if _fills_up of [line, i]:\n                waits is 1.0\n", "", HABITS),
    ("a trained mind does not learn to wait", LINE, "is waits - line.w[S_DIVIDE * 2 + i]\n", "is waits - (_born_filled of line)[i]\n", HABITS),
    ("a line is said to wait and does not", LINE, "        if _fills_up of [line, 0]:\n", "        if line.filled[0] > 0.75:\n", HABITS),
    ("the mind does not ask the line when to divide", MIND_SRC, "            from_ is [from_[i] + mind.own[S_DIVIDE * 2 + i] for i in range of 2]\n", "            from_ is from_\n", HABITS),
    ("dividing out of a lane becomes a habit", LINE, "    if (calm_of of (sense of [game, c])) < 0.5:\n        i is 1\n", "", HABITS),
    ("E too soon counts as dividing", LINE, "    if c.divide == 1 and (may_divide of [game, c]) == 1:\n        _saw", "    if c.divide == 1:\n        _saw", HABITS),
    ("once is a habit", LINE, "    if line.divided[0] > 2:\n", "    if line.divided[0] > 0:\n", HABITS),
    ("it never forgets what you once liked to grow", LINE, "    line.grew is [v * 0.9 for v in line.grew]\n", "", HABITS),
    ("whatever she does is called yours", LINE, "            if game.tick - yours[q * 2] <= YOURS_LASTS:\n", "            if true:\n", HABITS),
    ("she would have gone there anyway", MIND_SRC, "    if off > 1 and off < WAYS - 1:\n", "    if true:\n", HABITS),
    ("a dash of her own is called yours", MIND_SRC, "    if c.dash == 1 and young[best * 2 + 1] <= 0.0:\n", "    if c.dash == 1:\n", HABITS),
    ("more taken than there was is believed", LINE, "        if kept.took[i] < 0.0 or kept.took[i] > kept.had[i]:\n            return line\n", "        local fine is 1\n", HABITS),
    ("it takes a ring for a lane", MIND_SRC,
     "if h.spec.ring > 0.0 and (is_open of h) == 1:",
     "if h.spec.ring > 99.0 and (is_open of h) == 1:", MIND),
    ("it thinks once a second", MIND_SRC, 'THINK_EVERY is 6\n', 'THINK_EVERY is 60\n', MIND),
    ("it never dashes", MIND_SRC, '        c.dash is 1\n    if own', '        c.dash is 0\n    if own', MIND),
]
