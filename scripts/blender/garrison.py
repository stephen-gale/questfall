# The two sides' town guards, met by the other side in its towns and posts (Steve, 2026-12-25: "include the settlement / landmark and
# have the mobs be the relevant race(s)"; src/engine/garrison.ts, the census docs/rival-towns.md). Each is a player's figure (Hero,
# herokit.py) in what his people's guards wear in WoW:
#
#   guardhuman     Southshore Guard, Stormwind's own: steel over mail, an open helm, the blue and gold tabard, sword and kite shield
#   bowhuman       Menethil Guard, Honor Hold Archer: mail hood, the tabard over leather, a crossbow
#   guarddwarf     Ironforge Mountaineer: a green hood, brown leather, a square hammer and a round wooden shield
#   gundwarf       Bael'dun Rifleman: tan leathers, a flat cap and goggles, a long rifle
#   guardgnome     Gnomeregan's infantry: a riveted breastplate, goggles on a leather cap, a short blade and a cogged shield
#   magegnome      a gnome of Dalaran: violet robe, wide cuffs, a crystal staff
#   guardhighelf   Highvale Ranger: green leather edged in gold, a long curved sword
#   bowhighelf     the same company's archer: a green hood and cape, a recurved bow
#   guardorc       Orgrimmar Grunt: bare arms, red leather harness, one great spiked shoulder a side, fur boots, a war axe
#   shamanorc      Horde far seer: a wolf's pelt over the head, a long hide kilt, beads, a staff with a horned skull
#   guardtauren    Bluffwatcher and Brave: brown hide, spiked shoulders, straps and feathers, a long totemic axe
#   shamantauren   Spiritwalker: a painted hide robe, feathers at the shoulder, a carved totem staff alight
#   guarddeathless Deathguard: a dark violet hood over mail, iron shoulders, sword and coffin-shaped shield
#
#   HEROES=<models branch>/mobs python scripts/blender/garrison.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldtrolls import *
from oldtrolls import FORMS as _T, CORD, shield, hoodcap, sword, boots, vest, pal, tskin, tunic, fringe, collar
from herokit import Hero
_T.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
WOOD, STRAP, SHIELD, FEATHER = 60, 61, 62, 63
ROUND = lambda r, n=18: [(r * math.sin(a), r * math.cos(a)) for a in np.linspace(0, math.tau, n + 1)[:-1]]
KITE = [(-0.3, 0.36), (0.0, 0.42), (0.3, 0.36), (0.31, 0.05), (0.2, -0.28), (0.0, -0.52), (-0.2, -0.28), (-0.31, 0.05)]
COFFIN = [(-0.2, 0.44), (0.2, 0.44), (0.33, 0.14), (0.2, -0.48), (-0.2, -0.48), (-0.33, 0.14)]


def closehood(m, pid, peak=0.1, rim=None):      # a close hood coming to a point over the brow, its cape lying round the shoulders
    hp = m.hp; Z = [-0.24, -0.16, -0.07, 0.02, 0.09, 0.145, 0.19, 0.225, 0.25]; R = [0.222, 0.212, 0.204, 0.2, 0.193, 0.176, 0.14, 0.09, 0.02]; O = [0.62, 0.78, 0.86, 0.84, 0.72, 0.5, 0.2, 0.02, 0.0]; n = 17; vs = []; g = []
    for k in (1.0, 0.86):      # cloth of some thickness, its mouth an arch come to a point
        for z, r, o in zip(Z, R, O):
            for i in range(n):
                a = o + (math.tau - 2 * o) * i / (n - 1); e = max(0, 1 - min(i, n - 1 - i) / 2.2); f = max(0, math.cos(a)); lip = peak * f ** 6 * ss(0.08, 0.2, z) * ss(0.262, 0.225, z)
                vs.append(hp(r * k * math.sin(a), 0.045 - r * k * 1.02 * math.cos(a) - 0.035 * e * (z < 0.2) - lip, z - 0.45 * lip + (0.012 if k == 1 else 0))); g.append(0.75 + 0.25 * e if k == 1 else 0.0)
    h = len(Z); N_ = h * n; fs = [(q * n + i, q * n + i + 1, q * n + n + i + 1, q * n + n + i) for q in range(h - 1) for i in range(n - 1)]; fs += [tuple(v + N_ for v in f[::-1]) for f in fs]
    fs += [f for q in range(h - 1) for a, c_ in ((q * n, 1), (q * n + n - 1, -1)) for f in ((a, a + n, a + n + N_, a + N_)[::c_],)]; m.bits.add([V(v) for v in vs], fs, pid, g, 'head')
    lathe(m, m.HD + V((0, 0.03, -0.12)), V((0, -0.1, 1)), [(0, 0.27), (0.05, 0.26), (0.12, 0.2), (0.17, 0.165), (0.17, 0.14)], pid, 'chest', 18)
    if rim: lathe(m, m.HD + V((0, 0.03, -0.13)), V((0, -0.1, 1)), [(0, 0.262), (-0.01, 0.285), (0.03, 0.285), (0.035, 0.262)], rim, 'chest', 18)
