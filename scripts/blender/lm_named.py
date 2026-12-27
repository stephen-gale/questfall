# The places WoW names out in the old world's zones that we had no landmark for (Steve 2026-12-27: "figure out a way to identify other
# missing landmarks, then build them"), each after WoW's picture of it (docs/landmark-census.md names each one's). The Eastern Kingdoms
# here; Kalimdor, Outland and Northrend in lm_named2.py. The towns' own are lm_towns.py. Each has its front toward -Y.
#
#   python scripts/blender/lm_named.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_towns, lm_pact
from lm_towns import *
from lm_dwarven import DWARF, STEEL, BRASS
from lm_dwarven import LIT as DLIT

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
WESTST = Stone('#8a909c', '#7c828e', '#989eaa', '#a6acb4', '#666c78', '#464a54'); VINEL = P('#3e5a1e', '#587a2c', 0.6, 0.4, var='#6a6a24'); GRAPE = P('#6a3040', '#8a4458', 0.7, 0.3)
DUSKST = Stone('#646e80', '#586274', '#707a8a', '#7e8896', '#4a5464', '#323a46'); SPOREV = P('#4e5a3c', '#6a7650', 0.6, 0.4); SCOURGET = Stone('#747468', '#68685e', '#808074', '#8e8e82', '#56564c', '#3a3a32')
SNOWST = Stone('#868c94', '#787e88', '#949aa0', '#a6aaae', '#606670', '#444a52'); SNOWRK = Paint('#646a74', top='#8a909a', dark=0.5, blotch=0.4); OXIDE = P('#8a7434', '#a89048', 0.78, 0.25, var='#786428'); ARC_B = Paint('#7a9cf8', dark=1.0, glow=('#5070f0', 0.32))
ALGST = Stone('#9a9284', '#8a8276', '#a8a092', '#b0a898', '#6c665c', '#4a463e'); ALGRK = Paint('#5c5e54', top='#767c5c', dark=0.55, blotch=0.4, var='#50564a'); BUNKER = Stone('#a09070', '#908264', '#ae9e7c', '#b8aa88', '#746850', '#524a3a')
GRIMST = Stone('#4a525c', '#404852', '#565e68', '#646c74', '#343c46', '#222830'); GRIMRK = Paint('#626e7c', top='#8690a0', dark=0.55, blotch=0.35, var='#566270'); BLOODG = P('#7a5a34', '#94703e', 0.7, 0.3); PORTV = Paint('#7a5ad0', dark=1.0, glow=('#5a38c0', 0.26))
FAOL = Stone('#5e5470', '#524a62', '#6a607c', '#786e8a', '#463e56', '#2e2838'); BASIL = Stone('#b4a482', '#a49474', '#c2b28e', '#cbbd9a', '#867858', '#5e543e'); LEADB = Paint('#5a90d8', top='#88b8f0', dark=0.9, glow=('#3868b0', 0.14)); CARPET = P('#8e1a14', '#ac2820', 0.85, 0.15); GILTC = P('#c08a28', '#dca840', 0.85, 0.12)
STATUE = Paint('#a08458', top='#c4a878', dark=0.55, blotch=0.3, var='#8c7248'); STATUED = Paint('#6e5838', top='#8c7248', dark=0.55, blotch=0.3); GARL = P('#1c6a5c', '#2c8c78', 0.6, 0.4, var='#185048'); GRIN = Paint('#e0c848', dark=1.0, glow=('#a89020', 0.15)); STATG = P('#34601c', '#4a8028', 0.65, 0.35); FERNL = P('#3c7020', '#56922e', 0.6, 0.4)
WHITEG = Stone('#c4c0b0', '#b4b0a2', '#d0ccbc', '#d8d4c6', '#94907f', '#6a665a')

Town.batter, Town.loft, Town.awn, Town.crag = lm_pact.Pact.batter, lm_pact.Pact.loft, lm_pact.Pact.awn, Dwarf.crag

def garrison():
    """Westbrook Garrison: two huge tapering square towers of pale stone, belted with timber halfway and capped with blue-edged slabs on a
    fringe of beams; between them a pedimented gatehouse over a red-lit arch keyed with a lion, cypresses and a rail fence before it."""
    k = Town('lm_pl_garrison', 901, WESTST); st = k.st
    for s in (-1, 1):
        X = s * 3.5; Y = 1.0; h = 6.6; q = k.mark(); k.batter(3.5, 2.1, 0, h, 6, 3, st); k.box((3.75, 3.75, 0.55), (0, 0, 0), paint=st.trim)
        for a in (-1, 1):
            for b in (-1, 1):
                for i in range(7): t = (i + 0.5) / 7; w = 1.75 - 0.7 * t; k.box((0.42 if i % 2 else 0.3, 0.3 if i % 2 else 0.42, h / 7 * 0.94), (a * w, b * w, h * i / 7), paint=st.trim)
        w = 3.5 - 1.4 * 0.42 + 0.3; k.box((w + 0.22, w + 0.22, 0.26), (0, 0, h * 0.42), paint=TIMBER)
        for a in (-1, 1): k.tube([(a * w * 0.5, -w / 2 - 0.1, h * 0.42 - 0.6), (a * (w * 0.5 - 0.5), -w / 2 - 0.1, h * 0.42)], 0.11, TIMBER, n=4)
        for r in range(4):
            m = k.mark(); [k.box((0.17, 0.75, 0.2), (-1.05 + i * 0.35, -1.3, h - 0.28), rot=(-30, 0, 0), paint=TIMBER) for i in range(7)]; k.group(m, rot=(0, 0, 90 * r))
        k.box((3.1, 3.1, 0.24), (0, 0, h + 0.12), paint=TIMBER_D); m = k.mark(); k.hip(2.9, 2.9, h + 0.34, 0.5, BLUE_R, rows=3, over=0.12); k.group(m, rot=(0, 0, 0)); k.group(q, loc=(X, Y, 0))
    k.house(4.2, 2.6, 0, 3.7, 6, at=(0, 1.2), nw=6, nd=3, corners=False); F = -0.1; k.box((4.5, 0.5, 0.26), (0, F, 3.6), paint=st.trim); [k.box((0.22, 0.32, 0.26), (-1.9 + i * 0.42, F - 0.14, 3.36), paint=st.foot) for i in range(10)]
    k.prism([(-2.15, 3.82), (2.15, 3.82), (0, 5.1)], F - 0.1, F + 0.4, st.tones[2]); m = k.mark(); k.pitched(2.05, 3.85, 1.35, -1.55, 1.4, BLUE_R, rows=4, over=0.35); k.group(m, loc=(0, 1.2, 0))
    for s in (-1, 1): [(k.box((0.32, 0.2, 0.55), (s * 1.62, F - 0.02, z), paint=VOID), k.box((0.52, 0.28, 0.14), (s * 1.62, F - 0.04, z + 0.52), paint=st.trim)) for z in (1.1, 2.5)]
    k.round_door(F, 1.25, 2.3, wood=False, portal=P('#8a3018', '#c05024', 0.9, 0.2)); k.ball(0.3, (0, F - 0.4, 2.95), scale=(1, 0.9, 1.1), paint=st.trim, sub=2)
    k.box((2.6, 2.4, 0.12), (0, F - 1.4, 0), paint=st.tones[0])
    for s in (-1, 1): k.wall((s * 1.45, F - 0.3), (s * 1.45, F - 2.1), 0, 0.6, 1, 3, thick=0.3, top=st.trim); k.box((0.8, 0.8, 0.7), (s * 1.75, F - 2.5, 0), paint=st.foot); k.ball(0.4, (s * 1.75, F - 2.5, 1.15), scale=(0.8, 1, 1.25), paint=st.trim, sub=2); k.ball(0.26, (s * 1.75, F - 2.75, 1.75), paint=st.trim, sub=2)
    for x, y, h in ((-3.1, -2.2, 2.6), (3.0, -2.0, 2.0), (4.6, -1.9, 2.3), (-4.8, -1.8, 1.9)): k.cypress(x, y, h)
    k.fence([(1.3, -3.9), (2.6, -3.5), (4.2, -3.6)]); k.fence([(-1.3, -3.9), (-2.6, -3.6)]); return k

