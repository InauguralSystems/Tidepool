"""Faults in the program around the pool: input, screens, records, and what is drawn.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

# a key that calls a function nobody wrote stops the program by itself (#98)
RED = "ASSERT FAIL|undefined variable 'app_dash'|write_text: "

APP = '"$EIGENSCRIPT" test_app.eigs'

APP_SRC = "src/app.eigs"
WIDGETS = "src/widgets.eigs"
RECORD = "src/record.eigs"
STORY = "src/story.eigs"
SCREENS = "src/screens.eigs"

RECORD_TEST = '"$EIGENSCRIPT" test_record.eigs'
SCREENS_TEST = '"$EIGENSCRIPT" test_screens.eigs'
SCENE = "src/scene.eigs"
GUIDE_TEST = '"$EIGENSCRIPT" test_guide.eigs'
GUIDE = "src/guide.eigs"

FAULTS = [
    ("hover listens for a name that is never sent", APP_SRC, 'elif kind == "mousemove":', 'elif kind == "mousemotion":', APP),
    ("mouse button up is not handled", APP_SRC, 'elif kind == "mouseup":', 'elif kind == "mouserelease":', APP),
    ("a held key repeats", APP_SRC, '        if app.keys[ev.key] != 1:\n', '        if app.keys[ev.key] != 7:\n', APP),
    ("part clicks are one off", APP_SRC, "local i is num of (char_at of [id, 4])", "local i is ((num of (char_at of [id, 4])) + 1) % 3", APP),
    ("pause does not hold", APP_SRC,
     'if app.screen == "play" or app.screen == "title":\n        # a bite',
     'if app.screen == "play" or app.screen == "title" or app.screen == "pause":\n        # a bite', APP),
    ("buttons drawn beside where they are pressed", WIDGETS,
     'append of [_ui.hot, {"id": id, "x": x, "y": y, "w": w, "h": h}]',
     'append of [_ui.hot, {"id": id, "x": x, "y": y + h, "w": w, "h": h}]\n    _ui.focus is _ui.focus', APP),
    ("the minds teach themselves", APP_SRC,
     '            line_watches of [app.line, game, me]\n        else:\n',
     '            line_watches of [app.line, game, me]\n        else:\n            line_watches of [app.line, game, me]\n', APP),
    ("resize ignored", APP_SRC, '    cam_resize of [w, h]\n', '    cam_resize of [1024, 640]\n', APP),
    ("run not recorded", APP_SRC, '    app.save is 1\n', '    app.save is 0\n', APP),
    ("watch changes the pool", APP_SRC, '        app.seed is app.seed - 1\n', '        app.seed is app.seed - 0\n', APP),
    ("dash key dispatches a missing function", APP_SRC,
     '            if key == "space":\n                app.dashing is DASH_KEPT',
     '            if key == "space":\n                app_dash of app', APP),
    ("the cards forget that you hold the mouse", APP_SRC,
     '    app.since is 0\n    app.idle is 0\n', '    app.since is 0\n    app.mouse is 0\n    app.idle is 0\n', APP),
    ("SPACE a moment too soon is lost", APP_SRC, "DASH_KEPT is 12", "DASH_KEPT is 1", APP),
    ("a press is kept for a second", APP_SRC, "DASH_KEPT is 12", "DASH_KEPT is 60", APP),
    ("whoever swims over the button divides", APP_SRC, "        if app.under_t > CLICK_LASTS:\n", "        if app.under_t > 100000:\n", APP),
    ("a press let go elsewhere is a click", APP_SRC, 'if clicked != "" and clicked == (ui_at of [ev.x, ev.y]):', 'if clicked != "":', APP),
    ("a run ends without a question", APP_SRC, 'and (id == "again" or id == "title") and app.sure != id:', 'and id == "none":', APP),
    ("the question stays when you do something else", APP_SRC, '    app.sure is ""\n    if id == "swim"', '    if id == "swim"', APP),
    ("ESC on the title leaves at once", APP_SRC, 'if _ui.focus == "quit":', 'if true:', APP),
    ("the button in the corner does not pause", APP_SRC, '    elif id == "pause":\n        app_goto of [app, "pause"]\n', "", APP),
    ("E too soon is not answered", APP_SRC, "        guide_asked of [app.guide, app.game]\n", "        return null\n", APP),
    ("the button promises two parts where there is one", "src/hud.eigs", "    local n is parts_ahead of game\n", "    local n is 1 + game.me.full\n", APP),
    ("a death goes by unseen", APP_SRC, "            app.stop is DEATH_HOLDS\n", "", APP),
    ("the card covers the win", APP_SRC, "            after is WIN_AFTER\n", "            after is END_AFTER\n", APP),
    ("the newest mind is not the one that swims", APP_SRC, "minds[(len of minds) - 1].w", "minds[0].w", APP),
    ("a click does not dash", APP_SRC, "            if ev.button != 1:\n                app.dashing is DASH_KEPT\n", "            if ev.button != 1:\n                app.dashing is 0\n", '"$EIGENSCRIPT" test_hands.eigs mouse'),
    ("nobody can divide with the mouse", "src/hud.eigs", '    ui_button of ["divide", x, top, tw, th, label, c]\n', '    ui_button of ["none", x, top, tw, th, label, c]\n', '"$EIGENSCRIPT" test_hands.eigs mouse'),
    ("the arrows do not steer", APP_SRC, 'if x != 0 or y != 0:\n        steer', 'if x > 5:\n        steer', '"$EIGENSCRIPT" test_hands.eigs keys'),
    ("nobody says who the leviathan is", STORY,
     'if game.water == BOSS_WATER and story.champion != "":', 'if game.water == BOSS_WATER and story.champion == "":', APP),
    ("steering up is down", APP_SRC,
     '(_held_key of [app, "s", "down"]) - (_held_key of [app, "w", "up"])',
     '(_held_key of [app, "w", "up"]) - (_held_key of [app, "s", "down"])', APP),
    ("the second part cannot be chosen", APP_SRC,
     '            if (len of app.game.offer) > 0:\n                app_goto of [app, "part"]',
     '            if (len of app.game.offer) > 9:\n                app_goto of [app, "part"]', APP),
    ("the chosen pool is ignored", APP_SRC, '    local depth is app.record.depth\n', '    local depth is 0\n', APP),
    ("the title pool is the chosen one", APP_SRC, '    if who == "auto":\n        depth is 0\n', "", APP),
    ("a win is not hers", APP_SRC, "names[(len of names) - 1]]\n    app.record", "names[0]]\n    app.record", APP),
    ("a run that is left is forgotten", APP_SRC, "define app_start(app, who) as:\n    _app_keep of app\n", "define app_start(app, who) as:\n", APP),
    ("a run is forgotten when the window closes", APP_SRC, "define app_leave(app) as:\n    _app_keep of app\n", "define app_leave(app) as:\n", APP),
    ("a run is counted twice", APP_SRC, "    app.kept is 1\n", "    app.kept is 0\n", APP),
    ("the pool goes on without you", APP_SRC, "app.idle >= AWAY_AFTER", "app.idle >= 100000", APP),
    ("a mouse pushed aside wakes the pool", APP_SRC,
     'if kind != "resize" and (kind != "mousemove" or not (app_waits of app)):', 'if kind != "resize":', APP),
    ("the pool waits for whoever holds a key", APP_SRC, "    if _app_held of app:\n        app.idle is 0\n", "", APP),
    ("a dash takes a card", APP_SRC, "UNREAD is 30", "UNREAD is 0", APP),
    ("the right button divides", APP_SRC, 'if ev.button != 1:\n                app.dashing', 'if ev.button != 1 and id == "":\n                app.dashing', APP),
    ("one event a frame", APP_SRC, "QUIET is 4", "QUIET is 1", APP),
    ("the buttons of the last screen can be lit", APP_SRC, "    _ui.hot is []\n", "", APP),
    ("no button is lit after watching", APP_SRC, '        if app.who == "brain":\n            _ui.focus is "watch"\n', "", APP),
    ("the menu jumps back when the pool behind it ends", APP_SRC, "                _ui.focus is lit\n", "", APP),
    ("a record that cannot be written ends the game", RECORD,
     '        if err.kind != "io":\n            throw of err\n    return 0\n', '        throw of err\n    return 0\n', RECORD_TEST),
    ("a water that does not exist is believed", RECORD, "    r.water is clamp of [floor of r.water, 0, WATERS]\n", "", RECORD_TEST),
    ("a tall window sees too far", SCENE, ", w / VIEW_W, h / VIEW_H]", "]", SCREENS_TEST),
    ("the web of light grows without end", SCENE, "    size is min of [size, IMAGE_MOST]\n", "", SCREENS_TEST),
    ("the leviathan's lane is asked for whole", "src/view.eigs", 
     "min of [SWEEP_REACH, middle + far]\n    from_ is max of [from_, middle - far]\n", "SWEEP_REACH\n", SCREENS_TEST),
    ("a win in the gentle pool is a win", RECORD, '        r.depth is 0\n        return "gentle"\n', '        r.depth is 0\n', RECORD_TEST),
    ("a loss in the gentle pool goes into the best", RECORD, '        if game.won == 0:\n            return ""\n        r.gentle', '        r.gentle', RECORD_TEST),
    ("nobody is offered the gentle pool", SCREENS, "    elif _offers_gentle of app:\n", "    elif false:\n", SCREENS_TEST),
    ("a win opens nothing", RECORD, '            r.deepest is game.depth + 1\n', "", APP),
    ("the first pool is not the one asked for", APP_SRC, '"seed": seed - 2, ', '"seed": seed - 1, ', APP),
    ("the pause screen hides the number of the pool", SCREENS, "    draw_dim of 150\n    _pool_number of app\n", "    draw_dim of 150\n", APP),
    ("the pool button skips the gentle one", RECORD,
     '        r.depth is GENTLE_DEPTH\n\ndefine pool_name',
     '        r.depth is 0\n\ndefine pool_name', APP),
    ("you are not told who you are", STORY, '            _headline of [story, f"{end_line of [mother, game]}. You are {name} now."]\n', "", APP),
    ("the card comes at once", APP_SRC, '            app.soon is PART_AFTER\n', '            app.soon is 1\n', APP),
    ("a card without a part", APP_SRC, "if app.soon == 0 and (len of game.offer) > 0:", "if app.soon == 0:", APP),
    ("a sentence flickers with what it is about", GUIDE, "GUIDE_HOLD is 150", "GUIDE_HOLD is 0", GUIDE_TEST),
    ("a sentence cannot be interrupted", GUIDE, "        elif best.rank > now.rank and guide.held < GUIDE_LEAST:\n", "        elif guide.held < GUIDE_HOLD:\n", GUIDE_TEST),
    ("what is over keeps out what is now", GUIDE, "guide.held < GUIDE_LEAST:", "guide.held < GUIDE_HOLD:", GUIDE_TEST),
    ("what can wait does not wait", GUIDE, "or guide.silent >= GUIDE_REST:", "or true:", GUIDE_TEST),
    ("doing it teaches nothing", GUIDE, '            if e.who == me:\n                guide_learned of [guide, "tail"]\n', "            if e.who == me:\n", GUIDE_TEST),
    ("what your daughter does teaches you", GUIDE, '            if e.who == me:\n                guide_learned of [guide, "tail"]\n', '            if e.who > 0:\n                guide_learned of [guide, "tail"]\n', GUIDE_TEST),
    ("one lunge missed is enough", GUIDE, "MISSED_TWICE is 2", "MISSED_TWICE is 1", GUIDE_TEST),
    ("a full bar is learned by dividing sooner", GUIDE, "            if game.picks == 2:\n", "            if game.picks > 0:\n", GUIDE_TEST),
    ("what has not been done is learned in the end", GUIDE, "    if g.deed == 0 and used >= g.frames:\n", "    if used >= g.frames:\n", GUIDE_TEST),
    ("a sentence is said for ever", GUIDE, "    return g.deed == 0 or (_count of [guide.used, g.id, 0]) < g.frames\n", "    return true\n", GUIDE_TEST),
    ("the next run does not begin anew", GUIDE, "    guide.used is {}\n", "", GUIDE_TEST),
    ("slow motion keeps a sentence longer", APP_SRC, "        seen_for is 3\n", "        seen_for is 1\n", GUIDE_TEST),
    ("the pool never waits for a reader", GUIDE, "                guide.slow is g.slow\n", "                guide.slow is 0\n", GUIDE_TEST),
    ("the pool waits every time", GUIDE, "            if (_count of [guide.slowed, g.id, 1]) <= g.times:\n", "            if true:\n", GUIDE_TEST),
    ("the pool waits for whoever knows a lunge", GUIDE, ' and (g.id != "lunge" or guide.count["missed"] == null):', ":", GUIDE_TEST),
    ("the first lunge you see is over in a moment", GUIDE, "        guide.slow is SLOW_SHOW\n", "", GUIDE_TEST),
    ("whoever swims with the mouse is told of keys", GUIDE, '    if hand == "mouse":\n', '    if hand == "none":\n', GUIDE_TEST),
    ("a full bar gets the words of a short one", GUIDE, 'and (id == "full") == (me.full == 1)', 'and id == "divide"', GUIDE_TEST),
]