def start(name, race, fig='knight', **q): m = Hero(KK, OUT, name, fig, race, **q); m.w_ = 1.0; return (m, *unpack(m), m.hp)
def feather(m, p, d, L, bone, w=0.07, pid=FEATHER, bend=V((0, 0, -1)), k=0.5): m.tg(p, d, L, w, pid, bone, flat=0.2, rings=6, bend=bend, bendk=k, profile=lambda t: 0.45 + 1.3 * t - 1.7 * t ** 3)
def tunic(m, pid, z0=-0.28, out=0.0, L=0.42, bone='chest'):      # cloth laid close over breast and back, by the trunk under it row by row (as one straight hoop it stood off the chest like a barrel)
    vs, fs, g, n, top = [], [], [], 28, 9; lo = min(m.CH.z + z0, m.HP.z + 0.1); hi = max(m.CH.z + z0 + L, m.CH.z + 0.17); R = []
    for j in range(top):
        z = lo + (hi - lo) * j / (top - 1); row = []
        for k in range(n):
            a = math.tau * k / n; q = V((math.sin(a), -math.cos(a), 0)); o = V((0, 0.0, z)); hit = N.K.hit(m.btree, o + q * 0.6, -q)[0]; row.append(min((hit - o).length if hit else 0.24, 0.23 + 0.07 * abs(math.sin(a)) ** 3) + 0.014 + out)
        R.append(row)
    R = [[sum(R[min(max(j + b, 0), top - 1)][(k + c) % n] for b in (-1, 0, 1) for c in (-1, 0, 1)) / 9 for k in range(n)] for j in range(top)]
    for th in (0.022, 0.0):
        for j, row in enumerate(R):
            for k, r in enumerate(row): a = math.tau * k / n; vs.append(V((math.sin(a) * (r + th), -math.cos(a) * (r + th), lo + (hi - lo) * j / (top - 1)))); g.append(0.5 + 0.3 * (th > 0))
    h = top * n
    for j in range(top - 1):
        for k in range(n): a, b = j * n + k, j * n + (k + 1) % n; fs += [(a, b, b + n, a + n), (a + n + h, b + n + h, b + h, a + h)]
    for k in range(n): b = (k + 1) % n; e = (top - 1) * n; fs += [(k + h, b + h, b, k), (e + k, e + b, e + b + h, e + k + h)]
    m.bits.add(vs, fs, pid, g, bone)
def tabard(m, pid, L=0.62, w=0.27):      # breast and back in cloth, a panel hanging before and behind
    HP = m.HP; tunic(m, pid, -0.26, 0.012, 0.4)
    for y, s in ((-1, 1), (1, 1)):
        p = m.at(0 if y < 0 else math.pi, HP.z + 0.06)[0] or HP
        N.panel(m.bits, [p + V((0, y * (0.04 + 0.1 * t), 0.03 - L * t)) for t in np.linspace(0, 1, 7)], w, 0.025, pid, 'hips', taper=-0.1)
def pads(m, pid, rim, r=(0.2, 0.23, 0.12), rivets=True):      # two lames on each shoulder
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.05), r, pid, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.12, 0, -0.03), (r[0] * 0.88, r[1] * 0.9, r[2] * 0.75), pid, 0.65, 0.6, bone='chest')      # (hung on the arm, it turned its dark inside outwards on a broad race's shoulder)
        if rivets: [m.ball(u + V((0.13 * s, y, r[2] + 0.03 - abs(y) * 0.4)), 0.02, rim, 'chest', g=1, seg=8, rings=5) for y in (-0.12, 0, 0.12)]
def limbs(m, pid, rim, leg=True):
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.15, 1.0, 0.04, 0.045, pid, th=0.03); rings(m, f'lowerarm.{x}', (0.18, 0.94), 0.045, 0.04, 0.022, rim, 13)
        if leg: m.cuff(f'lowerleg.{x}', -0.02, 0.9, 0.045, 0.03, pid, th=0.03); m.ball(bh(f'lowerleg.{x}') + V((0, -0.11, 0.0)), (0.085, 0.05, 0.085), pid, f'lowerleg.{x}', g=0.8)
def tassets(m, pid, L=0.26, angles=(-1.35, -0.75, 0.75, 1.35), w=0.19):      # lames over the thighs, lying close and coming to a blunt point (hung square, they stood out like boards)
    for a in angles:
        p, q = m.at(a, m.HP.z + 0.05)
        if p is not None: [N.panel(m.bits, [p + q * (0.03 + 0.045 * t + 0.012 * i) + V((0, 0, -L * t * (1 - 0.42 * i))) for t in np.linspace(0, 1, 5)], w * (0.78 - 0.08 * i), 0.028, pid, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.55) for i in (0, 1)]
def clasp(m, pid, dz=0.04, h=0.11, buckle=METAL): m.belt(dz, h, pid, th=0.045); f = m.front(0, m.HP.z + dz + h * 0.5) or m.HP; m.ball(f + V((0, -0.05, 0)), (0.065, 0.028, 0.055), buckle, 'hips', g=1)
def bowl(m, pid, k=1.0, nose=True, rim=TRIM):      # an open helm: a bowl, its rim, a guard down the nose, cheeks
    hp = m.hp; ax = V((0, 0.05, 1)).normalized(); lathe(m, hp(0, 0.01, 0.055), ax, [(0, 0.2 * k), (0.06, 0.208 * k), (0.13, 0.2 * k), (0.21, 0.165 * k), (0.28, 0.1 * k), (0.31, 0.0)], pid, 'head', 18); ring(m.bits, hp(0, 0.01, 0.06), ax, 0.2 * k, 0.045, 0.02, rim, 'head', sides=18)
    if nose: slab(m, [(hp(0, 0, 0).x + a, hp(0, 0, 0).z + c) for a, c in ((-0.028, 0.1), (0.028, 0.1), (0.018, -0.03), (-0.018, -0.03))], hp(0, -0.22 * k, 0).y, hp(0, -0.17, 0).y, rim, 'head', 0.8)
def goggles(m, at=0.13, k=1.0):
    hp = m.hp; ring(m.bits, hp(0, 0.0, at), V((0, 0.05, 1)), 0.18 * k, 0.045, 0.018, STRAP, 'head', sides=16)
    for s in (1, -1): d = V((0.35 * s, -1, 0.25)).normalized(); c = hp(0.065 * s, -0.17 * k, at + 0.005); lathe(m, c, d, [(0, 0.05 * k), (0.03, 0.06 * k), (0.055, 0.055 * k), (0.06, 0.04 * k)], METAL, 'head', 12); m.ball(c + d * 0.055, (0.042 * k, 0.014, 0.042 * k), GLOW, 'head', d.to_track_quat('-Y', 'Z'), 0.9)
def levelled():      # a gun or a crossbow lies along the hand, as it's held to shoot: y on to the muzzle, x up, z to the side
    hl = N.slot('r'); o = hl(0, 0, 0); k = (hl(0, 1, 0) - o).length; return lambda x, y, z: o + V((-y, -x, z)) * k
