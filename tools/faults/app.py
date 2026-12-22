"""Faults in the program around the pool: input, screens, records, and what is drawn.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

# a key that calls a function nobody wrote stops the program by itself (#98)
RED = "ASSERT FAIL|undefined variable 'app_dash'"

APP = '"$EIGENSCRIPT" test_app.eigs'

APP_SRC = "src/app.eigs"
WIDGETS = "src/widgets.eigs"
RECORD = "src/record.eigs"
STORY = "src/story.eigs"
SCREENS = "src/screens.eigs"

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
     '            _app_teach of [app, game]\n        else:\n',
     '            _app_teach of [app, game]\n        else:\n            _app_teach of [app, game]\n', APP),
    ("resize ignored", APP_SRC, '    cam_resize of [w, h]\n', '    cam_resize of [1024, 640]\n', APP),
    ("run not recorded", APP_SRC, '                app.save is 1\n', '                app.save is 0\n', APP),
    ("watch changes the pool", APP_SRC, '        app.seed is app.seed - 1\n', '        app.seed is app.seed - 0\n', APP),
    ("dash key dispatches a missing function", APP_SRC,
     '            if key == "space":\n                app.game.me.dash is 1',
     '            if key == "space":\n                app_dash of app', APP),
    ("the cards forget that you hold the mouse", APP_SRC,
     '    app.since is 0\n    _ui.focus is ""\n', '    app.since is 0\n    app.mouse is 0\n    _ui.focus is ""\n', APP),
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
    ("a win is not hers", APP_SRC, "app.story.line[(len of app.story.line) - 1]", "app.story.line[0]", APP),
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
