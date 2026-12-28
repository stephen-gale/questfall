# The capitals' plans (src/engine/capitals/<city>.json): where you can walk, what stands where, the streets, the people. Change them
# here and run it again; if `open` or `pools` changed, make the city's rim again too (scripts/blender/capital_rim.py), and if a
# model did, measure what's solid of it first (scripts/capitals/solids.sh).
#
#   python scripts/capitals/plans.py [city ...]
#
# In metres about the middle, x east and z south. A strip of open ground is [ax, az, bx, bz, r], round-ended. A spot is a kind, where, and the
# way its door faces (0 south, toward the camera; pi/2 east). `halls` are where the trainers' buildings stand: Orgrimmar's own in
# Thunder Bluff, Stormwind's in every other (Steve 2026-12-27: one building a class, the same shape everywhere); what each is and
# what's solid of it, halls.json.
# `flank` is the city's own that stands either side of their doors. The folk are set out by themselves: guards by each hall's door, people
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
    # Stormwind (Steve 2026-12-28: "Ensure stormwind looks like stormwind"): WoW's districts where its map has them, each its own island
    # in the canals: the Valley of Heroes' bridge up to the Trade District, the Stockade on its islet behind it, Cathedral Square and the
    # Dwarven District to the north, Old Town and the Keep to the east, the Mage Quarter, Lion's Rest and the harbour to the west.
    # Open water only where WoW's map has it: the sea off the harbour and Lion's Rest, and the lake under the Valley of Heroes; elsewhere
    # canals between districts, and walls (Steve 2026-12-28: "shouldn't just the north west side be water around the city?").
    'kingsreach': dict(code='sw', wide=146, deep=124, style='stormwind',
        pools=[[7, 10, 31, 21, 1], [6, 69, 22, 41, 1], [2, -31, 7, 22, 1], [41, -24, 7, 18, 1], [-46, 2.5, 27, 5.5, 1], [-97, -36, 30, 44, 1]],
        wards=[['valley', -10, 28, 22, 70], ['stockade', -1, -9, 13, -2], ['trade', -19.5, -7, 32, 28], ['oldtown', 32, -7, 74, 44], ['keep', 40.5, -64, 74, -7], ['dwarven', 1.5, -64, 40.5, -7], ['cathedral', -44, -64, 1.5, -7], ['harbour', -74, -64, -44, -25], ['park', -74, -25, -44, 3], ['mage', -74, 3, -19.5, 44]],
        open=[[-4, 9, 16, 9, 9], [-4, 17, 16, 17, 9], [6, 24, 6, 33, 5.5], [6, 34, 6, 34, 7.5], [6, 36, 6, 57, 3.5],
              [6, 2, 6, -3.4, 2.6], [-10, 5, -11, -15, 2.6], [20, 5, 20, -17, 2.6], [22, 17.5, 40, 17.5, 2.6], [-11, 18, -27, 18, 2.6],
              [-30, -22, -16, -22, 11], [-23, -34, -23, -30, 13], [-36, -37, -34, -34, 7], [-7, -20, 9, -20, 2.4], [-38, -17, -50, -14, 3.2],
              [15, -24, 25, -24, 10], [20, -36, 22, -36, 9], [33, -20, 47, -20, 2.4],
              [57, -26, 57, -26, 13], [55, -16, 53, 0, 4], [47, 8, 61, 8, 10.5], [47, 20, 61, 20, 9],
              [-47, 17, -33, 17, 9.5], [-45, 26, -35, 26, 7], [-49, -7, -48, 12, 2.4], [-59, -13, -53, -13, 9.5], [-57, -20, -57, -34, 3.4], [-58, -42, -58, -34, 7]],
        halls=dict(barracks=[65, 4, 0], archery=[10.5, -29.5, 0], sanctum=[-41, 13, 0], tavern=[44.5, 1.7, 0.15], church=[-10.5, -28, -0.35], hall=[-51.5, 14.5, 0.4], totems=[-50, -17.5, -0.15], grove=[-62, -16.5, 0.2], barrow=[-37, -38, 0.2], library=[48.5, -26, 0.5]), flank=['lm_kr_lamp'],
        spots=[['lm_sw_bank', -1.8, 2.2, S], ['t_home_rose_sw', 13.2, 2.4, S], ['t_blacksmith_sw', -9.5, 11, 0.5], ['t_market_sw', 20, 10.5, -0.35], ['lm_sw_gate', 6, 28.4, S], ['lm_sw_stockade', 6, -10, S],
               ['lm_sw_turalyon', 6, 34, S], ['lm_sw_khadgar', 0.2, 43.5, 0.3], ['lm_sw_alleria', 11.8, 43.5, -0.3], ['lm_sw_kurdran', 0.2, 53, 0.3], ['lm_sw_danath', 11.8, 53, -0.3],
               ['lm_sw_cathedral', -23, -42, S], ['lm_sw_cityhall', -36.5, -24.5, 0.5], ['lm_sw_fountain', -23, -21, S], ['t_home_cath_sw', -9.5, -35.5, -0.3],
               ['lm_sw_forge', 20.5, -39.5, S], ['lm_sw_tram', 31.5, -28, -0.45], ['lm_sw_fountain', 20, -24.5, S], ['t_home_dwarf_sw', 29.5, -37, -0.45],
               ['lm_sw_keep', 57, -38, S], ['lm_sw_si7', 44.6, 23.6, 0.45], ['lm_sw_champions', 65, 19, -0.35], ['lm_sw_fountain', 54, 12, S], ['t_home_old_sw', 40.4, 11.2, 0.9],
               ['t_home_recluse_sw', -30.5, 12, -0.3], ['t_home_mage_sw', -53, 23.5, 0.9], ['lm_sw_lionsrest', -56, -8.5, S], ['lm_sw_lion', -58, -45, S],
               ['lm_sw_dock', -16.6, 9.5, W], ['lm_sw_dock', 28.4, 9, E], ['lm_sw_boat', -18.5, 4, 0.4], ['lm_sw_boat', 31.5, 13, 0.2], ['lm_sw_boat', 0, -26, 0.5], ['lm_sw_boat', 41, -12, 1.2], ['lm_sw_boat', -31, 4, 1.5], ['lm_sw_ship', -67.8, -41, S],
               ['t_meeting_stone', 6, 13.4, S], ['t_meeting_ring', 6, 13.4, S],
               *[['lm_kr_planter', x, z, S] for x, z in ((-6.5, 21.5), (18.8, 22.4), (-31, -17), (-15, -17), (-31, -27.5), (-15, -27.5), (13.6, -20.5), (64, -18.6), (48, 14.5), (60, 25.5), (-38, 22.5))],
               *[['lm_kr_bed', *b] for b in ((-23, -13.4, S), (57, -17.2, S), (0.5, 23.6, S))], ['lm_kr_wagon', -8, 16.8, 0.5], ['lm_kr_wagon', 25, -16.6, 0.3],
               *[['lm_kr_pine', x, z, S] for x, z in ((-64.5, -7.5), (-46.8, 21), (-33, 24), (66, -26))]],
        pairs=('lm_kr_lamp', [(6, 38), (-3.5, 18), (6, 0.6), (25, 17.5), (-14, 18), (-24, 18), (-23, -27), (27, -20), (54, -8), (54, 21), (20, 7), (-13, -17), (-57, -24)]),
        streets=way((6, 57), (6, -4)) + way((-10, 8), (-10, -14), (-15, -20), (-23, -26), (-23, -36)) + way((-10, 8), (22, 8)) + way((20, 8), (20, -20), (14, -20), (-8, -20), (-15, -20)) + way((20, -20), (47, -20), (57, -20), (57, -31)) + way((6, 18), (22, 17.5), (40, 17.5), (54, 17.5), (54, 6), (53, 0), (55, -16), (57, -20)) + way((54, 17.5), (54, 26)) + way((6, 18), (-16.5, 18), (-27, 18), (-46, 18), (-48, 12), (-49, -8), (-50, -13), (-41.5, -15.8), (-38, -17), (-26, -17), (-15, -20)) + way((-50, -13), (-57, -13), (-57, -27.5), (-57, -40)) + way((13, 21), (6, 18)),
        flight=dict(at=[13.2, 21.6], face=-0.3, land=[10.6, 23.4], roost=dict(at=[16.2, 20.4], face=-0.4), beast='gryphon', flyer='folk_flyer_human'), start=[6, 30.6], gate=[6, 61],
        people=dict(guard=['folk_guard_human'], folk=['folk_cook_human', 'folk_elder_human', 'folk_lady_human', 'folk_worker_human', 'folk_goodwife_human', 'folk_man_human', 'folk_woman_human', 'folk_lass_human', 'folk_man_dwarf', 'folk_woman_gnome', 'folk_man_nightelf', 'folk_worker_dwarf']), props=['t_barrel', 't_crate', 't_sack', 't_crate_b']),
    # Ironforge: a ring of quarters round the Great Forge, the Commons inside the gate to the south-west.
    'ironforge': dict(code='if', wide=112, deep=92, style='ironforge',
        open=[[-5, -5, 5, -5, 15.5], [-34, 23, -20, 24, 11.5], [-46, 26, -40, 24, 6], [0, 28, 0, 28, 6], [-14, 26, 20, 28, 4.6], [24, 23, 32, 22, 11], [34, 18, 42, 2, 4.8], [40, -3, 44, -3, 10], [42, -8, 34, -22, 4.8], [24, -26, 32, -26, 10.5], [24, -28, 0, -35, 4], [-3, -36, 3, -36, 7.5], [0, -35, -24, -28, 4],
              [-32, -26, -24, -26, 10.5], [-34, -22, -44, -4, 4.6], [-44, -4, -36, 18, 4.6], [0, 8, 0, 26, 3.6], [-18, -5, -42, -3, 3.6], [18, -5, 36, -3, 3.6]],
        halls=dict(barracks=[26, 18.5, 0], archery=[33, -28, 0], sanctum=[-28.5, -32, 0], tavern=[-41, 19, 0.5], church=[-38.5, -30, 0], hall=[-4.5, -40, 0], totems=[5, -38, -0.15], grove=[-18, 17, 0], barrow=[39, 22, -0.3], library=[-9.5, 17.5, -0.3]), flank=['lm_if_brazier', 'lm_if_banner'],
        spots=[['lm_if_forge', 0, -9, S], ['lm_if_anvil', 0, -1.4, S], ['lm_if_throne', 12.4, -13, -0.35], ['t_blacksmith_if', -12.5, -14, 0], ['lm_if_statue', 0, 28, S],
               ['t_meeting_stone', -27, 25.6, S], ['t_meeting_ring', -27, 25.6, S], ['t_market_if', -29.5, 15.5, 0], ['t_home_a_if', -18, -23.5, -0.3],
               ['t_home_b_if', 48.5, -1.5, 0], ['lm_if_tram', 47, -9, -0.3], ['lm_if_tinker', 37, -10.6, 0.15], ['lm_if_pool', -28, -20.6, S],
               *[['lm_if_brazier', x, z, S] for x, z in ((-9, 7.4), (9, 7.4), (4.4, 21), (-4.4, 21))]],
        pairs=('lm_if_brazier', [(-19, -4), (19, -4), (-13, 27), (14, 27), (36, -15), (-40, 5), (39, 6)]),
        streets=way((-46, 26), (-27, 25.6), (0, 28), (28, 25), (41, 2), (42, -6), (30, -24), (0, -34), (-28, -25), (-44, -4), (-36, 18), (-27, 25.6)) + way((0, 28), (0, 3)) + way((-44, -4), (-14, -4)) + way((14, -4), (41, -3)),
        flight=dict(at=[-7, 6], face=0.3, land=[-2.5, 7.6], roost=dict(at=[-10.2, 4.6], face=0.5), beast='gryphon', flyer='folk_flyer_dwarf'), start=[-27, 32.4], gate=[-50, 27],
        people=dict(guard=['folk_guard_dwarf'], folk=['folk_man_dwarf', 'folk_woman_dwarf', 'folk_worker_dwarf', 'folk_goodwife_dwarf', 'folk_man_gnome', 'folk_lass_gnome', 'folk_woman_gnome', 'folk_man_human']), props=['t_barrel', 't_crate', 't_sack', 't_crate_b']),
    # Darnassus: terraces round the lake, the Temple of the Moon at its head.
    'darnassus': dict(code='da', wide=112, deep=88, style='darnassus', pools=[[0, 0, 28.2, 13.2, 1]], scatter=dict(kinds=[['mw_bush', 2.0], ['mw_grass', 1.6], ['mw_grass', 1.4], ['mw_flower', 2.8], ['mw_flower', 2.4], ['mw_mush', 2.2], ['f_grass_1_a', 1.5]], n=190, trees=[['un_oak_1~magenta', 1.5], ['un_oak_4~purple', 1.4], ['un_oak_3~magenta', 1.6]], m=14),
        open=[[0, -1, 0, 0, 7.5], [0, -20, 0, 20, 2.6], [-24, 0, 24, 0, 2.4], [-30, 23, 30, 23, 10], [-24, -20, 24, -20, 7], [0, -27, 0, -27, 13], [-37, -18, -37, 18, 9], [37, -18, 37, 18, 9], [-36, -28, -30, -28, 10], [30, -28, 36, -28, 10]],
        halls=dict(barracks=[34, -31.5, 0], archery=[-28.5, 19, -0.3], sanctum=[10.5, 17.5, -0.15], tavern=[-17.4, 17.5, 0], church=[-9.2, 17, 0], hall=[-42.5, -18.5, 0.3], totems=[-38, -33, 0], grove=[-27.5, -33.5, 0], barrow=[-16, -22.5, 0], library=[32, 17, 0]), flank=['lm_da_lamp'],
        spots=[['lm_da_church', 0, -30, S], ['lm_da_banktree', 0, -3, S], ['t_blacksmith_da', 19.5, -24, 0], ['t_home_a_da', 42.5, -19, -0.5], ['t_market_da', 24, 17.5, 0], ['t_home_b_da', -42, 7.5, 0.8], ['t_home_a_da', 42.5, 18.5, -0.3], ['t_home_b_da', -42, 16, 0.8],
               ['t_meeting_stone', 0, 25, S], ['t_meeting_ring', 0, 25, S], ['lm_da_gazebo', -18, -20.6, S], ['lm_da_gazebo', 18, -20.6, S], ['lm_da_statue', 13.4, 18.6, S], ['lm_da_statue', -11.6, 18.6, S],
               *[['lm_da_lamp', x, z, S] for x, z in ((-4.6, 15), (4.6, 15), (-4.6, -14.6), (4.6, -14.6), (-10, 29.6), (10, 29.6), (30, 28.6), (-30, 28.6))]],
        pairs=('lm_da_lamp', [(-23, -18), (24, -18)]),
        streets=way((-37, -18), (-37, 23), (0, 23), (37, 23), (37, -18), (0, -18), (-37, -18)) + way((0, 23), (0, -22)) + way((-37, 0), (37, 0)) + way((14, 27.4), (9, 23)),
        flight=dict(at=[14.6, 28.4], face=-0.3, land=[11.6, 26], roost=dict(at=[17.8, 28.4], face=-0.4), beast='hippogryph', flyer='folk_flyer_nightelf'), start=[0, 31], gate=[0, 34],
        people=dict(guard=['folk_rogue_nightelf'], folk=['folk_elder_nightelf', 'folk_woman_nightelf', 'folk_man_nightelf', 'folk_lady_nightelf', 'folk_lass_nightelf']), props=['t_barrel', 't_crate', 't_sack']),
    # The Exodar: the Seat of the Naaru in the middle of the wreck, its halls round it.
    'exodar': dict(code='ex', wide=104, deep=84, style='exodar',
        open=[[-3, 0, 3, 0, 14.5], [-33, -19, -27, -19, 13], [27, -19, 33, -19, 13], [0, -27, 0, -27, 9], [0, -20, 0, -10, 3.6], [-14, 29, 14, 29, 11], [0, 12, 0, 22, 4.2], [-12, -5, -22, -12, 4.2], [12, -5, 22, -12, 4.2], [-37, 11, -33, 11, 10], [33, 11, 37, 11, 10], [-34, -8, -35, 4, 3.8], [34, -8, 35, 4, 3.8], [-28, 16, -16, 24, 3.8], [28, 16, 16, 24, 3.8]],
        halls=dict(barracks=[-31, -25.5, 0], archery=[29, -25, 0], sanctum=[41, 6.5, 0], tavern=[-20.5, 28.5, 0.4], church=[-19.5, -25.5, 0], hall=[29, 5.5, 0], totems=[41, -22.5, -0.3], grove=[-41, 7, 0.15], barrow=[-29, 6.5, 0], library=[-8.5, 18, 0]), flank=['lm_ex_lamp', 'lm_ex_crystal'],
        spots=[['lm_ex_naaru', 0, -2, S], ['lm_ex_arch', 0, -32, S], ['t_market_ex', 12, 20.5, 0.15], ['t_blacksmith_ex', 21.5, 28, -0.3], ['t_home_b_ex', -41.5, -17, 0.8],
               ['t_meeting_stone', 0, 31, S], ['t_meeting_ring', 0, 31, S], ['lm_ex_hologram', -26, -13, S], *[['lm_ex_crystal', x, z, a] for x, z, a in ((-9.6, -9.4, 0), (9.6, -9.4, 1), (-13, 5.6, 2), (13, 5.6, 3), (22, -10.4, 1), (37, -12, 2), (-41.6, 14.6, 0), (41.6, 14.6, 1), (5.6, -26.6, 2))],
               *[['lm_ex_lamp', x, z, S] for x, z in ((-4.8, 12.6), (4.8, 12.6), (-6, 24), (6, 24), (-3.8, -17), (3.8, -17))]],
        pairs=('lm_ex_lamp', [(-19, -10), (19, -10), (-34.5, 2), (34.5, 2)]),
        streets=way((0, 31), (0, 6)) + way((-12, -5), (-28, -16)) + way((12, -5), (28, -16)) + way((-14, 25), (-35, 12), (-34, -10)) + way((14, 25), (35, 12), (34, -10)) + way((0, -9), (0, -26)),
        flight=dict(at=[8.4, 34], face=-0.3, land=[6.2, 37.2], roost=dict(at=[11.6, 34.4], face=-0.4), beast='hippogryph', flyer='folk_flywoman_draenei'), start=[0, 37.4], gate=[0, 41],
        people=dict(guard=['folk_guard_broken'], folk=['folk_man_draenei', 'folk_lady_draenei', 'folk_elder_draenei', 'folk_woman_draenei', 'folk_goodwife_draenei']), props=['lm_ex_crate']),
    # Silvermoon: the Walk of Elders up from the Shepherd's Gate to the Court of the Sun and Sunfury Spire.
    'silvermoon': dict(code='sm', wide=108, deep=92, style='silvermoon',
        open=[[-5, -15, 5, -15, 14.5], [0, -30, 0, -30, 11], [0, 38, 0, -4, 6.5], [-10, 27, 10, 27, 9.5], [-38, 24, -28, 22, 11.5], [28, 22, 38, 24, 11.5], [-28, 23, 28, 23, 4.4], [-38, -17, -32, -17, 11.5], [32, -17, 38, -17, 11.5], [-32, -15, 32, -15, 4.2], [-35, -8, -36, 14, 3.6], [35, -8, 36, 14, 3.6]],
        halls=dict(barracks=[39.5, -21, -0.3], archery=[-37, -21.5, 0], sanctum=[11, -23.5, 0], tavern=[29.5, 15, 0], church=[-11.5, -23.5, 0], hall=[-25.5, -22, 0], totems=[-40.5, 17.5, 0], grove=[28, -23, 0.15], barrow=[15, 29, -0.8], library=[-17.5, 14.5, -0.3]), flank=['lm_sm_planter', 'lm_sm_crystal'],
        spots=[['lm_sm_sanctum', 0, -34.6, S], ['lm_sm_fountain', 0, -14, S], ['t_market_sm', -27, 15.5, 0], ['t_blacksmith_sm', 44.5, 19, 0], ['t_home_a_sm', -22.5, 28, -0.8], ['t_home_b_sm', 21, 16.5, 0], ['t_home_b_sm', 37, 18.5, -0.3], ['lm_sm_gate', 0, 41.5, S], ['lm_sm_statue', -12.4, -23, 0.3], ['lm_sm_statue', 12.4, -23, -0.3],
               ['t_meeting_stone', 0, 27, S], ['t_meeting_ring', 0, 27, S], *[['lm_sm_crystal', x, z, S] for x, z in ((-5.4, 5), (5.4, 5), (-14.6, -7), (14.6, -7), (-25, -19), (25, -19), (24.6, 27), (-26, 28.4))],
               *[['lm_sm_planter', x, z, S] for x, z in ((-5.2, 13.6), (5.2, 13.6), (-9.6, -26.6), (9.6, -26.6), (-28, 30.6), (30, 31), (-17.6, -12), (17.6, -12), (43.6, -11), (-43.6, -11))],
               *[[f'lm_sm_tree_{k}', x, z, a] for k, x, z, a in (('b', -9, -6, 2), ('a', 9, -6, 3), ('a', -26.4, -24, 1), ('b', 26.4, -24, 2), ('a', -29.4, 14.4, 0), ('b', 26, 14.6, 1), ('a', 44, 30, 2), ('b', -42, 32, 1), ('a', -5.4, 18.6, 2), ('b', 5.4, 18.6, 0))]],
        streets=[],
        flight=dict(at=[-8.4, 32], face=0.3, land=[-5, 33.4], roost=dict(at=[-11.6, 32], face=0.5), beast='bat', flyer='folk_flyer_highelf'), start=[0, 34], gate=[0, 44],
        people=dict(guard=['folk_guard_highelf'], folk=['folk_man_highelf', 'folk_lady_highelf', 'folk_elder_highelf', 'folk_woman_highelf']), props=[], walks=[[(0, 34), (0, 2), (-6, -8), (-30, -15)], [(-36, 22), (-10, 23.4), (10, 23.4), (32, 23)], [(34, -14), (35, -6), (36, 12)], [(-35.6, -10), (-36, 12)], [(6, -7), (26, -15), (36, -14)]]),
    # Shattrath: the Terrace of Light, Aldor Rise to the west of it, the Scryers' Tier to the east, the Lower City below.
    'shattrath': dict(code='sh', wide=108, deep=88, style='shattrath', scatter=dict(kinds=[['f_grass_1_a~moor', 1.5], ['f_grass_2_a~moor', 1.5], ['f_grass_1_a', 1.5]], n=110, trees=[['un_oak_2~moss', 1.3]], m=3),
        open=[[-4, -8, 4, -8, 17], [-40, -18, -34, -18, 12], [34, -18, 40, -18, 12], [-18, -10, -30, -16, 4], [18, -10, 30, -16, 4], [-26, 26, 26, 26, 10.5], [0, 6, 0, 24, 4.6], [-38, 22, -34, 22, 9], [34, 22, 38, 22, 9], [-39, -8, -38, 16, 4.2], [39, -8, 38, 16, 4.2], [0, 34, 0, 38, 5]],
        halls=dict(barracks=[-36.5, -23.5, 0], archery=[-15.5, 22, -0.15], sanctum=[12.5, -16, -0.5], tavern=[41.5, 21.5, -0.5], church=[-11.5, -17.5, 0.3], hall=[27, -22, 0.15], totems=[41.5, -23, 0], grove=[-31, 18, 0], barrow=[27.5, 20.5, 0], library=[9, 15.5, 0]), flank=['lm_sh_lamp'],
        spots=[['lm_sh_terrace', 0, -9, S], ['t_market_sh', 16.5, 20.5, 0], ['t_blacksmith_sh', -42, 21, 0.15], ['t_home_a_sh', -48, -18.5, 0.3], ['lm_sh_tent', -8.4, 31.6, 0.4], ['lm_sh_tent', 22, 32.4, -0.4], ['lm_sh_gatepost', -6.4, 35.4, 0.2], ['lm_sh_gatepost', 6.4, 35.4, -0.2],
               ['t_meeting_stone', 0, 25.6, S], ['t_meeting_ring', 0, 25.6, S], *[['lm_sh_crystal', x, z, a] for x, z, a in ((-14, 1.6, 0), (14, 1.6, 1), (-15.4, -17, 2), (15.4, -17, 0), (-31, -9.6, 1), (31, -9.6, 2), (-24, 33, 0), (-42.6, 26, 1), (43, 26, 2))],
               *[['lm_sh_lamp', x, z, S] for x, z in ((-5.6, 10.6), (5.6, 10.6), (-10, 21.4), (10, 21.4))]],
        pairs=('lm_sh_lamp', [(-23, -12), (23, -12), (-38, 5), (38, 5)]),
        streets=way((0, 36), (0, 6)) + way((-37, 22), (-20, 27), (0, 26), (20, 27), (37, 22)) + way((-12, -8), (-34, -16), (-39, -6), (-37, 22)) + way((12, -8), (34, -16), (39, -6), (37, 22)) + way((-13, -8), (-9, 2), (0, 5), (9, 2), (13, -8)) + way((9, 30.6), (0, 27.4)),
        flight=dict(at=[9.6, 31.4], face=-0.3, land=[6.6, 30.6], roost=dict(at=[13, 31.6], face=-0.4), beast='gryphon', flyer='folk_flyer_highelf'), start=[0, 33], gate=[0, 42],
        people=dict(guard=['folk_guard_broken', 'folk_guard_highelf'], folk=['folk_man_draenei', 'folk_lady_draenei', 'folk_man_highelf', 'folk_lady_highelf', 'folk_elder_draenei', 'folk_woman_highelf', 'folk_woman_draenei', 'folk_man_orc', 'folk_woman_human']), props=['t_crate', 't_barrel', 't_sack']),
    # Dalaran: a round city on a floating rock, the Violet Citadel at its head, Krasus' Landing out to the west.
    'dalaran': dict(code='dl', wide=118, deep=84, style='dalaran',
        open=[[-10, 0, 10, 0, 32], [0, -28, 0, -28, 10], [-46, 3, -44, 3, 10.5], [-42, 3, -34, 3, 4]],
        halls=dict(barracks=[13, -11.5, 0], archery=[25, 20.5, -0.8], sanctum=[-30.5, 16.5, 0.8], tavern=[-21, -24, 0], church=[37, 1.5, -0.3], hall=[21.5, -26, 0], totems=[32, -13, -0.3], grove=[-32, -17, 0.3], barrow=[-37.5, -5, 0.3], library=[-19.5, 25, 0.6]), flank=['lm_dl_lamp', 'lm_dl_planter'],
        spots=[['lm_dl_sanctum', 0, -29, S], ['lm_dl_fountain', 0, 0, S], ['lm_dl_statue', 0, -15.6, S], ['t_market_dl', -14.6, 17.6, 0.12], ['t_blacksmith_dl', 27.6, 9, -0.5], ['t_home_a_dl', 14, 25, -1.57], ['lm_dl_tower', -10.4, -22, S], ['lm_dl_tower', 11.4, -23.6, S],
               ['t_meeting_stone', 0, 16.4, S], ['t_meeting_ring', 0, 16.4, S], *[['lm_dl_lamp', x, z, S] for x, z in ((-7.4, 7), (7.4, 7), (-20, 3), (-20, -3), (-6, 25.6), (6, 25.6))],
               *[['lm_dl_planter', x, z, S] for x, z in ((-12.4, 0), (12.4, 0), (-6.4, -18), (6.4, -18), (12, 27.6), (-12.4, 27.6))],
               *[['lm_dl_tree', x, z, a] for x, z, a in ((-13, -8.6, 0.5), (13, -8.6, -0.5), (-13, 8.4, -0.4), (13, 8.4, 0.4), (-23, -11, 0.9), (23.6, 13.4, 0.2), (-25, 6, 1.571))]],
        streets=[],
        flight=dict(at=[-47, 1.4], face=0.3, land=[-44, 4.2], roost=dict(at=[-50.4, 1], face=0.6), beast='gryphon', flyer='folk_flyer_human'), start=[0, 23], gate=[0, 34],
        people=dict(guard=['folk_guard_human'], folk=['folk_lady_human', 'folk_elder_human', 'folk_mage_gnome', 'folk_man_highelf', 'folk_lady_highelf', 'folk_mage_nightelf', 'folk_man_human', 'folk_elder_highelf']), props=['t_crate', 't_barrel'], walks=[[(0, 24), (-9, 9), (-9, -9), (0, -20)], [(-44, 6), (-24, 3), (-10, 4)], [(9, 5), (22, 0), (21, 11), (9, 23)], [(-22, 26), (0, 28), (20, 28)]]),
    # Thunder Bluff: the great mesa with its totem tower, and the three rises on rope bridges.
    'thunderbluff': dict(code='tb', wide=116, deep=88, style='thunderbluff',
        open=[[-6, 4, 6, 8, 23], [-42, -20, -36, -20, 10.5], [36, -22, 42, -22, 11], [40, 24, 40, 24, 12.5], [-30, -14, -18, -6, 1.7], [30, -16, 18, -8, 1.7], [22, 14, 32, 20, 1.7]],
        bridges=[[-30.5, -14.3, -20.5, -7.8], [30.5, -16.4, 20.8, -9.8], [24.6, 15.6, 31, 19.4]],
        halls=dict(barracks=[42.5, 16.5, 0], archery=[-8.5, -14, 0], sanctum=[39, -29, 0], tavern=[10, -9, 0], church=[-36, -26, 0], hall=[-46.5, -25, 0], hold=[-22, 4, 1.2], grove=[49, -23, -0.3], barrow=[24, 7, -0.3], library=[-9, 17.5, 0]), flank=['lm_tb_totem'],
        spots=[['lm_tb_tower', 0, -4, S], ['t_market_tb', 21.5, -4, -0.15], ['t_blacksmith_tb', -19.5, 18, 0.8], ['t_home_a_tb', 30, 24.5, 0.15], ['t_home_b_tb', -17.5, -12.5, 0.15], ['t_home_a_tb', 0.5, -14.5, -0.15], ['t_home_b_tb', 28, -23.5, 0.3], ['lm_tb_mill', -14.2, 24, 0.4], ['lm_tb_totem', 7.4, 25.6, S], ['lm_tb_totem', -7.4, 9.6, 0.3], ['lm_tb_totem', 32.6, 30, -0.3], ['lm_tb_totem', -33, -16.4, 0.4], ['lm_tb_totem', 32, -26, -0.3], ['lm_tb_bonfire', 14.6, 21, S], ['lm_tb_sign', -11.4, 5.8, 0.4], ['lm_tb_sign', 11, 5.6, -0.4],
               ['t_meeting_stone', 0, 14, S], ['t_meeting_ring', 0, 14, S]],
        scatter=dict(kinds=[['f_grass_1_a', 1.5], ['f_grass_2_a', 1.5], ['f_grass_1_a', 1.7], ['f_grass_2_a', 1.7], ['un_stump~brown', 1.5]], n=150, trees=[['un_pine_1~pine', 1.5], ['un_pine_3~pine', 1.4], ['un_pine_5~pine', 1.5]], m=16),
        streets=way((0, 26), (0, 6)) + way((-15, 9), (0, 8), (15, 9)) + way((-17.6, -6), (-12, 3), (0, 8), (12, 2), (18, -8)) + way((0, 14), (22, 14.4)) + way((-33.6, -16.4), (-41, -18)) + way((32.6, -17.4), (41, -19.6)) + way((33.4, 21), (41, 25)),
        flight=dict(at=[7.6, 5.6], face=-0.2, land=[4.8, 7.4], roost=dict(at=[8, 9.4], face=-0.4), beast='wyvern', flyer='folk_flyer_tauren'), start=[0, 22], gate=[0, 30],
        people=dict(guard=['folk_guard_tauren'], folk=['folk_man_tauren', 'folk_woman_tauren', 'folk_elder_tauren', 'folk_goodwife_tauren']), props=['t_crate', 't_sack', 't_barrel']),
    # The Undercity: the Trade Quarter ringed by its canal, four quarters off it, the Royal Quarter at the back.
    'undercity': dict(code='uc', wide=112, deep=98, style='undercity', pools=[[0, 0, 13.6, 13.6]],
        open=[[0, 0, 0, 0, 7.6], [0, -16, 0, 16, 2.2], [-16, 0, 16, 0, 2.2], *ring(0, 0, 19, 19, 5.4, 12), [-40, -22, -34, -22, 11.5], [34, -22, 40, -22, 11.5], [-40, 24, -34, 24, 11.5], [34, 24, 40, 24, 11.5], [-15, -12, -28, -19, 3.4], [15, -12, 28, -19, 3.4], [-15, 13, -28, 21, 3.4], [15, 13, 28, 21, 3.4], [0, -20, 0, -34, 3.2], [-3, -39, 3, -39, 8.5], [0, 22, 0, 40, 4.4], [-5, 38, 5, 38, 7], [-39, -14, -39, 16, 2.8], [39, -14, 39, 16, 2.8]],
        halls=dict(barracks=[37.5, -26.5, 0], archery=[-33.5, -25.5, -0.15], sanctum=[-46, -26.5, 0.3], tavern=[45, 18, 0], church=[25.5, 25.5, 0.3], hall=[26.5, -25.5, 0.15], totems=[-44.5, 18.5, 0], grove=[32, 17, 0], barrow=[-33, 17, 0], library=[9.5, 32.5, 0]), flank=['lm_uc_lamp', 'lm_uc_skull'],
        spots=[['lm_uc_bank', 0, -0.6, S], ['lm_uc_throne', 0, -44, S], ['t_market_uc', 38.5, 28, 0], ['t_blacksmith_uc', 47, -20, -0.6], ['t_home_a_uc', -45, 28, 0.6], ['lm_uc_vats', -31, 30, 0.4],
               ['t_meeting_stone', 0, 36, S], ['t_meeting_ring', 0, 36, S], *[['lm_uc_lamp', x, z, S] for x, z in ((-3.4, 16.6), (3.4, 16.6), (-3.4, -16.6), (3.4, -16.6), (-28, -14), (28, -14), (-28, 16.6), (28, 16.6), (-7.6, -36), (7.6, -36), (-4.6, 28), (4.6, 28), (-41.4, 3), (41.4, 3))],
               *[['lm_uc_skull', x, z, S] for x, z in ((-29, -28), (29, -28), (30, 30))]],
        streets=[],
        flight=dict(at=[-8.4, 39.4], face=0.3, land=[-6.2, 41.6], roost=dict(at=[-10.6, 36.8], face=0.5), beast='bat', flyer='folk_flyer_deathless'), start=[0, 42], gate=[0, 45],
        people=dict(guard=['folk_guard_deathless'], folk=['folk_man_deathless', 'folk_lady_deathless', 'folk_elder_deathless', 'folk_goodwife_deathless']), props=['t_crate', 't_barrel', 't_sack'], walks=[[(0, 31), (0, 21), (13, 14), (30, 22)], [(-13, 14), (-19, 0), (-13, -14), (0, -19), (0, -34)], [(13, -14), (30, -20)], [(-15, -13), (-30, -20), (-39, -12), (-39, 12)]]),
}