def crossbow(m):
    hl = levelled(); N.haft(m.bits, hl, -0.14, 0.62, 0.034, WOOD, 'hand.r'); y = hl(0, 1, 0) - hl(0, 0, 0); tube(m, [hl(0, 0.3, 0.42), hl(0, 0.5, 0.26), hl(0, 0.55, 0.0), hl(0, 0.5, -0.26), hl(0, 0.3, -0.42)], 0.03, METAL, 'hand.r', n=13, sides=7); tube(m, [hl(0.02, 0.3, 0.42), hl(0.03, 0.14, 0), hl(0.02, 0.3, -0.42)], 0.008, STRAP, 'hand.r', n=8, sides=4)
    ring(m.bits, hl(0, 0.52, 0), y, 0.035, 0.08, 0.016, METAL, 'hand.r', sides=9); m.tg(hl(0.045, 0.12, 0), y, 0.56, 0.02, BONE, 'hand.r', rings=3)
def rifle(m):
    hl = levelled(); y = hl(0, 1, 0) - hl(0, 0, 0); N.haft(m.bits, hl, -0.12, 0.42, 0.04, WOOD, 'hand.r'); m.blade(hl, [(-0.11, 0.0, -0.42), (-0.12, 0.03, -0.3), (-0.03, 0.035, -0.08)], WOOD, th=0.035); lathe(m, hl(0.02, 0.1, 0), y, [(0, 0.0), (0, 0.032), (0.72, 0.026), (0.74, 0.05), (0.86, 0.062), (0.87, 0.03)], METAL, 'hand.r', 10); [ring(m.bits, hl(0.01, q, 0), y, 0.045, 0.04, 0.014, TRIM, 'hand.r', sides=10) for q in (0.18, 0.4)]; m.ball(hl(0.06, 0.05, 0), (0.035, 0.035, 0.05), TRIM, 'hand.r', g=0.9)
def hammer(m, k=1.0):
    hl = m.staff(-0.16, 0.6, 0.03, WOOD); a, w, d = 0.2 * k, 0.11 * k, 0.12 * k; vs = [hl(x * a * q, 0.62 + z * w * e, u * d * e) for x, q, e in ((-1, 1.2, 0.75), (-1, 1, 1), (1, 1, 1), (1, 1.2, 0.75)) for z, u in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    m.bits.add(vs, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(3) for j in range(4)] + [(3, 2, 1, 0), (12, 13, 14, 15)], METAL, 0.75, 'hand.r')
def waraxe(m, k=1.0, y0=-0.3, y1=0.72, double=False):      # a broad bearded blade, a spike or a second behind it
    hl = m.staff(y0, y1, 0.032, WOOD); y = y1 - 0.18; E = [(0.02, 0.1, -0.12), (0.02, 0.3, -0.24), (0.02, 0.38, -0.06), (0.02, 0.37, 0.1), (0.02, 0.26, 0.24), (0.02, 0.08, 0.12)]
    m.blade(hl, [(a, b * k, y + c * k) for a, b, c in E], METAL, th=0.045)
    if double: m.blade(hl, [(-b * k, -a, y + c * k) for a, b, c in E], METAL, th=0.045)
    else: m.tg(hl(-0.02, y, 0), hl(-1, 0.1, 0) - hl(0, 0, 0), 0.2 * k, 0.06, METAL, 'hand.r', rings=4)
    [ring(m.bits, hl(0, q, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.032, 0.07, 0.018, CORD, 'hand.r', sides=9) for q in (y - 0.17, 0.05)]; return hl
def bow(m):      # held in the left hand, its string to him
    hl = N.slot('l'); P = [(-0.16, 0.86), (0.02, 0.72), (0.1, 0.42), (0.02, 0.0), (0.1, -0.42), (0.02, -0.72), (-0.16, -0.86)]; tube(m, [hl(x, y, 0) for x, y in P], lambda t: 0.034 - 0.02 * abs(2 * t - 1), WOOD, 'hand.l', n=22, sides=7); tube(m, [hl(*P[0], 0), hl(*P[-1], 0)], 0.007, STRAP, 'hand.l', n=4, sides=4); ring(m.bits, hl(0.02, 0, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.034, 0.16, 0.014, TRIM, 'hand.l', sides=9)
def quiver(m): c = m.CH + V((0.1, 0.2, 0.0)); d = V((-0.45, 0.12, 1)).normalized(); lathe(m, c - d * 0.26, d, [(0, 0.0), (0, 0.06), (0.4, 0.075), (0.42, 0.05)], STRAP, 'chest', 10); [m.tg(c + d * 0.12 + V((0.025 * i, 0.02 * (i % 2), 0)), d, 0.2, 0.035, FEATHER, 'chest', flat=0.3, rings=3) for i in (-1, 0, 1)]
def cape(m, pid, L=0.85, w=0.42):
    p = m.at(math.pi, m.CH.z + 0.06)[0] or m.CH; [N.panel(m.bits, [p + V((w * 0.56 * j * (1 + 0.25 * t), 0.05 + 0.13 * t - 0.05 * abs(j) * (1 - t), 0.06 - L * t)) for t in np.linspace(0, 1, 7)], w * 0.62, 0.025, pid, 'chest', taper=-0.15) for j in (-1, 0, 1)]
def spiked(m, pid, rim, k=1.0, n=3):      # the Horde's shoulders: a great domed plate, iron teeth standing up from it
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.07), (0.25 * k, 0.28 * k, 0.17 * k), pid, 0.35, 0.6, bone='chest'); m.shell(s, x, (0.15, 0, -0.04), (0.21 * k, 0.25 * k, 0.11 * k), pid, 0.7, 0.5); ring(m.bits, u + V((0.07 * s, 0, 0.09 * k)), V((0.55 * s, 0, 1)), 0.245 * k, 0.05, 0.025, rim, 'chest', sides=16)
        for i in range(n): a = (i - (n - 1) / 2) * 0.75; m.tg(u + V((0.1 * s, 0.17 * k * math.sin(a), 0.17 * k + 0.05 * math.cos(a))), (0.55 * s, 0.75 * math.sin(a), 1), 0.3 * k, 0.085 * k, METAL, 'chest', rings=5, bend=V((-s, 0, 0.3)), bendk=0.3)