def stormgate():
    """The gate of Stormwind on the Elwynn side: a white wall under blue-capped round towers, a tall arch with the lion's banners, and
    the bridge's paving run out between two lamps."""
    k = Town('lm_pl_stormgate', 902, WHITEG); st = k.st
    for s in (-1, 1):
        k.drum(1.75, 1.5, 0, 5.6, 7, n=12, at=(s * 2.9, 1.2)); k.ring(1.85, 0, 0.5, (s * 2.9, 1.2)); k.ring(1.62, 2.6, 0.2, (s * 2.9, 1.2)); k.corbels(1.6, 5.2, 12, (s * 2.9, 1.2)); k.ring(1.85, 5.55, 0.3, (s * 2.9, 1.2)); k.merlons(1.9, 5.8, 8, (s * 2.9, 1.2), h=0.7); m = k.mark(); k.hip(2.7, 2.7, 6.0, 2.6, BLUE_R, rows=6, n=8, over=0.25); k.group(m, loc=(s * 2.9, 1.2, 0)); k.ball(0.18, (s * 2.9, 1.2, 8.75), paint=GOLD, sub=1)
        k.wall((s * 4.4, 1.3), (s * 6.6, 1.5), 0, 3.6, 5, 3, thick=0.9, top=st.trim); [k.box((0.55, 1.0, 0.6), (s * (4.8 + 0.85 * i), 1.35 + 0.08 * i, 3.75), paint=st.trim) for i in range(3)]; k.box((0.95, 0.08, 2.3), (s * 2.9, -0.42, 2.5), paint=BLUECLOTH); k.box((0.42, 0.1, 0.6), (s * 2.9, -0.46, 3.5), paint=GOLD); k.box((1.2, 0.14, 0.12), (s * 2.9, -0.44, 4.8), paint=GOLD)
        k.wall((s * 1.6, -0.9), (s * 1.6, -4.4), 0, 0.75, 1, 5, thick=0.45, top=st.trim); k.box((0.7, 0.7, 1.3), (s * 1.6, -4.5, 0), paint=st.trim); k.lamp(s * 1.6, -4.5, 2.3)
    k.house(3.4, 1.9, 0, 5.0, 6, at=(0, 1.2), nw=5, nd=2, corners=False); k.box((3.6, 2.2, 0.3), (0, 1.2, 4.95), paint=st.trim); [k.box((0.55, 0.5, 0.65), (x, 0.3, 5.2), paint=st.trim) for x in (-1.2, -0.4, 0.4, 1.2)]
    k.round_door(0.24, 2.0, 3.6, wood=False); [k.box((0.09, 0.1, 3.2), (x, 0.12, 0), paint=IRON) for x in (-0.7, -0.35, 0, 0.35, 0.7)]; k.ball(0.36, (0, -0.2, 4.45), scale=(1, 0.8, 1.1), paint=GOLD, sub=2)
    for i in range(6): [k.box((0.7, 0.62, 0.12 + 0.02 * ((i + j) % 2)), (-1.08 + 0.72 * j, -0.6 - 0.68 * i, 0), paint=st.tones[(i + j) % 3]) for j in range(4)]
    return k

def vineyard():
    """The Maclure Vineyards: a tapering slatted silo under a wide wooden hat, the family's plank cottage with a blue roof, and long rows
    of vines on posts bound with straw."""
    k = Town('lm_pl_vineyard', 903, FIELD); X, Y = 0.6, 2.4; k.lathe([(1.35, 0), (1.5, 0.8), (1.42, 2.4), (1.12, 4.3)], (X, Y, 0), 14, SILO); [k.ring(r, z, 0.17, (X, Y), n=14, paint=TIMBER) for r, z in ((1.44, 0.1), (1.54, 1.3), (1.44, 2.5), (1.27, 3.6))]
    for i in range(10): a = i / 10 * math.tau; k.tube([(X + math.cos(a) * r, Y + math.sin(a) * r, z) for r, z in ((1.42, 0), (1.55, 0.8), (1.48, 2.4), (1.17, 4.3))], 0.09, TIMBER, n=4)
    k.cyl(1.35, 1.25, 0.2, (X, Y, 4.3), n=14, paint=OLDWOOD); k.cyl(0.6, 0.5, 0.5, (X, Y, 4.5), n=10, paint=TIMBER); k.cyl(1.0, 0.85, 0.2, (X, Y, 4.95), n=12, paint=OLDWOOD)
    m = k.mark(); k.cottage(3.6, 2.8, 1.9, BLUE_R, OLDWOOD); k.group(m, rot=(0, 0, 14)); k.group(m, loc=(-3.4, 2.0, 0))
    for r in range(3):
        y = -0.7 - r * 1.45; k.box((9.0, 0.95, 0.12), (0.3, y, 0), paint=EARTH)
        for i in range(12): x = -3.8 + i * 0.74; k.ball(0.5, (x, y, 0.62), scale=(1.0, 0.62, k.r.uniform(0.9, 1.25)), paint=VINEL, sub=2, jitter=0.12); (i % 3 == r % 3) and k.ball(0.14, (x + 0.2, y - 0.36, 0.6), scale=(0.9, 0.9, 1.3), paint=GRAPE, sub=1)
        for i in range(5): x = -4.0 + i * 2.15; k.cyl(0.09, 0.08, 1.6, (x, y, 0), n=5, paint=TIMBER_D); k.cyl(0.17, 0.2, 0.4, (x, y, 1.12), n=7, paint=STRAWB)
    k.barrel(2.9, 1.2, 0.42); k.barrel(3.6, 1.5, 0.42); k.crate(3.3, 2.4, 0.7, 12); return k