def solids():
    t = open(os.path.join(OUT, 'solids.ts')).read() if os.path.exists(os.path.join(OUT, 'solids.ts')) else ''
    return {m[1]: json.loads(m[2]) for m in re.finditer(r'^  (\w+): (\[.*\]),$', t, re.M)}
SOLID = solids()
HALLS = json.load(open(os.path.join(OUT, 'halls.json')))
def hall_solids(city, hall): return HALLS['horde' if city == 'thunderbluff' else 'alliance'][hall]['solid']
LOOSE = re.compile(r'lamp|brazier|crystal|planter|skull|_tree_?|statue|gazebo')  # (what gives way to a building)
def model(kind): m = re.match(r'^t_([a-z_]+)_(if|da|ex|tb|uc|sm|sh|dl|sw)$', kind); return f'lm_{m[2]}_{m[1]}' if m else kind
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
    own_of = lambda kind: hall_solids(city, kind[2:-2]) if kind.endswith('_@') else SOLID.get(model(kind))
    def circles(kind, x, z, a):
        own = own_of(kind) or [[0, 0, 5.2 if kind == 't_meeting_ring' else 1.6 if kind == 't_meeting_stone' else 0.6]]; co, si = math.cos(a), math.sin(a)
        return [(x + lx * co + lz * si, z - lx * si + lz * co, q, kind) for lx, lz, q in own]
    built = [[f't_{k}_@', *at] for k, at in c['halls'].items()]; walls = [q for s in [*built, *(s for s in c['spots'] if s[0].startswith('t_') and 'meeting' not in s[0])] for q in circles(*s[:4])]
    stand = built + [s for s in c['spots'] if not (LOOSE.search(s[0]) and any(math.hypot(x - a, z - b) < q + q2 + 1 for x, z, q, _ in circles(*s[:4]) for a, b, q2, _ in walls))]
    for s in stand: taken += circles(*s[:4])
    # (Buildings standing in one another, said so.)
    for i, (x, z, q, k) in enumerate(taken):
        for x2, z2, q2, k2 in taken[:i]:
            if k != k2 and math.hypot(x - x2, z - z2) < q + q2 - 0.2 and not {k, k2} <= {'t_meeting_stone', 't_meeting_ring'}: problems.append(f'{k} in {k2} by {q + q2 - math.hypot(x - x2, z - z2):.1f}')
    f = c['flight']; taken += [(*f['roost']['at'], 1.7, 'roost'), (*f['at'], 1.0, 'flyer'), (*f['land'], 1.2, 'landing')]
    for k, p in (('roost', f['roost']['at']), ('flyer', f['at']), ('landing', f['land']), ('start', c['start'])):
        if outside(c['open'], *p) > -0.6: problems.append(f'{k} off the ground')
        for x, z, q, kk in taken:
            if kk not in ('roost', 'flyer', 'landing') and kk != k and math.hypot(p[0] - x, p[1] - z) < q + (1.4 if k == 'roost' else 0.5): problems.append(f'{k} in {kk}')
    seen = None  # (once everything's stood: where can be walked to from where you set out, in half-metres)
    def free(x, z, pad=0.55): return outside(c['open'], x, z) < -0.7 and all(math.hypot(x - a, z - b) > q + pad for a, b, q, _ in taken) and (seen is None or (round(x * 2), round(z * 2)) in seen)
    folk, who = [], c['people']; n = 0
    def person():
        nonlocal n; n += 1; return who['folk'][(n * 7 + n // len(who['folk'])) % len(who['folk'])]
    halls = [s for s in stand if s[0].startswith('t_') and 'meeting' not in s[0]]
    # (Its street lamps, a pair at each place asked for: one straight across the street from the other, moved along together to where both have room.)
    lamp, spots = c.get('pairs', (None, []))
    on = lambda p, a, b: min(math.dist(p, (a[0] + (b[0] - a[0]) * t / 40, a[1] + (b[1] - a[1]) * t / 40)) for t in range(41))
    def nearest(p, s): (ax, az), (bx, bz) = s; t = max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - az) * (bz - az)) / math.dist(*s) ** 2)); return (ax + (bx - ax) * t, az + (bz - az) * t)
    paths = [((x, z), min((nearest((x + 4 * math.sin(a), z + 4 * math.cos(a)), s) for s in c['streets']), key=lambda q: math.dist(q, (x, z)))) for _, x, z, a, *_ in halls] if spots else []  # (to their doors)
    for x, z in spots:
        s = min(c['streets'], key=lambda s: math.dist(nearest((x, z), s), (x, z))); (px, pz), L = nearest((x, z), s), math.dist(*s); ux, uz = (s[1][0] - s[0][0]) / L, (s[1][1] - s[0][1]) / L
        clear = lambda p: free(*p, 0.8) and all(on(p, *s) > 2.4 for s in c['streets']) and all(on(p, *w) > 1.6 for w in paths)
        for k in range(17):
            d = (k + 1) // 2 * 0.5 * (-1) ** k; two = [(round(px + ux * d - uz * w, 2), round(pz + uz * d + ux * w, 2)) for w in (-2.8, 2.8)]
            if all(map(clear, two)): stand += [[lamp, *p, 0] for p in two]; taken += [(*p, 0.6, lamp) for p in two]; break
        else: problems.append(f'no room for lamps by {x}, {z}')
    # (Either side of each trainer's door, the city's own lamps, banners, planters.)
    for kind, x, z, a in built:
        own = own_of(kind); front = max(lz + q for lx, lz, q in own if abs(lx) < q + 0.6); co, si = math.cos(a), math.sin(a); wide = 2.3
        for bit in c['flank']:
            q = max((abs(lx) + w for lx, _, w in SOLID.get(bit) or []), default=0.5)
            for w, out in ((wide + k * 0.4, front + o) for o in (0.8, 0.2, -0.6, -1.4) for k in range(9)):
                two = [(round(x + s * w * co + out * si, 1), round(z - s * w * si + out * co, 1)) for s in (-1, 1)]
                if all(free(*p, q + 0.1) and math.hypot(p[0] - f['land'][0], p[1] - f['land'][1]) > q + 3 for p in two):
                    for p in two: stand.append([bit, *p, a]); taken += circles(*stand[-1])
                    wide = w + q + 1; break
    go = (round(c['start'][0] * 2), round(c['start'][1] * 2)); todo, found = [go], {go}
    for x, z in todo:
        for k in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)):
            if k not in found and outside(c['open'], k[0] / 2, k[1] / 2) < -0.5 and all(math.hypot(k[0] / 2 - a, k[1] / 2 - b) > q + 0.5 for a, b, q, kk in taken if kk not in ('t_meeting_ring', 'landing', 'flyer')): found.add(k); todo.append(k)
    seen = found
    for kind, x, z, a, *_ in halls:
        own = own_of(kind) or [[0, 0, 4]]; front = max(lz + q for lx, lz, q in own if abs(lx) < q + 0.6) if any(abs(lx) < q + 0.6 for lx, lz, q in own) else 4; co, si = math.cos(a), math.sin(a)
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
        own = own_of(kind) or [[0, 0, 4]]; co, si = math.cos(a), math.sin(a)
        for _ in range(30):
            if sum(b[5] == kind + str(x) for b in bits) >= 3: break
            lx, lz, q = r.choice(own); g = r.uniform(-0.9, 0.9); lx, lz = lx + math.sin(g) * (q + 0.55), lz + math.cos(g) * (q + 0.55); p = (round(x + lx * co + lz * si, 1), round(z - lx * si + lz * co, 1))
            if abs(lx) > 1.3 and free(*p, 0.35) : k = r.choice(c['props']); bits.append([k, *p, round(r.random() * 3, 1), 4 if k.startswith('t_') else 1, kind + str(x)]); taken.append((*p, 0.5, 'bit'))
    s = built[0]; placed = 0  # (the barracks' yard)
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
    out = dict(about=f'{city}: made by scripts/capitals/plans.py; change it there.', wide=c['wide'], deep=c['deep'], style=c['style'], open=c['open'], pools=c.get('pools', []), bridges=c.get('bridges', []), **({'wards': c['wards']} if 'wards' in c else {}), cliffs=old.get('cliffs', []), spots=stand, bits=[b[:5] for b in bits] + old.get('trees', []), trees=old.get('trees', []), streets=c['streets'], folk=folk, **{k: c[k] for k in ('flight', 'start', 'gate')})
    lines = ['  ' + json.dumps(k) + ': ' + ('[\n' + ',\n'.join('    ' + json.dumps(row) for row in v) + '\n  ]' if k in ('spots', 'folk') else json.dumps(v)) for k, v in out.items()]
    open(was, 'w').write('{\n' + ',\n'.join(lines) + '\n}\n'); print(city, f"{len(folk)} folk, {len(bits)} bits", '; '.join(sorted(set(problems))) or 'clear')

if __name__ == '__main__':
    for city, c in CITIES.items():
        if not sys.argv[1:] or city in sys.argv[1:]: lay(city, c)
