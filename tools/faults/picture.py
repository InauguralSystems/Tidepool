"""Faults that make the picture tell something else than the rules do.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL|GFX ORACLE MISMATCH"

PICTURE = '"$EIGENSCRIPT" test_picture.eigs'
DISPLAY = '"$EIGENSCRIPT" test_display.eigs'
# real pixels, in a window that nobody sees
PIXELS = 'SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software "$EIGENSCRIPT" tools/gfx_oracle.eigs'

SCREENS = '"$EIGENSCRIPT" test_screens.eigs'
WATCH = '"$EIGENSCRIPT" test_watch.eigs 60043 9'
HANDS = '"$EIGENSCRIPT" test_hands.eigs mouse'

VIEW = "src/view.eigs"
SCENE = "src/scene.eigs"
HUNTERS = "src/hunters.eigs"
CREATURES = "src/creatures.eigs"
STORY = "src/story.eigs"
HUD = "src/hud.eigs"
GUIDE = "src/guide.eigs"

DUST = '_layer of ["dust1", 560, 0.92, -0.15, 0.07, 235, 0]\n'

FAULTS = [
    ("the lane forgets that it still swims", HUNTERS, "    return [go[0] - along * fx, go[1] - along * fy, along + (lunge_reach of h) + h.r]", "    return [0.0, 0.0, (lunge_reach of h) + h.r]", PICTURE),
    ("the lane forgets an older speed", HUNTERS, "    local slide is keeps * (1.0 - (pow of [keeps, ticks])) / (1.0 - keeps)", "    local slide is 0.0", PICTURE),
    ("the lane ends at the middle of the mouth", HUNTERS, "along + (lunge_reach of h) + h.r]", "along + (lunge_reach of h)]", PICTURE),
    ("the lane is drawn too wide", CREATURES, "long, half * 2.0 * 64 / 60, ang, alpha]", "long, half * 2.4 * 64 / 60, ang, alpha]", PICTURE),
    ("the water jumps where the world begins anew", SCENE, "    local cx is _cam.way_x * _cam.base\n", "    local cx is _cam.x * _cam.base\n", PICTURE),
    ("the water shrinks towards a corner", SCENE, "(cx * l.along + frame * l.x) * _cam.zoom - mid_x", "(cx * l.along + frame * l.x) * _cam.zoom", PICTURE),
    ("a piece of meat looks like its place in the list", VIEW, "            local flew is turn_of of (atan2 of [m.vy, m.vx])\n", "            local flew is i * 1.0\n", PICTURE),
    ("whoever lies in wait snaps round", VIEW, "TURN_SEEN is 0.3\n", "TURN_SEEN is 9.0\n", PICTURE),
    ("the dust is painted over and over", SCENE, DUST, DUST * 6, SCREENS),
    ("a win is more light than a picture can hold", VIEW, 'for i in range of 3:\n            spawn_ring of ["ring"', 'for i in range of 8:\n            spawn_ring of ["ring"', HANDS),
    ("a ring is painted when its line has left the window", SCENE, "                    if out * out < 1.2 * (dx * dx + dy * dy):\n", "                    if true:\n", PICTURE),
    ("the near dust goes too", SCENE, "(len of LAYERS) - 1]\n", "len of LAYERS]\n", PICTURE),
    ("a layer of light goes from one picture to the next", SCENE, "LAYER_FADES is 1.0 / 60\n", "LAYER_FADES is 1.0\n", PICTURE),
    ("another window does not get its light back", SCENE, "        _light.less is 0\n", "        _light.less is _light.less\n", PICTURE),
    ("the giant in the deep is larger than the window", VIEW, "BELOW_R is [4.4, 3.1, 2.2]", "BELOW_R is [13.0, 6.5, 3.2]", PICTURE),
    ("the giant in the deep looks the same from every water", VIEW, "BELOW_R is [4.4, 3.1, 2.2]", "BELOW_R is [4.4, 4.4, 4.4]", PICTURE),
    ("a ring does not say how soon it stings", VIEW, "h.spec.ring * k * gone, 200]", "h.spec.ring * k * 0.5, 200]", PICTURE),
    ("the second ring is the first in the way", VIEW, "h.spec.ring * k, 130 + floor of (125 * gone)]", "h.spec.ring * k * gone, 130 + floor of (125 * gone)]", PICTURE),
    ("a lane is fainter than the light in the water", VIEW, "            local alpha is 175 + floor of (50 * h.t / h.windup)\n", "            local alpha is 90 + floor of (110 * h.t / h.windup)\n", PIXELS),
    ("a jelly drifts away from its ring", HUNTERS, "        h.vx is 0.0\n        h.vy is 0.0\n    tell of [game, \"windup\"", "    tell of [game, \"windup\"", PICTURE),
    ("the lane of the crossing goes when the warning is over", VIEW, "    if to_ - from_ > 1.0:", "    if to_ - from_ > 1.0 and set == 0:", PICTURE),
    ("the lane of the crossing does not get shorter", VIEW, "    local from_ is s.along\n", "    local from_ is 0.0 - SWEEP_REACH\n", PICTURE),
    ("the lane of the crossing is cut too short", VIEW, "    local far is (sqrt of", "    local far is 0.6 * (sqrt of", PICTURE),
    ("a lane never says that its aim has stopped", VIEW, "            if h.t > h.windup - h.lock:\n                set is 1\n", "            if h.t > h.windup - h.lock:\n                set is 0\n", PICTURE),
    ("hunters are painted smaller than they bite", CREATURES, "    local k is r / HUNT_BAKED\n    _draw_stalk of [family", "    local k is r * 0.75 / HUNT_BAKED\n    _draw_stalk of [family", PIXELS),
    ("you are painted smaller than you are", VIEW, "LINE_SHOWN is 1.15", "LINE_SHOWN is 0.8", PIXELS),
    ("the leviathan is painted much bigger than it is", CREATURES, "HEAD_SHOWN is 0.9", "HEAD_SHOWN is 1.4", PIXELS),
    ("your daughter looks like you", VIEW, "            _draw_cell of [c, \"kin\"]\n    if game.me.active", "            _draw_cell of [c, \"me\"]\n    if game.me.active", PIXELS),
    ("the picture throws the dice of the pool", VIEW, "    _view.frame is _view.frame + 1\n", "    _view.frame is _view.frame + 1\n    _unlucky is random_int of [0, 9]\n", PICTURE),
    ("the story throws the dice of the pool", STORY, "define story_tick(story, game) as:\n", "define story_tick(story, game) as:\n    _unlucky is random_int of [0, 9]\n", PICTURE),
    ("the picture feeds you", VIEW, "    _view.frame is _view.frame + 1\n", "    _view.frame is _view.frame + 1\n    game.me.bar is game.me.bar + 0.001\n", PICTURE),
    ('the hints throw the dice of the pool', GUIDE, '    guide.slow is 0\n    guide.time is guide.time + frames\n', '    guide.slow is random_int of [0, 0]\n    guide.time is guide.time + frames\n', PICTURE),
    ("the arrows lead through the lane", VIEW, "    if side < 0.0:\n        return ang - PI * 0.5\n", "    if side > 0.0:\n        return ang - PI * 0.5\n", PICTURE),
    ('the arrows are for whoever is beside the lane too', VIEW, '        if aside * over >= 0.0 or (abs of aside) > half + me.r + INTO * (abs of over):\n            return null\n', '        side is aside\n', PICTURE),
    ('the arrows are for every mouth', VIEW, '        if (is_open of h) == 1 and h.small == 0 and (guide_helps of [guide, mouth_hint of h]):\n', '        if (is_open of h) == 1 and (guide_helps of [guide, mouth_hint of h]):\n', PICTURE),
    ('the arrows turn you round in the middle of a lane', VIEW, '        side is over\n', '        side is 0.0 - over\n', PICTURE),
    ("the arrows lead into the ring", VIEW, "                    a is atan2 of [dy, dx]\n", "                    a is atan2 of [0.0 - dy, 0.0 - dx]\n", PICTURE),
    ("the arrows stay when the leviathan has passed", VIEW, "        if q[0] > 0.0:\n            a is _out_of_lane", "        if true:\n            a is _out_of_lane", PICTURE),
    ("the display hides an open mouth behind it", HUD, "STEPPED_BACK is 0.45", "STEPPED_BACK is 1.0", PICTURE),
    ("the display steps back for whoever swims behind it", HUD, "        if (is_open of q) == 1:\n            local room", "        if true:\n            local room", PICTURE),
    ("the display does not see a lane behind it", HUD, "                reach is (lane_of of q)[2] * _cam.k\n", "                reach is 0.0\n", PICTURE),
    ("your dash hides with the display", HUD, "    draw_fade of 1.0\n    _draw_dash of [me, x - (px of 22), y + bh / 2]\n", "    _draw_dash of [me, x - (px of 22), y + bh / 2]\n    draw_fade of 1.0\n", PICTURE),
    ("only a shade of grey says whether you may dash", HUD, "    _thin_gauge of [x - (px of 12), y + (px of 12), px of 24, px of 5, 1.0 - me.dash_wait / (dash_rest of me), INK_TEAL]\n", "", PICTURE),
    ("the ladder says it only with colours", HUD, "            draw_rrect of [x - (px of 9), cy + (px of 17), px of 18, px of 3, 1, INK_AMBER[0], INK_AMBER[1], INK_AMBER[2], 230]\n", "", PICTURE),
    ("the menu lies over you while the pool is paused", "src/screens.eigs", "PAUSE_MENU_X is 0.18\n", "PAUSE_MENU_X is 0.45\n", SCREENS),
    ("in a tall window the menu lies over you", "src/screens.eigs", "        menu_y is y + (px of 8)\n", "", SCREENS),
    ("a staged lunge stops before its aim does", "tools/moments.eigs", "    loop while app.game.tick < until and app.screen == \"play\" and app.game.over == 0:\n        _next of app\n", "    for i in range of ticks:\n        _next of app\n", SCREENS),
    ("the display steps back at once", HUD, "    now is now + (goal - now) * 0.2\n", "    now is goal\n", PICTURE),
    ('the whole display steps back for a corner of it', HUD, '    draw_fade of (_steps_back of [game, "foot", left, y - (px of 6), w - left, px of 48])\n', '', PICTURE),
    ("the pool stays faint behind the display", HUD, "        _draw_divide of [game, frame, hand, x + bw + (px of 105), y + bh / 2]\n    draw_fade of 1.0\n", "        _draw_divide of [game, frame, hand, x + bw + (px of 105), y + bh / 2]\n", PICTURE),
    ("food is shown to whoever needs none", VIEW, "    if me.active == 0 or me.bar > (next_bite of [game, me]):\n        return null\n", "", PICTURE),
    ("the nearest food is shown where there is some in sight", VIEW, "        if (on_screen of [x, y, 0]) == 0:\n            _edge_glow of [\"glow_green\"", "        if true:\n            _edge_glow of [\"glow_green\"", PICTURE),
    ("fear is painted drop by drop", VIEW, 'sprite_box of ["fear", x + WAY_X[k] * mid, y + WAY_Y[k] * mid, row, r * 1.1, k * WAY_ARC, floor of (150 + 105 * q)]\n', 'for drop in range of 5:\n                sprite_box of ["fear", x + WAY_X[k] * mid, y + WAY_Y[k] * mid, row, r * 1.1, k * WAY_ARC, 60]\n', WATCH),
    ("there is no end of sparks", SCENE, "PARTICLES is 64\n", "PARTICLES is 400\n", SCREENS),
    ("the bite that kills you is not counted", "src/tally.eigs", "you_in of [game.events, game]", "game.me.id", PICTURE),
    ("the bite that kills you does not shake the picture", VIEW, "(you_in of [game.events, game])", "game.me.id", PICTURE),
    ("the bite that kills you is not heard", "src/audio.eigs", "you_in of [events, game]", "game.me.id", PICTURE),
    ('nobody shows the way back to whoever swims into a lane', VIEW, '        if aside * over >= 0.0 or (abs of aside) > half + me.r + INTO * (abs of over):\n            return null\n', '        return null\n', PICTURE),
    ('the arrows are for whoever knows the way', VIEW, ' and (guide_helps of [guide, mouth_hint of h]):\n', ':\n', PICTURE),
    ('the red line under the bar forgets who bites here', HUD, '    return min of [BAR_FULL, next_bite of [game, me]]\n', '    return bite_price of [game, me, BITE_COST]\n', DISPLAY),
    ('the bar is red as soon as it is short', HUD, '    if me.bar <= danger:\n        c is INK_RED\n', '    if me.bar <= danger + 10.0:\n        c is INK_RED\n', DISPLAY),
    ('the bar shows more than you have', HUD, '        local frac is clamp of [me.bar * QUARTERS / BAR_FULL - i, 0.0, 1.0]\n', '        local frac is clamp of [me.bar * QUARTERS / BAR_FULL - i + 0.2, 0.0, 1.0]\n', DISPLAY),
    ('the last drops of the bar are not seen', HUD, '            frac is max of [frac, (h - 2.0) / (wide - 4.0)]\n', '            frac is frac\n', DISPLAY),
    ('the bar says divide when you may not', HUD, '        if me.bar >= DIVIDE_FROM:\n            ink is INK\n', '        if me.bar >= DIVIDE_FROM - 5.0:\n            ink is INK\n', DISPLAY),
    ('the bar says double to whoever is not full', HUD, '        ink is INK_DIM\n        if me.full == 1:\n            ink is INK\n', '        ink is INK_DIM\n        if me.bar >= DIVIDE_FROM:\n            ink is INK\n', DISPLAY),
    ('the words stand under the wrong quarters', HUD, 'ui_text_mid of [x + (w * 2.5 - gap * 2) / QUARTERS, under', 'ui_text_mid of [x + (w * 1.5 - gap * 2) / QUARTERS, under', DISPLAY),
    ('the last water speaks of dividing', HUD, '    if game.water < WATERS - 1:\n        local ink', '    if game.water < WATERS:\n        local ink', DISPLAY),
    ("your daughter's bar is measured by yours", HUD, '(d.bar * 2.0 / KIN_KEEPS) - i, ink]', '(d.bar * 2.0 / BAR_FULL) - i, ink]', DISPLAY),
    ('nobody sees what your daughter carries', HUD, '    _thin_gauge of [gx + 2 * (wide + gap), y, wide, px of 7, d.gift / GIFT_MOST, INK_GREEN]\n', '    _thin_gauge of [gx + 2 * (wide + gap), y, wide, px of 7, 0.0, INK_GREEN]\n', DISPLAY),
    ('your daughter is about to die and nobody says so', HUD, '    if d.bar <= (next_bite of [game, d]):\n        ink is INK_RED\n', '', DISPLAY),
    ('the sign at the edge stays when your daughter is in sight', VIEW, '        if (on_screen of [x, y, d.r * _cam.k]) == 0:\n            local ex', '        if true:\n            local ex', DISPLAY),
    ('the sign at the edge looks away from your daughter', VIEW, 'draw_kin_sign of [ex, ey, px of 17, atan2 of [y - ey, x - ex]]', 'draw_kin_sign of [ex, ey, px of 17, atan2 of [ey - y, ex - x]]', DISPLAY),
    ('a gift flies away from you', VIEW, 'dx * 3.0 * (1.0 - t), dy * 3.0 * (1.0 - t), 34 + 2 * i, q[1]]', 'dx * -3.0 * (1.0 - t), dy * -3.0 * (1.0 - t), 34 + 2 * i, q[1]]', DISPLAY),
    ('a sentence hides the hunter it is about', HUD, '        _help.low is (_hides of [game, box.x, low, box.w, box.h]) < (_hides of [game, box.x, top, box.w, box.h])\n', '        _help.low is false\n', DISPLAY),
    ('a sentence jumps while you read it', HUD, '    if _help.id != id:\n', '    if true:\n', DISPLAY),
    ('somebody new sees the giant before the first lunge', VIEW, '        _view.waits is game.tick + BELOW_WAITS\n', '        _view.waits is 0\n', DISPLAY),
    ('somebody new never sees the giant', VIEW, '        if game.tick > _view.waits:\n            _view.waits is 0\n', '', DISPLAY),
    ('the giant is spoken of when only its tail is in the window', VIEW, '    return on_screen of [b.x, b.y, 0]\n', '    return on_screen of [b.x, b.y, 9.0 * b.r]\n', DISPLAY),
    ('what your daughter does out of sight is told', STORY, '            return (_you_see of [game, k]) == 1\n    return false\n', '            return true\n    return false\n', DISPLAY),
    ('nobody says which part died with you', STORY, '            if e.lost >= 0:\n', '            if e.lost >= PARTS:\n', DISPLAY),
    ('half a part is called a dead one', STORY, '                if game.me.parts[e.lost] > 0:\n', '                if game.me.parts[e.lost] > 9:\n', DISPLAY),
    ('the leviathan wears nothing while it is far below', VIEW, 'floor of (240 * fade), game.champion]', 'floor of (240 * fade), null]', PICTURE),
    ('the leviathan wears nothing when it crosses', VIEW, 'links, s.t * 0.05, 255, game.champion]', 'links, s.t * 0.05, 255, null]', PICTURE),
    ('the leviathan wears nothing in the deep', VIEW, 'links, _view.frame * 0.05, 255, game.champion]', 'links, _view.frame * 0.05, 255, null]', PICTURE),
    ('what the giant below wears is as bright as if it were near', "src/creatures.eigs", 'WORN_BELOW is 0.35\n', 'WORN_BELOW is 1.0\n', PICTURE),
]
