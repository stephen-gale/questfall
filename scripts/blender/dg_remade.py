# The old world's dungeons: set pieces made again from large pictures of WoW's own rooms (Steve 2026-12-24: "I want all the
# dungeons and raids to have this level of detail also"). Which picture each is from: docs/dungeon-rooms.md, "Set pieces made again".
# Read after the files that first modelled them, so these win; each keeps its old name, its front (-Y) and about its old reach.
from dungeonkit import *
from dungeonkit import MODELS
from dg_caves import DSPIKE, DEADB, PC, PAL, LEAF, LEAF2, SAND, SAND_D, OCHRE, TIT, TIT_D, RUNE
from dg_halls import AW, AD, CR, DOVE, GP, GPD, BRZ, RAD, TEAL, GST, BS, BD, MW, PEARL, TURF, TS, TD, crusade
from dg_halls2 import DI, DD, DG, HB, HBD, EG, ARG, ZIG, ZD, UB, UD

def remake(f):
    """This one instead of the older of the same name."""
    MODELS[f.__name__] = f; return f
def around(n, r, turn=0.0, y=1.0): return [(math.cos(i / n * math.tau + turn) * r, math.sin(i / n * math.tau + turn) * r * y, math.degrees(i / n * math.tau + turn) + 90) for i in range(n)]
def fall(k, x, y, z, w, p, foam, ground=0.1, out=0.5):
    """A sheet of water off a lip, in strands, bellying out as it drops, with foam where it lands."""
    n = max(3, round(w / 0.42))
    for i in range(n):
        q = (i + 0.5) / n - 0.5; o = out * k.u(0.75, 1.2); r = w / n * 0.62
        k.tube([(x + q * w * 0.94, y + 0.35, z), (x + q * w, y - o * 0.5, z - 0.12), (x + q * w, y - o, z * 0.55 + ground * 0.45), (x + q * w * 1.04, y - o * 1.1, ground)], [r * 0.8, r, r * 0.95, r * 1.1], p if i % 3 else foam, n=5, flat=(1, 0.5))
    for i in range(n + 2): k.ball(k.u(0.2, 0.36), (x + (i / (n + 1) - 0.5) * w * 1.3, y - out * 1.15 + k.u(-0.25, 0.2), ground), scale=(1.2, 1, 0.5), paint=foam)

# ==== Gnomeregan: steel gone green, orange bronze, dials that glow ====
DIAL = G('#d8ff70', 0.55); BLUE_ST = P('#2c3658', top='#4a5a86', up=0.35); RUSTY = P('#6a4014', top='#9a682a', up=0.4, var='#5a5a30'); OLIVE = P('#30341f', top='#525634', up=0.3, var='#5e4424')
def dial(k, r):  # a six-sided gauge in its frame, its face toward -Y
    k.cyl(r * 1.25, r * 1.12, 0.28, (0, 0.16, 0), rot=(90, 0, 0), n=6, paint=RUSTY); k.cyl(r, r, 0.06, (0, -0.12, 0), rot=(90, 0, 0), n=6, paint=DIAL)
    k.box((r * 0.12, 0.05, r * 0.8), (0, -0.2, -r * 0.1), rot=(0, 28, 0), paint=BLACK)
    for i in range(6): a = i / 6 * math.tau; k.box((r * 0.1, 0.05, r * 0.2), (math.sin(a) * r * 0.75, -0.19, math.cos(a) * r * 0.75), rot=(0, math.degrees(a), 0), paint=BLACK)
@remake
def gno_labs(k):  # the Engineering Labs' boiler, great pipes elbowing out of it
    k.dais(7.0, 7.0, 0.6, p=GPD, n=2, round_=12); k.cyl(2.3, 1.7, 0.7, (0, 0, 0.6), n=8, paint=RUSTY); k.cyl(1.7, 1.7, 0.35, (0, 0, 1.3), n=8, paint=BLUE_ST)
    k.cyl(1.7, 2.45, 1.3, (0, 0, 1.6), n=8, paint=OLIVE); k.cyl(2.6, 2.6, 0.3, (0, 0, 2.85), n=8, paint=tone(OLIVE, 0.7)); k.cyl(2.45, 2.1, 0.9, (0, 0, 3.1), n=8, paint=OLIVE); k.cyl(2.2, 0.7, 1.1, (0, 0, 3.95), n=8, paint=tone(OLIVE, 0.75)); k.cyl(0.7, 0.55, 0.45, (0, 0, 5.0), n=8, paint=RUSTY); k.cyl(0.8, 0.3, 0.3, (0, 0, 5.4), n=8, paint=BLUE_ST)
    for x, y, a in around(8, 2.22, math.pi / 8): k.box((0.3, 0.28, 0.9), (x, y, 3.2), rot=(0, 0, a), paint=RUSTY, taper=0.7); k.ball(0.11, (x * 1.12, y * 1.12, 3.0), paint=BRASS)
    for a, z, r, y in ((0, 3.55, 0.7, -2.5), (-62, 2.35, 0.46, -2.35), (62, 2.35, 0.46, -2.35), (0, 2.15, 0.36, -2.25)): m = k.mark(); dial(k, r); k.group(m, (0, y, z)); k.group(m, rot=(0, 0, a))
    for s in (-1, 1):
        k.pipe([(s * 2.3, 0.2, 2.6), (s * 3.3, 0.2, 2.6), (s * 3.3, 0.2, 5.6)], 0.42, BLUE_ST, RUSTY); k.pipe([(s * 1.5, 1.7, 2.4), (s * 2.0, 2.7, 2.4), (s * 2.0, 2.7, 6.0)], 0.32, OLIVE, RUSTY)
        k.box((0.8, 1.1, 1.5), (s * 2.0, -1.7, 0.6), rot=(0, 0, s * 40), paint=BLUE_ST, taper=0.55); k.gear(s * 3.0, -2.0, 0.65, 0.55, 0.2, BRASS, hub=RUSTY)
    k.lamp(0, -3.0, 10, '#d8ff80'); k.lamp(0, 2, 7, '#60d0b0')
def pillar_gnome(k):  # one of Tinkers' Court's six: a bronze post with an old gnome's face, a bomb chute in its foot
    k.box((1.7, 1.5, 0.4), paint=RUSTY); k.box((1.35, 1.15, 1.5), (0, 0.05, 0.4), paint=P('#70420f', top='#a86c26', up=0.4), taper=0.92); k.cyl(0.42, 0.42, 0.3, (0, -0.45, 0.95), rot=(90, 0, 0), n=8, paint=BLUE_ST); k.cyl(0.3, 0.3, 0.32, (0, -0.47, 0.95), rot=(90, 0, 0), n=8, paint=BLACK)
    k.box((1.6, 1.35, 0.25), (0, 0, 1.9), paint=tone(RUSTY, 0.8)); F_ = P('#4e4c3c', top='#7a745a', up=0.35)
    k.box((1.3, 1.1, 1.5), (0, 0, 2.15), paint=F_, taper=1.06); k.box((1.45, 1.25, 0.3), (0, 0, 3.4), paint=RUSTY); k.cyl(0.85, 0.45, 0.6, (0, 0, 3.7), n=8, paint=P('#7a4a14', top='#b07428', up=0.4))
    k.ball(0.26, (0, -0.7, 2.75), scale=(0.9, 1.3, 1.1), paint=F_); k.box((1.0, 0.16, 0.22), (0, -0.62, 3.12), paint=tone(F_, 0.7))
    for s in (-1, 1):
        k.disc(0.15, (s * 0.32, -0.58, 2.92), rot=(90, 0, 0), n=8, paint=DIAL); k.tube([(s * 0.08, -0.72, 2.5), (s * 0.45, -0.75, 2.42), (s * 0.7, -0.6, 2.62)], [0.14, 0.16, 0.04], tone(F_, 1.2), n=5)
        k.box((0.2, 0.55, 0.7), (s * 0.72, 0.05, 2.6), paint=F_); k.tube([(s * 0.75, 0, 1.0), (s * 1.05, 0, 1.6), (s * 0.78, 0, 2.2)], 0.1, BLUE_ST, n=5)
    k.box((0.55, 0.12, 0.42), (0, -0.6, 2.1), paint=tone(F_, 0.8)); k.ball(0.1, (0.5, -0.62, 1.55), paint=LAVA2)
@remake
def gno_thermaplugg(k):  # Tinkers' Court: his ring of bomb posts round the machine that hangs over it, here stood on its own stem
    k.dais(9.0, 9.0, 0.7, p=P('#383c38', top='#565a50'), n=2, round_=16); k.hoop(3.0, 0.14, RUSTY, z=0.74); k.hoop(1.9, 0.08, BLUE_ST, z=0.75)
    for i in range(16): a = i / 16 * math.tau; k.box((0.1, 1.0, 0.05), (math.cos(a) * 2.45, math.sin(a) * 2.45, 0.7), rot=(0, 0, math.degrees(a) + 90), paint=GPD)
    for i in range(6):
        a = math.radians(i * 60 + 30); m = k.mark(); pillar_gnome(k); k.group(m, scale=0.82)
        k.group(m, (math.cos(a) * 3.7, math.sin(a) * 3.7, 0.4), (0, 0, 0 if math.sin(a) > 0.6 else -38 * math.copysign(1, math.cos(a))))
    k.cyl(1.1, 0.8, 0.5, (0, 0, 0.7), n=10, paint=RUSTY); k.cyl(0.5, 0.5, 1.7, (0, 0, 1.2), n=8, paint=BLUE_ST); k.cyl(0.55, 0.95, 0.5, (0, 0, 2.6), n=10, paint=RUSTY)
    k.cyl(0.95, 1.35, 0.7, (0, 0, 3.1), n=10, paint=OLIVE); k.cyl(1.45, 1.45, 0.25, (0, 0, 3.75), n=10, paint=RUSTY); k.cyl(1.35, 1.0, 0.8, (0, 0, 4.0), n=10, paint=OLIVE); k.cyl(1.0, 0.5, 0.5, (0, 0, 4.8), n=10, paint=BLUE_ST); k.cyl(0.35, 0.5, 0.6, (0, 0, 5.3), n=8, paint=RUSTY)
    for x, y, a in around(6, 1.3, 0): k.tube([(x * 0.9, y * 0.9, 3.9), (x * 1.5, y * 1.5, 3.95), (x * 1.9, y * 1.9, 3.75)], [0.2, 0.16, 0.13], RUSTY, n=6); k.cyl(0.24, 0.16, 0.3, (x * 1.95, y * 1.95, 3.5), n=6, paint=BRASS); k.ball(0.14, (x * 1.05, y * 1.05, 4.4), paint=RAD)
    for x, y in ((-1.7, -1.8), (1.9, -1.4)): k.ball(0.34, (x, y, 1.05), paint=P('#2a2a30', top='#4a4a54'), sub=2); k.tube([(x, y, 1.35), (x + 0.1, y, 1.6)], 0.04, FIRE2, n=4)
    k.lamp(0, -2, 12, '#ffd080'); k.lamp(0, 2, 8, '#a0ff50')
_rocket = MODELS['gno_rocket']
@remake
def gno_rocket(k):  # the Launch Bay: the orange gantry, and the crane's claw over the nose
    _rocket(k); OR = P('#a8641c', top='#e0963c', up=0.4)
    k.box((4.4, 1.5, 0.45), (-2.2, 2.6, 3.0), paint=OR); k.box((4.5, 1.6, 0.14), (-2.2, 2.6, 2.95), paint=tone(OR, 0.6)); [k.ball(0.09, (-4.1 + i * 0.76, 1.84, 3.22), paint=BRASS) for i in range(6)]
    k.cyl(0.55, 0.45, 3.0, (-3.3, 2.7, 0), n=8, paint=BLUE_ST); k.cyl(0.75, 0.65, 0.4, (-3.3, 2.7, 0), n=8, paint=RUSTY)
    for x in (-3.4, -2.4, -1.4): k.cyl(0.12, 0.26, 0.35, (x, 2.1, 2.62), n=6, paint=BLUE_ST); k.disc(0.22, (x, 2.1, 2.6), rot=(180, 0, 0), n=6, paint=DIAL)
    k.cyl(0.32, 0.32, 6.2, (3.4, 2.6, 0), n=8, paint=BLUE_ST); [k.cyl(0.46, 0.46, 0.3, (3.4, 2.6, z), n=8, paint=RUSTY) for z in (0, 2.2, 4.4, 6.0)]; k.tube([(3.4, 2.6, 6.2), (2.2, 1.6, 7.0), (1.2, 0.7, 6.9)], [0.34, 0.28, 0.24], P('#8a8a80', top='#b8b8a8'), n=6)
    k.cyl(0.35, 0.28, 0.6, (1.1, 0.6, 6.4), n=6, paint=RUSTY); [k.tube([(1.1, 0.6, 6.4), (1.1 + x, 0.6 + y, 6.1), (1.1 + x * 0.7, 0.6 + y * 0.7, 5.6)], [0.12, 0.12, 0.03], OR, n=4) for x, y, _ in around(4, 0.55, 0.6)]
    k.lamp(-2.4, 1.6, 7, '#e8ff90')

