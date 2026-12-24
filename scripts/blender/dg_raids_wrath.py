# Northrend's small raids: the Obsidian Sanctum, the Eye of Eternity, the Vault of Archavon and the Ruby Sanctum. As dg_raids.py;
# the rooms are in scripts/wow-maps/northrend/dungeons.txt.
# (osa): brown-black rock standing in a sea of lava, seams of it running down the cliffs, the black flight's twilight eggs about.
# (eye): Malygos's platform in the dark: iron-grey stone lined with blue runes, great horned prongs curling in over its edge.
# (vau): titans' halls: green-grey stone with bronze bands, leafed capitals on the columns, patterned round floors, teal lamps.
# (rub): a green vale under grey-brown cliffs: red-leaved trees and shrubs, burnt trees, thorns of bone, the black flight's banners.
import math, random
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import ring, around, at, horn
from dg_raids import spire, seam, cracks

VIO = G('#a050f0', 0.6, '#5c2498'); VIOL = G('#d8a0ff', 0.8); BLU = G('#58a8ff', 0.7, '#2c60c0'); BLUL = G('#b8e0ff', 0.9)

def crk(k, z, r, n, w=0.14):   # one split wandering right across, a few short ones leaving it: never spokes from a middle
    R = random.Random(int(r * 100) + n); a = R.uniform(-0.5, 0.5); c, d = math.cos(a), math.sin(a)
    def line(pts, w0, w1):
        for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
            t = w0 + (w1 - w0) * i / max(1, len(pts) - 2); L = math.hypot(x1 - x0, y1 - y0)
            k.box((L + t * 0.8, t, 0.03), ((x0 + x1) / 2, (y0 + y1) / 2, z), rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))), paint=LAV)
    m = max(6, int(r * 3)); run = [(-r + 2 * r * i / m, (0.22 * r if i % 2 else -0.12 * r) * R.uniform(0.3, 1.0) + r * 0.25 * math.sin(i * 0.9)) for i in range(m + 1)]
    turn = lambda q: (q[0] * c - q[1] * d, q[0] * d + q[1] * c); h = m // 2
    line([turn(q) for q in run[h:]], w, w * 0.3); line([turn(q) for q in run[h::-1]], w, w * 0.3)
    for j in range(max(1, n - 3)):
        i = 1 + (j * 2 + 1) % (m - 1); x, y = run[i]; s = 1 if j % 2 else -1; l = r * R.uniform(0.3, 0.5)
        line([turn(q) for q in ((x, y), (x + l * 0.35, y + s * l * 0.5), (x + l * 0.3, y + s * l))], w * 0.6, w * 0.25)

# ==== the Obsidian Sanctum ====
OB = P('#3a2c28', top='#62504a', blotch=0.35, var='#30242a', freq=0.7); OBD = P('#241a1a', top='#40302e', blotch=0.35); OBL = P('#4c3c36', top='#7c685e', blotch=0.35); LAV = G('#ff5a14', 0.7, '#d02808'); LAVL = G('#ffb040', 0.8); TWE = P('#4a2a6c', top='#8c5cc0', smooth=True, blotch=0.35, freq=3); BHORN = P('#8a7c68', top='#cabca0', blotch=0.25)
def tegg(k, x, y, h, lean=0, rot=0): m = k.mark(); k.ball(h / 2, (0, 0, h * 0.46), scale=(0.72, 0.72, 1.0), paint=TWE, sub=2); [horn(k, [(math.cos(a) * h * 0.3, math.sin(a) * h * 0.3, h * z), (math.cos(a) * h * 0.46, math.sin(a) * h * 0.46, h * (z + 0.16))], h * 0.07, OBD, 5) for a, z in ((0.3, 0.55), (2.2, 0.62), (4.2, 0.5), (5.3, 0.7))]; k.group(m, (x, y, 0), (lean, 0, rot))
def lavafall(k, x, y, w, h, z=0): k.tube([(x, y + 0.5, h + z), (x + 0.1, y - 0.05, h * 0.86 + z), (x - 0.12, y - 0.15, h * 0.45 + z), (x, y - 0.35, z + 0.05)], [w * 0.4, w * 0.5, w * 0.42, w * 0.62], LAV, n=6, flat=(1, 0.35)); k.tube([(x, y + 0.35, h + z), (x + 0.05, y - 0.24, h * 0.8 + z), (x, y - 0.36, h * 0.3 + z)], [w * 0.16, w * 0.22, w * 0.1], LAVL, n=5, flat=(1, 0.35))
reg('osa',
    rock_a=lambda k: (k.heap(OB, 2.4, 3.6), spire(k, 0.5, 0.4, 4.6, 1.1, OB), spire(k, -1.1, 0.2, 3.4, 0.9, OBD)), rock_b=lambda k: (k.heap(OBL, 2.3, 2.9, 6), seam(k, [(0.9, -1.9, 0.1), (0.4, -1.95, 1.0), (0.9, -1.6, 1.9), (0.6, -1.0, 2.6)], 0.17)), rock_c=lambda k: (k.heap(OBD, 2.4, 3.2), spire(k, -0.4, 0.2, 4.0, 1.2, OB)),
    floor=lambda k: k.floor('plain', F('#4c3c36', 0.35)), floor2=lambda k: (k.floor('plain', F('#4c3c36', 0.35)), crk(k, 0.04, 1.8, 4, 0.13)),
    torch=lambda k: (k.cyl(0.6, 0.35, 0.7, n=7, paint=OBD, jitter=0.12), k.flame(0, 0, 0.6, 0.38, LAV, LAVL), k.lamp(0, 0, 6, '#ff7830')),
    stalag=lambda k: (spire(k, 0, 0, 2.4, 0.6, OB), spire(k, 0.8, 0.25, 1.3, 0.4, OBL, 8)), cracks=lambda k: k.fissure(1.8, LAVA), eggs=lambda k: (tegg(k, 0, 0, 1.3), tegg(k, 0.8, 0.3, 0.95, 10, 60), tegg(k, -0.7, 0.35, 0.85, 12, 210)),
    slab=lambda k: (k.cyl(1.5, 1.3, 0.35, n=9, paint=OBL, jitter=0.12), k.rock(0.5, (0.7, 0.4, 0.3), paint=OBD)), vent=lambda k: ([k.rock(0.5, (x, y, 0), paint=OBD) for x, y, _ in around(6, 0.75)], k.disc(0.7, (0, 0, 0.18), n=10, paint=LAV), k.disc(0.35, (0, 0, 0.2), n=8, paint=LAVL), k.lamp(0, 0, 4, '#ff6a20')))