def furry(m, bone, t, L=0.17, n=10, w=0.085, out=0.35): c, d, r = m.on(bone, t); [m.tg(c + V((math.sin(a) * (r + 0.015), -math.cos(a) * (r + 0.015), 0.02)), (out * math.sin(a), -out * math.cos(a), -1), L * (0.8 + 0.35 * (i % 2)), w, FUR, bone, flat=0.4, rings=4) for i, a in enumerate(np.linspace(0, math.tau, n + 1)[:-1])]
def straps(m, pid):      # crossed on the breast, a ring where they meet
    HD, CH, SP = m.HD, m.CH, m.SP
    for s in (1, -1): cord(m, [HD + V((0.2 * s, 0.17, -0.06)), HD + V((0.23 * s, -0.02, -0.04)), (m.front(0.17 * s, CH.z + 0.06) or CH) + V((0, -0.02, 0)), (m.front(0.0, CH.z - 0.1) or CH) + V((0, -0.022, 0)), (m.front(-0.17 * s, SP.z + 0.04) or SP) + V((0, -0.02, 0))], 0.036, pid, 'chest', n=16, sides=6, flat=0.5)
    ring(m.bits, (m.front(0, CH.z - 0.1) or CH) + V((0, -0.045, 0)), V((0, -1, 0)), 0.055, 0.025, 0.02, METAL, 'chest', sides=12)
def robe(m, z1=0.12, r1=0.46): m.skirt(m.HP.z + 0.1, z1, 0.27, r1, CLOTH, wave=0.05, folds=8, legs=0.7, rows=8, n=28, flare=1.15); tunic(m, CLOTH, -0.27, 0.0, 0.42)
def bell(m, pid, rim, w=0.13):      # wide sleeves, edged
    for s, x in SIDES: m.cuff(f'upperarm.{x}', 0.1, 1.0, 0.025, 0.045, pid, th=0.03); m.cuff(f'lowerarm.{x}', 0.0, 0.92, 0.04, w, pid, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.88,), w - 0.01, 0.04, 0.028, rim, 13)
def coat(b, m, sleeve, mail, legs, hands=None, neck=True):      # what the body itself is painted as: arms, trunk, hands
    sk = flesh(b); body = np.where(b.ax > abs(bh('upperarm.l').x) + 0.02, sleeve, mail); body = np.where(b.ax > abs(bh('hand.l').x) - 0.03, sk if hands is None else hands, body); return np.where(b.z > m.HD.z + 0.03, sk, np.where(b.z < m.HP.z + 0.03, legs, body))
def colours(b, m, body, legs, **q):
    D = dict(TRIM=((140, 88, 20), (252, 206, 104)), METAL=((88, 92, 104), (232, 236, 244)), WOOD=((58, 34, 18), (128, 82, 46), (186, 134, 88)), STRAP=((34, 22, 14), (86, 58, 38), (138, 100, 70)), LEATHER=((36, 24, 16), (92, 62, 42), (146, 106, 76)), CORD=((60, 38, 22), (138, 98, 60), (200, 156, 108)), BONE=((150, 130, 88), (228, 214, 172), (255, 250, 230)), FUR=((70, 54, 40), (150, 122, 92), (214, 188, 154)), MOUTH=((16, 8, 10),) * 3, GLOW=((60, 150, 200), (120, 220, 250), (220, 250, 255)))
    D.update(q); L = [(LEGS, legs), (HEAD, flesh(b)), (EYE, rgb(40, 40, 50) * one(b))]
    for k, v in D.items(): L.append((globals()[k], v if hasattr(v, 'shape') else MT(b, *v) if len(v) == 2 else HR3(b, v) if k in ('FUR', 'FEATHER') else C3(b, v, 3.0)))
    return b.layer(body, tuple(L))
links = lambda b, d, l: mix(C3(b, d, 3.0), rgb(*l), ss(0.35, 0.8, np.sin(b.z * 62 + b.x * 40) * np.sin(b.z * 62 - b.x * 40)) * 0.5)
DARKMAIL = ((24, 26, 32), (66, 70, 80), (120, 124, 136))
def edge(b, m, base, trim, w=0.115): return mix(base, trim, ss(0.014, 0.005, np.abs(b.ax - w)) * (b.z < m.HP.z + 0.02) + ss(0.016, 0.006, np.abs(b.z - m.HP.z + 0.5)) * (b.ax < w))
def badge(b, m, base, col, r=0.075): d = np.hypot(b.x, b.z - m.CH.z + 0.04); return mix(base, col, ss(r, r * 0.85, d) * ss(r * 0.35, r * 0.5, d + 0.02 * np.cos(np.arctan2(b.x, b.z - m.CH.z + 0.04) * 6)) * (b.y < 0))
BLUE = ((14, 26, 74), (38, 66, 150), (92, 126, 212))