# ==== The Deadmines: the Goblin Foundry ====
@remake
def dm_foundry(k):  # the great iron furnace on its red foot, hung about with chains, pouring at all four corners
    IR = P('#5a2a1c', top='#8a4a32', up=0.35, var='#3a2018'); FT = P('#6a2a1a', top='#a04a2e', up=0.35)
    k.dais(9.0, 7.6, 0.7, 0, 0.4, P('#5a2c1e', top='#88492f'), 2, step=0.6); k.cyl(1.75, 1.3, 1.9, (0, 0.8, 0.7), rot=(0, 0, 45), n=4, paint=FT); k.cyl(1.3, 1.1, 0.35, (0, 0.8, 2.6), rot=(0, 0, 45), n=4, paint=IRON)
    k.cyl(1.0, 3.7, 1.7, (0, 0.8, 2.9), rot=(0, 0, 45), n=4, paint=IR); k.cyl(3.9, 3.9, 0.55, (0, 0.8, 4.6), rot=(0, 0, 45), n=4, paint=tone(IR, 1.2)); k.cyl(3.7, 3.0, 0.7, (0, 0.8, 5.15), rot=(0, 0, 45), n=4, paint=IR); k.disc(2.55, (0, 0.8, 5.87), n=8, paint=LAVA2)
    for i in range(7): [k.ball(0.11, (-2.4 + i * 0.8, y, 4.88), paint=BRASS) for y in (-2.0,)]
    for s in (-1, 1):
        k.box((0.8, 0.5, 0.5), (s * 1.8, -2.2, 4.3), paint=IRON); k.tube([(s * 1.8, -2.2, 4.6), (s * 1.8, -2.7, 4.2), (s * 1.8, -2.85, 2.2), (s * 1.8, -2.85, 0.5)], [0.2, 0.22, 0.17, 0.2], LAVA2, n=6); k.box((1.5, 1.4, 0.55), (s * 1.8, -2.9, 0.1), paint=IRON, taper=1.15); k.box((1.25, 1.15, 0.06), (s * 1.8, -2.9, 0.63), paint=LAVA)
        k.box((0.8, 0.45, 0.45), (s * 3.0, 0.8, 4.3), paint=IRON); k.tube([(s * 3.0, 0.8, 4.6), (s * 3.45, 0.8, 4.1), (s * 3.55, 0.8, 0.6)], [0.18, 0.2, 0.17], LAVA2, n=6); k.box((1.2, 1.2, 0.5), (s * 3.55, 0.8, 0.3), paint=IRON, taper=1.15); k.box((1.0, 1.0, 0.05), (s * 3.55, 0.8, 0.8), paint=LAVA)
        for i in range(5):  # (the great chains going up into the dark)
            m = k.mark(); [k.box((0.22, 0.26, 0.95), (q * 0.26, 0, 0), paint=IRON) for q in (-1, 1)]; [k.box((0.74, 0.26, 0.22), (0, 0, z), paint=IRON) for z in (0, 0.75)]; k.group(m, (0, 0, 0), (0, s * 36, 90 if i % 2 else 0)); k.group(m, (s * (2.2 + i * 0.44), 2.6, 5.4 + i * 0.6))
        k.box((1.0, 0.8, 0.45), (s * 0.55, -0.7, 0.7), paint=IRON); k.cyl(0.24, 0.16, 0.4, (s * 0.55, -0.75, 1.15), n=6, paint=BRASS); k.ball(0.14, (s * 0.55, -0.75, 1.65), paint=FIRE2)
    k.crate(-4.2, -1.6, 0.9, rot=12); k.barrel(4.3, -1.7, WOOD, 0.9); k.lamp(0, -2.8, 11, '#ff8a30'); k.lamp(0, 2, 8, '#ff9a40')

# ==== The Scarlet Monastery ====
@remake
def smg_mausoleum(k):  # Honor's Tomb: violet-grey stone up a flight of steps, its great beams coming down, broken spires at the corners
    V = P('#5e5868', top='#968ea2', var='#4c4656'); D = P('#46414e', top='#6e6878'); T = P('#7a4a34', top='#a86a4c')
    k.dais(8.6, 7.0, 0.5, 0, 0.6, V, 1); k.box((6.8, 5.0, 1.3), (0, 1.4, 0.5), paint=V); k.box((7.1, 5.3, 0.25), (0, 1.4, 1.7), paint=tone(V, 1.12))
    k.stairs(2.2, 7, 0, -3.9, D, 0.27, 0.42); [k.box((0.7, 3.6, 0.7), (s * 1.6, -2.2, 0.5), rot=(26, 0, 0), paint=V) for s in (-1, 1)]; [(k.box((1.0, 1.0, 1.0), (s * 1.6, -4.1, 0), paint=V), k.box((1.15, 1.15, 0.2), (s * 1.6, -4.1, 0.95), paint=D)) for s in (-1, 1)]
    k.box((5.4, 3.4, 2.7), (0, 2.0, 1.9), paint=V)
    for s in (-1, 1):
        for y in (-0.5, 3.6):
            if (s, y) == (1, -0.5): continue
            k.box((1.1, 1.1, 3.4), (s * 2.9, y, 1.9), paint=V); k.box((1.35, 1.35, 0.4), (s * 2.9, y, 1.9), paint=D); k.box((1.4, 1.4, 0.35), (s * 2.9, y, 5.1), paint=D); k.cyl(0.85, 0.05, 1.9, (s * 2.9, y, 5.45), rot=(0, 0, 45), n=4, paint=V)
        k.arch(s * 1.55, 0.15, 1.4, 2.4, V, D, 0.3, z=1.9, pointed=True)
    k.box((1.3, 0.2, 2.1), (0, 0.24, 1.9), paint=BLACK); k.arch(0, 0.1, 1.7, 2.7, V, D, 0.36, z=1.9, pointed=True)
    k.box((6.0, 0.5, 0.45), (0, 0.2, 4.6), paint=D); k.box((6.2, 4.2, 0.3), (0, 2.0, 4.6), paint=D)
    k.sheet([(-3.1, -0.1, 4.9), (3.1, -0.1, 4.9), (3.1, 4.1, 4.9), (-3.1, 4.1, 4.9), (-2.2, 2.0, 6.6), (2.2, 2.0, 6.6)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], T)
    for i in range(4): z = 5.05 + i * 0.4; k.box((6.0 - i * 0.44, 0.2, 0.1), (0, 0.05 + i * 0.5, z), rot=(39, 0, 0), paint=tone(T, 0.8 if i % 2 else 1.15))
    k.box((0.9, 5.0, 0.9), (2.6, -1.6, 2.1), rot=(-24, 0, 34), paint=V); k.box((1.1, 1.0, 1.1), (3.9, -3.4, 0.5), rot=(-24, 0, 34), paint=D)  # (a beam fallen forward down the steps)
    k.cyl(0.8, 0.05, 2.2, (3.4, -1.0, 2.2), rot=(20, 26, 45), n=4, paint=V); k.rubble(9, 2.6, 4.4, V, (0.2, 0.55), y=-1.4); [k.tube([(x, 2, 6.55), (x, 2, 7.2)], 0.05, IRON, n=4) for x in (-1.4, 0, 1.4)]; k.tube([(-1.8, 2, 6.9), (1.8, 2, 6.9)], 0.05, IRON, n=4)
    for s in (-1, 1): k.brazier(s * 2.6, -3.4, IRON, 0.9, 0.42, fire=VIOLET, fire2=G('#d0a0ff', 0.7), colour='#c0a0ff')
@remake
def smg_atonement(k):  # the Chamber of Atonement: stocks, the rack, eight-sided cages, the iron maiden
    RI = P('#5a1c1a', top='#8a342c', up=0.35); k.dais(8.2, 5.6, 0.25, 0, 0.6, AD, 1)
    for x, z in ((-3.2, 2.2), (0, 3.0), (3.0, 2.4)):  # (hung from a gallows-beam across the back)
        k.cyl(0.35, 1.0, 0.25, (x, 2.6, z), n=8, paint=RI); k.cyl(1.0, 1.0, 0.22, (x, 2.6, z + 0.25), n=8, paint=tone(RI, 1.25)); k.cyl(0.95, 0.95, 0.14, (x, 2.6, z + 1.2), n=8, paint=RI); k.cyl(0.9, 0.2, 0.7, (x, 2.6, z + 1.95), n=8, paint=RI)
        [k.tube([(x + a * 0.92, 2.6 + b * 0.92, z + 0.4), (x + a * 0.92, 2.6 + b * 0.92, z + 2.0)], 0.05, RI, n=4) for a, b, _ in around(8, 1)]; k.chain((x, 2.6, z + 2.6), (x, 2.6, 6.2), IRON, 0.07)
    k.box((9.2, 0.45, 0.45), (0, 2.6, 6.1), paint=WOOD_D); [(k.box((0.5, 0.5, 6.2), (s * 4.5, 2.6, 0), paint=WOOD_D), k.box((0.3, 0.3, 1.9), (s * 3.95, 2.6, 4.9), rot=(0, s * -42, 0), paint=WOOD)) for s in (-1, 1)]
    k.box((1.5, 3.2, 0.2), (0, 0, 1.0), rot=(7, 0, 0), paint=WOOD_L); [k.box((1.62, 0.14, 0.28), (0, y, 0.96 + y * 0.12), paint=WOOD_D) for y in (-1.2, 0, 1.2)]; [k.box((0.22, 0.22, 1.1), (x, y, 0.2), paint=WOOD_D) for x in (-0.75, 0.75) for y in (-1.4, 1.4)]; [k.cyl(0.2, 0.2, 2.1, (-1.05, y, z), rot=(0, 90, 0), n=8, paint=WOOD) for y, z in ((-1.7, 0.95), (1.7, 1.4))]; [k.chain((s * 0.4, 1.6, 1.5), (s * 0.35, 0.8, 1.25)) for s in (-1, 1)]
    m = k.mark(); [k.box((0.3, 0.3, 2.0), (s * 1.0, 0, 0), paint=WOOD) for s in (-1, 1)]; [k.box((2.3, 0.22, 0.42), (0, 0, z), paint=WOOD_L) for z in (1.0, 1.5)]; [k.cyl(0.16 if x else 0.24, 0.16 if x else 0.24, 0.26, (x, 0.13, 1.45), rot=(90, 0, 0), n=8, paint=BLACK) for x in (-0.62, 0, 0.62)]; [k.box((0.3, 1.2, 0.2), (s * 1.0, 0, 0), paint=WOOD_D) for s in (-1, 1)]; k.group(m, (-3.2, -0.9, 0.2), (0, 0, 18))
    k.cyl(0.55, 0.72, 1.3, (3.2, -0.2, 0.25), n=8, paint=IRON); k.cyl(0.72, 0.5, 0.7, (3.2, -0.2, 1.55), n=8, paint=IRON); k.ball(0.42, (3.2, -0.25, 2.45), paint=STEEL, sub=2); k.box((0.06, 0.12, 1.9), (3.2, -0.92, 0.35), paint=BLACK); [k.box((0.5, 0.1, 0.12), (3.2, -0.86, z), paint=GOLD) for z in (0.7, 1.7)]
    k.brazier(-1.9, -1.9, fire=LAVA2); [k.candles(s * 4.4, -1.6, 2.1, GOLD, n=5) for s in (-1, 1)]; k.skull(1.5, -1.8, 0, 0.9); k.disc(0.8, (0.4, -1.3, 0.27), n=9, paint=P('#4a1010', soft=True)); k.lamp(0, -1, 9, '#ff9060')
@remake
def smc_fountain(k):  # the Chapel Gardens: a colossus on his plinth of dressed stone, a long basin before him with its jets
    ST = P('#5a5460', top='#8a8494'); WT = G('#4a90b8', 0.3); JET = G('#b0dcf0', 0.4)
    k.cyl(4.9, 4.9, 0.3, (0, -0.9, 0), n=8, paint=AD); k.cyl(4.6, 4.5, 0.65, (0, -0.9, 0.3), n=8, paint=AW); k.cyl(4.75, 4.75, 0.2, (0, -0.9, 0.9), n=8, paint=tone(AW, 1.12)); k.cyl(4.1, 4.1, 0.05, (0, -0.9, 1.08), n=8, paint=WT)
    k.box((3.6, 2.8, 2.2), (0, 3.0, 0), paint=AW); k.box((3.9, 3.1, 0.35), (0, 3.0, 0), paint=AD); k.box((4.0, 3.2, 0.3), (0, 3.0, 2.2), paint=AD); k.box((3.0, 2.4, 0.4), (0, 3.0, 2.5), paint=AW)
    for j in range(3): [k.box((0.95, 0.06, 0.5), (-1.25 + i * 1.02 + (j % 2) * 0.25, 1.59, 0.5 + j * 0.56), paint=tone(AW, 0.9 + 0.12 * ((i + j) % 3))) for i in range(3)]
    k.statue(0, 3.0, 5.4, ST, tone(ST, 0.8), plinth=0, z=2.9, wide=1.15, weapon='sword')
    for x, y in ((-2.2, -0.4), (0, -1.0), (2.2, -0.4), (-1.1, -2.7), (1.1, -2.7)):
        k.cyl(0.3, 0.2, 0.35, (x, y, 1.1), n=8, paint=ST)
        for a, b, _ in around(5, 1, 0.3): k.tube([(x, y, 1.4), (x + a * 0.35, y + b * 0.35, 2.5), (x + a * 0.8, y + b * 0.8, 2.2), (x + a * 1.0, y + b * 1.0, 1.12)], [0.045, 0.06, 0.05, 0.07], JET, n=4)
    for s in (-1, 1): k.box((1.0, 1.0, 1.9), (s * 4.3, 1.6, 0), paint=AW); k.box((1.2, 1.2, 0.25), (s * 4.3, 1.6, 1.9), paint=AD); k.ball(0.45, (s * 4.3, 1.6, 2.5), scale=(0.9, 1.2, 1), paint=ST); k.ball(0.3, (s * 4.3, 1.2, 2.95), paint=ST); [k.box((0.14, 0.2, 0.25), (s * 4.3 + q * 0.17, 1.2, 3.15), paint=ST) for q in (-1, 1)]; k.brazier(s * 4.4, -3.6, GOLD)
    k.lamp(0, -2, 9, '#90c8ff')