@model
def osa_arrival(k):   # where you come in: a ring of blue light on the rock between two fangs
    k.cyl(2.6, 2.9, 0.3, n=12, paint=OBL, jitter=0.06); ring(k, 2.1, 0.34, 0.12, BLU); k.disc(1.7, (0, 0, 0.33), n=18, paint=G('#3870d0', 0.4)); ring(k, 1.0, 0.36, 0.08, BLUL, n=18); k.lamp(0, 0, 8, '#70a8ff')
    [(spire(k, s * 3.6, 1.4, 5.6, 1.4, OB, 0, 16 * s), spire(k, s * 4.6, 0.2, 3.2, 1.0, OBD), k.brazier(s * 2.9, -1.8, OBD, fire=LAV, fire2=LAVL)) for s in (-1, 1)]; crk(k, 0.05, 5.0, 5, 0.18)
@model
def osa_island(k):   # Sartharion's island: a broad cracked shelf in the lava, a boulder or two gone adrift
    k.disc(6.6, (0, 0, 0.05), n=30, paint=LAV); [k.disc(r, (x, y, 0.07), n=9, paint=LAVL) for x, y, r in ((-5.4, 1.2, 0.5), (5.3, -1.6, 0.6), (1.8, -5.5, 0.45), (-2.4, 5.2, 0.6), (4.2, 3.8, 0.4))]
    k.cyl(4.7, 4.3, 0.4, n=13, paint=OBL, jitter=0.1); crk(k, 0.42, 4.2, 7, 0.17); [k.cyl(r * 1.1, r, 0.3, (x, y, 0), n=8, paint=OB, jitter=0.1) for x, y, r in ((5.5, 1.9, 0.8), (-5.6, -1.8, 0.7), (3.6, -4.8, 0.65), (-3.9, 4.4, 0.75))]; [spire(k, x, y, h, 0.6, OB) for x, y, h in ((-3.7, 2.2, 1.9), (3.9, 1.8, 1.5))]; k.lamp(0, 0, 14, '#ff6420')
@model
def osa_clutch(k):   # a drake's shelf: twilight eggs in a bowl of slag, black fangs behind
    [k.rock(0.95, (x, y, 0), paint=(OBD, OB, OBL)[i % 3], scale=(1.3, 1, 0.65 if y < -1 else 1.0)) for i, (x, y, _) in enumerate(around(12, 3.6))]; k.cyl(3.3, 3.0, 0.2, n=14, paint=OBD); ring(k, 2.7, 0.22, 0.08, VIO, n=22)
    [tegg(k, x, y, h, l, r) for x, y, h, l, r in ((0, 0.6, 2.4, 0, 0), (-1.5, 0.2, 1.8, 8, 100), (1.5, 0.4, 1.9, 6, 250), (-0.7, -1.2, 1.5, 6, 20), (0.9, -1.1, 1.6, 8, 300), (0, 2.1, 1.7, -6, 0))]; [spire(k, x, y, h, 1.0, OB, -8, 0) for x, y, h in ((-3.6, 2.9, 4.8), (3.7, 2.7, 5.4), (0.2, 4.0, 3.8))]; k.lamp(0, 0, 9, '#b070ff')
@model
def osa_fall(k):   # lava coming down the cliff in two falls, to a pool at its foot
    [spire(k, x, y, h, r, p) for x, y, h, r, p in ((-3.8, 2.4, 6.0, 2.0, OB), (-0.2, 3.0, 7.4, 2.2, OBD), (3.6, 2.4, 5.4, 2.0, OB), (5.2, 1.6, 3.2, 1.2, OBL), (-5.4, 1.4, 3.4, 1.2, OBL))]; k.disc(3.0, (0, -0.6, 0.06), n=20, paint=LAV); k.disc(1.4, (-0.6, -0.2, 0.08), n=14, paint=LAVL); lavafall(k, -1.7, 1.5, 1.5, 5.6); lavafall(k, 1.9, 1.4, 1.1, 4.4)
    [k.rock(0.7, (x, y - 0.6, 0), paint=(OB, OBD)[i % 2], scale=(1.3, 1, 0.6)) for i, (x, y, _) in enumerate(around(11, 3.2, 3.3)) if y < 1.6]; k.lamp(0, 0, 13, '#ff6420')
@model
def osa_portal(k):   # the way into the twilight: a violet rent held open by black horns
    k.cyl(2.9, 3.2, 0.3, n=11, paint=OBD, jitter=0.08); ring(k, 2.4, 0.33, 0.1, VIO); k.ball(1.0, (0, 0.6, 2.5), scale=(1.25, 0.25, 1.9), paint=G('#5a1ea8', 0.5), sub=2); k.ball(1.0, (0, 0.42, 2.5), scale=(0.75, 0.2, 1.35), paint=VIO, sub=2); k.ball(1.0, (0, 0.28, 2.5), scale=(0.28, 0.12, 0.85), paint=VIOL, sub=2)
    [horn(k, [(s * 2.0, 0.7, 0), (s * 2.7, 0.7, 1.9), (s * 2.2, 0.6, 3.8), (s * 0.8, 0.5, 5.2)], 0.62, OB, 7) for s in (-1, 1)]; [horn(k, [(s * 2.6, 0.8, 1.6), (s * 3.6, 0.7, 2.2), (s * 3.7, 0.5, 3.2)], 0.28, BHORN) for s in (-1, 1)]; [tegg(k, x, y, h) for x, y, h in ((-3.0, -1.4, 1.2), (-3.8, -0.8, 0.9), (3.2, -1.3, 1.1))]; k.lamp(0, 0, 10, '#a860ff')

