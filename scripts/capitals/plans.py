# The capitals' plans (src/engine/capitals/<city>.json): where you can walk, what stands where, the streets, the people. Change them
# here and run it again; if `open` or `pools` changed, make the city's rim again too (scripts/blender/capital_rim.py), and if a
# model did, measure what's solid of it first (scripts/capitals/solids.sh).
#
#   python scripts/capitals/plans.py [city ...]
#
# In metres about the middle, x east and z south. A strip of open ground is [ax, az, bx, bz, r], round-ended. A spot is a kind, where, and the
# way its door faces (0 south, toward the camera; pi/2 east). The folk are set out by themselves: guards by each hall's door, people
# talking in twos before the shops and in the squares, walkers along the streets, all clear of whatever's solid.
import heapq, json, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '../../src/engine/capitals')
S, E, W, N = 0, 1.571, -1.571, 3.142
MEET = 1.0  # (MEETING.scale is put in by index.ts)
def ring(cx, cz, rx, rz, r, n=12, a0=0, a1=360):
    """A round street as strips."""
    p = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return [[round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1), r] for a, b in zip(p, p[1:])]
def way(*pts): return [[list(a), list(b)] for a, b in zip(pts, pts[1:])]

CITIES = {
    # Ironforge: a ring of quarters round the Great Forge, the Commons inside the gate to the south-west.
    'ironforge': dict(code='if', wide=112, deep=92, style='ironforge',
        open=[[-5, -5, 5, -5, 15.5], [-34, 23, -20, 24, 11.5], [-46, 26, -40, 24, 6], [0, 28, 0, 28, 6], [-14, 26, 20, 28, 4.6], [24, 23, 32, 22, 11], [34, 18, 42, 2, 4.8], [40, -3, 44, -3, 10], [42, -8, 34, -22, 4.8], [24, -26, 32, -26, 10.5], [24, -28, 0, -35, 4], [-3, -36, 3, -36, 7.5], [0, -35, -24, -28, 4],
              [-32, -26, -24, -26, 10.5], [-34, -22, -44, -4, 4.6], [-44, -4, -36, 18, 4.6], [0, 8, 0, 26, 3.6], [-18, -5, -42, -3, 3.6], [18, -5, 36, -3, 3.6]],
        spots=[['lm_if_forge', 0, -9, S], ['lm_if_anvil', 0, -1.4, S], ['lm_if_throne', 12.4, -13, -0.35], ['t_blacksmith_if', -13, -12.6, 0.35], ['lm_if_statue', 0, 28, S],
               ['t_meeting_stone', -27, 25.6, S], ['t_meeting_ring', -27, 25.6, S], ['t_tavern_if', -35.6, 16, 0.12], ['t_market_if', -19.6, 16.6, -0.1], ['t_home_a_if', -43, 21, 0.9],
               ['t_barracks_if', 29, 14.6, S], ['t_home_b_if', 38.6, 27, -1.2], ['lm_if_tram', 47, -9, -0.3], ['lm_if_tinker', 37, -10.6, 0.15], ['t_hold_if', 28.4, -31.6, S], ['t_den_if', 0, -40, S], ['t_sanctum_if', -28.6, -32, S], ['lm_if_pool', -28, -20.6, S],
               *[['lm_if_brazier', x, z, S] for x, z in ((-9, 7.4), (9, 7.4), (-19, -3.4), (19, -3.4), (-13, 29), (14.6, 24.4), (-36.6, -14), (37, -15.4), (4.4, 21), (-4.4, 21), (-40, 5), (39.8, 8))],
               *[['lm_if_banner', x, z, S] for x, z in ((-24.2, 14.4), (23, 14.8), (35.2, 14.6), (22, -31), (34.8, -31), (-35, -31), (-22, -31))]],
        streets=way((-46, 26), (-27, 25.6), (0, 28), (28, 25), (41, 2), (42, -6), (30, -24), (0, -34), (-28, -25), (-44, -4), (-36, 18), (-27, 25.6)) + way((0, 28), (0, 3)) + way((-44, -4), (-14, -4)) + way((14, -4), (41, -3)),
        flight=dict(at=[-7, 6], face=0.3, land=[-4, 8.6], roost=dict(at=[-10.2, 4.6], face=0.5), beast='gryphon', flyer='folk_flyer_dwarf'), start=[-27, 32.4], board=[-20, 27.4], gate=[-50, 27],
        people=dict(guard=['folk_guard_dwarf'], folk=['folk_man_dwarf', 'folk_woman_dwarf', 'folk_worker_dwarf', 'folk_goodwife_dwarf', 'folk_man_gnome', 'folk_lass_gnome', 'folk_woman_gnome', 'folk_man_human']), props=['t_barrel', 't_crate', 't_sack', 't_crate_b']),
    # Darnassus: terraces round the lake, the Temple of the Moon at its head.
    'darnassus': dict(code='da', wide=112, deep=88, style='darnassus', pools=[[0, 0, 28.2, 13.2, 1]], scatter=dict(kinds=[['mw_bush', 2.0], ['mw_grass', 1.6], ['mw_grass', 1.4], ['mw_flower', 2.8], ['mw_flower', 2.4], ['mw_mush', 2.2], ['f_grass_1_a', 1.5]], n=190, trees=[['un_oak_1~magenta', 1.5], ['un_oak_4~purple', 1.4], ['un_oak_3~magenta', 1.6]], m=14),
        open=[[0, -1, 0, 0, 7.5], [0, -20, 0, 20, 2.6], [-24, 0, 24, 0, 2.4], [-30, 23, 30, 23, 10], [-24, -20, 24, -20, 7], [0, -27, 0, -27, 13], [-37, -18, -37, 18, 9], [37, -18, 37, 18, 9], [-36, -28, -30, -28, 10], [30, -28, 36, -28, 10]],
        spots=[['t_church_da', 0, -30, S], ['lm_da_banktree', 0, -3, S], ['t_grove_da', -33, -32, 0.12], ['t_den_da', -42.4, -15, 0.9], ['t_barracks_da', 38, 4, -0.7], ['t_blacksmith_da', 31, -33, -0.1], ['t_home_a_da', 41, -23, -0.8], ['t_market_da', 24, 17.4, S], ['t_tavern_da', -25, 17.6, S], ['t_home_b_da', -41, 6, 1.1], ['t_home_a_da', 35.6, 20.6, -0.6], ['t_home_b_da', -38, 20, 0.7],
               ['t_meeting_stone', 0, 25, S], ['t_meeting_ring', 0, 25, S], ['lm_da_gazebo', -18, -20.6, S], ['lm_da_gazebo', 18, -20.6, S], ['lm_da_statue', 13.4, 18.6, S], ['lm_da_statue', -11.6, 18.6, S],
               *[['lm_da_lamp', x, z, S] for x, z in ((-4.6, 15), (4.6, 15), (-4.6, -14.6), (4.6, -14.6), (-31, 0), (31, 0), (-10, 29.6), (10, 29.6), (30, 28.6), (-31, 28.6), (-29.4, -21), (29.4, -21))]],
        streets=way((-37, -18), (-37, 23), (0, 23), (37, 23), (37, -18), (0, -18), (-37, -18)) + way((0, 23), (0, -22)) + way((-37, 0), (37, 0)),
        flight=dict(at=[14.6, 28.4], face=-0.3, land=[11.6, 26], roost=dict(at=[17.8, 28.4], face=-0.4), beast='hippogryph', flyer='folk_flyer_nightelf'), start=[0, 31], board=[7.4, 21], gate=[0, 34],
        people=dict(guard=['folk_rogue_nightelf'], folk=['folk_elder_nightelf', 'folk_woman_nightelf', 'folk_man_nightelf', 'folk_lady_nightelf', 'folk_lass_nightelf']), props=['t_barrel', 't_crate', 't_sack']),
    # The Exodar: the Seat of the Naaru in the middle of the wreck, its halls round it.
    'exodar': dict(code='ex', wide=104, deep=84, style='exodar',
        open=[[-3, 0, 3, 0, 14.5], [-33, -19, -27, -19, 13], [27, -19, 33, -19, 13], [0, -27, 0, -27, 9], [0, -20, 0, -10, 3.6], [-14, 29, 14, 29, 11], [0, 12, 0, 22, 4.2], [-12, -5, -22, -12, 4.2], [12, -5, 22, -12, 4.2], [-37, 11, -33, 11, 10], [33, 11, 37, 11, 10], [-34, -8, -35, 4, 3.8], [34, -8, 35, 4, 3.8], [-28, 16, -16, 24, 3.8], [28, 16, 16, 24, 3.8]],
        spots=[['lm_ex_naaru', 0, -2, S], ['t_church_ex', -30, -24.6, S], ['t_totems_ex', 30, -24.6, S], ['lm_ex_arch', 0, -32, S], ['t_barracks_ex', -36, 7, 0.1], ['t_sanctum_ex', 36, 7, -0.1], ['t_tavern_ex', -15.6, 23.6, 0.12], ['t_market_ex', 12.4, 23, -0.1], ['t_blacksmith_ex', 21.6, 27, -0.6], ['t_home_a_ex', -22.4, 29.6, 0.9], ['t_home_b_ex', -40.4, -17, 0.9], ['t_home_a_ex', 40.4, -17, -0.9],
               ['t_meeting_stone', 0, 31, S], ['t_meeting_ring', 0, 31, S], ['lm_ex_hologram', -26, -13, S], *[['lm_ex_crystal', x, z, a] for x, z, a in ((-9.6, -9.4, 0), (9.6, -9.4, 1), (-13, 5.6, 2), (13, 5.6, 3), (22, -10.4, 1), (37, -12, 2), (-41.6, 14.6, 0), (41.6, 14.6, 1), (5.6, -26.6, 2))],
               *[['lm_ex_lamp', x, z, S] for x, z in ((-4.8, 16), (4.8, 16), (-20, -14.6), (18.6, -17), (-6, 24), (6, 24), (-31, 3), (31, 3), (-3.8, -17), (3.8, -17))]],
        streets=way((0, 31), (0, 6)) + way((-12, -5), (-28, -16)) + way((12, -5), (28, -16)) + way((-14, 25), (-35, 12), (-34, -10)) + way((14, 25), (35, 12), (34, -10)) + way((0, -9), (0, -26)),
        flight=dict(at=[8.4, 34], face=-0.3, land=[5, 35.2], roost=dict(at=[11.6, 34.4], face=-0.4), beast='hippogryph', flyer='folk_flywoman_draenei'), start=[0, 37.4], board=[-7.4, 32], gate=[0, 41],
        people=dict(guard=['folk_guard_broken'], folk=['folk_man_draenei', 'folk_lady_draenei', 'folk_elder_draenei', 'folk_woman_draenei', 'folk_goodwife_draenei']), props=['lm_ex_crate']),
    # Silvermoon: the Walk of Elders up from the Shepherd's Gate to the Court of the Sun and Sunfury Spire.
    'silvermoon': dict(code='sm', wide=108, deep=92, style='silvermoon',
        open=[[-5, -15, 5, -15, 14.5], [0, -30, 0, -30, 11], [0, 38, 0, -4, 6.5], [-10, 27, 10, 27, 9.5], [-38, 24, -28, 22, 11.5], [28, 22, 38, 24, 11.5], [-28, 23, 28, 23, 4.4], [-38, -17, -32, -17, 11.5], [32, -17, 38, -17, 11.5], [-32, -15, 32, -15, 4.2], [-35, -8, -36, 14, 3.6], [35, -8, 36, 14, 3.6]],
        spots=[['t_sanctum_sm', 0, -34.6, S], ['lm_sm_fountain', 0, -14, S], ['t_church_sm', -35.6, -22, 0.05], ['t_barracks_sm', 35.6, -22, -0.05], ['t_den_sm', -41, -1.6, 1.571], ['t_market_sm', -36, 17.6, 0.1], ['t_tavern_sm', 33, 16.6, -0.1], ['t_blacksmith_sm', 44, 22.6, -1.0], ['t_home_a_sm', -45.4, 24.6, 1.1], ['t_home_b_sm', 40, 1.6, -1.571], ['t_home_a_sm', -13, 21.6, 0.3], ['t_home_b_sm', 13.4, 21.4, -0.3], ['lm_sm_gate', 0, 41.5, S], ['lm_sm_statue', -12.4, -23, 0.3], ['lm_sm_statue', 12.4, -23, -0.3],
               ['t_meeting_stone', 0, 27, S], ['t_meeting_ring', 0, 27, S], *[['lm_sm_crystal', x, z, S] for x, z in ((-5.4, 5), (5.4, 5), (-14.6, -7), (14.6, -7), (-25, -19), (25, -19), (24.6, 27), (-26, 28.4))],
               *[['lm_sm_planter', x, z, S] for x, z in ((-5.2, 13.6), (5.2, 13.6), (-9.6, -26.6), (9.6, -26.6), (-28, 30.6), (30, 31), (-17.6, -12), (17.6, -12), (43.6, -11), (-43.6, -11))],
               *[[f'lm_sm_tree_{k}', x, z, a] for k, x, z, a in (('a', -9.6, -17.6, 0), ('b', 9.6, -17.6, 1), ('b', -9, -6, 2), ('a', 9, -6, 3), ('a', -26.4, -24, 1), ('b', 26.4, -24, 2), ('a', -29.4, 14.4, 0), ('b', 26, 14.6, 1), ('a', 44, 30, 2), ('b', -42, 32, 1), ('a', -5.4, 18.6, 2), ('b', 5.4, 18.6, 0))]],
        streets=[],
        flight=dict(at=[-8.4, 32], face=0.3, land=[-5, 33.4], roost=dict(at=[-11.6, 32], face=0.5), beast='bat', flyer='folk_flyer_highelf'), start=[0, 34], board=[7.4, 29.4], gate=[0, 44],
        people=dict(guard=['folk_guard_highelf'], folk=['folk_man_highelf', 'folk_lady_highelf', 'folk_elder_highelf', 'folk_woman_highelf']), props=[], walks=[[(0, 34), (0, 2), (-6, -8), (-30, -15)], [(-36, 22), (-10, 23.4), (10, 23.4), (32, 23)], [(34, -14), (35, -6), (36, 12)], [(-35.6, -10), (-36, 12)], [(6, -7), (26, -15), (36, -14)]]),
    # Shattrath: the Terrace of Light, Aldor Rise to the west of it, the Scryers' Tier to the east, the Lower City below.
    'shattrath': dict(code='sh', wide=108, deep=88, style='shattrath', scatter=dict(kinds=[['f_grass_1_a~moor', 1.5], ['f_grass_2_a~moor', 1.5], ['f_grass_1_a', 1.5]], n=110, trees=[['un_oak_2~moss', 1.3]], m=3),
        open=[[-4, -8, 4, -8, 17], [-40, -18, -34, -18, 12], [34, -18, 40, -18, 12], [-18, -10, -30, -16, 4], [18, -10, 30, -16, 4], [-26, 26, 26, 26, 10.5], [0, 6, 0, 24, 4.6], [-38, 22, -34, 22, 9], [34, 22, 38, 22, 9], [-39, -8, -38, 16, 4.2], [39, -8, 38, 16, 4.2], [0, 34, 0, 38, 5]],
        spots=[['lm_sh_terrace', 0, -9, S], ['t_church_sh', -37.6, -23, 0.05], ['t_sanctum_sh', 37.6, -23, -0.05], ['t_barracks_sh', -36.6, 17, 0.4], ['t_tavern_sh', 35.6, 17, -0.4], ['t_market_sh', 17.6, 20.4, -0.1], ['t_blacksmith_sh', -16.6, 20.6, 0.1], ['t_home_a_sh', -27.4, 21.6, 0.1], ['t_home_b_sh', 27.4, 22.4, -0.1], ['t_home_a_sh', -46, -14, 1.2], ['t_home_b_sh', 46, -14, -1.2], ['lm_sh_tent', -8.4, 31.6, 0.4], ['lm_sh_tent', 22, 32.4, -0.4], ['lm_sh_gatepost', -6.4, 35.4, 0.2], ['lm_sh_gatepost', 6.4, 35.4, -0.2],
               ['t_meeting_stone', 0, 25.6, S], ['t_meeting_ring', 0, 25.6, S], *[['lm_sh_crystal', x, z, a] for x, z, a in ((-14, 1.6, 0), (14, 1.6, 1), (-15.4, -17, 2), (15.4, -17, 0), (-31, -9.6, 1), (31, -9.6, 2), (-24, 33, 0), (-42.6, 26, 1), (43, 26, 2))],
               *[['lm_sh_lamp', x, z, S] for x, z in ((-5.6, 10.6), (5.6, 10.6), (-22, -8.4), (22, -8.4), (-10, 21.4), (10, 21.4), (-35, 5), (35, 5), (-30, -26), (30, -26))]],
        streets=way((0, 36), (0, 6)) + way((-37, 22), (-20, 27), (0, 26), (20, 27), (37, 22)) + way((-12, -8), (-34, -16), (-39, -6), (-37, 22)) + way((12, -8), (34, -16), (39, -6), (37, 22)) + way((-13, -8), (-9, 2), (0, 5), (9, 2), (13, -8)),
        flight=dict(at=[9.6, 31.4], face=-0.3, land=[6.4, 33], roost=dict(at=[13, 31.6], face=-0.4), beast='gryphon', flyer='folk_flyer_highelf'), start=[0, 33], board=[-7.4, 25], gate=[0, 42],
        people=dict(guard=['folk_guard_broken', 'folk_guard_highelf'], folk=['folk_man_draenei', 'folk_lady_draenei', 'folk_man_highelf', 'folk_lady_highelf', 'folk_elder_draenei', 'folk_woman_highelf', 'folk_woman_draenei', 'folk_man_orc', 'folk_woman_human']), props=['t_crate', 't_barrel', 't_sack']),
    # Dalaran: a round city on a floating rock, the Violet Citadel at its head, Krasus' Landing out to the west.
    'dalaran': dict(code='dl', wide=118, deep=84, style='dalaran',
        open=[[-10, 0, 10, 0, 32], [0, -28, 0, -28, 10], [-46, 3, -44, 3, 10.5], [-42, 3, -34, 3, 4]],
        spots=[['t_sanctum_dl', 0, -29, S], ['lm_dl_fountain', 0, 0, S], ['lm_dl_statue', 0, -15.6, S], ['t_barracks_dl', 32, -8, -0.75], ['t_church_dl', -29, 17, 0.6], ['t_tavern_dl', 17, 17.4, -0.15], ['t_market_dl', -14.6, 17.6, 0.12], ['t_blacksmith_dl', 27.6, 9, -0.5], ['t_home_a_dl', -18, -17, 0.3], ['t_home_b_dl', -27.6, -12, 0.6], ['t_home_a_dl', 18, -18.4, -0.3], ['t_home_b_dl', 29, 20.6, -0.6], ['lm_dl_tower', -10.4, -22, S], ['lm_dl_tower', 11.4, -23.6, S],
               ['t_meeting_stone', 0, 16.4, S], ['t_meeting_ring', 0, 16.4, S], *[['lm_dl_lamp', x, z, S] for x, z in ((-7, -7), (7, -7), (-7.4, 7), (7.4, 7), (-20, 4.6), (-20, -4), (20, 1), (-6, 25.6), (6, 25.6), (21, 26), (-21, 26), (-38.4, 8.6), (-39, -2.6))],
               *[['lm_dl_planter', x, z, S] for x, z in ((-12.4, 0), (12.4, 0), (-6.4, -18), (6.4, -18), (12, 27.6), (-12.4, 27.6))],
               *[['lm_dl_tree', x, z, a] for x, z, a in ((-13, -8.6, 0.5), (13, -8.6, -0.5), (-13, 8.4, -0.4), (13, 8.4, 0.4), (-23, -11, 0.9), (23.6, 13.4, 0.2), (-25, 6, 1.571))]],
        streets=[],
        flight=dict(at=[-47, 1.4], face=0.3, land=[-44, 4.2], roost=dict(at=[-50.4, 1], face=0.6), beast='gryphon', flyer='folk_flyer_human'), start=[0, 23], board=[7.4, 14.6], gate=[0, 34],
        people=dict(guard=['folk_guard_human'], folk=['folk_lady_human', 'folk_elder_human', 'folk_mage_gnome', 'folk_man_highelf', 'folk_lady_highelf', 'folk_mage_nightelf', 'folk_man_human', 'folk_elder_highelf']), props=['t_crate', 't_barrel'], walks=[[(0, 24), (-9, 9), (-9, -9), (0, -20)], [(-44, 6), (-24, 3), (-10, 4)], [(9, 5), (22, 0), (21, 11), (9, 23)], [(-22, 26), (0, 28), (20, 28)]]),
    # Thunder Bluff: the great mesa with its totem tower, and the three rises on rope bridges.
    'thunderbluff': dict(code='tb', wide=116, deep=88, style='thunderbluff',
        open=[[-6, 4, 6, 8, 23], [-42, -20, -36, -20, 10.5], [36, -22, 42, -22, 11], [40, 24, 40, 24, 12.5], [-30, -14, -18, -6, 1.7], [30, -16, 18, -8, 1.7], [22, 14, 32, 20, 1.7]],
        bridges=[[-30.5, -14.3, -20.5, -7.8], [30.5, -16.4, 20.8, -9.8], [24.6, 15.6, 31, 19.4]],
        spots=[['lm_tb_tower', 0, -4, S], ['t_tavern_tb', -16, 2, 0.4], ['t_market_tb', 15, 1.4, -0.4], ['t_blacksmith_tb', -18, 15.4, 0.8], ['t_home_a_tb', 19, 13, -0.9], ['t_home_b_tb', -8.6, -12, 0.3], ['t_home_a_tb', 10, -11.6, -0.3], ['t_hold_tb', -39, -24, 0.1], ['t_hall_tb', -45.4, -15.4, 1.1], ['t_grove_tb', 39, -26.4, -0.05], ['t_home_b_tb', 47, -18, -1.0], ['t_barracks_tb', 41, 18.4, S], ['lm_tb_mill', -12.6, 23, 0.4], ['lm_tb_totem', 7.4, 25.6, S], ['lm_tb_totem', -7.4, 9.6, 0.3], ['lm_tb_totem', 32.6, 30, -0.3], ['lm_tb_totem', -33, -16.4, 0.4], ['lm_tb_totem', 32, -26, -0.3], ['lm_tb_bonfire', 14.6, 21, S], ['lm_tb_sign', -11.4, 5.8, 0.4], ['lm_tb_sign', 11, 5.6, -0.4],
               ['t_meeting_stone', 0, 14, S], ['t_meeting_ring', 0, 14, S]],
        scatter=dict(kinds=[['f_grass_1_a', 1.5], ['f_grass_2_a', 1.5], ['f_grass_1_a', 1.7], ['f_grass_2_a', 1.7], ['un_stump~brown', 1.5]], n=150, trees=[['un_pine_1~pine', 1.5], ['un_pine_3~pine', 1.4], ['un_pine_5~pine', 1.5]], m=16),
        streets=way((0, 26), (0, 6)) + way((-15, 9), (0, 8), (15, 9)) + way((-17.6, -6), (-12, 3), (0, 8), (12, 2), (18, -8)) + way((0, 14), (22, 14.4)) + way((-33.6, -16.4), (-41, -18)) + way((32.6, -17.4), (41, -19.6)) + way((33.4, 21), (41, 25)),
        flight=dict(at=[7.6, 5.6], face=-0.2, land=[5.4, 8.8], roost=dict(at=[8, 9.4], face=-0.4), beast='wyvern', flyer='folk_flyer_tauren'), start=[0, 22], board=[-7.4, 16], gate=[0, 30],
        people=dict(guard=['folk_guard_tauren'], folk=['folk_man_tauren', 'folk_woman_tauren', 'folk_elder_tauren', 'folk_goodwife_tauren']), props=['t_crate', 't_sack', 't_barrel']),
    # The Undercity: the Trade Quarter ringed by its canal, four quarters off it, the Royal Quarter at the back.
    'undercity': dict(code='uc', wide=112, deep=98, style='undercity', pools=[[0, 0, 13.6, 13.6]],
        open=[[0, 0, 0, 0, 7.6], [0, -16, 0, 16, 2.2], [-16, 0, 16, 0, 2.2], *ring(0, 0, 19, 19, 5.4, 12), [-40, -22, -34, -22, 11.5], [34, -22, 40, -22, 11.5], [-40, 24, -34, 24, 11.5], [34, 24, 40, 24, 11.5], [-15, -12, -28, -19, 3.4], [15, -12, 28, -19, 3.4], [-15, 13, -28, 21, 3.4], [15, 13, 28, 21, 3.4], [0, -20, 0, -34, 3.2], [-3, -39, 3, -39, 8.5], [0, 22, 0, 40, 4.4], [-5, 38, 5, 38, 7], [-39, -14, -39, 16, 2.8], [39, -14, 39, 16, 2.8]],
        spots=[['lm_uc_bank', 0, -0.6, S], ['t_sanctum_uc', -37.4, -27, 0.05], ['t_barracks_uc', 37.4, -27, -0.05], ['t_hall_uc', -37.4, 19, 0.05], ['t_den_uc', 37.4, 19, -0.05], ['lm_uc_throne', 0, -44, S], ['t_tavern_uc', -21, -8.4, 1.0], ['t_market_uc', 21, -8.4, -1.0], ['t_blacksmith_uc', 45.4, -17, -1.0], ['t_home_a_uc', -45.6, -17, 1.0], ['t_home_b_uc', 21.2, 8.6, -1.9], ['t_home_a_uc', -21.2, 8.6, 1.9], ['t_home_b_uc', -45.6, 27, 1.0], ['t_home_a_uc', 45.6, 27, -1.0], ['lm_uc_vats', -31, 30, 0.4],
               ['t_meeting_stone', 0, 36, S], ['t_meeting_ring', 0, 36, S], *[['lm_uc_lamp', x, z, S] for x, z in ((-3.4, 16.6), (3.4, 16.6), (-3.4, -16.6), (3.4, -16.6), (-28, -14), (28, -14), (-28, 16.6), (28, 16.6), (-7.6, -36), (7.6, -36), (-4.6, 28), (4.6, 28), (-41.4, 3), (41.4, 3))],
               *[['lm_uc_skull', x, z, S] for x, z in ((-29, -28), (29, -28), (30, 30))]],
        streets=[],
        flight=dict(at=[-8.4, 39.4], face=0.3, land=[-5.4, 41.6], roost=dict(at=[-10.6, 36.8], face=0.5), beast='bat', flyer='folk_flyer_deathless'), start=[0, 42], board=[7.6, 37.4], gate=[0, 45],
        people=dict(guard=['folk_guard_deathless'], folk=['folk_man_deathless', 'folk_lady_deathless', 'folk_elder_deathless', 'folk_goodwife_deathless']), props=['t_crate', 't_barrel', 't_sack'], walks=[[(0, 31), (0, 21), (13, 14), (30, 22)], [(-13, 14), (-19, 0), (-13, -14), (0, -19), (0, -34)], [(13, -14), (30, -20)], [(-15, -13), (-30, -20), (-39, -12), (-39, 12)]]),
}