@remake
def sma_training(k):  # the Training Grounds: a row of butts before a wall of planks, straw thrown down, a dummy
    WH = P('#b8ac98', top='#e0d6c0', dark=0.8); RD = P('#8a2018', top='#c04030', dark=0.8); OCH = P('#a87820', top='#d8a840', dark=0.8)
    k.disc(4.4, (0, 0.4, 0.03), n=18, paint=STRAW)
    for i in range(3):
        x = (i - 1) * 3.0; [k.box((0.24, 0.24, 3.5), (x + s * 1.1, 3.1, 0), paint=WOOD_D) for s in (-1, 1)]; [k.box((2.7, 0.12, 0.48), (x + k.u(-0.1, 0.1), 2.92, 0.5 + j * 0.58), rot=(0, k.u(-3, 3), 0), paint=WOOD_L if (i + j) % 2 else WOOD) for j in range(5)]
    for x, y, a in ((-3.6, 1.3, 14), (-1.8, 1.7, 6), (0, 1.8, 0), (1.8, 1.7, -6), (3.6, 1.3, -14)):
        m = k.mark(); [k.box((0.18, 0.9, 0.18), (s * 0.5, 0, 0), paint=WOOD_D) for s in (-1, 1)]; [k.box((0.16, 0.16, 1.4), (s * 0.5, 0.2, 0.1), rot=(-10, 0, 0), paint=WOOD) for s in (-1, 1)]
        for r, p, d in ((0.85, OCH, 0.0), (0.82, WH, -0.12), (0.6, RD, -0.15), (0.4, WH, -0.18), (0.2, RD, -0.21)): k.cyl(r, r, 0.14, (0, 0.02 + d, 1.25), rot=(90, 0, 0), n=10, paint=p)
        [k.tube([(u, -0.25, 1.25 + v), (u * 1.15, -0.95, 1.4 + v)], 0.025, WOOD_L, n=3) for u, v in ((0.2, 0.15), (-0.35, -0.1))]; k.group(m, (x, y, 0), (0, 0, a))
    k.rack(-4.6, -1.4, WOOD, STEEL, rot=75); k.barrel(4.6, -0.4, WOOD); k.barrel(4.1, -1.2, WOOD, 0.8)
    for x in (-2.0, 2.2): k.cyl(0.35, 0.25, 0.2, (x, -2.0, 0), n=8, paint=WOOD_D); k.box((0.18, 0.18, 1.9), (x, -2.0, 0), paint=WOOD); k.cyl(0.34, 0.42, 0.9, (x, -2.0, 0.95), n=8, paint=STRAW); k.box((1.6, 0.16, 0.16), (x, -2.0, 1.5), paint=WOOD); k.ball(0.28, (x, -2.0, 2.1), paint=ROPE); k.cyl(0.36, 0.3, 0.12, (x, -2.0, 1.3), n=8, paint=CR)
    [crusade(k, s * 4.9, 3.0, 4.0, 1.3) for s in (-1, 1)]; k.lamp(0, 0, 9, '#ffcf90')
@remake
def sma_champions(k):  # the Hall of Champions: the four carved champions over a curved gallery, the round windows blue behind their heads
    SH = P('#3e4256', top='#666c88'); BL = G('#70b0ff', 0.55); N = 12
    k.disc(3.6, (0, -1.0, 0.04), n=24, paint=P('#6a6a50', top='#8e8e6c')); k.hoop(3.5, 0.14, CR, y=-1.0, z=0.06, n=28); k.hoop(2.0, 0.08, GOLD, y=-1.0, z=0.06, n=24)
    for i in range(N):  # (the gallery, its wall of stones with blind arches)
        a = math.radians(12 + i / (N - 1) * 156); x, y, t = math.cos(a) * 4.4, -1.0 + math.sin(a) * 4.4, math.degrees(a) - 90
        k.box((1.28, 0.9, 1.9), (x, y, 0), rot=(0, 0, t), paint=AW); k.box((1.36, 1.1, 0.22), (x, y, 1.85), rot=(0, 0, t), paint=AD); k.box((1.36, 1.05, 0.25), (x, y, 0), rot=(0, 0, t), paint=AD)
        if i % 3 != 1: k.box((0.7, 0.08, 1.0), (x * 0.888, -1.0 + (y + 1.0) * 0.888, 0.25), rot=(0, 0, t), paint=tone(AW, 0.6)); k.cyl(0.35, 0.35, 0.08, (x * 0.888, -1.0 + (y + 1.0) * 0.888 + 0.04, 1.25), rot=(90, 0, t), n=10, paint=tone(AW, 0.6))
    for i, w in enumerate(('staff', 'sword', 'hammer', 'sword')):
        a = math.radians((146, 112, 68, 34)[i]); x, y = math.cos(a) * 4.5, -1.0 + math.sin(a) * 4.5; t = (math.degrees(a) - 90) * 0.7
        k.statue(x, y, 3.6, SH, tone(SH, 0.75), rot=t, robe=i in (0, 3), hood=i == 0, weapon=w, plinth=0.3, z=2.0)
        m = k.mark(); k.cyl(1.0, 1.0, 0.2, (0, 0, 0), rot=(90, 0, 0), n=14, paint=AD); k.cyl(0.8, 0.8, 0.24, (0, -0.02, 0), rot=(90, 0, 0), n=14, paint=BL); [k.box((0.07, 0.3, 1.6), (0, -0.1, -0.8), rot=(0, r, 0), paint=AD) if r == 0 else k.box((1.6, 0.3, 0.07), (0, -0.1, 0), paint=AD) for r in (0, 90)]; k.group(m, (x * 1.14, y + 0.55, 5.2), (0, 0, t))
    [k.candles(s * 2.9, -2.4, 2.1, GOLD, n=5) for s in (-1, 1)]; k.lamp(0, -1, 9, '#ffc080'); k.lamp(0, 2.6, 9, '#80b0ff')

# ==== Blackfathom Deeps ====
GEL = P('#6a5820', top='#a89040', up=0.4, var='#5e6a3c'); POT = P('#17443e', top='#2f7468', var='#123430')
def bfd_post(k, x, y, h, s=1.0, broken=False):  # the squat green posts, swelling at the shoulder, pearl lamps hung about them
    k.cyl(0.95 * s, 0.95 * s, 0.3, (x, y, 0), n=10, paint=BS); k.cyl(0.55 * s, 0.85 * s, h * 0.55, (x, y, 0.3), n=10, paint=POT); k.cyl(0.88 * s, 0.88 * s, 0.14, (x, y, 0.3 + h * 0.55), n=10, paint=GEL)
    if broken: return k.cyl(0.85 * s, 0.7 * s, h * 0.15, (x, y, 0.4 + h * 0.55), n=10, paint=POT, jitter=0.12)
    k.cyl(0.85 * s, 0.5 * s, h * 0.35, (x, y, 0.44 + h * 0.55), n=10, paint=POT); k.box((1.6 * s, 1.6 * s, 0.4), (x, y, 0.4 + h * 0.9), paint=BS)
    for a, b, _ in around(4, 0.95 * s, 0.78): k.cyl(0.16, 0.22, 0.28, (x + a, y + b, 0.2 + h * 0.5), n=6, paint=PEARL); k.ball(0.17, (x + a, y + b, 0.6 + h * 0.5), paint=MW)
@remake
def bfd_sanctum(k):  # the Moonshrine Sanctum: the goddess in her gold ring over a gold altar, green posts either side, Kelris's four fires before her
    k.dais(9.0, 6.6, 0.7, 0, 0.7, BS, 2); k.cyl(2.0, 1.8, 0.9, (0, 1.8, 0.7), n=12, paint=GEL); k.cyl(2.1, 2.1, 0.18, (0, 1.8, 1.55), n=12, paint=tone(GEL, 1.15)); [k.box((0.5, 0.1, 0.5), (x, 1.8 + y, 0.9), rot=(0, 0, a), paint=tone(GEL, 0.65)) for x, y, a in around(10, 1.9)]
    k.statue(0, 1.8, 3.3, GEL, tone(GEL, 0.8), robe=True, weapon=None, plinth=0, ears=True, z=1.7)
    k.tube([(math.sin(i / 20 * math.tau) * 1.75, 2.3, 3.9 + math.cos(i / 20 * math.tau) * 1.95) for i in range(21)], 0.15, GEL, n=6)
    for a in (-120, -75, -35, 35, 75, 120): t = math.radians(a); X, Z = math.sin(t), math.cos(t); k.tube([(X * 1.75, 2.3, 3.9 + Z * 1.95), (X * 2.3, 2.3, 4.1 + Z * 2.3), (X * 2.2, 2.3, 4.8 + Z * 2.5)], [0.16, 0.12, 0.02], GEL, n=5)
    k.tube([(math.sin(math.radians(a)) * 0.6, 2.2, 6.4 - math.cos(math.radians(a)) * 0.6) for a in range(-120, 121, 30)], [0.03, 0.1, 0.16, 0.2, 0.22, 0.2, 0.16, 0.1, 0.03], MW, n=6)
    for s in (-1, 1):
        bfd_post(k, s * 3.9, 2.7, 4.6)
        for y in (-1.5, 1.0): k.cyl(0.6, 0.5, 0.35, (s * 2.9, y, 0.6), n=8, paint=BS); k.cyl(0.3, 0.3, 0.6, (s * 2.9, y, 0.95), n=8, paint=POT); k.cyl(0.35, 0.72, 0.35, (s * 2.9, y, 1.5), n=8, paint=PEARL); k.flame(s * 2.9, y, 1.8, 0.6, MW, FROST); k.lamp(s * 2.9, y, 6, '#60c0ff')
    k.lamp(0, 0.6, 8, '#ffe080')
@remake
def bfd_moonshrine(k):  # the Moonshrine Ruins: a round roof left standing on its fat green posts, the water coming down through it into the pool
    k.dais(8.4, 8.4, 0.6, p=BS, n=2, round_=14); k.cyl(2.0, 2.0, 0.35, (0, -0.4, 0.6), n=12, paint=BD); k.cyl(1.75, 1.75, 0.06, (0, -0.4, 0.92), n=12, paint=MW)
    for i, a in enumerate((20, 62, 118, 160, 215, 325)): t = math.radians(a); m = k.mark(); bfd_post(k, 0, 0, 4.0 if i < 4 else 2.8, 0.85, broken=i > 3); k.group(m, (math.cos(t) * 3.5, math.sin(t) * 3.5, 0.5))
    R = [(math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r) for r in (4.4, 1.9) for a in range(5, 176, 17)]; n = 11
    V = [(x, y, z) for z in (4.8, 5.4) for x, y in R]; k.sheet(V, [f for i in range(n - 1) for f in ((i, i + 1, n + i + 1, n + i)[::-1], (2 * n + i, 2 * n + i + 1, 3 * n + i + 1, 3 * n + i), (i, i + 1, 2 * n + i + 1, 2 * n + i), (n + i + 1, n + i, 3 * n + i, 3 * n + i + 1))] + [(0, n, 3 * n, 2 * n), (n - 1, 3 * n - 1, 4 * n - 1, 2 * n - 1)], BS)
    for i in range(0, 10, 2): t = math.radians(14 + i * 17); k.box((0.9, 0.1, 0.36), (math.cos(t) * 4.36, math.sin(t) * 4.36, 4.92), rot=(0, 0, math.degrees(t) + 90), paint=tone(BS, 1.25))
    fall(k, 0, 1.4, 5.35, 1.7, MW, FROST, 0.95, 0.9); k.fallen(-3.4, -2.8, 2.6, 0.5, POT, 24); k.rubble(8, 2.6, 4.4, BS, (0.2, 0.5), y=-0.6); [k.fern(x, y, 0.8, P('#1e5a3e', top='#3a8a60')) for x, y in ((3.6, -2.4), (-4.2, 0.2))]; k.lamp(0, -0.6, 10, '#70c8ff')

# ==== Razorfen Downs: the Bone Pile ====
@remake
def rfd_boneyard(k):  # a hill of bones, ribs and tusks standing out of it, a fire of skulls before it
    BN = P('#66684c', top='#98987a', smooth=True, dark=0.55); D = P('#55563c', top='#7a7a56'); k.ball(4.3, (0, 0.9, -0.5), scale=(1.2, 0.85, 0.72), paint=D, sub=3, jitter=0.18)
    H = lambda x, y: -0.5 + 3.1 * math.sqrt(max(0.0, 1 - (x / 5.2) ** 2 - ((y - 0.9) / 3.7) ** 2))
    for i in range(110):
        a, r = k.u(0, math.tau), math.sqrt(k.u(0, 0.94)); x, y = math.cos(a) * r * 5.0, 0.9 + math.sin(a) * r * 3.5
        if y > 2.6 and k.u(0, 1) < 0.7: continue
        z, L, t, tilt = H(x, y), k.u(0.6, 1.5), k.u(0, math.tau), k.u(-0.45, 0.45); dx, dy, dz = math.cos(t) * L / 2, math.sin(t) * L / 2, tilt * L / 2
        k.tube([(x - dx, y - dy, z - dz + 0.05), (x, y, z + 0.12), (x + dx, y + dy, z + dz + 0.05)], [0.12, 0.075, 0.12], BN if i % 3 else BONE, n=5)
    for x, y, s in ((-1.6, -1.6, 1.1), (1.3, -1.9, 0.95), (0.1, -0.9, 1.2), (2.9, -0.9, 0.9), (-3.2, -0.8, 1.0), (-0.6, 0.6, 1.1), (1.8, 0.4, 1.0)): k.skull(x, y, H(x, y) - 0.1, s, BONE, rot=k.u(-40, 40), horns=s > 1.05)
    for x, y, h, l in ((-2.6, 0.6, 2.2, -0.9), (-1.6, 1.4, 2.8, -0.5), (0.4, 1.4, 3.0, 0.5), (2.2, 1.0, 2.4, 0.9), (3.6, 0.7, 1.7, 1.1)): z = H(x, y) - 0.3; k.tube([(x, y, z), (x + l * 0.7, y - 0.2, z + h * 0.6), (x + l * 0.4, y - 0.5, z + h)], [0.26, 0.2, 0.03], BONE, n=6)
    m = k.mark(); k.ribs(0, 0, 2.6, 1.7, BN, 5); k.group(m, (3.1, -0.6, 0.4), (0, 12, 30)); k.bones(8, 1.0, -4.4, -2.4); [k.pike(x, y, 2.4) for x, y in ((-5.0, -0.8), (4.9, -1.6))]
    [k.skull(-0.2 + x, -3.5 + y, z, 0.62) for x, y, z in ((-0.4, 0, 0), (0.4, 0, 0), (0, -0.35, 0), (0, 0.3, 0), (0, 0, 0.35))]; k.flame(-0.2, -3.5, 0.7, 0.55); k.lamp(-0.2, -3.6, 7, '#ff9a48')