# ==== the Eye of Eternity ====
EI = P('#565268', top='#908aa8', blotch=0.25, var='#4c5470'); EID = P('#2e2a3e', top='#524c68', blotch=0.25); EB = P('#86745e', top='#bca888', blotch=0.25); EBD = P('#5c4e42', top='#867462', blotch=0.25)
def prong(k, x, y, h, rot=0, s=1.0):   # one of the platform's great prongs: it bows out, then hooks in, its tip squared off
    def f(): k.box((1.3 * s, 1.5 * s, 0.9 * s), paint=EID, bevel=0.05); k.tube([(0, 0.2 * s, 0.6 * s), (0, 1.0 * s, h * 0.35), (0, 0.9 * s, h * 0.7), (0, 0, h * 0.95), (0, -1.0 * s, h * 0.98)], [0.52 * s, 0.46 * s, 0.4 * s, 0.34 * s, 0.4 * s], EI, n=4, spin=math.pi / 4); k.box((0.8 * s, 0.4 * s, 0.95 * s), (0, -1.1 * s, h * 0.98 - 0.75 * s), paint=EI, taper=1.25); k.box((0.24 * s, 0.1, h * 0.3), (0, 0.46 * s, h * 0.34), rot=(-4, 0, 0), paint=BLU)
    at(k, x, y, rot, f)
def rune(k, x, y, z, s, i=0, p=BLU): [k.box((w * s, 0.08, 0.1 * s), (x + a * s, y, z + b * s), rot=(0, r, 0), paint=p) for a, b, w, r in (((0, 0, 0.5, 90), (0.1, 0.2, 0.35, 30), (-0.1, -0.1, 0.3, -30)), ((0, 0.2, 0.5, 0), (0, -0.05, 0.45, 60), (0, -0.2, 0.4, 0)), ((-0.15, 0, 0.45, 90), (0.15, 0, 0.45, 90), (0, 0.05, 0.35, 40)))[i % 3]]
def erail(k): k.box((4.04, 0.9, 1.5), paint=EID, bevel=0.05); k.box((4.06, 1.05, 0.3), (0, 0, 1.5), paint=EI); k.box((3.9, 0.12, 0.62), (0, -0.44, 0.55), paint=EI); [rune(k, -1.4 + i * 0.93, -0.53, 0.84, 0.62, i) for i in range(4)]
reg('eye', wall_a=erail, wall_b=lambda k: (erail(k), prong(k, 0, 0.1, 5.4)), wall_c=lambda k: (erail(k), k.crystal(0, 0, 1.6, 0.34, BLU, z=1.8), k.lamp(0, -1.0, 6, '#70a8ff')),
    low=lambda k: (k.low(EI, EID, 0.55), k.box((3.9, 0.66, 0.08), (0, 0, 0.42), paint=BLU)), col=lambda k: prong(k, 0, 0, 5.6, 0, 0.95),
    torch=lambda k: (k.cyl(0.5, 0.3, 0.9, n=6, paint=EID), k.crystal(0, 0, 1.2, 0.26, BLU, z=0.9), k.lamp(0, 0, 6, '#70a8ff')), floor=lambda k: k.floor('slabs', F('#7a6e68', 0.15), F('#5e5452')), floor2=lambda k: k.floor('border', F('#8a7c70', 0.12), F('#4a6a98')), floor3=lambda k: k.floor('runner', F('#7a6e68', 0.12), F('#544c5c', 0.1), F('#5a84c0')),
    shard=lambda k: (k.cluster(0, 0, 0.95, BLU, 5, VIO), k.lamp(0, 0, 4, '#80a0ff')), plinth=lambda k: (k.cyl(0.8, 0.65, 0.4, n=8, paint=EID), k.cyl(0.42, 0.36, 1.1, (0, 0, 0.4), n=8, paint=EI), k.ball(0.38, (0, 0, 2.1), paint=BLU, sub=2), ring(k, 0.6, 2.1, 0.06, EB, n=16)), glyph=lambda k: (k.disc(1.3, (0, 0, 0.03), n=18, paint=EID), ring(k, 1.15, 0.05, 0.07, BLU, n=22), ring(k, 0.45, 0.05, 0.05, BLU, n=14), [k.disc(0.13, (x, y, 0.06), n=6, paint=BLUL) for x, y, _ in around(5, 0.8)]),
    fang=lambda k: (k.box((0.9, 0.9, 0.5), paint=EID), horn(k, [(0, 0, 0.4), (0, 0.5, 1.4), (0, 0.1, 2.6), (0, -0.4, 3.0)], 0.32, EI, 5)), mist=lambda k: (k.ball(0.4, (0, 0, 1.0), paint=VIOL, sub=2), ring(k, 0.75, 1.0, 0.06, VIO, n=16), k.lamp(0, 0, 4, '#c090ff')))
@model
def eye_dial(k):   # the way back out: an arch of dark iron with the blue light turning in it, up three steps (the platform's floor: dg_lairs.py)
    k.dais(5.6, 4.0, 0.75, 0, 0.6, EBD, 3); k.arch(0, 0.9, 3.4, 4.6, EBD, EB, t=0.75, n=9, z=0.75); k.cyl(1.5, 1.5, 0.14, (0, 1.0, 3.0), rot=(90, 0, 0), n=24, paint=G('#5a90d8', 0.45)); [k.tube([(math.cos(a + t * 0.5) * (1.4 - t * 0.3), 0.8, 3.0 + math.sin(a + t * 0.5) * (1.4 - t * 0.3)) for t in range(5)], [0.05, 0.12, 0.12, 0.08, 0.02], G('#a8d0ff', 0.6), n=3) for a in (i * 1.2566 for i in range(5))]
    [k.crystal(s * 3.4, -0.4, 1.8, 0.35, G('#5a90d8', 0.45)) for s in (-1, 1)]; k.lamp(0, -0.6, 10, '#90b8ff')
@model
def eye_crown(k):   # the platform's rim: a drum of dark iron cut with runes, six prongs curling in over it
    [k.cyl(r, r2, h, (0, 0, z), n=24, paint=p) for r, r2, h, z, p in ((3.8, 3.4, 0.9, 0, EID), (3.4, 3.4, 0.7, 0.9, EI), (3.5, 3.9, 0.35, 1.6, EID))]; k.disc(3.2, (0, 0, 1.96), n=22, paint=EB); ring(k, 2.5, 1.98, 0.14, BLU, n=26); [at(k, x, y, d + 90, lambda: rune(k, 0, -0.06, 1.24, 0.8, i)) for i, (x, y, d) in enumerate(around(14, 3.46))]
    [prong(k, x, y, 6.4, d - 90, 0.95) for x, y, d in around(6, 4.4, 0.52)]; k.ball(0.7, (0, 0, 3.6), paint=BLU, sub=2); k.lamp(0, 0, 12, '#80a8ff')
