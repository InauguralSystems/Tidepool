"""Faults that make the picture tell something else than the rules do.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL|GFX ORACLE MISMATCH"

PICTURE = '"$EIGENSCRIPT" test_picture.eigs'
# real pixels, in a window that nobody sees
PIXELS = 'SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software "$EIGENSCRIPT" tools/gfx_oracle.eigs'

VIEW = "src/view.eigs"
HUNTERS = "src/hunters.eigs"
CREATURES = "src/creatures.eigs"
STORY = "src/story.eigs"

FAULTS = [
    ("the lane forgets that it still swims", HUNTERS, "    return [go[0] - along * fx, go[1] - along * fy, along + (lunge_reach of h) + h.r]", "    return [0.0, 0.0, (lunge_reach of h) + h.r]", PICTURE),
    ("the lane forgets an older speed", HUNTERS, "    local slide is keeps * (1.0 - (pow of [keeps, ticks])) / (1.0 - keeps)", "    local slide is 0.0", PICTURE),
    ("the lane ends at the middle of the mouth", HUNTERS, "along + (lunge_reach of h) + h.r]", "along + (lunge_reach of h)]", PICTURE),
    ("the lane is drawn too wide", CREATURES, "long, half * 2.0 * 64 / 60, ang, alpha]", "long, half * 2.4 * 64 / 60, ang, alpha]", PICTURE),
    ("a jelly drifts away from its ring", HUNTERS, "        h.vx is 0.0\n        h.vy is 0.0\n    tell of [game, \"windup\"", "    tell of [game, \"windup\"", PICTURE),
    ("the lane of the crossing goes when the warning is over", VIEW, "    if SWEEP_REACH - from_ > 1.0:", "    if SWEEP_REACH - from_ > 1.0 and set == 0:", PICTURE),
    ("the lane of the crossing does not get shorter", VIEW, "    local head is _sweep_head of s\n    if SWEEP_REACH - from_", "    local head is _sweep_head of s\n    from_ is 0.0 - SWEEP_REACH\n    if SWEEP_REACH - from_", PICTURE),
    ("the lane of the crossing wraps round the pool", VIEW,
     "    return [(screen_x of s.px) + (cos of s.ang) * s.along * _cam.k, (screen_y of s.py) + (sin of s.ang) * s.along * _cam.k]",
     "    return [screen_x of (s.px + (cos of s.ang) * s.along), screen_y of (s.py + (sin of s.ang) * s.along)]", PICTURE),
    ("a lane never says that its aim has stopped", VIEW, "            if h.t > h.windup - h.lock:\n                set is 1\n", "            if h.t > h.windup - h.lock:\n                set is 0\n", PICTURE),
    ("hunters are painted smaller than they bite", CREATURES, "    local k is r / HUNT_BAKED\n    _draw_stalk of [family", "    local k is r * 0.75 / HUNT_BAKED\n    _draw_stalk of [family", PIXELS),
    ("you are painted smaller than you are", VIEW, "LINE_SHOWN is 1.15", "LINE_SHOWN is 0.8", PIXELS),
    ("the leviathan is painted much bigger than it is", CREATURES, "HEAD_SHOWN is 0.9", "HEAD_SHOWN is 1.4", PIXELS),
    ("your daughter looks like you", VIEW, "            _draw_cell of [c, \"kin\"]\n    if game.me.active", "            _draw_cell of [c, \"me\"]\n    if game.me.active", PIXELS),
    ("the picture throws the dice of the pool", VIEW, "    _view.frame is _view.frame + 1\n", "    _view.frame is _view.frame + 1\n    _unlucky is random_int of [0, 9]\n", PICTURE),
    ("the story throws the dice of the pool", STORY, "define story_tick(story, game) as:\n", "define story_tick(story, game) as:\n    _unlucky is random_int of [0, 9]\n", PICTURE),
    ("the picture feeds you", VIEW, "    _view.frame is _view.frame + 1\n", "    _view.frame is _view.frame + 1\n    game.me.bar is game.me.bar + 0.001\n", PICTURE),
]