SILO = P('#8c8474', '#a09886', 0.75, 0.25, var='#7a7264'); STRAWB = P('#8a4a30', '#a8623e', 0.7, 0.3)

def ruintower(name, st, seed, moss=None, spores=False):
    """Beggar's Haunt and Plaguewood Tower: a stout old watchtower, its head broken to one tall jag, a stone face over the door, a slope of
    cobbles up to it between low piers."""
    k = Town(name, seed, st); Y = 1.4; k.drum(2.35, 1.95, 0, 3.0, 4, n=12, at=(0, Y)); k.ring(2.42, 0, 0.5, (0, Y), n=12); k.ring(2.05, 2.9, 0.26, (0, Y), n=12); k.drum(1.8, 1.55, 3.1, 5.0, 3, n=11, at=(0, Y)); k.corbels(1.65, 4.75, 11, (0, Y)); k.ring(1.85, 5.0, 0.26, (0, Y), n=12)
    k.drum(1.6, 1.4, 5.2, 6.1, 2, n=11, at=(0, Y), arc=(70, 330)); k.drum(1.42, 1.3, 6.1, 6.8, 1, n=6, at=(0, Y), arc=(110, 260)); k.fin([(-1.2, Y + 0.2, 6.5), (-1.5, Y + 0.2, 7.9), (-0.8, Y + 0.2, 9.2)], [1.5, 1.0, 0.06], [0.6, 0.5, 0.06], st.trim); k.cyl(1.5, 1.5, 0.1, (0, Y, 5.1), n=12, paint=VOID)
    F = Y - 2.2; k.round_door(F, 1.15, 2.1, wood=False); k.ball(0.42, (0, F - 0.05, 3.5), scale=(1, 0.7, 1.2), paint=st.trim, sub=2); [k.ball(0.09, (s * 0.15, F - 0.34, 3.58), paint=VOID, sub=1) for s in (-1, 1)]; k.box((0.3, 0.12, 0.1), (0, F - 0.32, 3.22), paint=VOID)
    for s in (-1, 1): k.box((0.3, 0.2, 0.6), (s * 1.05, Y - 1.45, 3.75), paint=VOID)
    for i in range(6):
        for j in range(5): k.box((0.72, 0.62, 0.5 - i * 0.07 + k.r.random() * 0.06), ((j - 2) * 0.66 * (1 + 0.06 * i), F - 0.45 - i * 0.6, 0), rot=(0, 0, k.r.uniform(-7, 7)), paint=st.tones[(i + j) % 3])
    for q in (-1, 1):
        for i, h in enumerate((1.9, 1.3, 0.9)): k.box((0.7, 0.85, h), (q * (2.0 + 0.18 * i), F - 0.4 - i * 1.1, 0), rot=(0, 0, q * 4), paint=st.tones[i], bevel=0.05); k.box((0.82, 0.97, 0.18), (q * (2.0 + 0.18 * i), F - 0.4 - i * 1.1, h - 0.05), rot=(0, 0, q * 4), paint=st.trim)
    [k.rock(r, (x, y, 0), paint=st.tones[i % 3], sub=1) for i, (x, y, r) in enumerate([(3.1, 0.6, 0.5), (3.6, -0.6, 0.35), (-3.2, 0.4, 0.45), (-3.4, 2.0, 0.6), (2.9, 2.6, 0.5)])]
    if spores: [k.shroom(x, y, h, r) for x, y, h, r in ((-3.7, -1.2, 2.6, 1.1), (3.8, -1.9, 1.8, 0.8), (-2.9, -3.0, 1.1, 0.55), (3.9, 1.6, 3.2, 1.2))]; [k.redflag(x, y, h) for x, y, h in ((-2.6, 0.2, 4.6), (3.2, -0.4, 4.4))]
    else: [k.ball(0.45, (x, y, z), scale=(1.3, 0.7, 0.8), paint=SPOREV, sub=2, jitter=0.14) for x, y, z in ((-1.7, 0.0, 3.1), (1.4, 0.2, 5.2), (2.6, -0.2, 0.2), (-2.7, -0.9, 0.2))]
    return k