@model
def eye_iris(k):   # the Focusing Iris: a ring of gold in a claw stand, the blue eye in it
    k.cyl(2.6, 2.9, 0.35, n=16, paint=EID); ring(k, 2.2, 0.38, 0.12, BLU); k.cyl(1.2, 0.8, 0.9, (0, 0, 0.35), n=10, paint=EI); [horn(k, [(x * 0.7, y * 0.7, 1.1), (x * 1.6, y * 1.6, 2.0), (x * 1.5, y * 1.5, 3.4), (x * 0.9, y * 0.9, 4.4)], 0.3, EB, 6) for x, y, _ in around(4, 1, 0.785)]
    k.tube([(math.cos(i / 20 * 6.2832) * 1.15, 0, 2.9 + math.sin(i / 20 * 6.2832) * 1.15) for i in range(21)], 0.2, GOLD, n=6); k.ball(0.8, (0, 0, 2.9), scale=(1, 0.5, 1), paint=BLU, sub=2); k.ball(0.36, (0, -0.32, 2.9), scale=(0.45, 0.4, 1), paint=BLUL, sub=2); [k.cluster(s * 3.2, 0.6, 0.9, BLU, 4, VIO) for s in (-1, 1)]; k.lamp(0, 0, 10, '#80b8ff')
@model
def eye_spark(k):   # where the power comes through: a violet rift between broken prongs, sparks round it
    k.cyl(3.0, 3.3, 0.3, n=12, paint=EID, jitter=0.06); [prong(k, x, y, 3.6 + (i % 2) * 1.2, d - 90, 0.7) for i, (x, y, d) in enumerate(around(5, 2.9, 0.3))]; k.ball(1.1, (0, 0, 2.6), paint=VIO, sub=2); k.ball(0.6, (0, -0.75, 2.75), paint=VIOL, sub=2); [k.ball(0.17, (x, y, 1.6 + (i % 3) * 0.9), paint=BLUL) for i, (x, y, _) in enumerate(around(7, 1.9))]; [k.tube([(0, 0, 2.6), (x * 0.5, y * 0.5, 3.0 - i * 0.3), (x, y, 2.2 + i * 0.4)], [0.12, 0.09, 0.02], VIOL, n=4) for i, (x, y, _) in enumerate(around(5, 1.9, 0.5))]; k.lamp(0, 0, 11, '#c080ff')
@model
def eye_gift(k):   # Alexstrasza's gift: a great eight-sided red crystal hung over the rune disc, glowing from within
    k.cyl(2.8, 3.0, 0.3, n=20, paint=EB); ring(k, 2.4, 0.33, 0.14, G('#ff8060', 0.5)); ring(k, 1.5, 0.33, 0.1, G('#ff5040', 0.5)); RC = G('#ff4438', 0.35, '#a01420')
    k.cyl(0.02, 1.35, 1.9, (0, 0, 0.75), n=4, paint=RC, rot=(0, 0, 20)); k.cyl(1.35, 0.02, 2.2, (0, 0, 2.65), n=4, paint=RC, rot=(0, 0, 20)); k.lamp(0, 0, 10, '#ff6050')