@form
def guardhuman():
    m, tg, HP, SP, CH, HD, hp = start('Guardhuman', 'human', dye=dict(hair=(rgb(44, 24, 12), rgb(150, 96, 56)))); bowl(m, METAL, 1.03); [tg(hp(0.0, 0.05 + 0.045 * i, 0.35 - 0.02 * i * i), (0, 0.75, 0.55 - 0.3 * i), 0.24, 0.1, FEATHER, flat=0.45, rings=5, bend=V((0, 0.2, -1)), bendk=0.9) for i in range(4)]
    tabard(m, CLOTH); pads(m, METAL, TRIM); limbs(m, METAL, TRIM); shoes(m, METAL, 1.05); clasp(m, LEATHER, buckle=TRIM); tassets(m, METAL); collar(m, METAL, 0.17, 0.07, 0.0); sword(m, 0.98, 0.066, 0.16); shield(m, KITE, SHIELD, TRIM)
    def paint(b): bl = C3(b, BLUE, 3.0); gd = MT(b, (140, 88, 20), (252, 206, 104)); ml = links(b, DARKMAIL, (190, 194, 206)); return colours(b, m, coat(b, m, ml, ml, ml, MT(b, (60, 62, 72), (170, 174, 186))), ml, CLOTH=badge(b, m, edge(b, m, bl, gd), gd), SHIELD=mix(bl, gd, ss(0.62, 0.72, b.g)), FEATHER=((20, 40, 110), (50, 90, 190), (120, 160, 240)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def bowhuman():
    m, tg, HP, SP, CH, HD, hp = start('Bowhuman', 'human', dye=dict(hair=(rgb(70, 40, 14), rgb(196, 144, 88)))); closehood(m, METAL); ring(m.bits, hp(0, 0.02, 0.1), V((0, 0.05, 1)), 0.178, 0.045, 0.018, LEATHER, 'head', sides=16)
    tabard(m, CLOTH, 0.5); pads(m, LEATHER, METAL, (0.17, 0.2, 0.1)); limbs(m, LEATHER, METAL, False); boots(m, LEATHER, LEATHER, 0.75); clasp(m, LEATHER); quiver(m); crossbow(m)
    def paint(b): bl = C3(b, BLUE, 3.0); wh = C3(b, ((140, 138, 140), (220, 218, 216), (255, 253, 250)), 3.0); ml = links(b, DARKMAIL, (190, 194, 206)); br = C3(b, ((44, 30, 20), (104, 76, 52), (160, 124, 90)), 3.0); return colours(b, m, coat(b, m, ml, ml, br), br, CLOTH=edge(b, m, np.where(b.x > 0, bl, wh), MT(b, (140, 88, 20), (252, 206, 104))), METAL=np.where(b.z > HD.z + 0.02, ml, MT(b, (88, 92, 104), (232, 236, 244))), FEATHER=((150, 40, 30), (216, 80, 60), (250, 150, 120)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def guarddwarf():
    m, tg, HP, SP, CH, HD, hp = start('Guarddwarf', 'dwarf', dye=dict(hair=(rgb(90, 34, 8), rgb(226, 118, 50))), without=('Beard',)); closehood(m, FIN); m.ball(HD + V((0, 0.02, -0.05)), (0.29, 0.26, 0.12), FIN, 'chest', g=0.5)
    tunic(m, CLOTH, -0.24, 0.0, 0.42); pads(m, LEATHER, METAL, (0.2, 0.22, 0.12)); limbs(m, LEATHER, METAL, False); boots(m, LEATHER, FUR, 0.7, 0.06); clasp(m, STRAP, 0.04, 0.13, TRIM); tassets(m, CLOTH, 0.22, (-1.2, -0.4, 0.4, 1.2), 0.21); hammer(m); shield(m, ROUND(0.36), SHIELD, METAL)
    def paint(b): gr = C3(b, ((18, 44, 20), (50, 96, 46), (108, 154, 90)), 3.0); br = C3(b, ((48, 30, 18), (112, 76, 46), (170, 126, 86)), 3.0); ml = links(b, DARKMAIL, (170, 174, 186)); wd = C3(b, ((62, 38, 20), (134, 92, 52), (190, 144, 96)), 3.0); wd = wd * (1 - 0.45 * ss(0.92, 0.99, np.sin(b.x * 60 + b.y * 40))); return colours(b, m, coat(b, m, ml, br, br), br, FIN=gr, CLOTH=br, SHIELD=wd)
    m.paint(FORM, paint, glow=[], strength=0)


@form
def gundwarf():
    m, tg, HP, SP, CH, HD, hp = start('Gundwarf', 'dwarf', dye=dict(hair=(rgb(40, 26, 18), rgb(140, 100, 68))), without=('Beard',)); lathe(m, hp(0, 0.01, 0.1), V((0, 0.08, 1)), [(0, 0.22), (0.02, 0.24), (0.05, 0.19), (0.14, 0.175), (0.2, 0.1), (0.21, 0.0)], CLOTH, 'head', 18); goggles(m, 0.13, 1.06)
    tunic(m, CLOTH, -0.24, 0.0, 0.42); vest(m, LEATHER); pads(m, LEATHER, METAL, (0.17, 0.2, 0.09)); limbs(m, LEATHER, TRIM, False); boots(m, LEATHER, LEATHER, 0.65); clasp(m, STRAP, 0.04, 0.12, TRIM); tassets(m, CLOTH, 0.24, (-1.2, -0.5, 0.5, 1.2), 0.21); straps(m, STRAP); [m.ball((m.at(a, HP.z + 0.06)[0] or HP) + V((0, -0.03, -0.02)), (0.06, 0.05, 0.075), STRAP, 'hips', g=0.6) for a in (-0.55, 0.55)]; rifle(m)
    def paint(b): tn = C3(b, ((96, 66, 34), (176, 134, 82), (226, 190, 138)), 3.0); br = C3(b, ((44, 28, 18), (102, 70, 44), (156, 116, 80)), 3.0); return colours(b, m, coat(b, m, tn, tn, br), br, CLOTH=tn, GLOW=((20, 80, 90), (60, 170, 180), (170, 240, 240)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def guardgnome():
    m, tg, HP, SP, CH, HD, hp = start('Guardgnome', 'gnome', dye=dict(hair=(rgb(110, 20, 60), rgb(250, 120, 180)))); goggles(m, 0.12, 1.06); N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.3, 0.035, METAL, 'chest', far=0.55); [m.ball(p + q * 0.045, 0.02, TRIM, 'chest', g=1, seg=7, rings=5) for a in (-0.9, -0.45, 0, 0.45, 0.9) for p, q in (m.at(a, CH.z + 0.08),) if p is not None]
    f = m.front(0, CH.z - 0.03) or CH; ring(m.bits, f + V((0, -0.05, 0)), V((0, -1, 0)), 0.07, 0.03, 0.025, TRIM, 'chest', sides=12); m.ball(f + V((0, -0.05, 0)), (0.05, 0.02, 0.05), GLOW, 'chest', g=1)
    pads(m, METAL, TRIM, (0.16, 0.18, 0.09)); limbs(m, METAL, TRIM, False); boots(m, LEATHER, METAL, 0.8, 0.03); clasp(m, STRAP, 0.03, 0.09, TRIM); tassets(m, CLOTH, 0.16, (-1.2, -0.4, 0.4, 1.2), 0.17); sword(m, 0.72, 0.06, 0.12); shield(m, [((0.27 + 0.045 * (i % 2)) * math.sin(a), (0.27 + 0.045 * (i % 2)) * math.cos(a)) for i, a in enumerate(np.linspace(0, math.tau, 21)[:-1])], SHIELD, TRIM)
    def paint(b): pu = C3(b, ((40, 22, 80), (90, 60, 150), (150, 118, 208)), 3.0); br = C3(b, ((48, 32, 22), (108, 78, 52), (164, 126, 90)), 3.0); return colours(b, m, coat(b, m, pu, pu, br, br), br, CLOTH=pu, SHIELD=MT(b, (90, 96, 110), (216, 222, 234)))
    m.paint(FORM, paint, glow=[GLOW], strength=0.5)


@form
def magegnome():
    m, tg, HP, SP, CH, HD, hp = start('Magegnome', 'gnome', 'mage', dye=dict(hair=(rgb(130, 130, 150), rgb(250, 250, 255)))); robe(m, 0.09, 0.4); bell(m, CLOTH, TRIM, 0.11); m.belt(0.05, 0.08, TRIM, th=0.035); shoes(m, LEATHER, 0.95); pads(m, TRIM, TRIM, (0.13, 0.16, 0.06), False); f = m.front(0, HP.z + 0.05) or HP; N.panel(m.bits, [f + V((0, -0.05 - 0.14 * t, 0.02 - 0.36 * t)) for t in np.linspace(0, 1, 6)], 0.16, 0.02, FIN, 'hips')
    hl = m.staff(-0.62, 0.7, 0.026, WOOD); d = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0, 0.66, 0), hl(q, 0.5, r) - hl(0, 0, 0), 0.22, 0.04, TRIM, 'hand.r', bend=d, bendk=1.4, rings=6) for q, r in ((1, 0), (-1, 0), (0, 1), (0, -1))]; m.ball(hl(0, 0.84, 0), (0.07, 0.07, 0.1), GLOW, 'hand.r', g=0.9)
    def paint(b): vi = C3(b, ((44, 18, 84), (98, 52, 160), (164, 118, 220)), 3.0); gd = MT(b, (140, 88, 20), (252, 206, 104)); vi2 = mix(vi, gd, np.exp(-((b.z - 0.15) / 0.02) ** 2) * 0.9); return colours(b, m, coat(b, m, vi, vi, vi), C3(b, ((30, 20, 50), (70, 50, 100), (120, 96, 150))), CLOTH=vi2, FIN=edge(b, m, C3(b, ((120, 116, 140), (206, 204, 224), (250, 250, 255))), gd, 0.07))
    m.paint(FORM, paint, glow=[GLOW], strength=0.8)


def highelf_(name, archer):
    m, tg, HP, SP, CH, HD, hp = start(name, 'highelf', 'mage' if archer else 'knight', dye=dict(hair=(rgb(150, 110, 40), rgb(255, 236, 160)) if archer else (rgb(90, 50, 20), rgb(226, 160, 90))))
    ring(m.bits, hp(0, 0.01, 0.1), V((0, 0.08, 1)), 0.178 if archer else 0.165, 0.03, 0.016, TRIM, 'head', sides=16); tunic(m, CLOTH, -0.27, 0.0, 0.44); f = m.front(0, CH.z) or CH; slab(m, sym([(0, CH.z - 0.22), (0.08, CH.z - 0.06), (0.15, CH.z + 0.1), (0, CH.z + 0.05)]), f.y - 0.05, f.y - 0.01, TRIM, 'chest', 0.86)
    for s, x in SIDES:      # leaf-shaped plates swept up off the shoulder
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.04), (0.17, 0.2, 0.09), LEATHER, 0.35, 0.6, bone='chest'); [tg(u + V((0.02 * s + 0.05 * s * i, 0.02, 0.1 - 0.05 * i)), (1 * s, 0.05, 0.5 - 0.35 * i), 0.27, 0.13, LEATHER if i else TRIM, 'chest' if i < 1 else f'upperarm.{x}', flat=0.3, rings=6, bend=V((0, 0, 1)), bendk=0.4) for i in range(3)]
    limbs(m, LEATHER, TRIM, False); boots(m, LEATHER, TRIM, 0.9, 0.02); clasp(m, STRAP, 0.05, 0.09, TRIM); tassets(m, CLOTH, 0.23, (-1.3, -0.75, -0.2, 0.2, 0.75, 1.3), 0.15); cape(m, FIN, 0.8 if archer else 0.7)
    if archer: quiver(m); bow(m)
    else: sword(m, 1.05, 0.055, 0.12, curve=0.16)
    def paint(b): gr = C3(b, ((12, 48, 30), (36, 108, 66), (100, 172, 116)), 3.0); br = C3(b, ((52, 34, 20), (118, 82, 50), (176, 134, 92)), 3.0); wh = C3(b, ((140, 146, 130), (222, 226, 208), (255, 255, 244)), 3.0); return colours(b, m, coat(b, m, wh, gr, br), br, CLOTH=mix(gr, rgb(236, 196, 90), ss(0.1, 0.04, b.g) * 0.7), FIN=C3(b, ((10, 34, 44), (28, 78, 94), (84, 140, 152)), 3.0), LEATHER=C3(b, ((20, 56, 34), (56, 116, 74), (120, 178, 126)), 3.0), FEATHER=((180, 180, 170), (240, 240, 230), (255, 255, 255)))
    m.paint(FORM, paint, glow=[], strength=0)