def anvilmar():
    """Anvilmar: a dwarven hall sunk under a snowy hump of mountain, only its porch out: square plaited columns under a banded lintel,
    an anvil over the door, a second small door along the rock."""
    k = Town('lm_pl_anvilmar', 906, SNOWST); st = k.st
    for x, y, r, h in ((-4.0, 4.4, 2.6, 3.6), (0.2, 5.0, 3.6, 5.6), (4.0, 4.2, 2.9, 4.2), (6.0, 3.2, 1.9, 2.4)): k.crag(x, y, r, h, SNOWRK, 0.7)
    k.ball(4.6, (0.8, 3.8, 0.4), scale=(1.25, 0.62, 0.72), paint=SNOW, sub=3, jitter=0.14)
    X = -1.6; k.box((4.2, 2.6, 3.3), (X, 1.4, 0), paint=st.tones[0]); k.box((4.8, 2.9, 0.3), (X, -0.6, 0), paint=st.tones[1])
    for x in (-1.8, -0.62, 0.62, 1.8): k.box((0.62, 0.62, 2.9), (X + x, -1.5, 0.25), paint=st.tones[2], taper=0.92); [k.box((0.72, 0.72, 0.18), (X + x, -1.5, 0.55 + 0.62 * i), rot=(0, 0, 0), paint=st.trim if i % 2 else st.foot) for i in range(4)]; k.box((0.86, 0.86, 0.3), (X + x, -1.5, 0.2), paint=st.foot)
    k.box((4.7, 2.4, 0.75), (X, -0.7, 3.1), paint=st.tones[1]); k.knot(4.6, X, -1.92, 3.18, 0.5); k.box((5.0, 2.7, 0.24), (X, -0.7, 3.82), paint=st.trim)
    arc = [(X + math.cos(math.pi * i / 10) * 2.0, 4.0 + math.sin(math.pi * i / 10) * 1.15) for i in range(11)]; k.prism(arc, -1.7, 1.2, st.tones[2]); k.box((0.95, 0.14, 0.3), (X, -1.78, 4.55), paint=BRASS); k.box((0.5, 0.14, 0.35), (X, -1.78, 4.25), paint=BRASS); k.box((0.8, 0.14, 0.14), (X, -1.78, 4.15), paint=BRASS)
    k.box((1.1, 1.6, 5.2), (X + 2.9, 0.6, 0), paint=st.tones[2], taper=0.86); k.box((1.25, 1.75, 0.35), (X + 2.9, 0.6, 5.0), paint=st.trim); k.box((1.3, 1.8, 0.4), (X + 2.9, 0.6, 0), paint=st.foot); k.box((0.4, 0.14, 1.1), (X + 2.9, -0.2, 2.9), paint=DLIT)
    k.prism([(X - 0.75, 0.3), (X + 0.75, 0.3), (X + 0.75, 1.8), (X, 2.5), (X - 0.75, 1.8)], -0.1, 0.4, VOID); [k.box((0.24, 0.3, 2.0), (X + s * 0.88, 0.0, 0.3), paint=st.trim) for s in (-1, 1)]
    k.box((1.7, 1.4, 2.2), (4.3, 1.0, 0), paint=st.tones[1], taper=0.9); k.box((1.9, 1.6, 0.28), (4.3, 1.0, 2.15), paint=st.trim); k.prism([(3.85, 0), (4.75, 0), (4.75, 1.2), (4.3, 1.7), (3.85, 1.2)], 0.2, 0.7, DLIT); [k.box((0.07, 0.12, 1.5), (4.3 + q, 0.15, 0), paint=IRON) for q in (-0.22, 0, 0.22)]
    k.snow([(X, -0.6, 3.95, 1.7, 0.18), (X + 2.9, 0.6, 5.3, 0.6, 0.3), (4.3, 1.0, 2.4, 0.8, 0.3), (-5.2, -0.6, 0, 1.3, 0.3), (2.6, -0.4, 0, 1.0, 0.25)])
    pts = [(2.6, -3.0), (3.8, -3.7), (5.2, -3.4)]; [k.wall(a, b, 0, 0.6, 1, 3, thick=0.4, top=st.trim) for a, b in zip(pts, pts[1:])]; k.lamp(-4.6, -2.3, 1.9); k.lamp(1.6, -2.3, 1.9); k.keg(3.4, -1.4); k.keg(4.0, -1.1, 0.42); return k

def steelgrill():
    """Steelgrill's Depot: a steam tank half built in the yard, its brass boiler and two stacks round a crackling blue core on a bolted
    keel, and a dwarf workshop with its forge chimney behind."""
    k = Town('lm_pl_steelgrill', 907, SNOWST); st = k.st; k.house(3.8, 2.6, 0, 2.2, 3, at=(-2.2, 2.2), nw=5, nd=3); k.knot(3.9, -2.2, 0.86, 2.2, 0.46); k.box((4.4, 3.2, 0.3), (-2.2, 2.2, 2.62), paint=st.trim); k.snow([(-2.2, 2.2, 2.85, 1.7, 0.4)]); k.box((1.0, 0.2, 1.6), (-2.2, 0.85, 0), paint=VOID); [k.box((0.24, 0.3, 1.75), (-2.2 + s * 0.62, 0.8, 0), paint=st.trim) for s in (-1, 1)]; [k.box((0.55, 0.16, 0.45), (-2.2 + s * 1.35, 0.86, 1.0), paint=DLIT) for s in (-1, 1)]; k.cyl(0.5, 0.36, 1.9, (-3.4, 2.9, 2.6), n=8, paint=st.tones[1])
    X, Y = 1.5, -1.0; k.prism([(-2.6, 0.45), (-2.2, 0.2), (2.0, 0.2), (2.7, 0.55), (2.7, 0.8), (-2.6, 0.8)], -1.1, 1.1, STEEL); m = k.mark(); k.group(m); 
    q = k.mark(); k.prism([(-2.6, 0.45), (-2.2, 0.15), (2.0, 0.15), (2.7, 0.5), (2.7, 0.85), (-2.6, 0.85)], -1.15, 1.15, st.foot)
    k.tube([(-0.2, 0, 1.55), (0.3, 0, 1.6), (1.9, 0, 1.55), (2.5, 0, 1.4)], [0.75, 1.0, 1.0, 0.6], OXIDE, n=14); [k.tube([(x, 0, 1.58), (x + 0.12, 0, 1.58)], 1.05, BRASS, n=14) for x in (0.4, 1.1, 1.8)]
    for x, y, h, r in ((-0.9, 0.5, 2.9, 0.42), (-1.9, -0.3, 2.0, 0.5)): k.cyl(r, r * 0.9, h - 0.8, (x, y, 0.8), n=10, paint=STEEL); [k.ring(r * 1.12, 0.8 + (h - 0.8) * t, 0.12, (x, y), n=10, paint=IRON) for t in (0.3, 0.65, 0.96)]; k.cyl(r * 0.7, r * 0.7, 0.06, (x, y, h + 0.02), n=10, paint=VOID)
    k.ball(0.42, (-0.75, -0.55, 1.35), paint=ARC_B, sub=2); [k.tube([(-0.75, -0.55, 1.35), (-0.75 + a, -0.8, 1.6 + b), (-0.75 + a * 2, -0.9, 1.5 + b * 2)], 0.05, ARC_B, n=4) for a, b in ((0.3, 0.2), (-0.35, 0.15), (0.05, 0.4))]; [k.cyl(0.5, 0.5, 0.24, (x, s * 1.2 + 0.12, 0.5), rot=(90, 0, 0), n=12, paint=IRON) for x in (-1.6, 0, 1.6) for s in (-1, 1)]; k.tube([(2.5, 0, 0.7), (3.3, 0, 0.35)], [0.3, 0.12], BRASS, n=6)
    k.group(q, rot=(0, 0, -24)); k.group(q, loc=(X, Y, 0)); m = k.mark(); k.awn(2.6, 2.0, 2.1, TANC); k.group(m, loc=(3.0, 2.3, 0)); k.crate(2.6, 2.2, 0.7, 10); k.keg(3.6, 2.4); k.keg(-0.4, -3.2); k.crate(-1.2, -2.6, 0.6, 24); [k.cyl(0.42, 0.42, 0.14, (-3.6, -0.6 - 0.1 * i, 0.14 * i), n=10, paint=IRON) for i in range(3)]; k.snow([(-4.4, 0.4, 0, 0.9, 0.3), (4.6, 0.4, 0, 1.0, 0.25)]); return k
TANC = P('#a08e6c', '#b8a684', 0.72, 0.3)