# ==== the Vault of Archavon ====
VA = P('#5c6a5c', top='#90a08a', blotch=0.3, var='#4c5e60', freq=0.7); VAD = P('#38443c', top='#5c6a58', blotch=0.3); BRZ = P('#7a5626', top='#c89a50', dark=0.6, blotch=0.25); BRD = P('#4c3418', top='#82602e', dark=0.6, blotch=0.25); TEAL = G('#50e0d0', 0.6, '#208078'); AMB = G('#ffb048', 0.7)
def leafcap(k, x, y, z, s, p=BRZ): [k.tube([(x + math.cos(a) * 0.4 * s, y + math.sin(a) * 0.4 * s, z), (x + math.cos(a) * 0.62 * s, y + math.sin(a) * 0.62 * s, z + 0.6 * s), (x + math.cos(a) * 1.05 * s, y + math.sin(a) * 1.05 * s, z + 0.95 * s), (x + math.cos(a) * 1.12 * s, y + math.sin(a) * 1.12 * s, z + 0.66 * s)], [0.26 * s, 0.3 * s, 0.2 * s, 0.03], p, n=5, flat=(1.3, 0.5)) for a in (i * 0.785 for i in range(8))]
def vcol(k, x, y, h, r, z=0): k.cyl(r * 1.7, r * 1.6, 0.35, (x, y, z), n=8, paint=VAD); k.cyl(r * 1.4, r * 1.15, 0.4, (x, y, z + 0.35), n=12, paint=BRD); k.cyl(r, r * 0.88, h - 1.4, (x, y, z + 0.75), n=12, paint=VA); k.cyl(r * 1.1, r * 1.1, 0.24, (x, y, z + h * 0.42), n=12, paint=BRZ); leafcap(k, x, y, z + h - 1.0, r * 1.25); k.box((r * 2.9, r * 2.9, 0.35), (x, y, z + h - 0.05), paint=VAD)
def vwall(k): k.wall(VA, VAD, 3.8); k.box((4.05, 0.82, 0.34), (0, 0, 2.95), paint=BRD); [k.box((0.42, 0.9, 0.2), (-1.5 + i, 0, 3.02), paint=BRZ) for i in range(4)]; [k.box((0.5, 0.95, 2.6), (s * 1.75, 0, 0.35), paint=VAD, taper=0.9) for s in (-1, 1)]
def spiralrel(k, x, y, z, s, p, q=1): k.tube([(x + q * s * math.cos(t) * (1 - t * 0.11), y, z + s * math.sin(t) * (1 - t * 0.11)) for t in (i * 0.6 for i in range(14))], 0.07 * s + 0.03, p, n=4)
reg('vau', wall_a=lambda k: (vwall(k), k.box((2.4, 0.16, 1.9), (0, -0.4, 0.8), paint=VAD), [spiralrel(k, s * 0.55, -0.5, 1.75, 0.5, BRZ, s) for s in (-1, 1)]), wall_b=lambda k: (vwall(k), k.box((1.5, 0.2, 2.2), (0, -0.4, 0.5), paint=BRD), k.box((0.7, 0.12, 1.7), (0, -0.52, 0.7), paint=TEAL), k.lamp(0, -1.3, 5, '#70e8d8')), wall_c=lambda k: (vwall(k), vcol(k, 0, -0.55, 4.2, 0.42)),
    low=lambda k: (k.low(VA, BRD, 0.7), [k.box((0.7, 0.7, 0.5), (x, 0, 0.7), paint=VAD) for x in (-1.5, 1.5)]), col=lambda k: vcol(k, 0, 0, 5.2, 0.72), torch=lambda k: (k.cyl(0.6, 0.4, 0.3, n=8, paint=VAD), k.cyl(0.22, 0.2, 1.0, (0, 0, 0.3), n=8, paint=BRZ), k.cyl(0.3, 0.55, 0.3, (0, 0, 1.3), n=8, paint=BRD), k.crystal(0, 0, 0.8, 0.24, TEAL, z=1.5), k.lamp(0, 0, 6, '#80f0e0')),
    floor=lambda k: k.floor('slabs', F('#6e7866', 0.2), F('#565f52')), floor2=lambda k: (k.floor('round', F('#6e7866', 0.15), F('#54604e')),), floor3=lambda k: k.floor('runner', F('#6e7866', 0.15), F('#4a5046', 0.12), F('#b08c4a')),
    urn=lambda k: (k.urn(0, 0, 0.95, BRZ), k.urn(0.9, 0.3, 0.7, VAD)), plinth=lambda k: (k.box((1.3, 1.3, 0.5), paint=VAD, bevel=0.05), k.box((1.0, 1.0, 0.8), (0, 0, 0.5), paint=VA, taper=0.85), k.cyl(0.35, 0.6, 0.35, (0, 0, 1.3), n=8, paint=BRZ), k.flame(0, 0, 1.6, 0.34, AMB, FIRE2), k.lamp(0, 0, 5, '#ffb860')), rubble=lambda k: k.rubble(7, 0.2, 1.2, VA, (0.25, 0.5)), disc=lambda k: (k.cyl(1.1, 1.2, 0.22, n=16, paint=BRD), ring(k, 0.85, 0.24, 0.09, BRZ, n=18), k.disc(0.4, (0, 0, 0.24), n=12, paint=TEAL)),
    frost=lambda k: k.cluster(0, 0, 0.95, G('#a0e4ff', 0.35, '#5090c0'), 6), coil=lambda k: (k.cyl(0.6, 0.45, 0.5, n=8, paint=VAD), k.cyl(0.16, 0.12, 2.0, (0, 0, 0.5), n=6, paint=BRD), [k.cyl(0.36 - z * 0.06, 0.36 - z * 0.06, 0.14, (0, 0, 0.8 + z * 0.4), n=10, paint=BRZ) for z in range(4)], k.ball(0.3, (0, 0, 2.7), paint=BLUL, sub=2), k.lamp(0, 0, 5, '#80c0ff')), ember=lambda k: (k.rubble(6, 0.3, 1.0, P('#2c1c16', top='#4c342a'), (0.25, 0.45)), k.flame(0, 0, 0.1, 0.42, FIRE, FIRE2), k.lamp(0, 0, 4, '#ff8030')))
def seal(k, r, g): k.cyl(r, r + 0.25, 0.25, n=30, paint=VAD); k.disc(r - 0.35, (0, 0, 0.27), n=28, paint=VA); ring(k, r - 0.5, 0.28, 0.16, BRZ, n=32); ring(k, r * 0.5, 0.28, 0.13, g, n=24); [spiralrel_f(k, x, y, d, r * 0.17, BRZ) for x, y, d in around(8, r * 0.68)]
def spiralrel_f(k, x, y, d, s, p): k.tube([(x + s * math.cos(t + d * 0.0175) * (1 - t * 0.12), y + s * math.sin(t + d * 0.0175) * (1 - t * 0.12), 0.29) for t in (i * 0.7 for i in range(11))], 0.07, p, n=3)
@model
def vau_hearth(k):   # the crossing: an eight-sided bronze hearth set in the patterned floor, two leafed columns behind
    seal(k, 4.6, TEAL); [k.box((1.55, 0.55, 0.95), (x, y, 0.25), rot=(0, 0, d + 90), paint=(BRD, VAD)[i % 2], bevel=0.05) for i, (x, y, d) in enumerate(around(8, 1.8, 0.39))]; k.cyl(1.7, 1.7, 0.5, (0, 0, 0.25), n=8, paint=BRD); k.disc(1.5, (0, 0, 0.78), n=8, paint=AMB); [k.flame(x, y, 0.75, 0.42, FIRE, AMB) for x, y in ((0, 0), (0.7, 0.3), (-0.6, 0.4))]
    [vcol(k, s * 3.6, 2.4, 6.2, 0.7) for s in (-1, 1)]; k.lamp(0, 0, 12, '#ffb860')
@model
def vau_sword(k):   # the vault's door: a titan's bronze sword as tall as the hall, point down in the stone
    k.dais(6.0, 3.6, 0.8, 0, 0.6, VAD, 2); k.box((1.5, 0.4, 5.0), (0, 0.6, 0.6), paint=P('#6c7472', top='#aab4ac', dark=0.7), taper=1.12); k.box((0.4, 0.5, 4.8), (0, 0.6, 0.7), paint=BRZ); [rune(k, 0, 0.3, 1.8 + i * 1.1, 0.9, i, TEAL) for i in range(3)]; k.box((4.6, 0.8, 0.6), (0, 0.6, 5.5), paint=BRZ, bevel=0.06); k.dia(1.2, 0, 0.2, 6.1, BRD, 0.5); k.dia(0.7, 0, -0.05, 6.1, TEAL, 0.3); [horn(k, [(s * 2.2, 0.6, 5.8), (s * 2.9, 0.6, 5.2), (s * 2.7, 0.6, 4.5)], 0.36, BRZ) for s in (-1, 1)]; k.cyl(0.28, 0.28, 1.6, (0, 0.6, 6.6), n=8, paint=BRD); k.ball(0.55, (0, 0.6, 8.4), paint=BRZ, sub=2)
    [k.brazier(s * 2.6, -1.0, BRZ, fire=TEAL, fire2=GHOST, colour='#80f0e0') for s in (-1, 1)]