# ==== Uldaman: Khaz'goroth's Seat ====
@remake
def uld_altar(k):  # the giant with his hammer on a round floor of green and gold stone, the old chest at his foot
    GS_ = P('#4a5e48', top='#6e8468'); GD_ = P('#2e4a34', top='#4e7050'); FIG = P('#3c4c42', top='#6a7e6c', var='#2e3a34')
    k.cyl(6.4, 6.4, 0.35, (0, 0, 0), n=16, paint=GD_); k.cyl(6.2, 6.2, 0.04, (0, 0, 0.35), n=16, paint=GS_); k.hoop(5.0, 0.16, GD_, z=0.41, n=32); k.hoop(3.4, 0.1, tone(GS_, 0.8), z=0.41, n=28)
    [k.box((0.8, 0.8, 0.03), (x, y, 0.39), rot=(0, 0, a), paint=P('#3a7a50', top='#5aa070')) for x, y, a in around(8, 4.2, 0.39)]; k.cyl(2.4, 2.2, 0.45, (0, 1.6, 0.35), n=10, paint=GD_); k.cyl(2.2, 2.2, 0.05, (0, 1.6, 0.8), n=10, paint=GS_)
    m = k.mark()  # (the giant: long arms, a leather apron, a hood)
    for s in (-1, 1):
        k.box((0.75, 0.85, 1.3), (s * 0.55, 0, 0), paint=FIG, taper=0.85); k.box((0.85, 1.2, 0.35), (s * 0.55, -0.15, 0), paint=tone(FIG, 0.8)); k.box((0.95, 0.95, 0.3), (s * 0.55, 0, 1.15), paint=tone(FIG, 1.2)); k.box((0.75, 0.75, 1.1), (s * 0.5, 0, 1.4), paint=FIG)
        k.ball(0.68, (s * 1.35, 0, 4.35), scale=(1.1, 1, 0.8), paint=tone(FIG, 1.15), sub=2); k.box((0.85, 0.9, 0.2), (s * 1.4, 0, 3.95), paint=tone(FIG, 0.75)); k.tube([(s * 1.45, 0, 4.2), (s * 1.75, -0.1, 3.1), (s * 1.8, -0.5, 2.2)], [0.36, 0.3, 0.34], FIG, n=7); k.cyl(0.42, 0.36, 0.55, (s * 1.79, -0.4, 2.25), n=7, paint=tone(FIG, 1.2)); k.ball(0.38, (s * 1.8, -0.6, 2.0), paint=FIG)
    k.box((1.5, 0.95, 1.0), (0, 0, 2.3), paint=FIG); k.box((1.75, 1.05, 1.4), (0, 0, 3.1), paint=FIG, taper=1.25); k.box((1.2, 0.14, 2.5), (0, -0.55, 0.8), paint=tone(FIG, 0.7), taper=0.9); k.box((1.7, 1.1, 0.25), (0, 0, 2.45), paint=TIT); k.box((0.4, 0.1, 0.4), (0, -0.58, 2.4), paint=GOLD); [k.box((0.2, 0.1, 1.5), (s * 0.5, -0.62, 3.0), rot=(0, s * -8, 0), paint=tone(FIG, 0.7)) for s in (-1, 1)]
    k.ball(0.5, (0, -0.15, 4.95), scale=(0.9, 1, 1.1), paint=FIG, sub=2); k.cyl(0.68, 0.12, 0.95, (0, 0.05, 4.8), n=8, paint=tone(FIG, 0.75)); k.box((0.6, 0.3, 0.6), (0, -0.5, 4.3), paint=tone(FIG, 1.15), taper=1.2); [k.ball(0.07, (s * 0.18, -0.62, 5.0), paint=RUNE) for s in (-1, 1)]
    k.tube([(-1.8, -0.1, 1.9), (-1.8, -1.6, 2.6)], 0.11, WOOD_D, n=6); k.box((0.8, 0.8, 1.25), (-1.8, -1.7, 2.1), rot=(-24, 0, 0), paint=STEEL); k.box((0.86, 0.86, 0.2), (-1.8, -1.7, 2.6), rot=(-24, 0, 0), paint=GOLD); k.group(m, (0, 1.6, 0.8))
    k.box((1.7, 1.0, 0.7), (0, -1.6, 0.4), paint=GD_, taper=0.92); k.box((1.8, 1.1, 0.2), (0, -1.6, 1.1), paint=GS_); k.box((0.4, 0.1, 0.4), (0, -2.12, 0.8), paint=GOLD)
    for s in (-1, 1): k.col(s * 5.0, 2.8, 4.6, 0.55, GD_, GS_); k.cyl(0.7, 0.45, 0.8, (s * 4.7, -2.6, 0.35), n=8, paint=GD_); k.brazier(s * 4.7, -2.6, GOLD, 0.35, 0.5, legs=False, z=1.05)
    k.lamp(0, -1, 10, '#b8ffb0')

# ==== Maraudon ====
CLIFF = P('#3a5a4c', top='#6a8a64', var='#2c4a44'); WTR = G('#58d8c8', 0.42); WTR2 = G('#c0fff4', 0.5)
def spire(k, x, y, r, h, p=CLIFF, lean=0):
    k.cyl(r, r * 0.8, h * 0.45, (x, y, -0.1), n=8, paint=p, jitter=0.13); k.cyl(r * 0.85, r * 0.6, h * 0.35, (x + lean * 0.4, y, h * 0.42), n=8, paint=p, jitter=0.12); k.cyl(r * 0.62, r * 0.12, h * 0.28, (x + lean, y, h * 0.75), n=8, paint=tone(p, 1.25), jitter=0.1)
    for z in (0.22, 0.5): k.cyl(r * 0.95 * (1 - z * 0.4), r * 0.98 * (1 - z * 0.4), 0.18, (x, y, h * z), n=8, paint=tone(p, 0.78), jitter=0.12)
@remake
def mar_falls(k):  # Earth Song Falls: four spires, the river breaking between them in two storeys to a green pool
    k.cyl(5.6, 5.6, 0.12, (0, -3.0, 0), n=18, paint=G('#1e8a80', 0.28)); k.hoop(5.6, 0.35, P('#3a6a50', top='#5a8a60'), y=-3.0, z=0.13, n=20)
    k.box((13.6, 3.6, 3.6), (0, 4.0, 0), paint=CLIFF, jitter=0.45, taper=0.95); k.box((10.6, 2.6, 3.4), (0, 5.2, 3.4), paint=CLIFF, jitter=0.4, taper=0.9); [k.box((13.4, 0.3, 0.2), (0, 2.2, z), paint=tone(CLIFF, 0.75), jitter=0.2) for z in (1.1, 2.3)]
    for x, h, r in ((-1.8, 9.2, 1.15), (1.7, 9.8, 1.25), (-5.2, 7.2, 1.3), (5.4, 6.8, 1.4)): spire(k, x, 4.4, r, h, lean=0.25)
    for x, w in ((0, 1.5), (3.6, 2.0), (-3.5, 1.4)): fall(k, x, 3.6, 6.8, w, WTR, WTR2, 3.6, 0.5)
    for x, w in ((-5.6, 1.7), (-1.6, 2.0), (1.5, 2.3), (4.6, 1.3)): fall(k, x, 2.1, 3.6, w, WTR, WTR2, 0.15, 0.55)
    for x, y, h in ((-3.6, 1.0, 2.4), (-0.1, 1.2, 1.7), (3.2, 0.7, 2.6), (6.4, 0.2, 2.0), (-7.0, 0.4, 2.2)): spire(k, x, y, 0.8, h, lean=0.2)
    [k.fern(x, y, s, P('#2a7a3a', top='#58b050')) for x, y, s in ((2.4, -0.6, 1.3), (-5.8, -1.0, 1.2), (6.0, -2.0, 1.1), (-3.0, 0.2, 0.9))]; [k.rock(r, (x, y, 0), paint=CLIFF) for r, x, y in ((0.9, -5.0, -4.4), (0.7, 5.2, -5.0), (0.6, 3.4, -7.4), (0.8, -3.0, -7.4))]
    [k.ball(r, (x, y, z), scale=(1, 1, 0.75), paint=P('#1e4a2a', top='#3a7a3e'), sub=2, jitter=0.12) for r, x, y, z in ((1.2, -6.6, 4.8, 4.6), (0.9, -5.8, 5.6, 5.2), (1.1, 6.6, 5.0, 4.4))]
    k.lamp(0, -2, 14, '#60f0dc'); k.lamp(0, 3, 9, '#90ffe8')
@remake
def mar_zaetar(k):  # Zaetar's Grave: the lone tree in its shaft of gold light on the green mound, a thin fall either side, the keeper's antlers before it
    GR = P('#24481c', top='#446a28', soft=True); GO = G('#ffe070', 0.4)
    k.ball(3.6, (0, 0.8, -0.9), scale=(1.15, 1, 0.65), paint=GR, sub=3, jitter=0.12)
    for s in (-1, 1): spire(k, s * 4.3, 2.8, 1.2, 5.6, lean=-s * 0.3); spire(k, s * 2.7, 3.6, 0.9, 3.8); fall(k, s * 3.9, 1.8, 4.6, 0.7, WTR, WTR2, 0.12, 0.3); k.disc(1.2, (s * 3.9, 0.8, 0.08), n=12, paint=G('#2a9a90', 0.3))
    k.tube([(0, 1.0, 1.2), (0.1, 1.0, 2.4), (-0.05, 1.0, 3.6)], [0.42, 0.3, 0.24], WOOD, n=7); [k.tube([(0, 1.0, 1.7), (c * 0.7, 1.0 + s * 0.7, 1.35), (c * 1.2, 1.0 + s * 1.2, 1.0)], [0.22, 0.16, 0.05], WOOD, n=5) for c, s, _ in around(5, 1)]
    for r, x, y, z in ((1.25, 0, 1.0, 4.6), (0.95, -1.1, 1.1, 4.2), (0.95, 1.1, 0.9, 4.3), (0.8, 0.1, 0.3, 4.1), (0.75, 0.2, 1.4, 5.4)): k.ball(r, (x, y, z), scale=(1, 1, 0.78), paint=P('#4a601a', top='#8a8a30', soft=True), sub=2, jitter=0.12)
    [k.ball(0.1, (k.u(-1.6, 1.6), k.u(-0.4, 1.6), k.u(1.8, 3.8)), paint=GO) for _ in range(9)]; k.box((0.9, 0.35, 1.5), (0, -1.9, 0.5), paint=CLIFF, taper=0.75); k.box((0.4, 0.06, 0.6), (0, -2.1, 0.95), paint=G('#70e060', 0.4))
    for s in (-1, 1): k.tube([(s * 0.2, -1.9, 1.9), (s * 0.9, -1.9, 2.6), (s * 1.0, -1.9, 3.4)], [0.12, 0.1, 0.02], BONE, n=5); [k.tube([(s * a, -1.9, b), (s * (a + 0.45), -2.0, b + 0.55)], [0.07, 0.01], BONE, n=4) for a, b in ((0.55, 2.25), (0.85, 2.6))]; k.fern(s * 2.4, -2.4, 1.1, P('#3a8a30', top='#78c048')); k.shroom(s * 1.6, -2.6, 0.5, 0.3, P('#a89040', top='#e0c868'))
    k.lamp(0, 0, 10, '#ffe880')