def dunalgaz():
    """Dun Algaz: the dwarves' tunnel through the mountain, a pointed arch between two square piers each hung with a red shield under a
    golden hammer, green-topped rock heaped behind."""
    k = Town('lm_pl_dunalgaz', 908, ALGST); st = k.st
    for x, y, r, h in ((-5.0, 4.0, 2.6, 4.4), (-2.4, 5.0, 3.2, 6.6), (1.4, 5.4, 3.4, 7.6), (4.8, 4.4, 2.8, 5.0)): k.crag(x, y, r, h, ALGRK)
    k.box((4.4, 2.4, 3.6), (0, 1.6, 0), paint=st.tones[0]); k.knot(3.4, 0, 0.34, 3.2, 0.5); k.box((3.6, 2.6, 0.28), (0, 1.6, 3.7), paint=st.trim)
    for s in (-1, 1):
        X = s * 2.65; k.box((2.1, 2.8, 4.2), (X, 1.2, 0), paint=st.tones[2], taper=0.82); [k.box((2.3 - 0.12 * i, 3.0 - 0.1 * i, 0.3), (X, 1.2, 0.34 * i), paint=STEEL if i == 1 else st.trim) for i in range(3)]; k.box((2.0, 2.6, 0.4), (X, 1.2, 4.0), paint=st.trim); k.box((1.15, 0.2, 2.6), (X, -0.05, 1.15), rot=(-3, 0, 0), paint=st.foot); [k.box((0.12, 0.24, 1.1), (X + a * 0.35, -0.1, 1.3), rot=(-3, a * 26, 0), paint=st.trim) for a in (-1, 1)]
        k.cyl(0.52, 0.52, 0.16, (X, -0.12, 2.75), rot=(90, 0, 0), n=14, paint=RED_P); k.cyl(0.24, 0.24, 0.24, (X, -0.12, 2.75), rot=(90, 0, 0), n=10, paint=GOLD); k.box((0.62, 0.2, 0.32), (X, -0.24, 3.38), paint=GOLD); k.box((0.18, 0.16, 0.5), (X, -0.22, 2.95), paint=GOLD)
    arch = [(-1.0, 0), (1.0, 0)] + [(math.cos(math.pi * i / 10) * 1.0, 1.5 + math.sin(math.pi * i / 10) * 1.5) for i in range(11)]; k.prism(arch, 0.2, 0.7, VOID); 
    for i in range(10): t = math.pi * (i + 0.5) / 10; x, z = math.cos(t) * 1.2, 1.5 + math.sin(t) * 1.72; k.box((0.4, 0.42, 0.56), (x, 0.3, z - 0.28), rot=(0, 90 - math.degrees(math.atan2(z - 1.5, x)), 0), paint=STEEL if i % 2 else st.trim)
    [k.box((0.42, 0.44, 0.75), (s * 1.2, 0.3, 0.76 * i), paint=st.trim if i else STEEL) for s in (-1, 1) for i in range(2)]
    for s in (-1, 1): k.box((0.5, 0.12, 0.9), (s * 0.45, 0.15, 0.3), paint=P('#7a2c18', '#944024', 0.7, 0.3)) if s < 0 else None
    for i in range(5): [k.box((0.75, 0.6, 0.12), (-0.8 + 0.8 * j + 0.1 * (i % 2), -0.4 - 0.66 * i, 0), rot=(0, 0, k.r.uniform(-6, 6)), paint=st.tones[(i + j) % 3]) for j in range(3)]
    k.bush(-3.9, -0.5, 0.5); k.bush(3.9, -0.6, 0.45); return k
RED_P = P('#94201a', '#b03024', 0.8, 0.2)

def algazstation():
    """Algaz Station: a great round bunker of pale rendered stone, its lid a plaited band over a ring of dark slits, moss on its crown, and
    a columned side porch down its flank."""
    k = Town('lm_pl_algaz', 909, BUNKER); st = k.st; Y = 1.0; k.lathe([(3.9, 0), (3.6, 1.2), (3.5, 2.2), (3.85, 2.3), (3.8, 2.75), (2.9, 2.85)], (0, Y, 0), 24, st.tones[0]); k.lathe([(4.25, 0), (4.2, 0.35), (3.9, 0.45)], (0, Y, 0), 24, st.trim); k.cyl(2.65, 2.65, 0.75, (0, Y, 2.8), n=20, paint=VOID)
    for i in range(12): a = i / 12 * math.tau + 0.13; k.box((0.7, 0.55, 0.78), (math.cos(a) * 2.6, Y + math.sin(a) * 2.6, 2.8), rot=(0, 0, math.degrees(a) + 90), paint=st.tones[2])
    k.lathe([(2.9, 3.5), (3.15, 3.6), (3.2, 4.15), (3.0, 4.3), (2.2, 4.5), (0.6, 4.75), (0.02, 4.8)], (0, Y, 0), 24, st.trim); N = 26
    for i in range(N):
        a = i / N * math.tau
        for s in (-1, 1): m = k.mark(); k.box((0.78, 0.12 + 0.05 * (s > 0), 0.16), (0, 0, -0.08), rot=(0, s * 27, 0), paint=STEEL if s > 0 else st.foot); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(math.cos(a) * 3.2, Y + math.sin(a) * 3.2, 3.88))
    [k.ball(r, (x, Y + y, 4.55), scale=(1.4, 1.2, 0.3), paint=MOSSB, sub=2, jitter=0.1) for x, y, r in ((0.4, 0.2, 1.2), (-1.4, -0.7, 0.6), (1.6, -1.0, 0.5))]; [k.tube([(math.cos(a) * 3.62, Y + math.sin(a) * 3.62, 1.2 + 0.7 * math.sin(a * 5)), (math.cos(a + 0.12) * 3.6, Y + math.sin(a + 0.12) * 3.6, 1.6 + 0.5 * math.sin(a * 5))], 0.03, st.foot, n=4) for a in (-2.6, -2.1, -1.5, -1.0, -0.6)]
    k.box((2.3, 2.3, 0.3), (2.7, -2.9, 0), paint=st.tones[1]); [(k.lathe([(0.36, 0), (0.36, 0.2), (0.22, 0.35), (0.3, 0.9), (0.24, 1.35), (0.38, 1.5), (0.38, 1.7)], (2.7 + x, -2.9 + y, 0.25), 10, st.trim)) for x in (-0.8, 0.8) for y in (-0.75,)]; k.box((2.0, 1.0, 1.9), (2.7, -2.2, 0.2), paint=st.tones[0]); k.box((0.9, 0.2, 1.4), (2.7, -2.72, 0.3), paint=VOID)
    k.box((2.3, 2.2, 0.4), (2.7, -2.8, 1.95), paint=st.tones[1]); k.knot(2.3, 2.7, -3.9, 1.95, 0.4); k.box((2.6, 2.5, 0.26), (2.7, -2.8, 2.35), paint=st.trim); k.ball(0.8, (2.7, -2.8, 2.6), scale=(1.2, 1.1, 0.3), paint=MOSSB, sub=2)
    k.wall((-3.6, -3.2), (1.2, -3.9), 0, 0.55, 1, 6, thick=0.4, top=st.trim); k.keg(-1.4, -3.0); k.keg(-0.7, -3.1, 0.42); k.lamp(-3.6, -3.2, 1.9); return k