def solids():
    t = open(os.path.join(OUT, 'solids.ts')).read() if os.path.exists(os.path.join(OUT, 'solids.ts')) else ''
    return {m[1]: json.loads(m[2]) for m in re.finditer(r'^  (\w+): (\[.*\]),$', t, re.M)}
SOLID = solids()
def model(kind): m = re.match(r'^t_([a-z_]+)_(if|da|ex|tb|uc|sm|sh|dl)$', kind); return f'lm_{m[2]}_{m[1]}' if m else kind
def outside(open_, x, z):
    best = 1e9
    for ax, az, bx, bz, r in open_:
        dx, dz = bx - ax, bz - az; l2 = dx * dx + dz * dz; t = max(0, min(1, ((x - ax) * dx + (z - az) * dz) / l2)) if l2 else 0
        best = min(best, math.hypot(x - ax - dx * t, z - az - dz * t) - r)
    return best

def route(free, a, b):
    """The way a walker takes from a to b round whatever stands between (half-metre steps, then drawn straight)."""
    key = lambda p: (round(p[0] * 2), round(p[1] * 2)); go, end = key(a), key(b); seen, ok, heap = {go: (0, None)}, {}, [(0, go)]
    def clear(k):
        if k not in ok: ok[k] = free(k[0] / 2, k[1] / 2)
        return ok[k]
    while heap:
        _, k = heapq.heappop(heap)
        if k == end: break
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                n, d = (k[0] + dx, k[1] + dz), seen[k][0] + math.hypot(dx, dz)
                if n != k and (n == end or clear(n)) and d < seen.get(n, (1e9,))[0]: seen[n] = (d, k); heapq.heappush(heap, (d + math.dist(n, end), n))
    if end not in seen: return None
    way, k = [], end
    while k: way.append((k[0] / 2, k[1] / 2)); k = seen[k][1]
    way = [a, *way[::-1][1:-1], b]; out, i = [a], 0
    def sight(p, q): n = max(1, math.ceil(math.dist(p, q) / 0.25)); return all(free(p[0] + (q[0] - p[0]) * t / n, p[1] + (q[1] - p[1]) * t / n) for t in range(1, n))
    while i < len(way) - 1: i = next((j for j in range(len(way) - 1, i + 1, -1) if sight(way[i], way[j])), i + 1); out.append(way[i])
    return out

