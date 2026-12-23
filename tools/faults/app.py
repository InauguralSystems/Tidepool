"""Faults in the program around the pool: input, screens, records, and what is drawn.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

# a key that calls a function nobody wrote stops the program by itself (#98)
RED = "ASSERT FAIL|pacing tests FAILED|undefined variable 'app_dash'|write_text: "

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
MAIN = "tidepool.eigs"
LOOP = '"$EIGENSCRIPT" test_loop.eigs'

FAULTS = [
    ("hover listens for a name that is never sent", APP_SRC, 'elif kind == "mousemove":', 'elif kind == "mousemotion":', APP),
    ("mouse button up is not handled", APP_SRC, 'elif kind == "mouseup":', 'elif kind == "mouserelease":', APP),
    ("a held key repeats", APP_SRC, '        if app.keys[ev.key] != 1:\n', '        if app.keys[ev.key] != 7:\n', APP),
    ("part clicks are one off", APP_SRC, "local i is num of (char_at of [id, 4])", "local i is ((num of (char_at of [id, 4])) + 1) % 3", APP),
    ("pause does not hold", APP_SRC,
     'if app.screen == "play" or app.screen == "title":\n        # a bite',
     'if app.screen == "play" or app.screen == "title" or app.screen == "pause":\n        # a bite', APP),
    ("after a pause the pool is at full speed at once", APP_SRC, '        app.slow is WAKES\n        app_goto of [app, "play"]\n', '        app_goto of [app, "play"]\n', APP),
    ("whoever was away finds the pool at full speed", APP_SRC, "        app.slow is WAKES\n        return null\n", "        return null\n", APP),
    ("buttons drawn beside where they are pressed", WIDGETS,
     'append of [_ui.hot, {"id": id, "x": x, "y": y, "w": w, "h": h}]',
     'append of [_ui.hot, {"id": id, "x": x, "y": y + h, "w": w, "h": h}]\n    _ui.focus is _ui.focus', APP),
    ("the minds teach themselves", APP_SRC,
     '            line_watches of [app.line, game, me]\n        else:\n',
     '            line_watches of [app.line, game, me]\n        else:\n            line_watches of [app.line, game, me]\n', APP),
    ("resize ignored", APP_SRC, '    cam_resize of [w, h]\n', '    cam_resize of [1024, 640]\n', APP),
    ("run not recorded", APP_SRC, '    app.save is 1\n', '    app.save is 0\n', APP),
    ("watch changes the pool", APP_SRC, '        app.other is app.other - 1\n', '        app.other is app.other - 0\n', APP),
    ("what you watched moves your own pools on", APP_SRC, '    if who == "you":\n        app.seed is seed\n    else:\n', '    app.seed is seed\n    if who != "you":\n', APP),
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
    ('the button promises a part where there is none left', "src/hud.eigs", '[growth_ahead of game]', '[1 + game.me.full]', APP),
    ("a death goes by unseen", APP_SRC, "            app.stop is DEATH_HOLDS\n", "", APP),
    ("the card covers the win", APP_SRC, "            after is WIN_AFTER\n", "            after is END_AFTER\n", APP),
    ("the newest mind is not the one that swims", APP_SRC, "minds[(len of minds) - 1].w", "minds[0].w", APP),
    ("a window of no size is taken at its word", APP_SRC, "    if w < 1 or h < 1:\n        return 0\n", "", APP),
    ("a line that knows nothing is offered to watch", APP_SRC, "    if app.line.lessons < LINE_KNOWS:\n        return len of app.young\n", "", APP),
    ("the button promises a line that is not there", SCREENS, "    if (app_picks of app) > (len of app.young):\n", "    if true:\n", APP),
    ('nobody hears what she has from you', STORY, '            if _deed of [story, game, d[0], YOURS_TEXT[d[1]]]:\n', '            if false:\n', APP),
    ('it is told every time', STORY, '                append of [story.yours, d[1]]\n', '                story.born is story.born\n', APP),
    ("no light runs to her", "src/view.eigs", "                    _view.thread is game.tick\n", "", APP),
    ("a watched brain has daughters of your line", APP_SRC, "        fly_daughters of [game, app.family, app.minds]\n", "        fly_daughters of [game, app.line, app.minds]\n", APP),
    ("a line that knows nothing swims behind the title", APP_SRC, "        app_pick of [app, (app_picks of app) - 1]\n", "        app_pick of [app, len of app.young]\n        app.family is app.line\n        app.mind is mind_of_line of app.line\n", APP),
    ("a line grows what the scripts grow", APP_SRC, "                    likes is line_likes of app.line\n", "                    likes is PART_ORDER\n", APP),
    ("nobody notes what you grow", APP_SRC, "            line_sees_part of [app.line, part]\n", "", APP),
    ("a click does not dash", APP_SRC, "            if ev.button != 1:\n                app.dashing is DASH_KEPT\n", "            if ev.button != 1:\n                app.dashing is 0\n", '"$EIGENSCRIPT" test_hands.eigs mouse'),
    ("nobody can divide with the mouse", "src/hud.eigs", '    ui_button of ["divide", x, top, tw, th, label, c]\n', '    ui_button of ["none", x, top, tw, th, label, c]\n', '"$EIGENSCRIPT" test_hands.eigs mouse'),
    ("a slow machine keeps all of its light", MAIN, "                light_less of null\n", "                probes.last is []\n", LOOP),
    ("one slow picture is enough to lose light", "src/pacing.eigs", "times[floor of (PROBES / 2)]", "times[PROBES - 1]", '"$EIGENSCRIPT" test_pacing.eigs'),
    ("what was learned is lost when the window closes", MAIN, "    keep of app.record\n    audio_end", "    audio_end", LOOP),
    ("the pictures are not given back", MAIN, "    sprites_close of null\n", "", LOOP),
    ("the arrows do not steer", APP_SRC, 'if x != 0 or y != 0:\n        steer', 'if x > 5:\n        steer', '"$EIGENSCRIPT" test_hands.eigs keys'),
    ("nobody says who the leviathan is", STORY,
     'if game.water == BOSS_WATER and story.champion != "":', 'if game.water == BOSS_WATER and story.champion == "":', APP),
    ("steering up is down", APP_SRC,
     '(_held_key of [app, "s", "down"]) - (_held_key of [app, "w", "up"])',
     '(_held_key of [app, "w", "up"]) - (_held_key of [app, "s", "down"])', APP),
    ('the card stays when you have chosen', APP_SRC, '            story_hush of app.story\n            app_goto of [app, "play"]\n', '            story_hush of app.story\n', APP),
    ("the chosen pool is ignored", APP_SRC, '    local depth is app.record.depth\n', '    local depth is 0\n', APP),
    ("the title pool is the chosen one", APP_SRC, '    if who == "auto":\n        depth is 0\n', "", APP),
    ("a win is not hers", APP_SRC, "names[(len of names) - 1]]\n    app.record", "names[0]]\n    app.record", APP),
    ("a run that is left is forgotten", APP_SRC, "define app_start(app, who) as:\n    _app_keep of app\n", "define app_start(app, who) as:\n", APP),
    ("a run is forgotten when the window closes", APP_SRC, "define app_leave(app) as:\n    _app_keep of app\n", "define app_leave(app) as:\n", APP),
    ("a run is counted twice", APP_SRC, "    app.kept is 1\n", "    app.kept is 0\n", APP),
    ("the pool goes on without you", APP_SRC, "app.idle >= AWAY_AFTER", "app.idle >= 100000", APP),
    ("a mouse pushed aside wakes the pool", APP_SRC,
     'if kind != "resize" and (kind != "mousemove" or not (app_waits of app)):', 'if kind != "resize":', APP),
    ("the last card waits for a key", APP_SRC, " and app.idle >= AWAY_AFTER and app.game.over == 0\n", " and app.idle >= AWAY_AFTER\n", APP),
    ("the pool waits for whoever holds a key", APP_SRC, "    if _app_held of app:\n        app.idle is 0\n", "", APP),
    ("a dash takes a card", APP_SRC, "UNREAD is 30", "UNREAD is 0", APP),
    ("the right button divides", APP_SRC, 'if ev.button != 1:\n                app.dashing', 'if ev.button != 1 and id == "":\n                app.dashing', APP),
    ("one event a frame", APP_SRC, "QUIET is 4", "QUIET is 1", APP),
    ("the buttons of the last screen can be lit", APP_SRC, "    _ui.hot is []\n", "", APP),
    ("no button is lit after watching", APP_SRC, '        if app.who == "brain":\n            _ui.focus is "watch"\n', "", APP),
    ("the menu jumps back when the pool behind it ends", APP_SRC, "                _ui.focus is lit\n", "", APP),
    ("a record that cannot be written ends the game", RECORD,
     '        if err.kind != "io":\n            throw of err\n    return 0\n', '        throw of err\n    return 0\n', RECORD_TEST),
    ("a damaged record is thrown away", RECORD, '            rename of [path, f"{path}.bad"]\n', "            remove_file of path\n", RECORD_TEST),
    ("nobody is told that the record was damaged", RECORD, "            _last.damaged is 1\n", "", RECORD_TEST),
    ("the second window takes back the run of the first", RECORD, "        _no_less of [r, _read_record of path]\n", "", RECORD_TEST),
    ("a window in which nothing happened writes all the same", RECORD, "    if path == _last.path and (json_encode of r) == _last.text:\n        return 1\n", "", RECORD_TEST),
    ("a water that does not exist is believed", RECORD, "    r.water is clamp of [floor of r.water, 0, WATERS]\n", "", RECORD_TEST),
    ("a tall window sees too far", SCENE, ", w / VIEW_W, h / VIEW_H]", "]", SCREENS_TEST),
    ("the web of light grows without end", SCENE, "    size is min of [size, IMAGE_MOST]\n", "", SCREENS_TEST),
    ("the leviathan's lane is asked for whole", "src/view.eigs", 
     "min of [SWEEP_REACH, middle + far]\n    from_ is max of [from_, middle - far]\n", "SWEEP_REACH\n", SCREENS_TEST),
    ("a win in the gentle pool is a win", RECORD, '        r.depth is 0\n        return "gentle"\n', '        r.depth is 0\n', RECORD_TEST),
    ("a loss in the gentle pool goes into the best", RECORD, '        if game.won == 0:\n            return ""\n        r.gentle', '        r.gentle', RECORD_TEST),
    ("nobody is offered the gentle pool", SCREENS, "    elif _offers_gentle of app:\n", "    elif false:\n", SCREENS_TEST),
    ("a win opens nothing", RECORD, '            r.deepest is game.depth + 1\n', "", APP),
    ("the first pool is not the one asked for", APP_SRC, '"seed": seed - 1, ', '"seed": seed, ', APP),
    ("the pause screen hides the number of the pool", SCREENS, "    draw_dim of 150\n    _pool_number of app\n", "    draw_dim of 150\n", APP),
    ("the pool button skips the gentle one", RECORD,
     '        r.depth is GENTLE_DEPTH\n\ndefine pool_name',
     '        r.depth is 0\n\ndefine pool_name', APP),
    ("you are not told who you are", STORY, '            _headline of [story, f"{end_line of [mother, game]}. You are {name} now."]\n', "", APP),
    ("the card comes at once", APP_SRC, '            app.soon is PART_AFTER\n', '            app.soon is 1\n', APP),
    ("a card without a part", APP_SRC, "if app.soon == 0 and (len of game.offer) > 0:", "if app.soon == 0:", APP),
    ('her dashes are the first thing that is told of her', STORY, ' and (d[1] != "dashes" or (len of story.yours) > 0)', '', APP),
    ('what the cards said is said again over the pool', APP_SRC, '            story_hush of app.story\n', '', APP),
    ('the card does not say who left and who came', STORY, '            story.family is f"{story.gone}{name_in of [story, e.n]} swims with you."\n', '            story.family is ""\n            story.news is ""\n', APP),
    ('that she has turned round is told again and again', APP_SRC, '        line_said of app.line\n', '        app.line.lessons is app.line.lessons\n', APP),
    ("the Jaw's card promises three lives where a bite takes one", SCREENS, '    if part == JAW and game.water == BOSS_WATER:\n', '    if false:\n', APP),
]