MOSSB = Paint('#566a28', top='#74883a', dark=0.6, blotch=0.4)

def grimbatol():
    """Grim Batol: the dead dwarven fortress in its mountain: a tall stepped keep of dark blocks with a pointed door burning violet under
    three bronze keystones, square slitted turrets standing out of the smooth blue rock round it."""
    k = Town('lm_pl_grimbatol', 910, GRIMST); st = k.st
    for x, y, r, h in ((-5.4, 3.6, 2.4, 4.6), (-3.2, 5.0, 3.0, 7.4), (0.4, 6.0, 3.6, 10.6), (3.8, 4.8, 3.0, 8.4), (6.0, 3.4, 2.4, 5.0), (2.9, 1.0, 1.4, 4.2), (4.9, -0.6, 1.5, 2.4), (-3.6, -0.2, 1.5, 2.4), (-5.4, 0.4, 1.4, 2.0)): k.crag(x, y, r, h, GRIMRK)
    X = -0.6; k.house(4.0, 2.6, 0, 6.4, 8, at=(X, 1.8), nw=5, nd=3, corners=False); k.box((4.3, 2.9, 0.4), (X, 1.8, 6.2), paint=st.trim); k.house(2.8, 2.2, 6.5, 8.6, 3, at=(X, 1.9), nw=4, nd=3, corners=False); k.box((3.1, 2.5, 0.35), (X, 1.9, 8.5), paint=st.trim); F = 0.45
    for s in (-1, 1): k.box((0.85, 0.7, 5.2), (X + s * 1.55, F, 0), paint=st.tones[2], taper=0.92); k.prism([(X + s * 1.55 - 0.5, 5.9), (X + s * 1.55 + 0.5, 5.9), (X + s * 1.55 + 0.3, 4.5), (X + s * 1.55, 4.1), (X + s * 1.55 - 0.3, 4.5)], F - 0.55, F - 0.2, BLOODG)
    k.prism([(X - 0.42, 7.2), (X + 0.42, 7.2), (X + 0.3, 6.0), (X - 0.3, 6.0)], F - 0.4, F + 0.6, BLOODG); k.prism([(X - 1.0, 0), (X + 1.0, 0), (X + 1.0, 3.2), (X, 4.7), (X - 1.0, 3.2)], F - 0.1, F + 0.3, st.foot); k.prism([(X - 0.72, 0), (X + 0.72, 0), (X + 0.72, 3.0), (X, 4.1), (X - 0.72, 3.0)], F - 0.18, F + 0.2, PORTV)
    [k.box((0.13, 0.14, 3.6 - abs(i) * 0.5), (X + i * 0.36, F - 0.24, 0), paint=st.foot) for i in (-1, 0, 1)]; [k.box((1.4, 0.12, 0.12), (X, F - 0.24, z), paint=st.foot) for z in (1.0, 2.0, 3.0)]
    def turret(x, y, z, h, w=1.5):
        k.house(w, w, z, z + h, 3, at=(x, y), nw=2, nd=2, corners=False); k.box((w * 1.14, w * 1.14, 0.3), (x, y, z + h * 0.72), paint=st.foot); k.box((w * 1.2, w * 1.2, 0.28), (x, y, z + h), paint=st.trim); [k.box((0.24, 0.14, h * 0.36), (x + q * w * 0.28, y - w * 0.52, z + h * 0.3), rot=(0, q * 8, 0), paint=BLOODG) for q in (-1, 0, 1)]
    turret(-4.3, 2.0, 0, 5.8, 1.4); turret(2.7, -0.3, 0, 3.6, 1.6); turret(5.0, 1.0, 0, 5.4, 1.9); turret(4.0, -2.2, 0, 1.9, 1.7)
    for x, y, r, h in ((-2.9, -2.2, 0.9, 0.8), (2.0, -3.0, 0.8, 0.7), (5.6, -2.0, 1.0, 1.2)): k.rock(r, (x, y, 0), scale=(1, 1, h), paint=GRIMRK, sub=2)
    k.tree(-3.0, -1.2, 4.2, 0, P('#9aa098', '#b8bcb0', 0.7, 0.3)); k.path([(X, -0.2), (X + 0.3, -2.2), (0.2, -4.2)], 1.5) if hasattr(k, 'path') else None; return k

