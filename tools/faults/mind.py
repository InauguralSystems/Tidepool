"""Faults in what a mind sees and does, in learning from the player, and in breeding.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

MIND = '"$EIGENSCRIPT" test_mind.eigs'

MIND_SRC = "src/mind.eigs"
HABITS = "src/habits.eigs"

FAULTS = [
    ("straight on forgets one axis", MIND_SRC, "WAY_X[k] * ca + WAY_Y[k] * sa", "WAY_X[k] * ca", MIND),
    ("behind is beside", MIND_SRC, "x[((k + 8) % WAYS) * SENSES + S_HUNTER]", "x[((k + 4) % 7) * SENSES + S_HUNTER]", MIND),
    ("the lane is read mirrored", MIND_SRC, "local aside is py * fx - px * fy", "local aside is py * fx + px * fy", MIND),
    ("names are not checked", MIND_SRC, 'if (len of words) < 3 or (join of [words[2:], " "]) != SENSE_NAMES[i]:', "if (len of words) < 3:", MIND),
    ("dash column lost in text", MIND_SRC, "w[i * 2 + 1] is num of words[1]", "w[i * 2 + 1] is 0.0", MIND),
    ("it goes the other way", MIND_SRC, "c.wx is cos of (a * WAY_ARC)", "c.wx is 0.0 - (cos of (a * WAY_ARC))", MIND),
    ("learns backwards", HABITS,
     "line.habits[i] is clamp of [line.habits[i] + pull[i], -1.0, 1.0]",
     "line.habits[i] is clamp of [line.habits[i] - pull[i], -1.0, 1.0]", MIND),
    ("learns in a fright", HABITS, '    local calm is calm_of of x\n    local feel', '    local calm is 1.0\n    local feel', MIND),
    ("never unsure", HABITS, "line.sure is clamp of [line.sure + SURE_RATE", "line.sure is clamp of [line.sure + 0.0 * SURE_RATE", MIND),
    ("no lapse", HABITS, "LAPSE is 0.1", "LAPSE is 0.0", MIND),
    ("evidence of a damaged file is trusted", HABITS,
     '        if kept.proof[i * HABITS + i] < 0.5 * DOUBT:\n            return line\n',
     '        pass_ is 0\n', MIND),
    ("habits do not reach the mind", HABITS, '        line.own[i * 2] is extra[i]\n', '        line.own[i * 2] is 0.0\n', MIND),
    ("it says what nobody showed it", HABITS, " and (now > was) == (line.habits[q[3]] > 0.0) and (_has_seen of [line, q[3]])", "", MIND),
    ("it says the opposite of what it saw", HABITS, " and (now > was) == (line.habits[q[3]] > 0.0)", "", MIND),
    ("what she was born to like stays", HABITS, "    return max of [least * (max of [0.2, w[S_PLANT * 2]]), w[sense_no * 2]]\n", "    return least * (max of [0.2, w[S_PLANT * 2]])\n", MIND),
    ("it says 'more' of whatever has changed", HABITS, "            elif now < was:\n                text is q[5]\n", "", MIND),
    ("it divides whenever it was born to", HABITS, "            line.own[S_DIVIDE * 2 + i] is line.filled[i] - line.w[S_DIVIDE * 2 + i]\n", "            line.own[S_DIVIDE * 2 + i] is 0.0\n", MIND),
    ("the mind does not ask the line when to divide", MIND_SRC, "            from_ is [from_[i] + mind.own[S_DIVIDE * 2 + i] for i in range of 2]\n", "            from_ is from_\n", MIND),
    ("dividing out of a lane becomes a habit", HABITS, "    if (calm_of of (sense of [game, c])) < 0.5:\n        i is 1\n", "", MIND),
    ("E too soon counts as dividing", HABITS, "    if c.divide == 1 and (may_divide of [game, c]) == 1:\n        _saw", "    if c.divide == 1:\n        _saw", MIND),
    ("once is a habit", HABITS, "    if line.divided[0] > 2:\n", "    if line.divided[0] > 0:\n", MIND),
    ("it never forgets what you once liked to grow", HABITS, "    line.grew is [v * 0.9 for v in line.grew]\n", "", MIND),
    ("whatever she does is called yours", HABITS, "            if game.tick - yours[q * 2] <= YOURS_LASTS:\n", "            if true:\n", MIND),
    ("she would have gone there anyway", MIND_SRC, "    if off > 1 and off < WAYS - 1:\n", "    if true:\n", MIND),
    ("a dash of her own is called yours", MIND_SRC, "    if c.dash == 1 and born[best * 2 + 1] <= 0.0:\n", "    if c.dash == 1:\n", MIND),
    ("nobody sees what she leaves alone", MIND_SRC, "                mind.left is cause\n", "                mind.left is -1\n", MIND),
    ("it says what it only guesses", HABITS, "return line.proof[habit * HABITS + habit] > 1.6 * DOUBT", "return true", MIND),
    ("a dash is only seen in one tick of six", HABITS,
     "    if c.dash == 1 and (can_dash of c) == 1:\n", "    if c.dash == 1 and game.tick % THINK_EVERY == 0:\n", MIND),
    ("it takes a ring for a lane", MIND_SRC,
     "if h.spec.ring > 0.0 and (is_open of h) == 1:",
     "if h.spec.ring > 99.0 and (is_open of h) == 1:", MIND),
    ("it thinks once a second", MIND_SRC, 'THINK_EVERY is 6\n', 'THINK_EVERY is 60\n', MIND),
    ("it never dashes", MIND_SRC, '        c.dash is 1\n    if mind.own', '        c.dash is 0\n    if mind.own', MIND),
]