@form
def guardhighelf(): highelf_('Guardhighelf', False)
@form
def bowhighelf(): highelf_('Bowhighelf', True)


@form
def guardorc():
    m, tg, HP, SP, CH, HD, hp = start('Guardorc', 'orc', bare=True); straps(m, CLOTH); spiked(m, CLOTH, LEATHER, 0.92); clasp(m, CLOTH, 0.04, 0.14); [N.panel(m.bits, [p + q * (0.04 + 0.08 * t) + V((0, 0, 0.02 - L * t)) for t in np.linspace(0, 1, 6)], 0.25, 0.025, CLOTH, 'hips', taper=0.15) for a, L in ((0, 0.44), (math.pi, 0.46)) for p, q in (m.at(a, HP.z + 0.04),) if p is not None]; tassets(m, FUR, 0.2, (-1.4, -0.8, 0.8, 1.4), 0.2)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.2, 1.0, 0.035, 0.04, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.25, 0.92), 0.04, 0.05, 0.022, METAL, 13); [tg(m.on(f'lowerarm.{x}', t)[0] + V((0, -m.on(f'lowerarm.{x}', t)[2] - 0.03, 0.02)), (0.2 * s, -1, 0.3), 0.1, 0.045, METAL, f'lowerarm.{x}', rings=3) for t in (0.4, 0.7)]
    boots(m, LEATHER, FUR, 0.75, 0.07, STRAP); [furry(m, f'lowerleg.{x}', 0.3) for s, x in SIDES]; waraxe(m, 1.0, -0.3, 0.58)
    def paint(b): sk = tskin(b, m, ((52, 80, 34), (108, 146, 60), (176, 206, 116)), (26, 44, 20)); rd = C3(b, ((66, 12, 10), (146, 34, 26), (212, 88, 68)), 3.0); br = C3(b, ((40, 26, 18), (92, 64, 44), (144, 108, 80)), 3.0); return colours(b, m, np.where(b.z < HP.z + 0.05, br, sk), br, HEAD=sk, CLOTH=rd, METAL=((66, 66, 72), (200, 202, 208)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def shamanorc():
    m, tg, HP, SP, CH, HD, hp = start('Shamanorc', 'orc', dye=dict(hair=(rgb(60, 58, 62), rgb(190, 186, 190)))); vest(m, CLOTH); tunic(m, HIDE, -0.27, 0.0, 0.42); m.skirt(HP.z + 0.1, 0.14, 0.31, 0.52, HIDE, wave=0.04, folds=7, legs=0.7, rows=8, n=28); fringe(m, FUR, 0.24, 26, 0.13, w=0.06)
    # the wolf: its skull over his own, ears up, its forelegs and hide down his shoulders
    lathe(m, hp(0, 0.05, -0.02), (0, -0.1, 1), [(0, 0.2), (0.12, 0.195), (0.22, 0.15), (0.28, 0.07), (0.3, 0.0)], FUR, 'head', 14); m.ball(hp(0, -0.17, 0.2), (0.075, 0.15, 0.055), FUR, 'head', g=0.7); m.ball(hp(0, -0.27, 0.205), (0.028, 0.025, 0.022), MOUTH, 'head', g=0)
    for s in (1, -1): tg(hp(0.09 * s, 0.03, 0.24), (0.35 * s, 0.1, 1), 0.17, 0.07, FUR, flat=0.4, rings=4); m.ball(hp(0.045 * s, -0.12, 0.235), (0.016, 0.014, 0.014), GLOW, 'head', g=1); [tg(hp(0.024 * s * i, -0.25 + 0.03 * i, 0.165), (0, -0.1, -1), 0.05, 0.018, BONE, rings=3) for i in (1, 2)]; [tg(HD + V((0.1 * s + 0.06 * s * i, 0.1 - 0.06 * i, 0.02)), (0.55 * s, 0.1 - 0.2 * i, -0.75), 0.36, 0.15, FUR, 'chest', flat=0.45, rings=5) for i in range(4)]
    [tg(HD + V((0.09 * j, 0.2, 0.0)), (0.12 * j, 0.3, -1), 0.6, 0.15, FUR, 'chest', flat=0.35, rings=6) for j in (-2, -1, 0, 1, 2)]; clasp(m, CLOTH, 0.08, 0.1, BONE); cord(m, [(m.front(x, CH.z + z) or CH) + V((0, -0.035, 0)) for x, z in ((-0.17, 0.1), (-0.09, -0.02), (0, -0.07), (0.09, -0.02), (0.17, 0.1))], 0.024, BONE, 'chest', n=14, sides=6)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.3, 0.98, 0.03, 0.045, CLOTH, th=0.03); furry(m, f'lowerarm.{x}', 0.35, 0.12, 9)
    shoes(m, LEATHER, 1.2); hl = m.staff(-1.0, 0.42, 0.032, WOOD, wob=0.02); m.ball(hl(0, 0.48, 0), (0.1, 0.1, 0.11), BONE, 'hand.r', g=0.7); [tg(hl(0.06 * s, 0.52, 0), hl(1.0 * s, 0.35, 0) - hl(0, 0, 0), 0.27, 0.07, BONE, 'hand.r', bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.9) for s in (1, -1)]; m.ball(hl(0, 0.48, 0), (0.125, 0.05, 0.05), GLOW, 'hand.r', g=0.9); [feather(m, hl(0, 0.32, 0), V((0.4 * s, -0.1, -1)), 0.26, 'hand.r') for s in (1, 0, -1)]
    def paint(b): sk = tskin(b, m, ((52, 80, 34), (108, 146, 60), (176, 206, 116)), (26, 44, 20)); hi = C3(b, ((66, 46, 30), (142, 108, 74), (204, 170, 130)), 3.0); rd = C3(b, ((66, 12, 10), (146, 34, 26), (212, 88, 68)), 3.0); zig = np.abs(np.mod(np.arctan2(b.x, -b.y) * 3.2, 1) - 0.5) * 0.12; hem = mix(hi, rd, ss(0.03, 0.02, np.abs(b.z - 0.42 - zig))); return colours(b, m, sk, hi, HEAD=sk, HIDE=hem, CLOTH=rd, FUR=((44, 44, 52), (112, 112, 124), (190, 190, 202)), FEATHER=((120, 30, 20), (206, 70, 40), (250, 190, 130)))
    m.paint(FORM, paint, glow=[GLOW], strength=0.8)


COATBROWN = dict(skin=(rgb(54, 32, 18), rgb(180, 128, 84)), hair=(rgb(24, 14, 10), rgb(110, 74, 50)))
def tauren_(name, seer):
    m, tg, HP, SP, CH, HD, hp = start(name, 'tauren', dye=COATBROWN if not seer else dict(skin=(rgb(96, 84, 70), rgb(236, 224, 204)), hair=(rgb(70, 60, 50), rgb(200, 186, 166))), bare=not seer); straps(m, LEATHER) if not seer else None
    [feather(m, hp(0.15 * s, 0.1, 0.02 - 0.04 * i), (0.35 * s, 0.3 + 0.15 * i, -1), 0.36, 'head', 0.06) for s in (1, -1) for i in range(2)]
    if seer:
        m.skirt(HP.z + 0.16, 0.16, 0.33, 0.6, HIDE, wave=0.03, folds=7, legs=0.7, rows=8, n=30); fringe(m, CORD, 0.26, 28, 0.13, w=0.05); tunic(m, HIDE, -0.28, 0.0, 0.46); [(m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.04, 0.09, HIDE, th=0.03, sides=13), rings(m, f'lowerarm.{x}', (0.9,), 0.085, 0.05, 0.028, CLOTH, 13)) for s, x in SIDES]; clasp(m, CLOTH, 0.1, 0.12, TRIM)
        for s, x in SIDES: m.shell(s, x, (0.02, 0, 0.03), (0.22, 0.26, 0.12), LEATHER, 0.35, 0.6, bone='chest'); [feather(m, bh(f'upperarm.{x}') + V((0.08 * s, 0.12 * j, 0.1)), (1 * s, 0.5 * j, 0.15), 0.42, 'chest', 0.1) for j in (-1, -0.3, 0.4, 1.1)]
        cord(m, [(m.front(x, CH.z + z) or CH) + V((0, -0.04, 0)) for x, z in ((-0.22, 0.1), (-0.11, -0.05), (0, -0.1), (0.11, -0.05), (0.22, 0.1))], 0.03, BONE, 'chest', n=14, sides=6)
        hl = m.staff(-1.05, 0.3, 0.04, WOOD); y = hl(0, 1, 0) - hl(0, 0, 0); lathe(m, hl(0, 0.22, 0), y, [(0, 0.05), (0.02, 0.11), (0.16, 0.11), (0.18, 0.08), (0.2, 0.12), (0.36, 0.12), (0.4, 0.0)], CORD, 'hand.r', 8); [m.ball(hl(q * 0.05, 0.49, r * 0.11), (0.025, 0.025, 0.03), GLOW, 'hand.r', g=1) for q in (1, -1) for r in (1, -1)]; [tg(hl(0, 0.35, 0.1 * r), hl(0, 0.3, r) - hl(0, 0, 0), 0.24, 0.1, CLOTH, 'hand.r', flat=0.3, rings=4) for r in (1, -1)]; [feather(m, hl(0, 0.2, 0), V((0.4 * s, -0.1, -1)), 0.3, 'hand.r') for s in (1, 0, -1)]
    else:
        spiked(m, LEATHER, CORD, 1.08, 3); clasp(m, LEATHER, 0.08, 0.14, TRIM); [N.panel(m.bits, [p + q * (0.04 + 0.08 * t) + V((0, 0, 0.04 - L * t)) for t in np.linspace(0, 1, 6)], 0.3, 0.025, HIDE, 'hips', taper=0.1) for a, L in ((0, 0.55), (math.pi, 0.55)) for p, q in (m.at(a, HP.z + 0.06),) if p is not None]; tassets(m, HIDE, 0.3, (-1.4, -0.8, 0.8, 1.4), 0.24)
        for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.15, 0.95, 0.035, 0.045, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.2, 0.55, 0.9), 0.045, 0.045, 0.022, CORD, 13); rings(m, f'upperarm.{x}', (0.7,), 0.012, 0.07, 0.025, CLOTH, 13); feather(m, m.on(f'upperarm.{x}', 0.7)[0] + V((0.1 * s, 0, -0.05)), (0.25 * s, 0, -1), 0.26, f'upperarm.{x}')
        hl = waraxe(m, 1.0, -0.6, 0.68, True); [feather(m, hl(0, 0.24, 0), V((0.4 * s, -0.1, -1)), 0.28, 'hand.r') for s in (1, 0, -1)]
    def paint(b):
        sk = tskin(b, m, ((54, 32, 18), (124, 82, 50), (180, 128, 84)), (30, 18, 12)); hi = C3(b, ((104, 74, 44), (188, 150, 102), (238, 210, 164)), 3.0); rd = C3(b, ((80, 26, 14), (164, 66, 36), (222, 126, 80)), 3.0); tq = rgb(40, 130, 140) * b.occ; z = b.z - (0.5 if seer else HP.z - 0.36); tri = np.abs(np.mod((np.arctan2(b.x, -b.y) * 2.6 if seer else b.x * 8), 1) - 0.5) * 0.16; hh = mix(hi, rd, ss(0.03, 0.02, np.abs(z - tri))); hh = mix(hh, tq, ss(0.016, 0.01, np.abs(z + 0.07)))
        return colours(b, m, sk, sk, HEAD=sk, HIDE=hh, CLOTH=rd, FEATHER=mix(C3(b, ((180, 170, 150), (238, 232, 216), (255, 255, 248))), rgb(120, 34, 22), ss(0.7, 0.85, b.g)), METAL=((96, 90, 84), (222, 216, 206)))
    m.paint(FORM, paint, glow=[GLOW] if seer else [], strength=0.8 if seer else 0)