def boss_dais(k, g, col, f): seal(k, 5.2, g); [(vcol(k, x, y, 5.4, 0.6), f(k, x * 0.8, y * 0.62, i)) for i, (x, y) in enumerate(((-4.6, 2.6), (4.6, 2.6)))]; k.lamp(0, 0, 13, col)
@model
def vau_stone(k):   # Archavon's: boulders wrenched out of the floor
    boss_dais(k, TEAL, '#c8e8d0', lambda k, x, y, i: (k.rock(1.1, (x, y, 0.2), paint=VA, rough=0.4), k.rock(0.7, (x * 1.25, y - 1.2, 0.1), paint=VAD))); k.rubble(12, 3.4, 5.6, VA, (0.25, 0.6)); [k.box((1.4, 1.1, 0.4), (x, y, 0.2), rot=(18, 12, r), paint=VAD) for x, y, r in ((-2.6, -2.8, 20), (2.9, -2.4, 70))]
@model
def vau_storm(k):   # Emalon's: conductors, a charge running between them
    boss_dais(k, BLU, '#90c8ff', lambda k, x, y, i: (k.cyl(0.7, 0.5, 0.6, (x, y, 0.2), n=8, paint=VAD), k.cyl(0.18, 0.14, 3.0, (x, y, 0.8), n=6, paint=BRD), [k.cyl(0.5 - z * 0.07, 0.5 - z * 0.07, 0.18, (x, y, 1.3 + z * 0.55), n=10, paint=BRZ) for z in range(5)], k.ball(0.42, (x, y, 4.1), paint=BLUL, sub=2))); k.tube([(-3.6, 1.6, 4.1), (-2.2, 1.7, 4.7), (-1.4, 1.5, 3.8), (0, 1.7, 4.6), (1.2, 1.5, 3.9), (2.3, 1.7, 4.6), (3.6, 1.6, 4.1)], 0.09, BLUL, n=4)
@model
def vau_flame(k):   # Koralon's: molten grates, fire up the columns
    boss_dais(k, FIRE, '#ff9048', lambda k, x, y, i: (k.box((1.8, 1.8, 0.5), (x, y, 0.2), paint=BRD, bevel=0.05), k.disc(0.75, (x, y, 0.72), n=10, paint=LAV), k.flame(x, y, 0.7, 0.7, FIRE, AMB))); crk(k, 0.29, 3.6, 7, 0.16); [k.flame(x, y, 0.25, 0.4, FIRE, AMB) for x, y in ((-3.6, -2.6), (3.4, -2.8))]
@model
def vau_ice(k):   # Toravon's: ice grown over columns and floor
    IC = G('#a0e4ff', 0.35, '#5090c0'); boss_dais(k, BLUL, '#b0e4ff', lambda k, x, y, i: k.cluster(x, y, 1.5, IC, 7)); [k.cluster(x, y, s, IC, 5) for x, y, s in ((-3.8, -2.6, 0.8), (4.0, -2.2, 1.0), (0.4, 4.4, 1.2))]

# ==== the Ruby Sanctum ====
CL = P('#5c5048', top='#8c8074', blotch=0.35, var='#54504c', freq=0.7); CLD = P('#3e3632', top='#625850', blotch=0.35); REDL = P('#7c1610', top='#c43a1c', dark=0.6, soft=True, blotch=0.45); REDD = P('#641410', top='#a42c1c', dark=0.6, soft=True, blotch=0.4); GRA = P('#2c4418', top='#64883a', dark=0.7, soft=True, blotch=0.4); BRK = P('#4c3426', top='#7c5c44', blotch=0.35); BCH = P('#1e1816', top='#443832', blotch=0.3); SPK = P('#5a5a68', top='#a0a0b0', blotch=0.3); CLOTHR = P('#4c1414', top='#7c2a24', blotch=0.3); SIL = P('#7c7c74', top='#d4d4c4', dark=0.6)
def crown(k, x, y, z, r, p=REDL, q=REDD, n=7): k.ball(r, (x, y, z), scale=(1.15, 1.1, 0.72), paint=p, sub=2, jitter=0.12 * r); [k.ball(r * 0.62, (x + X, y + Y, z - r * 0.18 + (i % 3) * 0.16 * r), scale=(1.1, 1.1, 0.72), paint=(q, p)[i % 2], sub=2, jitter=0.1 * r) for i, (X, Y, _) in enumerate(around(n, r * 0.88))]
def redtree(k, x, y, h, r=1.0): k.tube([(x, y, 0), (x + 0.22 * r, y, h * 0.28), (x - 0.12 * r, y, h * 0.56)], [0.1 * h, 0.06 * h, 0.045 * h], BRK, n=8); [k.tube([(x, y, h * 0.45), (x + math.cos(a) * h * 0.24, y + math.sin(a) * h * 0.24, h * 0.7)], [0.04 * h, 0.018 * h], BRK, n=5) for a in (0.4, 1.9, 3.4, 5.0)]; [k.tube([(x, y, 0.06 * h), (x + math.cos(a) * h * 0.2, y + math.sin(a) * h * 0.2, 0)], [0.05 * h, 0.01], BRK, n=5) for a in (0.9, 2.6, 4.2, 5.8)]; crown(k, x, y, h * 0.8, h * 0.27)
def gaunt(k, x, y, h, rot=0):   # a burnt tree: a twisted black trunk, its boughs forking into crooked fingers
    def f():
        k.tube([(0, 0, 0), (0.09 * h, 0, h * 0.2), (-0.03 * h, 0.03 * h, h * 0.42), (0.06 * h, 0, h * 0.6)], [0.12 * h, 0.085 * h, 0.07 * h, 0.05 * h], BCH, n=8)
        for a, z, L in ((0.2, 0.42, 0.36), (2.9, 0.48, 0.38), (1.4, 0.56, 0.3), (4.6, 0.52, 0.26), (0.9, 0.6, 0.34)): c, s = math.cos(a), math.sin(a); A = (c * L * h * 0.55, s * L * h * 0.55, h * (z + 0.1)); B = (c * L * h, s * L * h, h * (z + 0.3)); k.tube([(0, 0, h * z), A, B], [0.045 * h, 0.03 * h, 0.006 * h], BCH, n=5); [k.tube([A, (A[0] + math.cos(a + q) * 0.13 * h, A[1] + math.sin(a + q) * 0.13 * h, A[2] + 0.14 * h), (A[0] + math.cos(a + q * 1.6) * 0.17 * h, A[1] + math.sin(a + q * 1.6) * 0.17 * h, A[2] + 0.25 * h)], [0.024 * h, 0.016 * h, 0.004 * h], BCH, n=4) for q in (-0.9, 0.9)]
        [k.tube([(0, 0, 0.08 * h), (math.cos(a) * h * 0.22, math.sin(a) * h * 0.22, 0)], [0.06 * h, 0.01], BCH, n=5) for a in (0.5, 2.2, 3.7, 5.3)]
    at(k, x, y, rot, f)
