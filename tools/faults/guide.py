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
HUNTERS = "src/hunters.eigs"

FAULTS = [
    ('nobody is warned of a hunter that has bitten before', HUNTERS, '    h.hit is 0\n', '', GUIDE_TEST),
    ('a sentence flickers with what it is about', GUIDE, '    if not g.brief or (_guide_applies of [guide, game, g]) > 0:\n        return 0\n', '    if (_guide_applies of [guide, game, g]) > 0:\n        return 0\n', GUIDE_TEST),
    ('what is over is still said', GUIDE, '    if not g.brief or (_guide_applies of [guide, game, g]) > 0:\n        return 0\n', '    if true:\n        return 0\n', GUIDE_TEST),
    ('what is said of one kind stays when another opens its mouth at you', GUIDE, '            if h.kind != g.kind and (_opens_at_you of [game, h]):\n', '            if h.kind == LEVIATHAN:\n', GUIDE_TEST),
    ('a sentence cannot be interrupted', GUIDE, '        if g.press > presses and (', '        if presses < 0 and (', GUIDE_TEST),
    ('every sentence interrupts the one before', GUIDE, '        if g.press > presses and (', '        if g.press >= presses and (', GUIDE_TEST),
    ('what can wait does not wait', GUIDE, '(g.press > WAITS or guide.silent >= GUIDE_REST):', 'true:', GUIDE_TEST),
    ('a tail waits for a moment of silence', GUIDE, '(g.press > WAITS or guide.silent >= GUIDE_REST):', '(g.press > SOFT or guide.silent >= GUIDE_REST):', GUIDE_TEST),
    ('what was pushed aside counts as read', GUIDE, '        _guide_ends of [guide, _by_id[guide.now], guide.held >= guide.need or guide.done > 0]\n', '        _guide_ends of [guide, _by_id[guide.now], true]\n', GUIDE_TEST),
    ('what was cut short counts as read', GUIDE, '            return g.press\n        _guide_ends of [guide, g, false]\n', '            return g.press\n        _guide_ends of [guide, g, true]\n', GUIDE_TEST),
    ('a sentence is gone before it is read', GUIDE, 'READ_WORD is 15\n', 'READ_WORD is 9\n', GUIDE_TEST),
    ('a sentence stays long after a slow reader has read it', GUIDE, 'READ_SLOWLY is 24\n', 'READ_SLOWLY is 60\n', GUIDE_TEST),
    ('a sentence is begun though it cannot be finished', GUIDE, '    if g.short != "" and room >= (reading_time of g.short):\n        return 1\n    return 0\n', '    if g.short != "" and room >= (reading_time of g.short):\n        return 1\n    return 2\n', GUIDE_TEST),
    ('it says everything again in full', GUIDE, '    if room >= (reading_time of (in_your_hand of [g.text, guide.hand])) and (g.short == "" or guide.whole[g.id] == null):\n', '    if room >= (reading_time of (in_your_hand of [g.text, guide.hand])):\n', GUIDE_TEST),
    ('it is short before you have read it once', GUIDE, '    if room >= (reading_time of (in_your_hand of [g.text, guide.hand])) and (g.short == "" or guide.whole[g.id] == null):\n', '    if room >= (reading_time of (in_your_hand of [g.text, guide.hand])) and g.short == "":\n', GUIDE_TEST),
    ('the next mouth is met without a word if it opens soon', GUIDE, ' and (g.press != AT_YOU or guide.about[g.id] == game.mouths):\n', ':\n', GUIDE_TEST),
    ('the pool stands still and says nothing', GUIDE, ' and (g.press != AT_YOU or guide.about[g.id] == game.mouths):\n', ':\n', READING),
    ('the same is said twice in a row', GUIDE, 'GUIDE_AGAIN is 600\n', 'GUIDE_AGAIN is 0\n', GUIDE_TEST),
    ('doing it teaches nothing', GUIDE, '                guide_learned of [guide, "tail"]\n', '', GUIDE_TEST),
    ('doing it is not seen', GUIDE, '        if guide.now == id:\n            guide.done is DONE_LASTS\n', '        if guide.now == id:\n            guide.done is 1\n', GUIDE_TEST),
    ('what your daughter does teaches you', GUIDE, '        elif w == "tail_bitten":\n            if e.who == me:\n', '        elif w == "tail_bitten":\n            if e.who > 0:\n', GUIDE_TEST),
    ('a hunter that your daughter has bitten is an old friend', GUIDE, '        if g.id == "again" and not (has_key of [guide.bitten, f"{h.id}"]):\n            return 0\n', '', GUIDE_TEST),
    ('one lunge missed is enough', GUIDE, 'SAVED_TWICE is 2\n', 'SAVED_TWICE is 1\n', GUIDE_TEST),
    ('a full bar is learned by dividing sooner', GUIDE, '            if game.grows == 2:\n', '            if game.grows > 0:\n', GUIDE_TEST),
    ('what has not been done is learned in the end', GUIDE, ' >= g.reads and not g.deed:\n', ' >= g.reads:\n', GUIDE_TEST),
    ('a sentence is said for ever', GUIDE, '    return n == null or n < g.reads\n', '    return true\n', GUIDE_TEST),
    ('the next run does not begin anew', GUIDE, '    guide.read is {}\n', '    if not (has_key of [guide, "read"]):\n        guide.read is {}\n', GUIDE_TEST),
    ('your daughter is told what befell you', GUIDE, '            guide.hurt is 0\n            guide.low is 0\n            guide.slow is 0\n', '            guide.slow is 0\n', GUIDE_TEST),
    ('a lancer gets the words for the others', GUIDE, '    if h.kind == LANCER:\n        return "lead"\n', '', GUIDE_TEST),
    ('a full bar gets the words of a short one', GUIDE, '        return me.full == 1 and (may_divide', '        return false and (may_divide', GUIDE_TEST),
    ('a low bar is told of again and again', GUIDE, '    elif guide.low == -1:\n', '    elif guide.low <= 0:\n', GUIDE_TEST),
    ('what nobody could hear is answered later', GUIDE, '    # what nobody can hear just now is not answered later\n    guide.asked is ""\n', '', GUIDE_TEST),
    ('slow motion keeps a sentence longer', APP_SRC, '        seen_for is 3\n', '        seen_for is 1\n', GUIDE_TEST),
    ('a ring closes as fast the first time as ever', GUIDE, '            if (_count of [guide.slowed, id, 1]) <= SLOW_TIMES:\n                guide.slow is SLOW_SHOW\n', '            if (_count of [guide.slowed, id, 1]) <= SLOW_TIMES:\n                guide.slow is 0\n', GUIDE_TEST),
    ('the pool waits every time', GUIDE, '            if (_count of [guide.slowed, id, 1]) <= SLOW_TIMES:\n', '            if true:\n', GUIDE_TEST),
    ('the pool waits for whoever knows a lunge', GUIDE, ' and (id != "lunge" or guide.count["saved"] == null):\n            if (_count of [guide.slowed', ':\n            if (_count of [guide.slowed', GUIDE_TEST),
    ('the first lunge you see is over in a moment', GUIDE, '(_count of [guide.slowed, kind, 1]) == 1:\n            guide.slow is SLOW_SHOW\n', '(_count of [guide.slowed, kind, 1]) == 1:\n            guide.slow is 0\n', GUIDE_TEST),
    ('a soft tail is over before you know what it is', GUIDE, '            return SLOW_TAIL\n', '            return 0\n', GUIDE_TEST),
    ('the pool waits at every tail', GUIDE, '        if before == null or before < SLOW_TIMES:\n', '        if true:\n', GUIDE_TEST),
    ('whoever swims with the mouse is told of keys', GUIDE, '    if hand == "mouse":\n', '    if hand == "none":\n', GUIDE_TEST),
    ('the pause forgets what was said before the last sentence', GUIDE, '        append of [guide.log, last[0]]\n', '        guide.log is guide.log\n', GUIDE_TEST),
    ('a beginner is not told how to divide', GUIDE, '    if id == "full":\n', '    if id == "full" or id == "divide":\n        return false\n    if id == "full":\n', KEYS),
    ('a beginner is not told about the tail', GUIDE, '        if h.state != TIRED or h.kind == LEVIATHAN:\n            return 0\n', '        return 0\n', MOUSE),
    ('in a whole run a sentence goes as soon as a quick reader is done', GUIDE, '    if over == 1 or guide.held >= (slow_reading_time of (guide_says of [guide, guide.hand])):\n', '    if true:\n', READING),
    ('whoever has eaten is told to eat until it is cut off', GUIDE, '    if id == "last" and guide.low == -1:\n        return 2\n', '', GUIDE_TEST),
    ('the pool does not stand still at the first white lane', GUIDE, '                    guide.hold is 2 * (reading_time of (guide_text of [id, guide.hand]))\n', '                    guide.hold is 0\n', GUIDE_TEST),
    ('the pool stands still at every white lane', GUIDE, '                if (_count of [guide.stood, id, 1]) <= HOLDS[id]:\n', '                if true:\n', GUIDE_TEST),
    ('the pool stands still for whoever cannot dash', GUIDE, '    if (can_dash of game.me) == 0:\n        return null\n    for h in game.hunters:\n        local id is mouth_hint of h\n', '    for h in game.hunters:\n        local id is mouth_hint of h\n', GUIDE_TEST),
    ('the pool stands still for whoever is out of the lane', GUIDE, ' and (way_out_of of [game.me, h]) != null:\n                guide.stood_at', ':\n                guide.stood_at', GUIDE_TEST),
    ('the first dash goes where you steer', APP_SRC, '            app.led is 1\n', '            app.led is 0\n', GUIDE_TEST),
    ('the pool stays still when you dash', APP_SRC, '                app.guide.hold is 0\n                app.beat is 2\n                app.led is 1\n', '                app.beat is 2\n                app.led is 1\n', GUIDE_TEST),
    ('the pool stays still when you divide', APP_SRC, '                # dividing is a way out as well\n                app.guide.hold is 0\n', '                # dividing is a way out as well\n', GUIDE_TEST),
    ('E lets the pool go on although you may not divide', APP_SRC, 'elif game.me.divide == 1 and (may_divide of [game, game.me]) == 1:', 'elif game.me.divide == 1:', GUIDE_TEST),
    ('a mouth at you is slow only for a moment', GUIDE, '                    guide.slow is 3 * (h.windup + h.spec.lunge)\n', '                    guide.slow is 30\n', GUIDE_TEST),
    ('nobody is told that they are out of the lane', GUIDE, '    if id == "sweep" and game.sweep != null:\n        return 2\n', '', GUIDE_TEST),
    ("nobody is told that they are out of a hunter's lane", GUIDE, '            if (is_open of h) == 1 and h.hit == 0 and h.small == 0 and (mouth_hint of h) == id and', '            if h.hit == 9 and', GUIDE_TEST),
    ('whoever was bitten is told that they did it', GUIDE, '            if (is_open of h) == 1 and h.hit == 0 and h.small == 0', '            if (is_open of h) == 1 and h.small == 0', GUIDE_TEST),
    ('a dash long before the light teaches the lesson', GUIDE, '            return game.tick - guide.dashed <= h.lock + h.spec.lunge + JUST_BEFORE\n', '            return guide.dashed > 0\n', GUIDE_TEST),
    ('a lunge that misses by itself teaches the dash', GUIDE, '                elif _a_dash_did_it of [guide, game, e.n]:\n', '                elif true:\n', GUIDE_TEST),
    ('the crossing is explained twice', GUIDE, '(guide.crossing != game.sweeps and ', '(true and ', GUIDE_TEST),
    ('something is explained while you are hunted', GUIDE, '            if (g.brief or g.deed or g.press > WAITS or not hunted) and', '            if', GUIDE_TEST),
    ('something else begins while a mouth is open at you', GUIDE, '            presses is max of [presses, SOFT]\n', '            presses is max of [presses, -1]\n', GUIDE_TEST),
    ('the starving are told so for ever', GUIDE, '    if id == "starving" and game.me.active == 1:\n        return 2\n', '', GUIDE_TEST),
    ('a slow reader is interrupted', GUIDE, '    local still is g.press\n    if g.press == AT_YOU:\n', '    local still is -1\n    if g.press == AT_YOU:\n', GUIDE_TEST),
]