def faolsrest():
    """Faol's Rest: a ring of tall pointed arches of purple stone, broken trellises between them, the bishop's tomb and its angel within,
    a fallen column across the grass."""
    k = Town('lm_pl_faolsrest', 911, FAOL); st = k.st
    def arch(a, R=3.7, w=1.9, h=2.5):
        q = k.mark(); 
        for s in (-1, 1): k.box((0.72, 0.72, 0.35), (s * w / 2, 0, 0), paint=st.foot); [k.box((0.55 - 0.04 * (i % 2), 0.55 - 0.04 * (i % 2), h / 5 * 0.95), (s * w / 2, 0, 0.3 + (h - 0.3) * i / 5), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[i % 3]) for i in range(5)]; k.box((0.7, 0.7, 0.2), (s * w / 2, 0, h - 0.02), paint=st.trim); k.tube([(s * w / 2, 0, h + 0.1), (s * w * 0.42, 0, h + 0.75), (s * w * 0.2, 0, h + 1.3), (0, 0, h + 1.6)], [0.25, 0.23, 0.21, 0.2], st.trim, n=5)
        k.group(q, rot=(0, 0, a + 90)); t = math.radians(a); k.group(q, loc=(math.cos(t) * R, 0.6 + math.sin(t) * R * 0.92, 0))
    for a in (-65, 5, 60, 118, 175): arch(a)
    def trellis(p, r): 
        q = k.mark(); [k.box((0.1, 0.09, 1.55 + 0.12 * (i % 3)), (-0.8 + i * 0.32, 0, 0), paint=OLDWOOD) for i in range(6)]; [k.box((2.0, 0.12, 0.1), (0, -0.02, z), paint=OLDWOOD) for z in (0.35, 0.75, 1.2)]; k.group(q, rot=(0, 0, r)); k.group(q, loc=(*p, 0))
    for a in (-32, 32, 90, 147, -98): t = math.radians(a); trellis((math.cos(t) * 3.6, 0.6 + math.sin(t) * 3.3), a + 90)
    k.box((1.5, 2.4, 0.35), (0.2, 0.7, 0), paint=st.trim); k.box((1.2, 2.1, 0.35), (0.2, 0.7, 0.33), paint=st.tones[1]); k.box((1.35, 2.25, 0.16), (0.2, 0.7, 0.66), paint=GRAVEL); 
    k.cyl(0.85, 0.75, 0.4, (-0.3, 2.9, 0), n=10, paint=st.trim); k.cyl(0.4, 0.34, 0.7, (-0.3, 2.9, 0.38), n=8, paint=st.tones[2]); k.lathe([(0.42, 0), (0.26, 0.55), (0.32, 0.95), (0.12, 1.15)], (-0.3, 2.9, 1.05), 9, GRAVEL); k.ball(0.17, (-0.3, 2.9, 2.35), paint=GRAVEL, sub=2); [k.fin([(-0.3 + s * 0.15, 3.0, 1.9), (-0.3 + s * 0.65, 3.1, 2.4), (-0.3 + s * 0.85, 3.1, 1.6)], [0.3, 0.4, 0.05], [0.07] * 3, GRAVEL, side=(0, 0, 1)) for s in (-1, 1)]
    m = k.mark(); [k.cyl(0.42, 0.42, 0.8, (0, 0, 0.84 * i), n=9, paint=st.tones[i % 3]) for i in range(3)]; k.group(m, rot=(90, 0, 62)); k.group(m, loc=(-4.6, -2.9, 0.38)); k.tube([(-4.9, -1.6, 0.2), (-4.3, -1.0, 0.24), (-3.4, -1.4, 0.2)], 0.2, st.trim, n=5); k.bush(1.6, 1.8, 0.45); k.bush(-1.8, 1.5, 0.4); k.lamp(1.9, -3.4, 1.7); return k
GRAVEL = P('#8a8494', '#a8a2b0', 0.72, 0.3)

def basilica():
    """The Scarlet Basilica: Tyr's Hand's cathedral in pale gold stone: a porch and a middle spire between two broad wings, each with three
    tall blue lancets under a square belfry drawn up to a needle, a red carpet edged with gold down its steps."""
    k = Town('lm_pl_basilica', 912, BASIL); st = k.st
    def lancet(x, y, z, w, h, g=LEADB): k.prism([(x - w * 0.72, z - 0.1), (x + w * 0.72, z - 0.1), (x + w * 0.72, z + h * 0.62), (x, z + h * 1.14), (x - w * 0.72, z + h * 0.62)], y - 0.06, y + 0.2, st.trim); k.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h * 0.62), (x, z + h), (x - w / 2, z + h * 0.62)], y - 0.12, y + 0.1, g); k.box((0.06, 0.1, h * 0.85), (x, y - 0.13, z), paint=st.foot)
    def spire(x, y, z, w, h, pin=True):
        k.house(w, w, z, z + h * 0.36, 3, at=(x, y), nw=2, nd=2, corners=False); lancet(x, y - w / 2 - 0.02, z + h * 0.08, w * 0.3, h * 0.2, VOID); k.box((w * 1.16, w * 1.16, 0.16), (x, y, z + h * 0.36), paint=st.trim); k.box((w * 0.86, w * 0.86, h * 0.16), (x, y, z + h * 0.38), paint=st.tones[2], taper=0.8); k.lathe([(w * 0.52, 0), (w * 0.3, h * 0.12), (w * 0.12, h * 0.32), (0.02, h * 0.5)], (x, y, z + h * 0.52), 8, st.tones[0])
        if pin: [k.spike((x + a * w * 0.5, y + b * w * 0.5, z + h * 0.38), (0, 0, 1), h * 0.18, w * 0.09, st.trim) for a in (-1, 1) for b in (-1, 1)]
    for s in (-1, 1):
        X = s * 3.5; k.house(3.2, 3.4, 0, 3.7, 5, at=(X, 1.9), nw=4, nd=4, corners=False); k.box((3.4, 3.6, 0.45), (X, 1.9, 0), paint=st.foot); k.box((3.4, 3.6, 0.22), (X, 1.9, 3.6), paint=st.trim); k.prism([(X - 1.6, 3.8), (X + 1.6, 3.8), (X + 0.8, 5.0), (X - 0.8, 5.0)], 0.3, 3.5, st.tones[1]); [lancet(X + q * 0.85, 0.2, 1.0, 0.5, 2.3) for q in (-1, 0, 1)]
        spire(X, 1.5, 4.8, 1.5, 6.0)
        for q in (-1, 1): bx = X + q * 1.72; k.box((0.5, 0.75, 3.9), (bx, 0.05, 0), paint=st.tones[2], taper=0.85); k.box((0.62, 0.86, 0.2), (bx, 0.05, 3.85), paint=st.trim); k.box((0.4, 0.4, 0.6), (bx, 0.1, 4.0), paint=st.tones[0]); k.spike((bx, 0.1, 4.6), (0, 0, 1), 1.0, 0.24, st.trim)
        k.fin([(s * 5.3, 1.6, 3.4), (s * 6.0, 1.4, 1.7), (s * 6.6, 1.3, 0.1)], [0.5, 0.55, 0.7], [0.9] * 3, st.tones[2], side=(1, 0, 0))
    k.house(3.4, 3.0, 0, 4.8, 6, at=(0, 2.4), nw=4, nd=3, corners=False); k.box((3.5, 3.1, 0.24), (0, 2.4, 4.7), paint=st.trim); lancet(0, 0.86, 3.0, 0.55, 1.6); spire(0, 2.4, 4.9, 1.6, 6.6)
    k.box((2.2, 1.5, 2.3), (0, 0.4, 0.5), paint=st.tones[0]); k.prism([(-1.3, 2.75), (1.3, 2.75), (0, 3.9)], -0.45, 1.0, st.tones[2]); [k.box((0.18, 0.2, 1.75), (s * 0.68, -0.52, 2.75), rot=(0, -s * 48, 0), paint=st.trim) for s in (-1, 1)]; k.prism([(-0.55, 0.6), (0.55, 0.6), (0.55, 1.7), (0, 2.5), (-0.55, 1.7)], -0.42, -0.2, VOID); [k.box((0.24, 0.3, 1.9), (s * 0.95, -0.45, 0.5), paint=st.trim) for s in (-1, 1)]
    n = 6
    for i in range(n): z = 0.09 * (n - i); k.box((3.6 + i * 0.5, 0.52, z), (0, -0.6 - i * 0.5, 0), paint=st.tones[i % 3]); k.box((1.2, 0.54, 0.05), (0, -0.61 - i * 0.5, z), paint=CARPET); [k.box((0.12, 0.55, 0.06), (s * 0.66, -0.62 - i * 0.5, z), paint=GILTC) for s in (-1, 1)]
    k.lamp(-2.4, -2.8, 1.9); k.lamp(2.4, -2.8, 1.9); return k