@remake
def mar_satyr(k):  # Vyletongue's Seat: a ruined terrace of pale green stone, stairs winding down its front, crimson hangings lit violet
    ST = P('#5c7068', top='#93a698', var='#4a5e5a'); D = P('#3e504c', top='#647870'); CL = P('#6a1034', top='#a8285a', soft=True)
    k.box((11.0, 4.6, 1.9), (0, 2.6, 0), paint=ST); k.box((11.3, 4.9, 0.3), (0, 2.6, 0), paint=D); k.box((11.4, 5.0, 0.24), (0, 2.6, 1.8), paint=tone(ST, 1.15))
    for i in range(3): [k.box((1.5, 0.08, 0.5), (-4.6 + j * 1.6 + (i % 2) * 0.4, 0.26, 0.35 + i * 0.52), paint=tone(ST, 0.86 + 0.1 * ((i + j) % 3))) for j in range(6)]
    k.stairs(3.6, 7, 0.4, -2.9, ST, 0.27, 0.46)
    for s in (-1, 1): k.box((0.55, 3.7, 0.7), (0.4 + s * 2.1, -1.4, 0.55), rot=(28, 0, 0), paint=D); k.box((0.95, 0.95, 1.5), (0.4 + s * 2.1, -3.2, 0), paint=ST); k.box((1.15, 1.15, 0.22), (0.4 + s * 2.1, -3.2, 1.45), paint=D)
    for x0, x1 in ((-5.4, -2.2), (3.0, 5.4)): n = int((x1 - x0) / 0.45); k.box((x1 - x0, 0.35, 0.18), ((x0 + x1) / 2, 0.5, 2.75), paint=tone(ST, 1.1)); [k.cyl(0.13, 0.1, 0.75, (x0 + 0.25 + i * 0.45, 0.5, 2.0), n=6, paint=ST) for i in range(n)]
    for x, b in ((-4.8, 0), (-2.1, 0), (2.1, 0), (4.8, 1)):
        k.box((1.0, 1.0, 0.4), (x, 4.2, 2.0), paint=D); k.box((0.75, 0.75, 2.2 if b else 4.0), (x, 4.2, 2.4), paint=ST, taper=0.9)
        if not b: k.box((1.05, 1.05, 0.4), (x, 4.2, 6.3), paint=D)
    for x, w in ((-3.5, 2.7), (0, 4.2)): k.box((w, 0.9, 0.55), (x, 4.2, 6.6), paint=ST); k.box((w + 0.2, 1.05, 0.18), (x, 4.2, 7.1), paint=tone(ST, 1.15))
    for x in (-4.8, -2.1, 2.1): k.box((0.95, 0.08, 2.6), (x, 3.7, 3.6), paint=CL, taper=1.0)
    k.throne(0, 3.4, ST, D, CL, 0.9, 2.8, z=2.0); [k.brazier(s * 1.5, 2.2, GEL, 0.7, 0.45, fire=VIOLET, fire2=G('#ff80e0', 0.8), colour='#ff60d8', z=2.0) for s in (-1, 1)]
    k.tube([(-5.6, 3.6, 0), (-6.0, 2.6, 2.8), (-5.0, 2.2, 5.0), (-4.2, 2.6, 6.0)], [0.42, 0.32, 0.2, 0.04], P('#3a4038', top='#5a6456'), n=6); k.tube([(5.6, -0.4, 0), (4.6, -1.2, 1.0), (3.6, -2.2, 0.6)], [0.4, 0.3, 0.08], P('#3a4038', top='#5a6456'), n=6); k.rubble(7, 3.6, 5.0, ST, (0.2, 0.5), y=-0.8); k.lamp(0, 1.4, 11, '#e060ff')
@remake
def mar_noxxion(k):  # the Foulspore Cavern: a great blue-capped fungus, green slimes, amber pods hanging from the vine over it
    k.disc(4.2, (0, 0, 0.05), n=16, paint=P('#3a4a1c', top='#5a6a28', soft=True)); BC = P('#12406a', top='#28709a', smooth=True); GLO = G('#50b8ff', 0.45); SL = G('#58d828', 0.38); AM = G('#ffc030', 0.5); PD = P('#4a4a18', top='#747428')
    k.cyl(0.95, 0.5, 1.6, (0, 1.2, 0), n=9, paint=BC, rings=2); k.cyl(0.5, 1.0, 1.0, (0, 1.2, 1.6), n=9, paint=GLO); k.ball(2.5, (0, 1.2, 2.7), scale=(1, 1, 0.42), paint=BC, sub=3); k.cyl(2.3, 1.0, 0.3, (0, 1.2, 2.5), n=12, paint=GLO); [k.ball(k.u(0.16, 0.34), (x * 0.8, 1.2 + y * 0.8, 3.45), scale=(1, 1, 0.35), paint=G('#90e0ff', 0.4)) for x, y, _ in around(7, 1.7)]
    [k.tube([(x * 0.4, 1.2 + y * 0.4, 0.8), (x, 1.2 + y, 0.35), (x * 1.5, 1.2 + y * 1.5, 0)], [0.24, 0.16, 0.04], BC, n=5) for x, y, _ in around(6, 1.1)]
    for x, y, r in ((-2.4, -1.4, 0.8), (-0.6, -2.3, 0.6), (1.2, -1.8, 0.95), (2.9, -0.8, 0.65), (-3.3, 0.5, 0.6), (0.4, -3.2, 0.4)): k.ball(r, (x, y, 0.05), scale=(1.15, 1.05, 0.72), paint=SL, sub=2, jitter=0.08); k.ball(r * 0.3, (x - r * 0.25, y - r * 0.4, r * 0.5), paint=G('#d0ff80', 0.6)); k.disc(r * 1.5, (x, y, 0.07 + r * 0.05), n=11, paint=P('#4a8a1c', soft=True))
    k.tube([(-4.4, 2.6, 0), (-4.2, 2.4, 3.4), (-2.0, 2.2, 5.6), (1.0, 2.0, 5.4), (3.4, 2.2, 4.6), (4.4, 2.8, 0)], [0.4, 0.3, 0.24, 0.24, 0.28, 0.42], PD, n=7)
    for x, z, s in ((-2.6, 4.5, 1.0), (2.3, 3.9, 1.15), (3.3, 3.5, 0.8)): k.ball(0.8 * s, (x, 2.1, z), scale=(0.85, 0.85, 1.25), paint=PD, sub=2); [k.ball(0.27 * s, (x + a * 0.62 * s, 2.1 - abs(b) * 0.62 * s, z + c * s), scale=(1, 0.6, 1.2), paint=AM) for a, b, c in ((-0.7, 0.7, 0.35), (0.1, 1, 0.0), (0.75, 0.65, 0.3), (-0.55, 0.8, -0.5), (0.5, 0.85, -0.55))]
    [k.tube([(x, 2.1, z), (x + 0.1, 2.0, z - L * 0.5), (x, 2.05, z - L)], [0.12, 0.08, 0.01], P('#6a7a28', top='#98a040', soft=True), n=4) for x, z, L in ((-3.6, 4.4, 2.0), (-1.5, 5.6, 1.6), (-0.6, 5.5, 2.0), (0.7, 5.4, 1.5), (1.5, 5.2, 1.9))]
    k.lamp(0, -1, 9, '#a8ff50'); k.lamp(0, 2, 7, '#60c0ff')

# ==== Blackrock Depths ====
@remake
def brd_vault(k):  # the Black Vault: two war golems stood down either side of a wall of strongboxes
    S = P('#54524c', top='#85827a', up=0.3); GI = P('#2e211c', top='#54392f', up=0.35, var='#46281c')
    k.dais(9.4, 3.4, 0.3, 0, 2.2, DI, 1); k.box((9.2, 1.0, 4.8), (0, 3.2, 0.2), paint=DI); k.box((9.5, 1.3, 0.4), (0, 3.2, 4.8), paint=DD); [k.box((0.7, 1.4, 5.0), (s * 4.5, 3.1, 0.2), paint=DD, taper=0.92) for s in (-1, 1)]; k.box((8.2, 0.1, 0.4), (0, 2.68, 4.2), paint=DG); [k.box((0.5, 0.12, 0.5), (-3.6 + i * 0.9, 2.66, 4.15), rot=(0, 45, 0), paint=DD) for i in range(9)]
    for i in range(6):
        for j in range(3):
            x, z = -2.75 + i * 1.1, 0.5 + j * 1.2; k.box((1.0, 0.16, 1.08), (x, 2.66, z), paint=S if (i, j) != (3, 1) else GOLD); k.box((0.76, 0.1, 0.82), (x, 2.57, z + 0.13), paint=tone(S, 0.85)); k.box((0.34, 0.1, 0.34), (x, 2.5, z + 0.3), rot=(0, 45, 0), paint=S); k.ball(0.07, (x + 0.3, 2.5, z + 0.54), paint=BRASS)
    for s in (-1, 1):
        m = k.mark()
        for q in (-1, 1): k.box((0.95, 1.2, 0.45), (q * 0.6, -0.1, 0), paint=GI); k.cyl(0.5, 0.36, 0.95, (q * 0.6, 0, 0.4), n=8, paint=GI); k.cyl(0.52, 0.52, 0.16, (q * 0.6, 0, 0.8), n=8, paint=BRASS)
        k.box((1.5, 1.0, 0.6), (0, 0, 1.3), paint=GI); k.box((1.8, 1.25, 1.3), (0, 0, 1.8), paint=GI, taper=1.25); k.cyl(0.42, 0.42, 0.16, (0, -0.7, 2.45), rot=(90, 0, 0), n=10, paint=BRASS); k.cyl(0.3, 0.3, 0.18, (0, -0.72, 2.45), rot=(90, 0, 0), n=10, paint=LAVA); k.box((0.75, 0.75, 0.6), (0, -0.25, 3.0), paint=GI, taper=0.8); k.box((0.5, 0.06, 0.1), (0, -0.62, 3.28), paint=LAVA2)
        for q in (-1, 1): k.ball(0.62, (q * 1.35, 0, 2.95), scale=(1.1, 1, 0.85), paint=GI, sub=2); [k.cyl(0.13, 0.02, 0.4, (q * 1.4 + e * 0.3, 0, 3.4), n=5, paint=IRON) for e in (-1, 0, 1)]; k.cyl(0.32, 0.4, 1.0, (q * 1.6, -0.1, 1.75), n=8, paint=GI); k.cyl(0.46, 0.46, 0.18, (q * 1.6, -0.1, 1.85), n=8, paint=BRASS); k.box((0.75, 0.8, 0.75), (q * 1.6, -0.25, 1.0), paint=GI, taper=1.1); [k.box((0.18, 0.3, 0.4), (q * 1.6 + e * 0.24, -0.45, 0.7), paint=IRON) for e in (-1, 0, 1)]
        k.group(m, (s * 2.7, 0.4, 0.05), (0, 0, s * -8), 1.05)
    k.chest(0, 0.6, DD, GOLD, open_=True, s=1.15); [k.ball(0.1, (k.u(-0.9, 0.9), -0.3 + k.u(-0.3, 0.3), 0.08), paint=GOLD) for _ in range(9)]; [k.brazier(s * 4.4, -1.2, DD) for s in (-1, 1)]; k.lamp(0, 0, 8, '#ffc070')
@remake
def brd_works(k):  # the Mold Foundry: a dwarf's great stone face, molten metal running from his mouth down a chute to the moulds
    RK = P('#5a2c22', top='#8c4a38', up=0.3, var='#442018'); k.dais(8.0, 4.4, 0.4, 0, 1.6, DI, 1); k.box((7.4, 1.4, 4.9), (0, 3.2, 0.2), paint=DI, taper=0.96); k.box((7.6, 1.6, 0.4), (0, 3.2, 5.0), paint=DD); [k.box((0.55, 0.1, 0.55), (-3.0 + i * 1.0, 2.36, 5.0), rot=(0, 45, 0), paint=DG) for i in range(7)]
    k.box((3.2, 1.4, 2.4), (0, 2.4, 3.2), paint=RK, taper=0.85); k.box((3.3, 0.6, 0.55), (0, 1.7, 4.4), paint=tone(RK, 0.85)); k.ball(0.5, (0, 1.45, 3.9), scale=(0.8, 1.1, 1.25), paint=RK, sub=2)
    for s in (-1, 1): k.ball(0.2, (s * 0.75, 1.62, 4.25), scale=(1.3, 0.5, 0.7), paint=LAVA2); k.ball(0.6, (s * 1.1, 1.9, 3.7), paint=RK, sub=2); k.tube([(s * 0.35, 1.4, 3.35), (s * 1.1, 1.3, 3.0), (s * 1.5, 1.4, 2.0), (s * 1.3, 1.5, 0.9)], [0.34, 0.42, 0.36, 0.16], tone(RK, 0.8), n=6); k.box((0.5, 0.7, 1.4), (s * 1.8, 2.3, 3.4), paint=DD)
    k.box((1.35, 0.5, 1.1), (0, 1.75, 2.35), paint=BLACK); k.tube([(0, 1.7, 3.0), (0, 1.1, 2.8), (0, 0.3, 1.5), (0, -0.4, 0.95)], [0.4, 0.42, 0.36, 0.36], LAVA2, n=7, flat=(1.2, 0.5)); [k.box((0.2, 2.6, 0.5), (s * 0.55, 0.2, 1.35), rot=(-38, 0, 0), paint=IRON) for s in (-1, 1)]
    k.box((1.9, 1.7, 0.75), (0, -1.0, 0.1), paint=IRON, taper=1.12); k.box((1.65, 1.45, 0.06), (0, -1.0, 0.84), paint=LAVA)
    for s in (-1, 1): k.box((1.7, 0.5, 0.4), (s * 1.6, -1.0, 0), paint=IRON); k.box((1.6, 0.26, 0.05), (s * 1.6, -1.0, 0.4), paint=LAVA); k.box((1.5, 2.2, 0.45), (s * 3.1, -1.1, 0), paint=IRON); [k.box((1.0, 0.36, 0.05), (s * 3.1, -1.8 + i * 0.7, 0.45), paint=LAVA if i != 1 else LAVA2) for i in range(3)]; k.tube([(s * 3.2, 1.2, 0.4), (s * 3.2, 1.2, 3.6), (s * 2.5, 0.6, 3.9)], 0.09, IRON, n=5); k.chain((s * 2.5, 0.6, 3.9), (s * 2.5, 0.6, 2.7), IRON, 0.06); k.box((0.6, 0.5, 0.7), (s * 2.5, 0.6, 2.0), paint=GP)
    k.lamp(0, -1, 10, '#ff7a28'); k.lamp(0, 1.4, 8, '#ff4a20')