def shrub(k, x, y, s, p=REDL): k.ball(0.55 * s, (x, y, 0.42 * s), scale=(1.1, 1.0, 0.85), paint=p, sub=2, jitter=0.1 * s); [k.ball(0.34 * s, (x + X, y + Y, 0.26 * s), paint=(REDD, p)[i % 2], sub=1, jitter=0.07 * s) for i, (X, Y, _) in enumerate(around(5, 0.5 * s))]
def spikes(k, x, y, s, n=5, rot=0): at(k, x, y, rot, lambda: [horn(k, [((i - n / 2 + 0.5) * 0.42 * s, 0.1 * (i % 2), 0), ((i - n / 2 + 0.5) * 0.62 * s, -0.25 * s, 0.7 * s), ((i - n / 2 + 0.5) * 0.6 * s, -0.75 * s, (1.15 + 0.3 * (i % 2)) * s)], 0.2 * s, SPK, 5) for i in range(n)])
def wingbanner(k, x, y, h, rot=0):   # the black flight's standard: a pair of dark red wings on a plaited pole, a silver hammer in a spiked ring
    def f():
        s = h / 5; k.cyl(0.1 * s, 0.1 * s, h * 0.62, n=6, paint=SIL); [k.cyl(0.16 * s, 0.1 * s, 0.14 * s, (0, 0, 0.3 * s * i + 0.2 * s), n=6, paint=SIL) for i in range(8)]
        for q in (-1, 1): L = [(0.1, 1.9), (0.75, 1.5), (0.95, 2.1), (1.4, 2.0), (1.3, 2.7), (1.7, 2.9), (1.45, 3.6), (1.55, 4.3), (0.9, 5.0), (0.5, 4.5), (0.1, 4.4)]; [k.tube([(q * a * s, 0.02, b * s), (q * c * s, 0.02, d * s)], 0.05 * s, BCH, n=4) for (a, b), (c, d) in zip(L, L[1:])]; [k.box((0.21 * s, 0.07, (hi - lo) * s), (q * (0.1 + 0.2 * i) * s, 0.02 + 0.01 * (i % 2), lo * s), paint=CLOTHR) for i, (lo, hi) in enumerate(((1.85, 4.4), (1.7, 4.42), (1.52, 4.55), (1.72, 4.8), (2.1, 4.98), (2.02, 4.75), (2.12, 4.5), (2.7, 4.35)))]; [k.tube([(q * 0.1 * s, -0.04, 3.4 * s), (q * a * s, -0.04, b * s)], [0.05 * s, 0.025 * s], BCH, n=4) for a, b in ((0.95, 2.15), (1.35, 2.75), (1.5, 3.5), (0.9, 4.9))]
        k.tube([(math.cos(i / 16 * 6.2832) * 0.6 * s, -0.12, (3.45 + math.sin(i / 16 * 6.2832) * 0.6) * s) for i in range(17)], 0.08 * s, SIL, n=5); [horn(k, [(math.cos(a) * 0.6 * s, -0.12, (3.45 + math.sin(a) * 0.6) * s), (math.cos(a) * 1.15 * s, -0.16, (3.5 + math.sin(a) * 1.1) * s)], 0.12 * s, SIL, 5) for a in (-0.5, 0.1, 0.7, 2.44, 3.04, 3.64)]; k.cyl(0.08 * s, 0.08 * s, 1.0 * s, (0, -0.2, 2.75 * s), n=6, paint=SIL); k.box((0.85 * s, 0.3 * s, 0.4 * s), (0, -0.2, 3.65 * s), paint=SIL, bevel=0.04)
    at(k, x, y, rot, f)
reg('rub', rock_a=lambda k: (k.heap(CL, 2.4, 3.6), k.rock(1.6, (0.4, 0.4, 2.0), paint=CL, scale=(1, 1, 1.5), rough=0.4)), rock_b=lambda k: (k.heap(CLD, 2.3, 2.8, 6), shrub(k, 0.9, -1.7, 1.2), shrub(k, -0.6, -0.6, 1.0, REDD)), rock_c=lambda k: (k.heap(CL, 2.4, 3.1), k.rock(1.5, (-0.6, 0.3, 1.9), paint=CLD, scale=(1, 1, 1.4), rough=0.4)),
    floor=lambda k: k.floor('plain', F('#4c6430', 0.4)), floor2=lambda k: k.floor('plain', F('#4a3e30', 0.4)), torch=lambda k: (k.rubble(6, 0.45, 0.6, CLD, (0.2, 0.3)), k.flame(0, 0, 0.05, 0.42, FIRE, FIRE2), k.lamp(0, 0, 6, '#ffa060')),
    shrub=lambda k: (shrub(k, 0, 0, 1.4), shrub(k, 0.9, 0.3, 0.9, REDD)), grass=lambda k: [k.fern(x, y, s, GRA, 6) for x, y, s in ((0, 0, 0.9), (0.8, 0.3, 0.7), (-0.6, 0.5, 0.6))], thorns=lambda k: spikes(k, 0, 0, 1.2), gaunt=lambda k: gaunt(k, 0, 0, 5.0), redtree=lambda k: redtree(k, 0, 0, 5.4), banner=lambda k: wingbanner(k, 0, 0, 3.6), ash=lambda k: (k.disc(1.4, (0, 0, 0.03), n=12, paint=BCH), k.rubble(4, 0.3, 1.0, BCH, (0.15, 0.3)), k.flame(0.3, 0.2, 0.05, 0.26, FIRE, FIRE2)), rocks=lambda k: k.rubble(6, 0.2, 1.2, CL, (0.3, 0.6)))