def janeiro():
    """Janeiro's Point: the goblins' great statue over Booty Bay, robed, arms flung wide, long-eared and grinning gold, a teal garland looped
    over its shoulders, on a grassy knoll."""
    k = Town('lm_pl_janeiro', 913, SAND_ST); k.ball(2.9, (0, 0.4, -0.6), scale=(1.2, 1.0, 0.55), paint=Paint('#5c6a24', top='#8a963c', dark=0.6, blotch=0.4), sub=3, jitter=0.12); Z = 0.85; Y = 0.4
    k.lathe([(1.55, 0), (1.35, 0.8), (1.15, 1.9), (0.95, 2.9), (0.85, 3.3)], (0, Y, Z), 12, STATUED); [k.fin([(q * 0.5, Y - 1.35, Z + 0.2), (q * 0.32, Y - 1.1, Z + 1.4), (q * 0.15, Y - 0.92, Z + 2.6)], [0.24, 0.2, 0.1], [0.16] * 3, STATUE) for q in (-1.6, 0, 1.6)]
    k.ring(1.0, Z + 3.1, 0.26, (0, Y), n=12, paint=STATUE); k.lathe([(0.9, 0), (0.98, 0.5), (1.12, 1.2), (1.15, 1.75), (0.7, 2.1), (0.36, 2.25)], (0, Y, Z + 3.25), 12, STATUE); k.ball(0.2, (0, Y - 0.98, Z + 3.7), paint=STATUED, sub=2)
    for s in (-1, 1):
        k.tube([(s * 0.9, Y, Z + 4.95), (s * 1.9, Y - 0.15, Z + 4.75), (s * 2.8, Y - 0.3, Z + 4.7)], [0.52, 0.56, 0.62], STATUE, n=9); k.fin([(s * 1.9, Y - 0.15, Z + 4.4), (s * 2.6, Y - 0.25, Z + 4.0), (s * 2.95, Y - 0.3, Z + 3.4)], [0.5, 0.7, 0.4], [0.35, 0.3, 0.1], STATUED, side=(1, 0, 0)); k.tube([(s * 2.7, Y - 0.3, Z + 4.75), (s * 3.3, Y - 0.35, Z + 4.8)], [0.28, 0.24], STATUE, n=7); k.ball(0.32, (s * 3.55, Y - 0.38, Z + 4.85), scale=(1.1, 0.9, 0.55), paint=STATUE, sub=2); [k.tube([(s * 3.65, Y - 0.38 + q, Z + 4.86), (s * 4.1, Y - 0.42 + q * 1.5, Z + 4.96)], [0.09, 0.05], STATUE, n=5) for q in (-0.2, 0, 0.2)]
    H = Z + 5.95; k.cyl(0.36, 0.34, 0.5, (0, Y, Z + 5.4), n=9, paint=STATUE); k.ball(0.68, (0, Y, H + 0.35), scale=(0.9, 0.95, 1.12), paint=STATUE, sub=3); k.ball(0.5, (0, Y - 0.22, H - 0.05), scale=(1.0, 0.9, 0.75), paint=STATUE, sub=2); k.fin([(0, Y - 0.6, H + 0.55), (0, Y - 1.15, H + 0.28), (0, Y - 1.05, H + 0.05)], [0.18, 0.24, 0.14], [0.26, 0.26, 0.12], STATUE); k.box((1.0, 0.24, 0.17), (0, Y - 0.56, H + 0.66), paint=STATUED)
    [k.ball(0.09, (s * 0.24, Y - 0.62, H + 0.52), paint=VOID, sub=1) for s in (-1, 1)]; k.tube([(-0.36, Y - 0.62, H - 0.02), (-0.18, Y - 0.72, H - 0.14), (0.18, Y - 0.72, H - 0.14), (0.36, Y - 0.62, H - 0.02)], 0.09, GRIN, n=5)
    for s in (-1, 1): k.fin([(s * 0.55, Y, H + 0.45), (s * 1.1, Y + 0.05, H + 0.75), (s * 1.75, Y + 0.15, H + 1.25)], [0.5, 0.42, 0.04], [0.14, 0.12, 0.03], STATUE, side=(0, 0, 1)); k.ball(0.13, (s * 0.62, Y - 0.15, H + 0.0), scale=(0.8, 0.8, 1.8), paint=STATG, sub=1)
    g = spline([(2.9, Y - 0.65, Z + 3.2), (2.4, Y - 0.7, Z + 5.0), (0.9, Y - 0.95, Z + 5.0), (0, Y - 1.35, Z + 4.1), (-0.9, Y - 1.1, Z + 4.9), (-2.3, Y - 0.7, Z + 5.2), (-2.5, Y - 0.8, Z + 3.6), (-2.5, Y - 0.8, Z + 2.2)], 5); [k.ball(0.23, p, scale=(1.0, 1.0, 1.0), paint=GARL, sub=1, jitter=0.1) for p in g]
    for x, y, t in ((2.6, -1.2, 0), (-2.8, -0.9, 2), (3.0, 1.6, 1)): [k.fin([(x, y, 0.5), (x + math.cos(a + t) * 0.7, y + math.sin(a + t) * 0.7, 1.15), (x + math.cos(a + t) * 1.4, y + math.sin(a + t) * 1.4, 0.55)], [0.2, 0.45, 0.05], [0.05] * 3, FERNL, side=(-math.sin(a + t), math.cos(a + t), 0)) for a in (i / 7 * math.tau for i in range(7))]
    return k
SAND_ST = Stone('#a08458', '#8c7248', '#b09468', '#c4a878', '#6e5838', '#4a3c28')

ALL = { 'garrison': garrison, 'stormgate': stormgate, 'vineyard': vineyard, 'beggars': lambda: ruintower('lm_pl_beggars', DUSKST, 904), 'plaguetower': lambda: ruintower('lm_pl_plaguetower', SCOURGET, 905, spores=True), 'anvilmar': anvilmar, 'steelgrill': steelgrill, 'dunalgaz': dunalgaz,
    'algaz': algazstation, 'grimbatol': grimbatol, 'faolsrest': faolsrest, 'basilica': basilica, 'janeiro': janeiro }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