# ==== Blackrock Spire: the Hall of Binding ====
@remake
def ubrs_binding(k):  # a ramped mound of dark stone, a violet fire bound on its top, chains from it to four posts
    F_ = G('#ff50c0', 0.6); F2 = G('#ffb0f0', 0.75); k.box((7.4, 5.4, 0.4), (0, 0.6, 0), paint=UD); k.box((6.2, 4.4, 1.9), (0, 0.9, 0.3), paint=UB, taper=0.72); k.box((4.6, 3.3, 0.3), (0, 0.9, 2.15), paint=UD); k.box((2.4, 1.9, 0.35), (0, 0.9, 2.45), paint=UB)
    k.box((2.4, 4.0, 0.35), (0, -1.6, 0.85), rot=(33, 0, 0), paint=tone(UB, 1.15)); [k.box((0.35, 4.1, 0.55), (s * 1.3, -1.6, 0.85), rot=(33, 0, 0), paint=UD) for s in (-1, 1)]; [k.box((2.2, 0.12, 0.08), (0, -2.8 + i * 0.5, 0.3 + i * 0.325), rot=(33, 0, 0), paint=UD) for i in range(6)]
    k.cyl(0.9, 1.15, 0.4, (0, 0.9, 2.8), n=8, paint=IRON); [k.flame(x, 0.9 + y, 3.1, s, F_, F2) for x, y, s in ((0, 0, 0.62), (-0.42, -0.2, 0.42), (0.42, 0.1, 0.45), (0.1, -0.45, 0.32))]; [k.box((0.5, 0.1, 0.5), (-2.0 + i * 1.33, -1.42, 0.9), rot=(-10, 45, 0), paint=DG) for i in range(4) if i in (0, 3)]
    for x in (-3.7, 3.7):
        for y in (-1.7, 3.0): k.box((1.0, 1.0, 0.4), (x, y, 0), paint=UB); k.box((0.75, 0.75, 2.8), (x, y, 0.3), paint=UD, taper=0.75); k.cyl(0.4, 0.05, 0.7, (x, y, 3.1), rot=(0, 0, 45), n=4, paint=IRON); k.chain((x, y, 2.7), (x * 0.24, 0.9 + (y - 0.9) * 0.25, 3.0), IRON, 0.1, 0.35)
    k.lamp(0, -0.6, 11, '#ff70d0')

# ==== Dire Maul: the Capital Gardens' pylons ====
def pylon(k, trees=True):  # a block of blue-white crystal afloat over a broken drum of pale stone, dead trees and glowing caps about it
    CP = P('#8a80b0', top='#e0b8e8', smooth=True); DT = P('#2e2824', top='#4c443c')
    k.disc(2.6, (0, 0, 0.03), n=14, paint=P('#3c4224', top='#565c34', soft=True)); k.cyl(1.35, 1.25, 0.4, (0, 0, 0), n=10, paint=HB); k.cyl(1.0, 0.9, 1.0, (0, 0, 0.4), n=10, paint=HB); k.cyl(1.2, 1.2, 0.25, (0, 0, 1.4), n=10, paint=tone(HB, 1.12)); k.cyl(0.85, 0.6, 0.3, (0, 0, 1.65), n=8, paint=HBD, jitter=0.1)
    for x, y, r, h, z in ((0, 0, 0.95, 4.2, 1.9), (-0.55, 0.1, 0.5, 2.6, 2.3), (0.55, -0.05, 0.55, 2.9, 2.1), (0.05, -0.5, 0.45, 2.2, 2.0)): k.cyl(r * 0.45, r, h * 0.3, (x, y, z), n=6, paint=ARG); k.cyl(r, r * 0.85, h * 0.4, (x, y, z + h * 0.3), n=6, paint=G('#b8e0ff', 0.6)); k.cyl(r * 0.85, 0.06, h * 0.3, (x, y, z + h * 0.7), n=6, paint=ARG)
    for x, y, s in ((-1.7, -1.1, 0.7), (-1.1, -1.7, 0.5), (1.3, -1.5, 0.75), (1.95, -0.7, 0.5), (-2.1, -0.2, 0.45)): k.cyl(0.13 * s, 0.17 * s, 0.6 * s, (x, y, 0), n=6, paint=PEARL); k.ball(0.5 * s, (x, y, 0.65 * s), scale=(1, 1, 0.62), paint=CP, sub=2); k.cyl(0.42 * s, 0.2 * s, 0.1, (x, y, 0.52 * s), n=8, paint=ARG)
    if trees: k.tree(3.4, 0.2, DT, 6, x=-1.9, y=1.5, roots=4); k.tree(3.0, 0.18, DT, 6, x=2.0, y=1.4, roots=4)
    k.lamp(0, 0, 11, '#98c8ff')
@remake
def dmw_pylon(k): pylon(k)
@remake
def dmw_pylon_b(k):  # (between two arches of the garden wall)
    pylon(k, False); k.arch(-3.2, 1.7, 2.4, 4.2, HB, HBD, 0.6); k.arch(3.2, 1.7, 2.4, 4.2, HB, HBD, 0.6); [k.vines(3, 0.2, 0.9, 3.8, P('#2a4a1e', top='#4a6e2c'), s * 3.2, 1.4) for s in (-1, 1)]
@remake
def dmw_pylon_c(k):  # (between two of the gold dancers on their blocks)
    pylon(k); GN = P('#8a5c14', top='#d8a030', up=0.4)
    for s in (-1, 1): k.box((1.5, 1.4, 1.1), (s * 3.8, -0.4, 0), paint=HB, taper=0.9); k.box((1.65, 1.55, 0.25), (s * 3.8, -0.4, 1.05), paint=HBD); m = k.mark(); k.tube([(0, 0, 0), (0.12, 0, 0.7), (-0.05, 0, 1.4), (0, 0, 2.0)], [0.2, 0.26, 0.2, 0.26], GN, n=7); k.ball(0.2, (0.05, 0, 2.4), paint=GN); k.tube([(0.2, 0, 1.9), (0.5, 0, 2.5), (0.35, 0, 3.4)], [0.1, 0.08, 0.02], GN, n=5); k.tube([(-0.2, 0, 1.9), (-0.6, -0.1, 1.6), (-0.4, -0.2, 1.2)], [0.1, 0.08, 0.06], GN, n=5); k.cyl(0.5, 0.2, 0.9, (0.05, 0, 0), n=7, paint=GN); k.group(m, (s * 3.8, -0.4, 1.3), (0, 0, s * -15), 1.1)

# ==== Stratholme: the ziggurats ====
def zigg(k, deco):  # ribbed walls leaning in like a shut fist, a steep stair to a lit door, great claws curling over an orb of violet fire
    ZG = P('#36402a', top='#647a3c', var='#2a2e22'); OR = G('#9a40ff', 0.55)
    k.cyl(4.5, 4.2, 0.6, (0, 1.0, 0), n=8, paint=ZD); k.cyl(3.9, 2.5, 3.0, (0, 1.0, 0.5), n=8, paint=ZIG, rings=2); k.cyl(2.7, 2.7, 0.3, (0, 1.0, 3.4), n=8, paint=ZD); k.cyl(2.4, 1.9, 0.9, (0, 1.0, 3.7), n=8, paint=ZIG); k.cyl(1.9, 1.6, 0.3, (0, 1.0, 4.58), n=8, paint=ZD); k.disc(0.9, (0, 1.0, 4.9), n=8, paint=SCG_)
    for x, y, a in around(8, 1, math.pi / 8): k.tube([(x * 4.3, 1.0 + y * 4.0, 0), (x * 3.8, 1.0 + y * 3.6, 1.6), (x * 2.7, 1.0 + y * 2.6, 3.6), (x * 2.6, 1.0 + y * 2.5, 4.4)], [0.42, 0.38, 0.3, 0.06], ZG, n=5)
    for x, y, a in around(4, 1, math.pi / 4): k.tube([(x * 2.0, 1.0 + y * 1.9, 4.0), (x * 3.0, 1.0 + y * 2.8, 5.2), (x * 3.1, 1.0 + y * 2.9, 6.5), (x * 2.1, 1.0 + y * 2.0, 7.4), (x * 1.3, 1.0 + y * 1.2, 7.3)], [0.42, 0.42, 0.36, 0.24, 0.03], ZG, n=6); [k.tube([(x * r, 1.0 + y * r * 0.95, z), (x * (r + 0.6), 1.0 + y * (r + 0.6) * 0.95, z + 0.35)], [0.16, 0.01], ZD, n=4) for r, z in ((3.1, 5.6), (2.9, 6.6))]
    k.ball(0.85, (0, 1.0, 6.3), paint=OR, sub=2); k.tube([(math.cos(i * 0.628) * 1.0, 1.0 + math.sin(i * 0.628) * 0.5, 6.3 + math.sin(i * 0.628) * 0.8) for i in range(11)], 0.05, G('#e0b0ff', 0.7), n=4)
    k.stairs(1.9, 7, 0, -4.4, ZIG, 0.24, 0.32); [k.box((0.5, 2.7, 0.7), (s * 1.2, -3.4, 0.45), rot=(34, 0, 0), paint=ZD) for s in (-1, 1)]; k.box((2.6, 1.0, 2.8), (0, -1.9, 1.2), paint=ZD, taper=0.85); k.box((1.2, 0.2, 1.7), (0, -2.42, 1.65), paint=SCG_); k.arch(0, -2.4, 1.5, 2.2, ZIG, ZG, 0.34, z=1.65, pointed=True); k.skull(0, -2.7, 3.9, 1.7, eyes=SCG_)
    for s in (-1, 1): k.tube([(s * 1.3, -2.4, 3.6), (s * 2.0, -2.9, 2.6), (s * 1.8, -3.4, 1.2)], [0.3, 0.26, 0.05], ZG, n=5)
    deco(k); k.lamp(0, -3, 10, '#a0ff60'); k.lamp(0, 1.0, 9, '#b070ff')
SCG_ = G('#80ff60', 0.45); FRZ = G('#80d0ff', 0.4)
@remake
def std_nerub(k): zigg(k, lambda k: ([k.web((s * 3.6, -1.6, 3.2), (s * 5.0, -3.8, 0.1), (s * 2.2, -4.2, 0.1), 5) for s in (-1, 1)], [k.cocoon(s * 3.7, -3.4, 1.9) for s in (-1, 1)], k.eggs(5, 0.8, P('#a8a890', top='#dcdcc4', smooth=True), 2.7, -4.6)))
@remake
def std_anastari(k): zigg(k, lambda k: [(k.statue(s * 3.4, -3.4, 3.0, ZIG, BONE, robe=True, hood=True, weapon=None, plinth=0.7), k.banner(s * 2.1, -3.2, 3.6, 0.9, P('#3a2a5a', top='#5e4690', soft=True), IRON, mark=BONE, torn=True)) for s in (-1, 1)])
@remake
def std_maleki(k): zigg(k, lambda k: [(k.crystal(s * 3.2, -3.4, 2.4, 0.42, FRZ, lean=s * 10), k.crystal(s * 4.0, -3.0, 1.6, 0.32, P('#5aa0d0', top='#b0e4ff', dark=0.9), lean=s * 20), k.brazier(s * 2.1, -4.2, fire=FRZ, fire2=FROST, colour='#90d8ff')) for s in (-1, 1)])

# ==== Zul'Farrak: the great stair ====
@remake
def zf_stair(k):  # storeys of pale stone, each lipped and flared at its corners, one straight stair, the troll shrine flat on top
    S = P('#6c6450', top='#968c70', var='#565444'); L = P('#7c7258', top='#a89e80'); D = P('#46443a', top='#686450'); z = 0
    for i, (w, d) in enumerate(((12.4, 9.8), (10.2, 7.8), (8.0, 5.9), (6.0, 4.3))):
        k.box((w, d, 1.15), (0, 1.4, z), paint=S, taper=0.94); k.box((w * 0.98, d * 0.98, 0.32), (0, 1.4, z + 1.05), paint=L, taper=1.03); [k.box((1.0, 0.1, 0.5), (-w / 2 + 1.0 + j * (w - 2) / 5, 1.4 - d / 2 + 0.02, z + 0.32), paint=D) for j in range(6) if abs(-w / 2 + 1.0 + j * (w - 2) / 5) > 2.2]
        for s in (-1, 1): k.box((1.1, 1.1, 0.55), (s * (w / 2 - 0.25), 1.4 - d / 2 + 0.3, z + 1.2), rot=(0, s * 12, 0), paint=L, taper=0.8)
        z += 1.3
    for i in range(13): k.box((2.5, 0.42, 0.4 * (i + 1)), (0, -4.7 + i * 0.36, 0), paint=S if i % 2 else L)
    for s in (-1, 1): k.box((0.6, 6.4, 0.8), (s * 1.6, -2.3, 2.55), rot=(47.5, 0, 0), paint=S); k.box((1.1, 1.1, 1.4), (s * 1.6, -4.7, 0), paint=S); k.box((1.3, 1.3, 0.25), (s * 1.6, -4.7, 1.35), paint=L); k.brazier(s * 1.6, -4.7, D, 0.3, 0.45, legs=False, z=1.6)
    for s in (-1, 1): [k.box((0.9, 0.9, 1.5), (s * 1.9, y, z), paint=S, taper=0.85) for y in (0.4, 2.6)]
    k.box((3.0, 2.0, 1.4), (0, 1.8, z), paint=D); k.box((1.1, 0.2, 1.2), (0, 0.75, z), paint=BLACK); k.box((5.4, 3.8, 0.4), (0, 1.5, z + 1.45), paint=L, taper=1.05); k.box((4.0, 2.8, 0.45), (0, 1.5, z + 1.85), paint=S)
    for s in (-1, 1): k.tube([(s * 2.0, 1.5, z + 2.1), (s * 3.0, 1.3, z + 2.3), (s * 3.3, 1.1, z + 2.9)], [0.4, 0.3, 0.05], L, n=5); k.ball(0.2, (s * 0.8, 0.08, z + 2.1), paint=P('#1e7a78', top='#3ac0b0')); k.cage(s * 3.6, -2.6, 1.7, 1.4, 1.9, z=1.35)
    k.box((1.4, 0.4, 0.5), (0, 0.1, z + 1.85), paint=L, taper=0.7); [k.skull(x, y, 0, 0.8) for x, y in ((2.8, -4.4), (-2.9, -4.1))]; k.lamp(0, -4, 9, '#ffb868'); k.lamp(0, 0.4, 8, '#ffc070')