@model
def rub_tree(k):   # the great red tree on its rise
    k.ball(4.6, (0, 1.2, 0), scale=(1.15, 0.9, 0.2), paint=GRA, sub=2); H = 9.0; k.tube([(0, 1.6, 0), (0.5, 1.6, 2.2), (-0.2, 1.7, 4.4), (0.3, 1.8, 6.2)], [1.5, 0.95, 0.75, 0.5], BRK, n=9); [k.tube([(0, 1.6, 0.9), (math.cos(a) * 1.9, 1.6 + math.sin(a) * 1.7, 0.75), (math.cos(a) * 3.4, 1.6 + math.sin(a) * 2.8, 0.3)], [0.6, 0.38, 0.06], BRK, n=6) for a in (0.3, 1.5, 2.9, 3.9, 4.8, 5.6)]
    for a, z, L, r in ((0.1, 3.6, 3.6, 1.7), (3.0, 4.0, 3.7, 1.8), (1.4, 4.8, 2.6, 1.7), (4.4, 4.4, 2.0, 1.3), (5.4, 4.9, 2.6, 1.4)): X, Y = math.cos(a) * L, 1.7 + math.sin(a) * L * 0.7; k.tube([(0, 1.7, z), (X * 0.5, (Y + 1.7) / 2, z + 1.0), (X, Y, z + 1.5)], [0.45, 0.3, 0.14], BRK, n=6); crown(k, X, Y, z + 2.2, r)
    crown(k, 0.2, 1.8, H - 0.9, 2.5, n=8); [shrub(k, x, y, 1.1) for x, y in ((-3.8, -0.8), (3.9, -1.0))]
@model
def rub_ring(k):   # the middle of the vale: a ring scorched black round Halion's place, coals still in it
    k.disc(6.4, (0, 0, 0.03), n=34, paint=P('#4a3e2c', dark=1, blotch=0.4)); ring(k, 5.8, 0.05, 0.62, BCH, n=36); k.disc(3.0, (0, 0, 0.05), n=20, paint=P('#2c2420', dark=1, blotch=0.4)); crk(k, 0.07, 4.6, 7, 0.15); [k.flame(x, y, 0.05, 0.34, FIRE, FIRE2) for x, y, _ in around(9, 5.8, 0.3)]; k.rubble(10, 5.4, 6.2, BCH, (0.2, 0.42)); k.lamp(0, 0, 12, '#ff9050')
@model
def rub_banner(k):   # the black flight's standard, stuck in the grass among thorns of bone
    wingbanner(k, 0, 0.4, 7.0); spikes(k, -3.0, 0.6, 2.0, 5, 16); spikes(k, 3.0, 0.8, 2.0, 5, -16); spikes(k, 0, -1.6, 1.0, 4); gaunt(k, 4.8, 2.4, 5.4, 60); shrub(k, -4.6, -0.8, 1.5); shrub(k, 2.0, -1.8, 1.0); k.lamp(0, -1, 7, '#ffb090')
@model
def rub_burnt(k):   # what the invaders left of the grove
    gaunt(k, -2.6, 0.8, 6.8, 20); gaunt(k, 2.8, 1.4, 5.6, 140); k.disc(3.8, (0, -0.4, 0.03), n=20, paint=P('#2c241e', dark=1, blotch=0.4)); k.tube([(-1.6, -1.8, 0.35), (0.6, -1.4, 0.4), (2.8, -2.0, 0.3)], [0.42, 0.36, 0.2], BCH, n=7); [k.flame(x, y, 0.05, s, FIRE, FIRE2) for x, y, s in ((-0.4, 0.2, 0.7), (1.4, -0.6, 0.45), (-3.6, -1.2, 0.4))]; shrub(k, 4.4, -0.6, 1.3); spikes(k, -4.6, 0.2, 1.4, 4, 30); k.lamp(0, 0, 9, '#ff9048')
@model
def rub_door(k):   # the way the sanctum was sealed: a black dragon-headed door, red light strung across it
    k.dais(7.6, 3.6, 0.8, 0, 1.0, CLD, 3); RG = G('#ff3828', 0.7)
    for s in (-1, 1): k.box((1.1, 1.0, 4.8), (s * 2.2, 1.6, 0.8), paint=BCH, taper=0.9); k.box((1.4, 1.3, 0.45), (s * 2.2, 1.6, 3.0), paint=CLD); k.box((1.5, 1.6, 0.9), (s * 2.0, 1.2, 5.4), paint=BCH, bevel=0.06); k.box((0.8, 1.2, 0.45), (s * 2.0, 0.2, 5.4), paint=BCH, taper=0.8); k.ball(0.12, (s * 1.75, 0.38, 6.05), paint=RG); [horn(k, [(s * (2.2 + 0.4 * i), 1.6, 6.1 - 0.3 * i), (s * (3.1 + 0.4 * i), 1.9, 6.7 - 0.5 * i), (s * (3.7 + 0.3 * i), 1.5, 7.6 - 0.8 * i)], 0.26, SPK) for i in range(3)]; k.brazier(s * 3.8, -1.2, BCH)
    k.box((3.8, 0.9, 0.7), (0, 1.6, 5.3), paint=BCH); k.box((3.4, 0.2, 4.6), (0, 1.9, 0.8), paint=G('#5c1018', 0.25)); [k.tube([(0, 1.3, 4.6), (s * 2.6, -0.4, 1.8)], 0.08, RG, n=4) for s in (-1, 1)]; k.lamp(0, 0, 10, '#ff5040')
