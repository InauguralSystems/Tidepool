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
     '            if key == "space":\n                app.game.me.dash is 1',
     '            if key == "space":\n                app_dash of app', APP),
    ("the cards forget that you hold the mouse", APP_SRC,
     '    app.since is 0\n    app.idle is 0\n', '    app.since is 0\n    app.mouse is 0\n    app.idle is 0\n', APP),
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
    ("the right button divides", APP_SRC, 'if ev.button == 1 and id != "":', 'if id != "":', APP),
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
    ("a win opens nothing", RECORD, '            r.deepest is game.depth + 1\n', "", APP),
    ("the first pool is not the one asked for", APP_SRC, '"seed": seed - 2, ', '"seed": seed - 1, ', APP),
    ("the pause screen hides the number of the pool", SCREENS, "    draw_dim of 130\n    _pool_number of app\n", "    draw_dim of 130\n", APP),
    ("the pool button skips the gentle one", RECORD,
     '        r.depth is GENTLE_DEPTH\n\ndefine pool_name',
     '        r.depth is 0\n\ndefine pool_name', APP),
    ("you are not told who you are", STORY, '            _headline of [story, f"You are {name} now."]\n', "", APP),
    ("the card comes at once", APP_SRC, '            app.soon is PART_AFTER\n', '            app.soon is 1\n', APP),
    ("a card without a part", APP_SRC, "if app.soon == 0 and (len of game.offer) > 0:", "if app.soon == 0:", APP),
    ("a sentence flickers with what it is about", GUIDE, "GUIDE_HOLD is 150", "GUIDE_HOLD is 0", GUIDE_TEST),
    ("a sentence cannot be interrupted", GUIDE, "    for g in GUIDE:\n        if not (list_contains of [guide.learned, g.id]):\n            if (g.id == guide.now",
     "    if guide.now != \"\" and guide.held < GUIDE_HOLD:\n        guide.held is guide.held + 1\n        return null\n    for g in GUIDE:\n        if not (list_contains of [guide.learned, g.id]):\n            if (g.id == guide.now", GUIDE_TEST),
    ("doing it teaches nothing", GUIDE, "        elif e.what == \"tail_bitten\":\n            guide_learned of [guide, \"tail\"]\n", "", GUIDE_TEST),
    ("the pool never waits for a reader", "src/app.eigs", "            app.slow is SLOW_FIRST\n", "            app.slow is 0\n", GUIDE_TEST),
    ("the pool waits every time", GUIDE, "    if n == null:\n        n is 0\n        guide.fresh is g.id\n", "    if n == null:\n        n is 0\n    if guide.now != g.id:\n        guide.fresh is g.id\n", GUIDE_TEST),
]