# ==== The Temple of Atal'Hakkar: the Pit of Sacrifice ====
@remake
def st_pit(k):  # an eight-sided floor of mossed gold stone about a black well, the carved altar-wall behind it, one tall candle
    GY = P('#5c5c34', top='#8c8a50', var='#3e5236'); k.cyl(5.7, 5.7, 0.3, (0, -0.4, 0), n=8, paint=TD); k.cyl(5.5, 5.5, 0.04, (0, -0.4, 0.3), n=8, paint=GY)
    for r, w in ((4.6, 0.1), (3.2, 0.12), (1.9, 0.09)): k.hoop(r, w, TD, y=-0.4, z=0.36, n=8)
    [k.box((0.1, 3.5, 0.03), (x, -0.4 + y, 0.34), rot=(0, 0, a), paint=TD) for x, y, a in around(8, 3.5, math.pi / 8)]; k.hoop(1.45, 0.3, tone(GY, 0.7), y=-0.4, z=0.4, n=16); k.disc(1.2, (0, -0.4, 0.42), n=16, paint=BLACK); [k.box((0.42, 0.5, 0.16), (x, -0.4 + y, 0.33), rot=(0, 0, a), paint=TS) for x, y, a in around(12, 1.55)]
    k.box((5.0, 1.2, 0.6), (0, 4.0, 0), paint=TD); k.box((4.4, 0.9, 3.6), (0, 4.1, 0.5), paint=TS); k.box((3.4, 0.14, 2.6), (0, 3.6, 0.95), paint=P('#5a5a30', top='#8a8648')); k.box((4.8, 1.15, 0.45), (0, 4.1, 4.1), paint=TD, taper=1.06); k.box((3.4, 0.9, 0.5), (0, 4.1, 4.55), paint=TS)
    for i in range(5):
        for j in range(4): k.box((0.44, 0.1, 0.42), (-1.3 + i * 0.65, 3.5, 1.1 + j * 0.62), rot=(0, 45 if (i + j) % 2 else 0, 0), paint=P('#7a6e30', top='#b0a04c') if (i + j) % 2 else TD)
    for s in (-1, 1): k.box((0.9, 0.9, 4.4), (s * 2.6, 3.9, 0), paint=TD, taper=0.88); k.skull(s * 2.6, 3.3, 3.2, 1.0, TS, eyes=G('#40e090', 0.42)); k.brazier(s * 3.7, 2.6, TD, fire=FIRE)
    k.cyl(0.35, 0.3, 0.3, (0, 2.6, 0.33), n=8, paint=GOLD); k.cyl(0.16, 0.13, 1.7, (0, 2.6, 0.6), n=7, paint=WAX); k.flame(0, 2.6, 2.3, 0.22, FIRE2); k.vines(7, 1.0, 2.4, 4.4, P('#2c4a24', top='#4a6e34'), 0, 3.7)
    for x, y in ((-3.6, -0.6), (3.4, -1.8), (-1.6, -3.6)): k.bones(5, 0.7, x, y + 0.0, h=0.7)
    k.lamp(0, -0.6, 9, '#ffe890')

# ==== the old world's raids ====
from dg_raids import MRD, MR, MRO
from dg_raids_south import ZS, ZD, ZB, TEAL, TIM, VINE, LEAF as ZLEAF, OCH, BLUD, BLOOD, QD, QS, QC, QSA, OBE, OBG, FLS, FLD, PIT, TS as TQ, TSD as TQD, VBR, ORG, TSAND, stair, mask, spiral, drape, post, bamboo, cobra
GSTONE = P('#5e5234', top='#867850', blotch=0.4, var='#4c5c34', freq=0.9); GSTONE_D = P('#3e3522', top='#5c5034', blotch=0.35); TEAL_D = P('#0f4a46', top='#23786c', dark=0.7, blotch=0.4, var='#3c3a22', freq=1.6); LEDGE = P('#54432a', top='#7e6844', blotch=0.35)
def storey(k, w, d, h, z=0, y=0, batter=0.88, ledge=True, eave=0.35):
    """One storey of a Gurubashi temple: walls of squared blocks leaning in, a teal band under a timber ledge."""
    k.box((w, d, h), (0, y, z), paint=GSTONE, taper=batter)
    n = max(3, round(h / 0.62))
    for j in range(n):  # the courses of blocks, on the front and the two sides that show
        zz = z + h * (j + 0.08) / n; q = 1 - (1 - batter) * (j + 0.5) / n; m = max(3, round(w / 1.05))
        for i in range(m): x = (i + 0.5 + (0.24 if j % 2 else -0.24)) / m - 0.5; k.box((w / m * 0.86, 0.12, h / n * 0.82), (x * w * q * 0.94, y - d / 2 * q - 0.01, zz), paint=GSTONE if (i * 3 + j) % 4 else GSTONE_D, jitter=0.02)
        for s in (-1, 1):
            c = max(2, round(d / 1.2))
            for i in range(c): k.box((0.12, d / c * 0.84, h / n * 0.82), (s * (w / 2 * q + 0.01), y + ((i + 0.5) / c - 0.5) * d * q * 0.94, zz), paint=GSTONE if (i + j) % 3 else GSTONE_D, jitter=0.02)
    if not ledge: return
    W, D = w * batter + eave * 2, d * batter + eave * 2
    k.box((W - 0.2, D - 0.2, 0.34), (0, y, z + h - 0.12), paint=TEAL_D)
    for i in range(max(4, round(W / 0.95))): x = (i + 0.5) / max(4, round(W / 0.95)) - 0.5; k.box((0.34, 0.05, 0.16), (x * (W - 0.4), y - D / 2 + 0.07, z + h - 0.03), rot=(0, 28 if i % 2 else -28, 0), paint=TEAL)
    k.box((W + 0.1, D + 0.1, 0.24), (0, y, z + h + 0.2), paint=LEDGE)
    for x in (-W / 2, W / 2):
        for yy in (y - D / 2, y + D / 2): k.box((0.42, 0.42, 0.5), (x, yy, z + h + 0.12), paint=ZB, jitter=0.04)
def props(k, xs, y, z, h):  # the timbers a ledge rests on, braced
    for x in xs: k.box((0.3, 0.3, h), (x, y, z), paint=TIM, jitter=0.04); [k.tube([(x, y, z + h - 0.75), (x + s * 0.5, y, z + h - 0.05)], 0.09, TIM, n=4) for s in (-1, 1)]
def flight(k, x, y0, y1, h, w=1.7, z=0):  # a long flight with a heavy rail each side, blocks along it
    n = max(5, round(h / 0.36))
    for i in range(n): k.box((w, (y1 - y0) / n + 0.04, h * (i + 1) / n), (x, y0 + (y1 - y0) * (i + 0.5) / n, z), paint=GSTONE if i % 2 else GSTONE_D)
    for s in (-1, 1):
        X = x + s * (w / 2 + 0.18); k.tube([(X, y0 - 0.15, z + 0.35), (X, y1, z + h + 0.35)], 0.2, LEDGE, n=4)
        for t in (0.0, 0.34, 0.67, 1.0): k.box((0.42, 0.42, 0.6), (X, y0 + (y1 - y0) * t, z + h * t + 0.12), paint=ZB, jitter=0.05)
@remake
def zg_altar(k):  # the Altar of the Blood God: a broad battered base with a skull-lined terrace, the stepped tower and its mask, red siphon horns
    k.dais(9.6, 7.0, 0.3, 0, 0.5, GSTONE_D, 1); storey(k, 9.0, 5.4, 1.9, 0.3, 1.1, 0.9); props(k, (-4.1, 4.1), -1.75, 0.3, 1.8)
    storey(k, 5.6, 3.2, 1.3, 2.7, 1.9, 0.92); storey(k, 3.4, 2.2, 1.1, 4.4, 2.1, 0.92); k.box((1.7, 1.3, 1.5), (0, 2.1, 5.9), paint=GSTONE, taper=0.86); k.box((1.9, 1.5, 0.3), (0, 2.1, 7.3), paint=TEAL_D); k.box((2.1, 1.7, 0.26), (0, 2.1, 7.6), paint=LEDGE)
    mask(k, 0, 1.35, 5.85, 0.9, OCH); flight(k, 0, -3.1, -1.2, 2.3); [k.box((0.55, 0.06, 1.7), (s * 1.75, -1.62, 0.45), paint=BLUD) for s in (-1, 1)]; k.box((1.2, 0.1, 0.5), (0, 0.1, 2.75), paint=BLUD)
    for s in (-1, 1):
        for i in range(5): k.skull(s * (1.5 + i * 0.56), -1.25, 2.55, 0.62, rot=s * -4)
        for i in range(4): k.skull(s * (0.55 + i * 0.55), 0.25, 4.25, 0.5)
        for q, (dx, h) in enumerate(((0, 2.6), (0.55, 2.0))): k.tube([(s * (3.6 + dx), 0.1 - q * 0.5, 2.6), (s * (4.7 + dx), -0.2 - q * 0.5, 2.7 + h * 0.4), (s * (4.6 + dx), -0.4 - q * 0.5, 2.6 + h * 0.85), (s * (3.7 + dx), -0.5 - q * 0.5, 2.6 + h)], [0.3, 0.26, 0.17, 0.03], P('#7a1016', top='#c42a26', smooth=True), n=7)
        k.cyl(0.85, 1.05, 0.45, (s * 3.4, -2.6, 0), n=8, paint=GSTONE_D); k.disc(0.8, (s * 3.4, -2.6, 0.46), paint=BLOOD, n=8); bamboo(k, s * 4.9, 2.9, 5, 4.2)
    drape(k, -3.2, -1.5, 2.2, 1.5); drape(k, 2.7, -1.5, 2.2, 1.3); k.lamp(0, -2, 10, '#ff8a60')
@remake
def zg_panther(k):  # the Temple of Bethekk: storeys leaning in, teal under every ledge, the long railed stair up one side to a hipped roof
    k.dais(8.6, 6.8, 0.25, 0, 0.6, GSTONE_D, 1); storey(k, 8.0, 5.2, 1.8, 0.25, 1.1, 0.9); props(k, (-3.75, -1.6), -1.7, 0.25, 1.75)
    storey(k, 5.8, 3.6, 1.5, 2.5, 1.5, 0.9); props(k, (-2.7, -0.5), -0.45, 2.45, 1.5); k.box((3.6, 2.2, 0.9), (-0.2, 1.7, 4.4), paint=GSTONE_D); k.box((0.9, 0.12, 0.7), (0.6, 0.56, 4.45), paint=BLACK)
    k.box((4.9, 3.2, 0.34), (-0.2, 1.7, 5.3), paint=TEAL_D); k.box((5.2, 3.5, 0.24), (-0.2, 1.7, 5.6), paint=LEDGE); k.box((4.9, 3.2, 1.0), (-0.2, 1.7, 5.84), paint=GSTONE, taper=0.6)
    for x, y, r in ((-1.6, 0.42, 26), (0.2, 0.36, -22), (1.2, 0.46, 30)): k.box((0.95, 0.08, 0.5), (x, y, 6.0), rot=(-36, r, 0), paint=TEAL)
    k.box((3.0, 1.95, 0.3), (-0.2, 1.7, 6.8), paint=TEAL_D); k.box((3.2, 2.15, 0.22), (-0.2, 1.7, 7.05), paint=LEDGE); flight(k, 1.75, -3.3, 0.0, 4.2, 1.5)
    PAN = P('#1c1c26', top='#3e3e50', blotch=0.2)
    from dg_raids_south import cat
    k.box((1.7, 1.8, 0.6), (-1.6, -2.5, 0), paint=GSTONE_D); cat(k, -1.6, -2.5, 0.6, 0.95, PAN); [k.brazier(x, -2.9, GSTONE_D, h=1.0) for x in (-3.6, 3.9)]; bamboo(k, 4.3, 2.4, 6, 4.4); bamboo(k, -4.4, 2.9, 5, 3.8); drape(k, -3.4, -1.6, 2.0, 1.4); drape(k, -2.4, -0.4, 3.9, 1.3)
