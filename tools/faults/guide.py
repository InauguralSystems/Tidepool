"""Faults in the hints: what a new player is told, when, and for how long.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

GUIDE_TEST = '"$EIGENSCRIPT" test_guide.eigs'
# whole runs, played with nothing but what the game has said
KEYS = '"$EIGENSCRIPT" test_hands.eigs keys'
MOUSE = '"$EIGENSCRIPT" test_hands.eigs mouse'
READING = '"$EIGENSCRIPT" test_reading.eigs novice 97101'

GUIDE = "src/guide.eigs"
APP_SRC = "src/app.eigs"

FAULTS = [
    ('a sentence flickers with what it is about', GUIDE, '    return g.brief and not (_guide_applies of [guide, game, g])\n', '    return not (_guide_applies of [guide, game, g])\n', GUIDE_TEST),
    ('what is over is still said', GUIDE, '    return g.brief and not (_guide_applies of [guide, game, g])\n', '    return false\n', GUIDE_TEST),
    ('what is said of one kind stays when another opens its mouth at you', GUIDE, '            if h.kind != g.kind and (_opens_at_you of [game, h]):\n', '            if h.kind == LEVIATHAN:\n', GUIDE_TEST),
    ('a sentence cannot be interrupted', GUIDE, '        if g.press > presses and (', '        if presses < 0 and (', GUIDE_TEST),
    ('every sentence interrupts the one before', GUIDE, '        if g.press > presses and (', '        if g.press >= presses and (', GUIDE_TEST),
    ('what can wait does not wait', GUIDE, '(g.press > WAITS or guide.silent >= GUIDE_REST):', 'true:', GUIDE_TEST),
    ('a tail waits for a moment of silence', GUIDE, '(g.press > WAITS or guide.silent >= GUIDE_REST):', '(g.press > SOFT or guide.silent >= GUIDE_REST):', GUIDE_TEST),
    ('what was pushed aside counts as read', GUIDE, '    guide.now is g.id\n    guide.held is 0\n', '    if guide.now != "":\n        _guide_ends of [guide, _by_id[guide.now], 1]\n    guide.now is g.id\n    guide.held is 0\n', GUIDE_TEST),
    ('what was cut short counts as read', GUIDE, '            _guide_ends of [guide, g, 0]\n        else:\n', '            _guide_ends of [guide, g, 1]\n        else:\n', GUIDE_TEST),
    ('a sentence is gone before it is read', GUIDE, 'READ_WORD is 15\n', 'READ_WORD is 9\n', GUIDE_TEST),
    ('a sentence stays long after it is read', GUIDE, '        elif guide.held >= guide.need:\n', '        elif guide.held >= guide.need + 60:\n', GUIDE_TEST),
    ('a sentence is begun though it cannot be finished', GUIDE, '    return (_is_near of [game, h, far]) and (_pictures_left of [guide, g.id, h]) >= (_need of [guide, g])\n', '    return _is_near of [game, h, far]\n', GUIDE_TEST),
    ('it says everything again in full', GUIDE, '    return g.short != "" and guide.read[g.id] != null\n', '    return false\n', GUIDE_TEST),
    ('it is short before you have read it once', GUIDE, '    return g.short != "" and guide.read[g.id] != null\n', '    return g.short != ""\n', GUIDE_TEST),
    ('the same is said twice in a row', GUIDE, 'GUIDE_AGAIN is 600\n', 'GUIDE_AGAIN is 0\n', GUIDE_TEST),
    ('doing it teaches nothing', GUIDE, '                guide_learned of [guide, "tail"]\n', '', GUIDE_TEST),
    ('doing it is not seen', GUIDE, '        if guide.now == id:\n            guide.done is DONE_LASTS\n', '        if guide.now == id:\n            guide.done is 1\n', GUIDE_TEST),
    ('what your daughter does teaches you', GUIDE, '        elif w == "tail_bitten":\n            if e.who == me:\n', '        elif w == "tail_bitten":\n            if e.who > 0:\n', GUIDE_TEST),
    ('a hunter that your daughter has bitten is an old friend', GUIDE, '        if g.id == "again" and not (has_key of [guide.bitten, f"{h.id}"]):\n            return false\n', '', GUIDE_TEST),
    ('one lunge missed is enough', GUIDE, 'MISSED_TWICE is 2\n', 'MISSED_TWICE is 1\n', GUIDE_TEST),
    ('a full bar is learned by dividing sooner', GUIDE, '            if game.grows == 2:\n', '            if game.grows > 0:\n', GUIDE_TEST),
    ('what has not been done is learned in the end', GUIDE, ' >= g.reads and not g.deed:\n', ' >= g.reads:\n', GUIDE_TEST),
    ('a sentence is said for ever', GUIDE, '    return n == null or n < g.reads\n', '    return true\n', GUIDE_TEST),
    ('the next run does not begin anew', GUIDE, '    guide.read is {}\n', '    if not (has_key of [guide, "read"]):\n        guide.read is {}\n', GUIDE_TEST),
    ('your daughter is told what befell you', GUIDE, '            guide.hurt is 0\n            guide.low is 0\n            if guide.now', '            if guide.now', GUIDE_TEST),
    ('a lancer gets the words for the others', GUIDE, '    if h.kind == LANCER:\n        return "lead"\n', '', GUIDE_TEST),
    ('a full bar gets the words of a short one', GUIDE, '        return me.full == 1 and (may_divide', '        return false and (may_divide', GUIDE_TEST),
    ('a low bar is told of again and again', GUIDE, '    elif guide.low == -1:\n', '    elif guide.low <= 0:\n', GUIDE_TEST),
    ('what nobody could hear is answered later', GUIDE, '    # what nobody can hear just now is not answered later\n    guide.asked is ""\n', '', GUIDE_TEST),
    ('slow motion keeps a sentence longer', APP_SRC, '        seen_for is 3\n', '        seen_for is 1\n', GUIDE_TEST),
    ('the pool never waits for a reader', GUIDE, '            if (_count of [guide.slowed, id, 1]) <= SLOW_TIMES:\n                guide.slow is SLOW_SHOW\n', '            if (_count of [guide.slowed, id, 1]) <= SLOW_TIMES:\n                guide.slow is 0\n', GUIDE_TEST),
    ('the pool waits every time', GUIDE, '            if (_count of [guide.slowed, id, 1]) <= SLOW_TIMES:\n', '            if true:\n', GUIDE_TEST),
    ('the pool waits for whoever knows a lunge', GUIDE, ' and (id != "lunge" or guide.count["missed"] == null):', ':', GUIDE_TEST),
    ('the first lunge you see is over in a moment', GUIDE, '(_count of [guide.slowed, kind, 1]) == 1:\n            guide.slow is SLOW_SHOW\n', '(_count of [guide.slowed, kind, 1]) == 1:\n            guide.slow is 0\n', GUIDE_TEST),
    ('a soft tail is over before you know what it is', GUIDE, '            return SLOW_TAIL\n', '            return 0\n', GUIDE_TEST),
    ('the pool waits at every tail', GUIDE, '        if before == null or before < SLOW_TIMES:\n', '        if true:\n', GUIDE_TEST),
    ('whoever swims with the mouse is told of keys', GUIDE, '    if hand == "mouse":\n', '    if hand == "none":\n', GUIDE_TEST),
    ('the pause forgets what was said before the last sentence', GUIDE, '        append of [guide.log, last[0]]\n', '        guide.log is guide.log\n', GUIDE_TEST),
    ('a beginner is not told how to divide', GUIDE, '    if id == "sweep":\n        return game.sweep != null\n', '    if id == "full" or id == "divide":\n        return false\n    if id == "sweep":\n        return game.sweep != null\n', KEYS),
    ('a beginner is not told about the tail', GUIDE, '        if h.state != TIRED or h.kind == LEVIATHAN:\n            return false\n', '        return false\n', MOUSE),
    ('in a whole run most sentences are cut short', GUIDE, '        elif _guide_is_over of [guide, game, g]:\n', '        elif guide.held > 40 or (_guide_is_over of [guide, game, g]):\n', READING),
    ('whoever has eaten is told to eat until it is cut off', GUIDE, '            guide.done is DONE_LASTS\n    elif guide.low == -1:\n', '            guide.done is 0\n    elif guide.low == -1:\n', GUIDE_TEST),
]