def lay(city, c):
    r = random.Random(sum(map(ord, city))); taken = []; problems = []
    for kind, x, z, a, *_ in c['spots']:
        own = SOLID.get(model(kind)); co, si = math.cos(a), math.sin(a)
        circles = [[lx, lz, q] for lx, lz, q in own] if own else [[0, 0, 5.2 if kind == 't_meeting_ring' else 1.6 if kind == 't_meeting_stone' else 0.6]]
        taken += [(x + lx * co + lz * si, z - lx * si + lz * co, q, kind) for lx, lz, q in circles]
    # (Buildings standing in one another, said so.)
    for i, (x, z, q, k) in enumerate(taken):
        for x2, z2, q2, k2 in taken[:i]:
            if k != k2 and math.hypot(x - x2, z - z2) < q + q2 - 0.2 and not {k, k2} <= {'t_meeting_stone', 't_meeting_ring'}: problems.append(f'{k} in {k2} by {q + q2 - math.hypot(x - x2, z - z2):.1f}')
    f = c['flight']; taken += [(*f['roost']['at'], 1.7, 'roost'), (*f['at'], 1.0, 'flyer'), (*c['board'], 1.6, 'board'), (*f['land'], 1.2, 'landing')]
    for k, p in (('roost', f['roost']['at']), ('flyer', f['at']), ('landing', f['land']), ('board', c['board']), ('start', c['start'])):
        if outside(c['open'], *p) > -0.6: problems.append(f'{k} off the ground')
        for x, z, q, kk in taken:
            if kk not in ('roost', 'flyer', 'landing', 'board') and kk != k and math.hypot(p[0] - x, p[1] - z) < q + (1.4 if k == 'roost' else 0.5): problems.append(f'{k} in {kk}')
    def free(x, z, pad=0.55): return outside(c['open'], x, z) < -0.7 and all(math.hypot(x - a, z - b) > q + pad for a, b, q, _ in taken)
    folk, who = [], c['people']; n = 0
    def person():
        nonlocal n; n += 1; return who['folk'][(n * 7 + n // len(who['folk'])) % len(who['folk'])]
    halls = [s for s in c['spots'] if s[0].startswith('t_') and 'meeting' not in s[0]]
    for kind, x, z, a, *_ in halls:
        own = SOLID.get(model(kind), [[0, 0, 4]]); front = max(lz + q for lx, lz, q in own if abs(lx) < q + 0.6) if any(abs(lx) < q + 0.6 for lx, lz, q in own) else 4; co, si = math.cos(a), math.sin(a)
        put = lambda lx, lz: (round(x + lx * co + lz * si, 1), round(z - lx * si + lz * co, 1))
        if re.search('barracks|sanctum|church|hold|grove', kind):
            for s in (-1, 1):
                for w in (2.4, 3.2, 1.8):
                    p = put(s * w, front + 0.9)
                    if free(*p): folk.append([who['guard'][len(folk) % len(who['guard'])], *p, round(a, 2)]); taken.append((*p, 0.5, 'folk')); break
        if re.search('tavern|market|blacksmith|home|hall|den', kind):
            for lx, lz in ((1.6, front + 1.8), (-2.2, front + 1.6), (2.6, front + 2.6)):
                p, q = put(lx, lz), put(lx + 1.3, lz + 0.5)
                if free(*p) and free(*q):
                    d = math.atan2(q[0] - p[0], q[1] - p[1]); folk += [[person(), *p, round(d, 2)], [person(), *q, round(d + math.pi, 2)]]; taken += [(*p, 0.5, 'folk'), (*q, 0.5, 'folk')]; break
    for _ in range(400):
        if len(folk) >= 40: break
        ax, az, bx, bz, rr = r.choice([o for o in c['open'] if o[4] > 6]); t = r.random(); g, d = r.random() * math.tau, r.random() ** 0.5 * (rr - 1.5); p = (round(ax + (bx - ax) * t + math.cos(g) * d, 1), round(az + (bz - az) * t + math.sin(g) * d, 1)); h = r.random() * math.tau; q = (round(p[0] + math.sin(h) * 1.4, 1), round(p[1] + math.cos(h) * 1.4, 1))
        if free(*p, 1.2) and free(*q, 1.2) and all(math.hypot(p[0] - w[1], p[1] - w[2]) > 6 for w in folk): folk += [[person(), *p, round(h, 2)], [person(), *q, round(h + math.pi, 2)]]; taken += [(*p, 0.5, 'folk'), (*q, 0.5, 'folk')]
    # (Walkers: along the streets, a step to the side of the middle, round whatever stands in it.)
    walks = c.get('walks') or [[tuple(w[0]) for w in c['streets'][i:i + 3]] + [tuple(c['streets'][min(i + 2, len(c['streets']) - 1)][1])] for i in range(0, len(c['streets']) - 2, 3)]
    for w in walks[:6]:
        pts = []
        for x, z in w:
            for d in range(0, 14):
                spots = [(round(x + math.cos(k * math.pi / 4) * d * 0.7, 1), round(z + math.sin(k * math.pi / 4) * d * 0.7, 1)) for k in range(8)]; ok = [p for p in spots if free(*p, 0.6)]
                if ok: pts.append(list(ok[0])); break
        if len(pts) > 1: folk.append([person(), *pts[0], 0, pts])
    # Clutter by the shops' walls.
    bits = []
    for kind, x, z, a, *_ in halls:
        if not c['props'] or not re.search('tavern|market|blacksmith|home', kind): continue
        own = SOLID.get(model(kind), [[0, 0, 4]]); co, si = math.cos(a), math.sin(a)
        for _ in range(30):
            if sum(b[5] == kind + str(x) for b in bits) >= 3: break
            lx, lz, q = r.choice(own); g = r.uniform(-0.9, 0.9); lx, lz = lx + math.sin(g) * (q + 0.55), lz + math.cos(g) * (q + 0.55); p = (round(x + lx * co + lz * si, 1), round(z - lx * si + lz * co, 1))
            if abs(lx) > 1.3 and free(*p, 0.35) : k = r.choice(c['props']); bits.append([k, *p, round(r.random() * 3, 1), 4 if k.startswith('t_') else 1, kind + str(x)]); taken.append((*p, 0.5, 'bit'))
    if 't_barracks_' + c['code'] in [s[0] for s in c['spots']]:
        s = next(s for s in c['spots'] if s[0].startswith('t_barracks')); own = SOLID.get(model(s[0]), [[0, 0, 4]]); placed = 0
        for g in [k * 0.5 for k in range(-6, 7)]:
            p = (round(s[1] + math.sin(s[3] + g) * 9, 1), round(s[2] + math.cos(s[3] + g) * 9, 1))
            if placed < 3 and abs(g) > 0.4 and free(*p, 0.6): bits.append([['t_target', 't_weaponrack', 't_target'][placed], *p, round(s[3], 1), 4]); taken.append((*p, 0.8, 'bit')); placed += 1
    # What grows on open ground: grass and flowers clear of the streets, a few small trees by its edges.
    grow = c.get('scatter'); green = []
    def off(x, z): return min([math.hypot(x - a[0] - (b[0] - a[0]) * t, z - a[1] - (b[1] - a[1]) * t) for a, b in c['streets'] for t in [max(0, min(1, ((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / max(1e-6, math.dist(a, b) ** 2)))]] or [9])
    if grow:
        for _ in range(6000):
            x, z = round(r.uniform(-c['wide'] / 2, c['wide'] / 2), 1), round(r.uniform(-c['deep'] / 2, c['deep'] / 2), 1); d = outside(c['open'], x, z)
            if d > -0.5 or off(x, z) < 2.6 or any(outside([[*b, 3]], x, z) < 0 for b in c.get('bridges', [])): continue
            trees = [g for g in green if g[5]]
            if len(trees) < grow['m'] and -3.4 < d and free(x, z, 1.7) and off(x, z) > 3.6 and all(math.hypot(x - g[1], z - g[2]) > 9 for g in trees): k, sc = r.choice(grow['trees']); green.append([k, x, z, round(r.random() * 6, 1), round(sc * r.uniform(0.85, 1.15), 2), 1]); taken.append((x, z, 0.5, 'tree'))
            elif len(green) - len(trees) < grow['n'] and free(x, z, 0.2) and (d > -3 or r.random() < 0.5): k, sc = r.choice(grow['kinds']); green.append([k, x, z, round(r.random() * 6, 1), round(sc * r.uniform(0.8, 1.2), 2), 0])
    bits += green
    for f_ in folk:
        if len(f_) < 5: continue
        way = [f_[4][0]]
        for p in f_[4][1:]:
            leg = route(lambda x, z: free(x, z, 0.5), way[-1], p)
            if leg: way += leg[1:]
            else: problems.append(f'no way for a walker to {p}')
        f_[4] = [[round(x, 1), round(z, 1)] for x, z in way]
    was = os.path.join(OUT, city + '.json'); old = json.load(open(was)) if os.path.exists(was) else {}
    out = dict(about=f'{city}: made by scripts/capitals/plans.py; change it there.', wide=c['wide'], deep=c['deep'], style=c['style'], open=c['open'], pools=c.get('pools', []), bridges=c.get('bridges', []), cliffs=old.get('cliffs', []), spots=c['spots'], bits=[b[:5] for b in bits] + old.get('trees', []), trees=old.get('trees', []), streets=c['streets'], folk=folk, **{k: c[k] for k in ('flight', 'start', 'board', 'gate')})
    lines = ['  ' + json.dumps(k) + ': ' + ('[\n' + ',\n'.join('    ' + json.dumps(row) for row in v) + '\n  ]' if k in ('spots', 'folk') else json.dumps(v)) for k, v in out.items()]
    open(was, 'w').write('{\n' + ',\n'.join(lines) + '\n}\n'); print(city, f"{len(folk)} folk, {len(bits)} bits", '; '.join(sorted(set(problems))) or 'clear')

if __name__ == '__main__':
    for city, c in CITIES.items():
        if not sys.argv[1:] or city in sys.argv[1:]: lay(city, c)
