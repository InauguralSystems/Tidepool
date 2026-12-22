"""Faults that make the picture tell something else than the rules do.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

PICTURE = '"$EIGENSCRIPT" test_picture.eigs'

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
    ("the picture throws the dice of the pool", VIEW, "    _view.frame is _view.frame + 1\n", "    _view.frame is _view.frame + 1\n    _unlucky is random_int of [0, 9]\n", PICTURE),
    ("the story throws the dice of the pool", STORY, "define story_tick(story, game) as:\n", "define story_tick(story, game) as:\n    _unlucky is random_int of [0, 9]\n", PICTURE),
    ("the picture feeds you", VIEW, "    _view.frame is _view.frame + 1\n", "    _view.frame is _view.frame + 1\n    game.me.bar is game.me.bar + 0.001\n", PICTURE),
]
