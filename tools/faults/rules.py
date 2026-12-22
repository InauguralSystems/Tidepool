"""Faults in the rules of the game. RULES stages the moments, RUNS plays whole runs.

make faults plants each in a copy and demands that the test beside it goes red
(tools/plant.py)."""

RED = "ASSERT FAIL"

RUNS = '"$EIGENSCRIPT" test_runs.eigs'
RULES = '"$EIGENSCRIPT" test_rules.eigs'

FOOD = "src/food.eigs"
HUNTERS = "src/hunters.eigs"
LEVIATHAN = "src/leviathan.eigs"
CONSTANTS = "src/constants.eigs"
CELLS = "src/cells.eigs"
GAME = "src/game.eigs"

FAULTS = [
    ("hunters appear anywhere", FOOD,
     'define far_point(game) as:\n    for k in range of 40:',
     'define far_point(game) as:\n    return [rand_range_f of [0.0, WORLD_W], rand_range_f of [0.0, WORLD_H]]\n    for k in range of 40:', RUNS),
    ("two mouths at once", HUNTERS, 'define may_open(game, h) as:\n', 'define may_open(game, h) as:\n    return 1\n', RULES),
    ("two aims closer than a dash takes to return", HUNTERS,
     '    if game.tick + (aim_stops of h.spec) < game.aimed + DASH_WAIT:\n        return 0\n    return 1',
     "    return 1", RULES),
    ("a mouth opens during the crossing", HUNTERS, "if s.lurks == 1 or h.lunges >= LUNGED_OUT:", "if s.lurks == 1:", RULES),
    ("hunting goes on during the crossing", LEVIATHAN,
     '        if h.stalking == 1 and h.state <= WINDUP:\n            end_hunt of [game, h]\n        else:\n            h.lunges is LUNGED_OUT\n',
     '        h.lunges is h.lunges\n', RULES),
    ("the aim never locks", HUNTERS, "if h.t > h.windup - h.lock:", "if h.t > h.windup:", RULES),
    ("a chasing hunter bites", HUNTERS,
     "if h.state == LUNGE and h.spec.ring == 0.0 and ahead > MOUTH_COS:",
     "if (h.state == LUNGE or h.state == CHASE) and h.spec.ring == 0.0 and ahead > MOUTH_COS:", RULES),
    ("its side bites too", CONSTANTS, "MOUTH_COS is 0.7", "MOUTH_COS is -2.0", RULES),
    ("no safety after a bite", CELLS, "c.safe is SAFE_AFTER_BITE", "c.safe is 0", RULES),
    ("the bar overflows", CELLS, "c.bar is min of [BAR_FULL, c.bar + amount]", "c.bar is c.bar + amount", RUNS),
    ("a run is not decided by its seed", GAME, '    seed_random of seed\n', '    seed_random of (monotonic_ns of null)\n', RUNS),
    ("dash too weak to dodge", CONSTANTS, "DASH_SPEED is 10.0", "DASH_SPEED is 5.0", RULES),
    ("a dash takes the last point", CELLS, "return min of [DASH_COST, max of [0.0, c.bar - 1.0]]", "return DASH_COST", RULES),
    ("an eel rests too short to be bitten", HUNTERS, '"second": 30, "tired": 106', '"second": 30, "tired": 72', RULES),
    ("a ring closes too soon", HUNTERS, '{"windup": 62, "lock": 62', '{"windup": 40, "lock": 40', RULES),
    ("jaw does nothing", CELLS, "return 1 + c.parts[JAW]", "return 1", RULES),
    ("fins do nothing", CELLS, "return CELL_SPEED * (1.0 + FIN_GAIN * c.parts[FINS])", "return CELL_SPEED", RULES),
    ("jet does nothing", CELLS, "return DASH_SPEED + JET_GAIN * c.parts[JET]", "return DASH_SPEED", RULES),
    ("coil does nothing", CONSTANTS, "COIL_WAIT is 24", "COIL_WAIT is 48", RULES),
    ("hide does nothing", CONSTANTS, "HIDE_SHARE is 0.67", "HIDE_SHARE is 1.0", RULES),
    ("filter does not draw plants in", CONSTANTS, "FILTER_PULL is 1.6", "FILTER_PULL is 0.35", RULES),
    ("poison tires nobody", HUNTERS,
     '                    set_state of [h, TIRED]\n                    tell of [game, "poisoned"',
     '                    tell of [game, "poisoned"', RULES),
    ("spikes work from behind", HUNTERS,
     "if c.parts[SPIKES] > 0 and (cell_faces of [c, 0.0 - dx, 0.0 - dy, dist, MOUTH_COS]) == 1:",
     "if c.parts[SPIKES] > 0:", RULES),
    ("hunters keep their size when you divide", GAME, "h.r is h.r * 0.5", "h.r is h.r * 1.0", RULES),
    ("your daughter gets less than half", GAME, 'c.px, c.py, c.bar]\n    k.kin is 1', 'c.px, c.py, c.bar * 0.6]\n    k.kin is 1', RULES),
    ("a full bar gives one part", GAME, "game.picks is 1 + c.full", "game.picks is 1", RULES),
    ("a bite leaves you full", CELLS,
     '    if c.bar < BAR_FULL - 10.0:\n        c.full is 0\n    elif',
     '    if c.bar < 0.0:\n        c.full is 0\n    elif', RULES),
    ("every card can be taken", GAME,
     "    game.offer is [p for p in game.offer if p != part and game.picks > 0]",
     "    game.offer is [p for p in game.offer if p != part]", RULES),
    ("the same part twice in an offer", CELLS,
     "if c.parts[part] == 0 and not (list_contains of [game.ate, kind]):",
     "if c.parts[part] == 0:", RULES),
    ("two daughters", CONSTANTS, "FAMILY_MOST is 1", "FAMILY_MOST is 2", RULES),
    ("the one who leaves stays in sight", GAME,
     '            k.active is 0\n    game.leavers is',
     '            k.active is 1\n    game.leavers is', RULES),
    ("the crossing gives no warning", CONSTANTS, "SWEEP_WARNING is 150", "SWEEP_WARNING is 60", RULES),
    ("the crossing is wider than its lane", LEVIATHAN,
     'local half is LEVI_R[SWEEP_WATER]\n    for c',
     'local half is LEVI_R[SWEEP_WATER] + 5.0\n    for c', RULES),
    ("a bitten leviathan stays big", HUNTERS, '        h.r is boss_radius of h.hp\n        if h.hp == 0', "        if h.hp == 0", RULES),
    ("the beaten leviathan is too fast", HUNTERS,
     '"speeds": [5.0, 7.0, 1.0, 8.0, 2.5, 17.0, 1.0, 1.0, 12.0, 3.6]',
     '"speeds": [5.0, 7.0, 1.0, 8.0, 2.5, 17.0, 1.0, 1.0, 12.0, 6.2]', RULES),
    ("blooms grow back on the screen", FOOD,
     'if left <= 2 and (unseen of [game, game.blooms[b].px, game.blooms[b].py]) == 1:\n            local q is far_point of game',
     'if left <= 2:\n            local q is [game.me.px, game.me.py]', RULES),
    ("in a deep pool one bite kills", CONSTANTS, "DEEP_BITE_MOST is 10.0", "DEEP_BITE_MOST is 30.0", RULES),
    ("in a deep pool an aim is a blink", CONSTANTS, "DEEP_QUICKEST is 8", "DEEP_QUICKEST is 20", RULES),
    ("the depth does not matter to hunger", GAME, "(1.0 + DEEP_HUNGER * game.depth)", "1.0", RULES),
    ("the calm never shrinks", CONSTANTS, "CALM_LEAST is 0.4", "CALM_LEAST is 1.0", RULES),
    ("you are hunted before you have seen how", GAME,
     "if game.calm > 0 and (game.shown == 1 or game.tick - game.entered > SHOW_LATEST):",
     "if game.calm > 0:", RUNS),
    ("a grazer cannot be taken from you", HUNTERS, '    if h.state == LUNGE:\n        hunter_grazes of [game, h]\n', "", RULES),
]