@remake
def zg_madness(k):  # the Edge of Madness: standing stones like shark's teeth, thorned vines thick as trees coiled over them, skull-faced drums, the fire
    SLAB = P('#6e5c3c', top='#9c8860', blotch=0.45, var='#50502e', freq=1.0)
    for x, y, h, w, l in ((0.5, 2.9, 6.4, 2.5, 0), (2.7, 2.5, 4.6, 2.0, 5), (-2.6, 2.6, 5.0, 2.2, -6), (-4.3, 1.4, 3.2, 1.6, -9)):
        m = k.mark(); k.box((w, 0.9, h * 0.62), paint=SLAB, taper=0.86, jitter=0.05); k.box((w * 0.86, 0.8, h * 0.24), (0, 0, h * 0.6), paint=SLAB, taper=0.62); k.box((w * 0.54, 0.6, h * 0.17), (0, 0, h * 0.82), paint=SLAB, taper=0.2)
        for j in range(4): k.box((w * (0.94 - j * 0.05), 0.06, 0.07), (0, -0.46 + j * 0.01, h * (0.12 + j * 0.13)), paint=GSTONE_D)
        k.group(m, (x, y, -0.1), (0, l, 0))
    k.skull(0.5, 2.2, 3.6, 1.5); k.box((0.7, 0.08, 0.8), (0.5, 2.38, 1.7), paint=P('#5a1814', top='#8e3020'))
    for x, y, s in ((-3.0, 0.2, 1.0), (3.9, 0.3, 0.86)):  # the drums, a skull cut in each
        k.cyl(0.95 * s, 0.85 * s, 0.5 * s, (x, y, 0), n=9, paint=GSTONE_D); k.cyl(0.8 * s, 0.86 * s, 1.8 * s, (x, y, 0.5 * s), n=9, paint=SLAB); k.cyl(1.0 * s, 0.9 * s, 0.4 * s, (x, y, 2.3 * s), n=9, paint=LEDGE); k.skull(x, y - 0.62 * s, 0.75 * s, 1.9 * s, P('#7c6a46', top='#ab9668')); [k.cyl(0.1, 0.02, 0.5 * s, (x + math.cos(a) * 0.8 * s, y + math.sin(a) * 0.8 * s, 2.7 * s), n=4, paint=BONE) for a in (0.6, 1.8, 3.4, 4.7, 5.8)]
    V = P('#4a4a2a', top='#767646', smooth=True, blotch=0.3); V2 = P('#3c4226', top='#646a3c', smooth=True, blotch=0.3)
    k.thorn([(5.2, 2.8, -0.2), (4.6, 1.9, 2.6), (3.2, 1.3, 4.6), (1.9, 1.2, 4.3), (1.7, 1.1, 3.2), (2.7, 1.0, 2.8), (3.3, 1.0, 3.6), (2.8, 0.95, 4.2)], 0.5, V, 18); k.thorn([(-1.2, 2.2, -0.2), (-1.7, 1.6, 2.2), (-3.0, 1.2, 3.7), (-4.2, 1.0, 3.2), (-4.1, 0.9, 2.2), (-3.2, 0.8, 2.3), (-3.0, 0.8, 3.0)], 0.42, V2, 15); k.thorn([(4.9, 0.6, -0.3), (4.5, -0.9, 1.0), (3.2, -1.9, 0.9), (1.9, -2.2, -0.3)], 0.4, V, 10); k.thorn([(-4.8, 0.2, -0.3), (-4.4, -1.3, 0.9), (-3.0, -2.1, 0.8), (-2.0, -2.2, -0.3)], 0.34, V2, 9)
    k.cyl(1.1, 1.3, 0.25, (0, -0.8, 0), n=9, paint=GSTONE_D); [k.rock(0.3, (x, y - 0.8, 0.15), paint=SLAB) for x, y, _ in around(8, 0.95)]; [k.flame(x, y - 0.8, 0.3, q) for x, y, q in ((0, 0.1, 0.7), (-0.35, -0.1, 0.45), (0.35, -0.05, 0.5))]; k.flame(0.1, -1.15, 0.3, 0.4, VIOLET, VIOLET); k.lamp(0, -1, 10, '#ffa870')
@remake
def aqr_comb(k):  # the Comb: a hill of pale egg-pods heaped on a spread of red honeycombed flesh
    COMB = P('#7a2e1c', top='#c0603a', smooth=True, blotch=0.5, var='#8a5a24', freq=1.6); EGG_ = P('#c08a5c', top='#f0c898', smooth=True, blotch=0.3, var='#e09060', freq=1.4); TIP = P('#c0481c', top='#f08040', smooth=True)
    k.ball(1, (0, 1.6, 0), scale=(5.6, 3.6, 1.5), paint=COMB, sub=3, jitter=0.05); [k.ball(1, (s * 4.6, 0.6, 0), scale=(1.5, 1.6, 0.8), paint=FLD, sub=2, jitter=0.08) for s in (-1, 1)]
    for i in range(34):  # its cells, dark, over the skirt of it
        a = math.pi + (i * 0.618 % 1) * math.pi; t = 0.12 + (i * 0.414 % 1) * 0.55; c = math.cos(t); k.ball(0.26 + 0.1 * (i % 3), (math.cos(a) * 5.55 * c, 1.6 + math.sin(a) * 3.55 * c, 1.5 * math.sin(t)), scale=(1.2, 1.0, 0.7), paint=PIT if i % 5 else ORG, sub=1)
    rows = ((9, 3.7, 2.2, 0.9, 1.0), (8, 3.1, 1.8, 1.7, 1.05), (6, 2.3, 1.3, 2.5, 1.0), (4, 1.4, 0.7, 3.2, 0.95), (1, 0, 0, 3.8, 1.0))
    for n, rx, ry, z, s in rows:
        for i in range(n):
            a = math.pi * 1.0 + math.pi * (i + 0.5) / n if n > 1 else 0; x, y = math.cos(a) * rx, 2.2 + math.sin(a) * ry; q = s * k.u(0.85, 1.15); m = k.mark()
            k.ball(1, (0, 0, 0.5 * q), scale=(0.56 * q, 0.52 * q, 0.85 * q), paint=EGG_, sub=2); k.cyl(0.3 * q, 0.2 * q, 0.22 * q, (0, 0, 1.18 * q), n=7, paint=TIP); k.disc(0.15 * q, (0, 0, 1.42 * q), n=7, paint=PIT); k.group(m, (x, y, z - 0.35), (-math.sin(a) * 26 if n > 1 else 0, math.cos(a) * 26 if n > 1 else 0, 0))
    for i in range(7): x = -3.6 + i * 1.2; k.tube([(x, 0.0 - (i % 2) * 0.3, 0.7), (x * 1.08, -1.5 - (i % 2) * 0.4, 0.35), (x * 1.15, -2.4 - (i % 3) * 0.3, 0)], [0.4, 0.28, 0.08], COMB, n=6)
    for x, y, s in ((-3.6, -2.0, 0.42), (2.9, -2.3, 0.5), (0.7, -2.6, 0.36)): k.ball(s, (x, y, s * 0.6), scale=(1.3, 1, 0.8), paint=QSA, sub=2)
    for s in (-1, 1): k.tube([(s * 4.9, 2.4, -0.2), (s * 5.3, 2.2, 2.4), (s * 4.4, 1.8, 4.2), (s * 3.2, 1.6, 4.7)], [0.55, 0.42, 0.28, 0.05], FLS, n=7)
    k.lamp(0, -0.5, 11, '#ff9a60')
@remake
def aqt_altar(k):  # the Temple Gates: a long low front under a parapet, the way up its middle, the sun disc in its claws, obelisks behind
    SL = P('#4a3e58', top='#75657e', blotch=0.35, var='#5a4452', freq=0.8); SLD = P('#2e2638', top='#4c4256', blotch=0.3); BLU = P('#27305c', top='#465498', blotch=0.3); BRZ_ = P('#4c3a30', top='#8a6a50', up=0.35)
    def key(x, y, z, s): spiral(k, x, y, z, s, SLD)
    k.box((10.4, 1.5, 1.3), (0, 0.1, 0), paint=SL, taper=0.96); k.box((10.7, 1.8, 0.26), (0, 0.1, 1.3), paint=SLD); k.box((10.0, 2.6, 1.4), (0, 2.0, 0), paint=SLD)
    for s in (-1, 1):
        for i in range(3): X = s * (2.2 + i * 1.35); k.box((0.95, 0.1, 0.72), (X, -0.67, 0.3), paint=SLD); key(X, -0.74, 0.62, 0.42)
        k.box((2.7, 1.9, 1.7), (s * 3.0, 2.3, 1.4), paint=BLU); [k.box((0.34, 0.24, 1.7), (s * (1.9 + i * 0.75), 1.25, 1.4), paint=SL) for i in range(4)]
        k.box((1.1, 1.0, 1.1), (s * 4.3, 0.0, 1.5), paint=SL, taper=0.86); k.box((1.3, 1.2, 0.2), (s * 4.3, 0, 2.6), paint=SLD)  # a winged beast on its block
        k.ball(0.4, (s * 4.3, 0.05, 3.1), scale=(0.8, 1.0, 1.0), paint=SLD, sub=2); k.ball(0.26, (s * 4.3, -0.35, 3.6), scale=(0.8, 1.2, 0.9), paint=SLD); k.cyl(0.1, 0.02, 0.3, (s * 4.3, -0.6, 3.55), rot=(90, 0, 0), n=4, paint=BRZ_)
        for q in (-1, 1): k.tube([(s * 4.3 + q * 0.2, 0.15, 3.2), (s * 4.3 + q * 0.75, 0.2, 3.9), (s * 4.3 + q * 1.05, 0.15, 3.3)], [0.16, 0.3, 0.04], SLD, n=5, flat=(1, 0.35))
        for i in range(4): k.box((0.7, 0.5, 0.36 * (i + 1)), (s * 1.62, 0.3 + i * 0.42, 1.3), paint=SL if i % 2 else SLD)
    for i in range(5): k.box((2.0, 0.45, 0.27 * (i + 1)), (0, -2.6 + i * 0.42, 0), paint=SL if i % 2 else SLD)
    [k.box((0.36, 2.3, 0.7), (s * 1.2, -1.7, 0), rot=(0, 0, 0), paint=SLD) for s in (-1, 1)]; k.box((2.3, 0.2, 1.8), (0, 1.5, 1.35), paint=PIT); k.box((1.7, 0.1, 0.12), (0, 1.36, 3.0), paint=OBG)
    k.box((9.6, 2.6, 0.42), (0, 2.4, 3.1), paint=SLD); k.box((10.0, 2.9, 0.75), (0, 2.4, 3.5), paint=SL, taper=0.97); [key(x, 0.9, 3.86, 0.5) for x in (-3.9, -2.6, -1.3, 1.3, 2.6, 3.9)]; k.box((3.0, 1.9, 0.5), (0, 2.4, 4.25), paint=SLD)
    for x, h, w in ((0, 5.4, 1.1), (-3.2, 3.2, 0.8), (3.2, 3.2, 0.8)):
        y = 3.4 if x == 0 else 2.6; k.box((w * 1.5, w * 1.5, 0.4), (x, y, 4.2), paint=SLD); k.box((w, w, h * 0.8), (x, y, 4.6), paint=BLU, taper=0.72); k.cyl(w * 0.51, 0.02, h * 0.18, (x, y, 4.6 + h * 0.8), rot=(0, 0, 45), n=4, paint=BLU); k.box((w * 1.05, w * 1.05, 0.2), (x, y, 4.6 + h * 0.55), paint=BRZ_); [k.box((w * 0.45, 0.05, 0.1), (x, y - w * (0.5 - 0.02 * j), 4.9 + j * 0.42), rot=(0, (0, 40, -40)[j % 3], 0), paint=OBG) for j in range(int(h / 0.62))]
    k.cyl(0.95, 0.95, 0.24, (0, 2.1, 5.75), rot=(90, 0, 0), n=20, paint=P('#9a4c14', top='#e09040', up=0.2)); k.ball(0.66, (0, 1.86, 5.75), scale=(1, 0.3, 1), paint=ORG, sub=2)
    for s in (-1, 1): k.tube([(s * 0.3, 2.0, 4.6), (s * 1.15, 2.0, 5.0), (s * 1.4, 2.0, 5.9), (s * 0.95, 2.0, 6.7), (s * 0.45, 2.0, 7.0)], [0.2, 0.26, 0.24, 0.16, 0.03], BRZ_, n=6); [k.cyl(0.1, 0.01, 0.45, (s * (1.25 + 0.15 * (j == 1)), 2.0, 5.1 + j * 0.62), rot=(0, s * (70 - j * 24), 0), n=4, paint=BRZ_) for j in range(3)]
    k.lamp(0, -0.5, 11, '#ffa060')
@remake
def mc_ragnaros(k):  # his isle: a dark crescent curling round a pool of lava, slag heaped at its back, lava dripping from above
    AM = P('#3a2016', top='#6a4430', blotch=0.45, var='#4a1c10', freq=1.0, dark=0.5); k.disc(6.4, (0, 0.2, 0.05), n=26, paint=LAVA)
    pts = [(math.cos(a) * (4.3 - 0.42 * (a - 0.2)) * 1.12, math.sin(a) * (4.3 - 0.42 * (a - 0.2)) + 0.3) for a in [0.2 + i * 0.36 for i in range(15)]]
    for i, (x, y) in enumerate(pts): q = 1.85 - 0.075 * i; k.cyl(q * 1.12, q * 0.84, 0.3 + 0.04 * (i % 3), (x, y, 0), n=9, paint=AM if i % 2 else MRO, jitter=0.1); k.disc(q * 0.7, (x, y, 0.34 + 0.04 * (i % 3)), n=8, paint=AM)
    [k.rock(r, (x, y, 0), paint=(MR, MRD, MRO)[i % 3], scale=(1.35, 1, s)) for i, (x, y, r, s) in enumerate(((-3.4, 3.4, 1.7, 0.9), (-1.0, 4.2, 1.5, 0.7), (2.4, 4.0, 1.9, 1.1), (4.6, 2.6, 1.3, 0.8), (-5.0, 1.8, 1.1, 0.8)))]
    for x, y, h, r, l in ((-3.6, 3.9, 5.4, 1.1, -7), (3.4, 4.2, 6.4, 1.3, 6), (0.2, 4.7, 3.6, 0.9, 0)):  # slag stacks with lava running down them
        k.tube([(x, y, -0.2), (x + l * 0.02, y, h * 0.5), (x + l * 0.07, y - 0.1, h)], [r * 1.25, r * 0.75, r * 0.2], MR, n=8); k.tube([(x + l * 0.05, y - r * 0.3, h * 0.8), (x + l * 0.02, y - r * 0.72, h * 0.5), (x, y - r * 1.12, h * 0.18), (x, y - r * 1.5, 0.1)], [0.1, 0.17, 0.2, 0.4], LAVA2, n=5)
    k.cyl(1.15, 0.9, 0.22, (0.1, 0.5, 0.05), n=12, paint=LAVA2); [k.flame(x, y, 0.2, q, FIRE, FIRE2) for x, y, q in ((0.1, 0.6, 0.8), (-0.6, 0.2, 0.55), (0.8, 0.3, 0.6))]
    for x, y, r in ((-2.2, -2.9, 0.4), (3.0, -2.2, 0.35), (4.6, -1.0, 0.45), (-4.7, -0.9, 0.4)): k.ball(r, (x, y, 0.1), scale=(1.2, 1.2, 0.5), paint=LAVA2)
    k.lamp(0, 0, 14, '#ff7020'); k.lamp(0, 3.5, 9, '#ff5010')