@form
def guardtauren(): tauren_('Guardtauren', False)
@form
def shamantauren(): tauren_('Shamantauren', True)


@form
def guarddeathless():
    m, tg, HP, SP, CH, HD, hp = start('Guarddeathless', 'deathless'); closehood(m, FIN); m.ball(HD + V((0, 0.03, -0.05)), (0.25, 0.23, 0.11), FIN, 'chest', g=0.5); tabard(m, CLOTH, 0.62, 0.24); pads(m, METAL, BONE, (0.2, 0.23, 0.12)); [tg(bh(f'upperarm.{x}') + V((0.1 * s, 0, 0.15)), (0.6 * s, 0, 1), 0.2, 0.07, METAL, 'chest', rings=4) for s, x in SIDES]
    limbs(m, METAL, LEATHER); shoes(m, METAL, 1.05); clasp(m, LEATHER, buckle=BONE); tassets(m, LEATHER, 0.28); sword(m, 0.98, 0.062, 0.15); shield(m, COFFIN, SHIELD, METAL)
    def paint(b): vi = C3(b, ((26, 14, 42), (66, 42, 92), (118, 88, 150)), 3.0); ml = links(b, ((20, 20, 26), (54, 54, 64), (104, 104, 116)), (150, 150, 164)); bn = rgb(206, 200, 176) * b.occ; return colours(b, m, coat(b, m, ml, ml, ml), ml, FIN=vi, CLOTH=badge(b, m, edge(b, m, vi, bn, 0.1), bn, 0.08), SHIELD=mix(vi, bn, ss(0.66, 0.74, b.g)), METAL=((50, 50, 60), (168, 168, 182)), TRIM=((70, 66, 80), (186, 180, 196)))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
