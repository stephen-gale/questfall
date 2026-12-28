# Icecrown Citadel's (Man, outkit.py; coliseumfolk.py's and naxxfolk.py's kit), each off its own WoW picture:
#
#   lichking     the king in his whole armour: a crown of tall spikes over a slit helm, white hair, fur and skulls at the shoulder, a
#                skull on belly, knee and boot, shaggy shins, a dark tabard and cloak, Frostmourne lit blue in his right hand
#   marrowgar    no legs: a cage of ribs with four skulls crowded in it, a fan of spines over them, four bone arms ending in scythes,
#                and two hands on a bone haft with a blade of ice
#   deathwhisper a lich in maroon: a tall flat-topped hood with a violet drop on it, hooked grey blades at the shoulder, chains, a grey
#                bell of a skirt ending in long icy petals
#   saurfang     the Deathbringer: a pale orc in violet steel edged with bronze, a skull with burning sockets for a right shoulder,
#                faces on knee and boot, a great double axe alight with red
#   overlord     his father: a horned helm down to the mouth, two long grey plaits, grey plate lit red, a red tabard edged with fur
#   festergut    a heap of sewn parts: a lump of a head weeping to one side, a great eye, a beast's jaw stuck out of his left cheek with an
#                eye on its end, odd arms, shaggy legs (rotface: the same body, as in WoW, paler, his eyes the other way about)
#   putricide    a stooped dead scholar: bald crown, violet hair straight out at the sides, one goggle, jaw hanging, a long flared green
#                coat, bandaged claws, bare white feet
#   bloodprince  a San'layn: a horned crown, long hair, a bare chest under plated shoulders, jewels down a long split skirt
#                (valanar blue, keleseth red and green, taldaram orange: one body, as in WoW)
#   lanathel     the blood queen: a seven-pointed fan of a crown, wings folded round her like a cloak with a row of talons, jewels down a
#                red gown, green fire in one hand
#
#   python scripts/blender/citadelfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coliseumfolk import *
from coliseumfolk import FORMS as _C, tube, unpack
from naxxfolk import bones, fingers, skullhead, sockets
from herokit import Hero
from kinds import stand
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def nolegs(m): [bpy.data.objects.remove(o) for o in m.legs]; m.legs = []; m.wtree = m.btree
BLADE, CLOTH2, LID, GUM = 28, 29, 30, 31
def prune(m, n0, cut):      # take out what bones() laid where nothing is wanted (Marrowgar's legs): folded up small into the hip
    for i in range(n0, len(m.bits.verts)):
        if cut(V(m.bits.verts[i])): m.bits.verts[i] = V((0, m.HP.y, m.HP.z + 0.02))
def cord(m, P, r, pid, bone, n=16, **k): tube(m, P, r, pid, bone, n, **k)
def plaque(m, P, s, y0, y1, pid, bone, u=V((0, 0, 0)), k=0.84): slab(m, [(u.x + a * s, u.z + c) for a, c in P][::s], y0, y1, pid, bone, k)
def skullface(m, c, r, d, bone, pid=METAL, eye=EYE, fangs=3, horns=0):      # a steel skull: dome, brow, sockets lit, a row of teeth
    c, d = V(c), V(d).normalized(); u = V((0, 0, 1)); u = (u - d * u.dot(d)).normalized(); s_ = d.cross(u).normalized(); at = lambda x, y, z: c + (s_ * x + d * y + u * z) * r
    q = d.to_track_quat('-Y', 'Z'); m.ball(at(0, 0, 0.1), (r, r * 0.95, r * 0.95), pid, bone, q, 0.6); m.ball(at(0, 0.35, -0.6), (r * 0.62, r * 0.6, r * 0.42), pid, bone, q, 0.5)
    for s in (1, -1):
        m.ball(at(0.4 * s, 0.76, 0.05), (r * 0.27, r * 0.2, r * 0.2), MOUTH, bone, q, 0); eye and m.ball(at(0.4 * s, 0.86, 0.05), (r * 0.17, r * 0.12, r * 0.12), eye, bone, q, 1); m.tg(at(0.1 * s, 0.85, 0.2), s_ * s + u * 0.45, r * 0.8, r * 0.17, pid, bone, rings=4)
        for i in range(horns): m.tg(at(0.75 * s, 0.1, 0.4 + 0.3 * i), s_ * s + u * (0.4 + 0.8 * i), r * 1.1, r * 0.24, pid, bone, bend=u, bendk=0.7)
    for k in range(fangs * 2): x = (k - fangs + 0.5) / fangs; m.tg(at(0.55 * x, 0.9 - 0.25 * abs(x), -0.42), u * -1, r * (0.42 if k in (0, 2 * fangs - 1) else 0.28), r * 0.1, BONE, bone, rings=3)
def shag(m, c, r, n, L, w, bone, pid=FUR, d=(0, 0, -1), out=0.45, a0=0.0, a1=math.tau, tree=None):
    for i in range(n): a = a0 + (a1 - a0) * i / n; q = V((math.sin(a), -math.cos(a), 0)); m.tg(V(c) + q * r, q * out + V(d), L * (1 + 0.15 * math.sin(i * 2.4)), w, pid, bone, part=m.hair, flat=0.5, rings=4, bend=V((0, 0, -1)), bendk=0.5)
def petal(m, a, P, w0, w1, pid, tip, gem, bone, k=1.0):      # one stiff tail of a lich's robe along P, a point and a drop at its end
    sd = V((math.cos(a), math.sin(a), 0)); q = V((math.sin(a), -math.cos(a), 0)); n = 10; vs, gs, fs = [], [], []
    for i in range(n): t = i / (n - 1); p = curve_(P, t); w = w0 + (w1 - w0) * t; vs += [p - sd * w, p + q * 0.03 + V((0, 0, 0.03)), p + sd * w, p - V((0, 0, 0.03)) - q * 0.02]; gs += [1 - t] * 4
    for i in range(n - 1): fs += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
    m.bits.add(vs, fs + [(3, 2, 1, 0), tuple(4 * n - 4 + j for j in range(4))], pid, gs, bone); p = V(P[-1]); d = (p - curve_(P, 0.85)).normalized(); up = sd.cross(d).normalized(); up = up if up.z > 0 else -up
    R = [p - d * 0.14 * k - sd * w1 * 1.12, p - d * 0.03, p - d * 0.14 * k + sd * w1 * 1.12, p + d * 0.05 * k + sd * w1 * 1.2, p + d * 0.42 * k, p + d * 0.05 * k - sd * w1 * 1.2]; nn = 6
    m.bits.add([r + up * 0.05 for r in R] + [r - up * 0.03 for r in R], [tuple(range(nn))[::-1], tuple(range(nn, 2 * nn))] + [(j, (j + 1) % nn, nn + (j + 1) % nn, nn + j) for j in range(nn)], tip, [0.95] * nn + [0.3] * nn, bone); K.ellipsoid(m.bits, p - d * 0.05 + up * 0.05, (w1 * 0.42, w1 * 0.62, 0.05), gem, bone, rot=d.to_track_quat('Y', 'Z'), seg=10, rings=6, g=0.8)


@form
def lichking():
    m = Hero(KK, OUT, 'Lichking', 'knight', tuck=0.86, bald=True, keep=(HAIR, EYE), pad=0.8); tg, HP, SP, CH, HD = unpack(m); casque(m, 1.16, PLATE, (0.115, 0.022), 0.015); hp = m.hp
    [m.ball(hp(0.055 * s, -0.175, 0.015), (0.034, 0.014, 0.014), EYE, 'head', rot((0, 1, 0), -0.25 * s), 1) for s in (1, -1)]
    # the crown: a ridged band, five blades standing off it, the middle the tallest, the back ones swept; cheeks down either side of a slit
    ring(m.bits, hp(0, 0.01, 0.12), V((0, -0.03, 1)), 0.2, 0.09, 0.035, TRIM, 'head', sides=16)
    for a, L, w in ((0, 0.62, 0.075), (0.62, 0.46, 0.065), (-0.62, 0.46, 0.065), (1.3, 0.5, 0.065), (-1.3, 0.5, 0.065), (2.2, 0.36, 0.06), (-2.2, 0.36, 0.06)): q = V((math.sin(a), -math.cos(a), 0)); tg(hp(0, 0.01, 0.12) + q * 0.2, V((0, 0.02, 1)) + q * 0.32, L, w, PLATE, flat=0.5, rings=7, bend=V((0, 0, 1)) - q * 0.4, bendk=0.45)
    for s in (1, -1): plaque(m, [(0.025, 0.0), (0.16, 0.06), (0.17, -0.12), (0.08, -0.26), (0.025, -0.16)], s, hp(0, -0.24, 0).y, hp(0, -0.12, 0).y, PLATE, 'head', V((0, 0, m.HC.z))); tg(hp(0.05 * s, -0.17, 0.05), (0.9 * s, 0.1, 0.45), 0.2, 0.05, TRIM, flat=0.5, rings=4)
    tg(hp(0, -0.19, 0.12), (0, -0.05, -1), 0.22, 0.05, TRIM, flat=0.6, rings=4)
    for k in range(9): a = -1.7 + 3.4 * k / 8; tg(hp(0.13 * math.sin(a), 0.1 + 0.05 * math.cos(a), -0.02), (0.35 * math.sin(a), 0.8, -0.5), 0.62, 0.085, HAIR, part=m.hair, flat=0.5, rings=8, bend=V((0, 0.1, -1)), bendk=0.9)
    # shoulders: a mantle of fur, a great skull each side with its jaw over the arm, a tall flange by the neck
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.1), (0.36, 0.38, 0.24), PLATE, 0.25, 0.5, bone='chest'); skullface(m, u + V((0.2 * s, -0.06, 0.2)), 0.23, (0.75 * s, -0.7, 0.15), 'chest', PLATE, None, 3, 1); m.shell(s, x, (0.18, 0, -0.08), (0.27, 0.32, 0.15), PLATE, 0.7, 0.5)
        plaque(m, [(-0.24, 0.02), (-0.06, 0.02), (-0.05, 0.34), (-0.16, 0.46), (-0.26, 0.3)], s, u.y - 0.26, u.y + 0.26, TRIM, 'chest', u); c, d, r = m.on(f'upperarm.{x}', 0.55); [tg(c + V((0, math.sin(a) * r, math.cos(a) * r)), (0.6 * s, math.sin(a) * 0.5, math.cos(a) * 0.5 - 0.7), 0.3, 0.12, FUR, f'upperarm.{x}', part=m.hair, rings=4) for a in np.linspace(0, 6.28, 11)[:-1]]
        c, d, r = m.on(f'lowerarm.{x}', 0.25); [tg(c + V((0.09 * i * s, 0, r + 0.02)), (-0.4 * s, 0.3, 1), 0.2, 0.06, TRIM, f'lowerarm.{x}', rings=4) for i in range(3)]
        k = bh(f'lowerleg.{x}'); skullface(m, k + V((0, -0.2, 0.0)), 0.2, (0.15 * s, -1, 0.1), f'lowerleg.{x}', PLATE, None, 3, 1); f_ = bh(f'foot.{x}'); skullface(m, V((f_.x, f_.y - 0.36, 0.14)), 0.125, (0, -1, 0.25), f'toes.{x}', PLATE, None, 2, 0)
        for t, n in ((0.35, 13), (0.62, 13), (0.86, 12)): c, d, r = m.on(f'lowerleg.{x}', t); shag(m, c, r + 0.02, n, 0.4, 0.13, f'lowerleg.{x}')
    for j in range(2):
        for i in range(18): a = math.tau * (i + 0.5 * (j % 2)) / 18; loc, q = m.at(a, CH.z + 0.36 - 0.07 * j, far=2.4, c=(0, CH.y)); loc is not None and abs(loc.x) < 0.75 and tg(loc, q * 0.6 + V((0, 0, -0.6)), 0.2, 0.1, FUR, 'chest', part=m.hair, flat=0.5, rings=4, bend=V((0, 0, -1)), bendk=0.8)
    armour(m, PLATE, TRIM, LEATHER); boots(m, PLATE, 0.8); m.band(CH.z + 0.02, 0.4, PLATE, 'chest', th=0.05); m.belt(0.08, 0.2, PLATE, th=0.08); f = m.front(0, HP.z + 0.1) or HP; skullface(m, f + V((0, -0.08, 0.06)), 0.17, (0, -1, 0.05), 'hips', TRIM, None, 3, 1)
    g = m.front(0, CH.z) or CH; plaque(m, [(0, -0.3), (0.16, -0.14), (0.3, 0.1), (0.12, 0.16), (0, 0.06)], 1, g.y - 0.1, g.y - 0.03, TRIM, 'chest', V((0, 0, CH.z))); plaque(m, [(0, -0.3), (0.16, -0.14), (0.3, 0.1), (0.12, 0.16), (0, 0.06)], -1, g.y - 0.1, g.y - 0.03, TRIM, 'chest', V((0, 0, CH.z)))
    L = HP.z - 0.12; N.panel(m.bits, [f + V((0, -0.1 - 0.08 * t, -0.06 - L * 0.86 * t)) for t in np.linspace(0, 1, 7)], 0.27, 0.035, CLOTH, 'hips', taper=-0.1)
    for a in (-1.25, -0.8, 0.8, 1.25): p, q = m.at(a, HP.z + 0.05); p is not None and N.panel(m.bits, [p + q * (0.07 + 0.14 * t) + V((0, 0, -0.36 * t)) for t in np.linspace(0, 1, 4)], 0.26, 0.05, PLATE, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.15)
    # the cloak, from shoulder to heel, torn at the hem
    for k in range(9): u = (k - 4) / 4; P = [CH + V((0.4 * u, 0.32 - 0.12 * u * u, 0.24)), SP + V((0.5 * u, 0.42 - 0.1 * u * u, 0.0)), V((0.62 * u, HP.y + 0.56 - 0.1 * u * u, HP.z * 0.55)), V((0.72 * u, HP.y + 0.74 - 0.1 * u * u, 0.14 + 0.1 * (k % 2)))]; N.panel(m.bits, [curve_(P, t) for t in np.linspace(0, 1, 9)], 0.2, 0.035, CLOTH, 'spine' if abs(u) < 0.6 else 'spine', taper=-0.35)
    # Frostmourne: a ram's skull for a guard, a broad notched blade, runes down it
    hl = N.slot('r'); N.haft(m.bits, hl, -0.42, 0.16, 0.032, LEATHER, 'hand.r'); m.ball(hl(0, -0.45, 0), 0.06, METAL, 'hand.r', g=1); skullface(m, hl(0, 0.22, 0.0), 0.1, hl(0, 0, 1) - hl(0, 0, 0), 'hand.r', METAL, GLOW, 2, 0); skullface(m, hl(0, 0.22, 0.0), 0.1, hl(0, 0, -1) - hl(0, 0, 0), 'hand.r', METAL, GLOW, 2, 0)
    for q in (1, -1): cord(m, [hl(0.05 * q, 0.22, 0), hl(0.22 * q, 0.3, 0), hl(0.31 * q, 0.2, 0), hl(0.26 * q, 0.08, 0)], lambda t: 0.05 * (1 - 0.8 * t), METAL, 'hand.r', n=9, sides=7)
    m.blade(hl, [(-0.09, 0.09, 0.28), (-0.17, 0.17, 0.4), (-0.1, 0.1, 0.52), (-0.15, 0.15, 0.62), (-0.1, 0.1, 0.72), (-0.125, 0.125, 0.86), (-0.11, 0.11, 1.4), (-0.09, 0.09, 1.72), (0.0, 0.0, 2.02)], BLADE, th=0.035); [m.ball(hl(0, 0.62 + 0.13 * i, z), (0.028, 0.028, 0.03), GLOW, 'hand.r', g=1, seg=6, rings=4) for i in range(8) for z in (0.034, -0.034)]
    def paint(b):
        pl = MT(b, (12, 16, 26), (96, 112, 138)); pl = mix(pl, rgb(160, 188, 216), ss(0.1, 0.04, b.g) * 0.5); lt = C3(b, ((12, 12, 18), (38, 38, 50), (78, 80, 98)))
        return b.layer(lt, ((LEGS, lt), (HEAD, pl * 0.4), (PLATE, pl), (TRIM, MT(b, (52, 56, 66), (184, 194, 208))), (FUR, HR3(b, ((52, 56, 68), (128, 134, 148), (214, 222, 232)))), (HAIR, HR3(b, ((150, 156, 170), (222, 226, 234), (255, 255, 255)))), (CLOTH, mix(C3(b, ((8, 12, 26), (28, 38, 66), (62, 80, 116))), rgb(140, 170, 200), np.exp(-((b.ax - 0.34) / 0.012) ** 2) * (b.y < 0) * 0.7)), (LEATHER, lt), (METAL, MT(b, (70, 76, 90), (220, 228, 238))), (BLADE, mix(rgb(60, 130, 190), rgb(214, 244, 255), b.g)), (BONE, C3(b, ((120, 116, 104), (200, 196, 180), (246, 244, 232)))), (MOUTH, rgb(4, 6, 12) * one(b)), (GLOW, rgb(150, 236, 255) * one(b)), (EYE, rgb(150, 236, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[EYE, GLOW], strength=0.9)


@form
def marrowgar():
    AX = {'u': [(0.16, 0.12, 0.2), (0.75, 0.1, 0.62), (1.5, -0.05, 0.72), (2.05, -0.3, 0.1)], 'd': [(0.2, 0.05, -0.1), (0.72, -0.1, 0.16), (1.3, -0.25, 0.08), (1.62, -0.5, -0.5)]}; C0 = {}
    def bn(eb):
        c = eb['chest'].head.copy(); C0['c'] = c
        for s, x in SIDES:
            for k, P in AX.items():
                par = 'chest'
                for i in range(3): e = eb.new(f'{k}{i}.{x}'); a, b = P[i], P[i + 1]; e.head = c + V((a[0] * s, a[1], a[2])); e.tail = c + V((b[0] * s, b[1], b[2])); e.parent = eb[par]; par = e.name
    m = Man(KK, OUT, 'Marrowgar', leg=2.6, sh=0.36, arm=1.75, w=0.3, ak=0.28, lk=0.2, hk=0.4, fk=0.3, toes=0, waist=0.8, bones=bn, bend={'chest': 10, 'head': -10}, body_ratio=0.1); nolegs(m); tg, HP, SP, CH, HD = unpack(m)
    n0 = len(m.bits.verts); bones(m, ribs=5, k=1.5); prune(m, n0, lambda v: v.z < HP.z - 0.12 and abs(v.x) < 0.8); fingers(m, 0.26, 1.5); skullhead(m, (0, -0.18, 0.3), 1.9, 0.02); hp = m.hp; m.eyes(0.052, 0.025, (0.034, 0.024, 0.028), 0)
    # three more skulls, one under the first and one at each side, each lit within; a fan of spines behind them
    for c, r, d in (((0, -0.46, -0.16), 0.25, (0, -1, -0.05)), ((0.36, -0.28, 0.02), 0.22, (0.75, -1, 0)), ((-0.36, -0.28, 0.02), 0.22, (-0.75, -1, 0))):
        c = CH + V(c); skullface(m, c, r, d, 'chest', BONE, EYE, 3, 0); [tg(c + V((0.05 * k, 0.08, r * 0.85)), (0.25 * k, 0.25, 1), r * 0.9, 0.05, METAL, 'chest', rings=4) for k in (-1, 0, 1)]
    for k in range(9): u = (k - 4) / 4; tg(CH + V((0.4 * u, 0.12, 0.36 - 0.1 * u * u)), (0.55 * u, 0.15, 1), 0.95 - 0.35 * abs(u) + 0.12 * (k % 2), 0.075, METAL, 'chest', flat=0.55, rings=7, bend=V((0.3 * u, 0, 0.4)), bendk=0.4)
    for s, x in SIDES:
        m.ball(bh(f'upperarm.{x}') + V((0.02 * s, 0, 0.04)), (0.17, 0.17, 0.15), BONE, f'upperarm.{x}', g=0.6); [tg(bh(f'upperarm.{x}') + V((0.06 * s, 0.03 * i, 0.12)), (0.5 * s, 0.4 * i, 1), 0.28, 0.06, METAL, f'upperarm.{x}', rings=4) for i in (-1, 1)]
        for bone in (f'upperarm.{x}', f'lowerarm.{x}'): a, b_ = bh(bone), bt(bone); cord(m, [a, a.lerp(b_, 0.5), b_], lambda t: 0.075 * (1 + 0.7 * abs(2 * t - 1) ** 3), BONE, bone, n=9, sides=9, g=0.6)
        for k, P in AX.items():
            Q = [CH + V((p[0] * s, p[1], p[2])) for p in P]
            for i in range(2):
                a, b_ = Q[i], Q[i + 1]; cord(m, [a, a.lerp(b_, 0.5) + V((0, 0, 0.05)), b_], lambda t: 0.072 * (1 + 0.6 * abs(2 * t - 1) ** 3), BONE, f'{k}{i}.{x}', n=9, sides=8, g=0.6); m.ball(b_, (0.13, 0.12, 0.12), BONE, f'{k}{i}.{x}', g=0.7); tg(b_ + V((0, 0, 0.06)), (0.2 * s, 0.2, 1), 0.36, 0.07, METAL, f'{k}{i}.{x}', rings=4); tg(b_ + V((0, 0.06, 0)), (0.3 * s, 0.6, 0.5), 0.26, 0.055, METAL, f'{k}{i}.{x}', rings=4)
            a, e = Q[2], Q[3]; H_ = [a + V((-0.05 * s, 0, 0.02)), a + V((0.32 * s, -0.02, 0.18 if k == 'u' else 0.1)), a.lerp(e, 0.6) + V((0.24 * s, 0, 0.12)), e + V((0.05 * s, 0, 0)), e + V((-0.16 * s, -0.05, -0.42))]; cord(m, H_, lambda t: 0.17 * (0.55 + 1.2 * t) * (1 - t) ** 0.8 + 0.012, METAL, f'{k}2.{x}', n=15, sides=7, flat=0.35)
    # the heart: a cold light among the ribs, and what hangs below him, a tail of backbone and an iron-dark hip
    m.ball(CH + V((0, -0.08, -0.3)), (0.24, 0.2, 0.3), GLOW, 'chest', g=0.8); [tg(CH + V((0.1 * math.sin(a), -0.08 - 0.1 * math.cos(a), -0.35)), (0.7 * math.sin(a), -0.7 * math.cos(a), -0.5), 0.36, 0.1, GLOW, 'chest', rings=5, bend=V((0, 0, 1)), bendk=0.6) for a in np.linspace(0, 6.28, 8)[:-1]]
    for s in (1, -1): plaque(m, [(0.0, 0.0), (0.2, 0.16), (0.46, 0.2), (0.34, -0.02), (0.12, -0.16), (0, -0.22)], s, HP.y - 0.16, HP.y + 0.06, METAL, 'hips', HP)
    for i in range(6): p = HP + V((0, 0.05 + 0.04 * i, -0.16 - 0.13 * i)); m.ball(p, (0.1 - 0.012 * i,) * 2 + (0.06,), BONE, 'hips', g=0.5, seg=8, rings=5); [tg(p, (s, 0.1, 0.2), 0.2 - 0.025 * i, 0.04, BONE, 'hips', rings=3) for s in (1, -1)]
    # the axe: a thigh bone for a haft, a sheaf of ice for a blade
    hl = m.staff(-0.75, 1.1, 0.06, BONE); [m.ball(hl(0.07 * q, -0.8, 0), 0.11, BONE, 'hand.r', g=0.7) for q in (1, -1)]; d = hl(0, 1, 0) - hl(0, 0, 0)
    for q, L, y in ((1, 0.95, 0.72), (1, 1.1, 0.92), (1, 0.8, 1.08), (-1, 0.5, 0.8), (-1, 0.62, 1.0)): e = hl(q, 0.28, 0) - hl(0, 0, 0); tg(hl(0, y, 0), e, L, 0.2, GEM, 'hand.r', flat=0.3, rings=6, bend=d, bendk=0.35)
    tg(hl(0, 1.0, 0), d, 0.7, 0.16, GEM, 'hand.r', flat=0.35); ring(m.bits, hl(0, 0.7, 0), d.normalized(), 0.08, 0.1, 0.04, METAL, 'hand.r', sides=10)
    for c, a, k in (('Idle', 7, 1), ('Running_A', 11, 1), ('1H_Melee_Attack_Chop', 26, 1), ('Hit_A', 16, 0.5), ('Death_A', -40, 0.25)): O.key(c, lambda t, a=a, k=k: {f'{l}{i}.{x}': ((0, 1, 0), s * a * (1 - 0.3 * i) * (1 if l == 'u' else -0.8) * O.S(t, k, 0.12 * i)) for s, x in SIDES for l in 'ud' for i in range(3)})
    def paint(b):
        bn_ = mix(b.horn(rgb(52, 66, 74), rgb(132, 156, 160), rgb(224, 238, 236)), rgb(90, 210, 230), ss(0.7, 0.2, (b.pos - np.array(CH + V((0, -0.1, -0.2)), np.float32)).__pow__(2).sum(-1)[..., None] ** 0.5) * 0.35)
        return b.layer(bn_, ((HEAD, sockets(b, m, bn_, (8, 30, 46))), (BONE, bn_), (CLAW, bn_), (METAL, b.horn(rgb(20, 28, 34), rgb(66, 82, 90), rgb(150, 172, 178))), (GEM, mix(rgb(40, 150, 170), rgb(206, 252, 250), b.g)), (GLOW, mix(rgb(30, 160, 200), rgb(170, 246, 255), b.up * 0.5 + 0.5)), (MOUTH, rgb(8, 34, 48) * one(b)), (EYE, rgb(140, 246, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.92, glow=[EYE, GLOW, GEM], strength=0.8)


@form
def deathwhisper():
    m = Man(KK, OUT, 'Deathwhisper', leg=3.3, sh=0.27, arm=1.5, w=0.55, ak=0.4, lk=0.22, hk=0.3, fk=0.3, toes=0, waist=0.7, bend={'chest': 4, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = unpack(m); nolegs(m)
    fingers(m, 0.4, 1.35); skullhead(m, (0, -0.1, 0.14), 1.3, 0.03); hp = m.hp; m.eyes(0.052, 0.025, (0.03, 0.022, 0.026), 0)
    # the hood: a square tower open at the face, a rolled lip on top, a violet drop on its brow, long side boards to the breast
    lathe(m, hp(0, 0.07, -0.2), (0, 0.03, 1), [(0, 0.2), (0.1, 0.21), (0.42, 0.185), (0.72, 0.165), (0.8, 0.2), (0.86, 0.19), (0.84, 0.08)], CLOTH, 'head', 14); plaque(m, [(-0.13, 0.17), (0.13, 0.17), (0.14, 0.62), (0.18, 0.7), (-0.18, 0.7), (-0.14, 0.62)], 1, hp(0, -0.2, 0).y, hp(0, 0.0, 0).y, CLOTH, 'head', m.HC, 0.92)
    for s in (1, -1): cord(m, [hp(0.12 * s, -0.12, 0.2), hp(0.155 * s, -0.13, 0.0), hp(0.14 * s, -0.15, -0.22), hp(0.09 * s, -0.17, -0.5)], lambda t: 0.055, CLOTH, 'head', n=12, sides=7); plaque(m, [(0.1, 0.1), (0.135, 0.1), (0.16, 0.66), (0.125, 0.66)], s, hp(0, -0.23, 0).y, hp(0, -0.19, 0).y, TRIM, 'head', m.HC, 0.95)
    m.ball(hp(0, -0.21, 0.3), (0.055, 0.03, 0.085), GEM, 'head', g=0.9); tg(hp(0, -0.21, 0.34), (0, 0, 1), 0.15, 0.045, GEM, rings=4); ring(m.bits, hp(0, -0.2, 0.31), V((0, -1, 0)), 0.085, 0.03, 0.02, TRIM, 'head', sides=12)
    for s, x in SIDES:       # hooks of grey steel: one up by the head and over, two out along the arm
        u = bh(f'upperarm.{x}'); cord(m, [u + V((-0.1 * s, 0.06, 0.05)), u + V((0.0 * s, 0.06, 0.45)), u + V((0.02 * s, 0.04, 0.85)), u + V((0.14 * s, 0.0, 0.98)), u + V((0.26 * s, -0.04, 0.86))], lambda t: 0.075 * (1 - 0.75 * t ** 2), PLATE, 'chest', n=15, sides=7, flat=0.5)
        for dx, dz, dd, L in ((-0.05, 0.14, (0.75 * s, -0.2, 0.75), 0.62), (0.06, 0.06, (1 * s, -0.15, 0.3), 0.6), (0.04, -0.06, (0.9 * s, -0.3, -0.35), 0.46)): tg(u + V((dx * s, -0.03, dz)), dd, L, 0.17, PLATE, 'chest', flat=0.28, rings=7, bend=V((0, 0, 1)), bendk=0.4, profile=lambda t: 0.8 + 0.5 * t - 1.3 * t ** 4)
        m.cuff(f'upperarm.{x}', 0.1, 1.0, 0.04, 0.05, FIN); m.cuff(f'lowerarm.{x}', 0.0, 0.9, 0.04, 0.17, FIN, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.88,), 0.15, 0.05, 0.03, TRIM, 14); c, d, r = m.on(f'lowerarm.{x}', 0.4); m.ball(c + V((0, -r - 0.09, 0)), (0.07, 0.03, 0.06), GEM, f'lowerarm.{x}', g=0.9); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.7)
        for i in range(8): a = math.tau * i / 8; tg(h + V((0.0, 0.12 * math.sin(a), 0.12 * math.cos(a))), (0.2 * s, math.sin(a), math.cos(a)), 0.16, 0.05, GLOW, f'hand.{x}', rings=4)
        for k in range(3): c = bh(f'lowerarm.{x}').lerp(bh(f'hand.{x}'), 0.35 + 0.25 * k); N.panel(m.bits, [c + V((0, 0.02, -0.08)), c + V((0.03 * s, 0.05, -0.3)), c + V((0.02 * s, 0.08, -0.56 + 0.12 * k))], 0.15, 0.025, FIN, f'lowerarm.{x}', taper=0.5)
    # a narrow maroon breast, drops down its middle; the skirt: a pinched waist, a grey bell, five long icy petals
    N.girdle(m.bits, m.btree, CH.z - 0.04, 0.0, 0.36, 0.03, FIN, 'chest', far=0.4); m.band(SP.z + 0.06, 0.4, FIN, 'spine', th=0.03); [m.ball((m.front(0, z) or CH) + V((0, -0.06, 0)), (0.045, 0.03, 0.065), GEM, bo, g=0.9) for z, bo in ((CH.z - 0.02, 'chest'), (SP.z + 0.06, 'spine'))]
    m.belt(0.08, 0.1, TRIM, th=0.04); m.skirt(HP.z + 0.05, HP.z * 0.36, 0.2, 0.52, CLOTH2, wave=0.07, folds=5, legs=0.2, rows=8, flare=1.35); z1 = HP.z * 0.42
    for i in range(5): a = math.tau * i / 5; q = V((math.sin(a), -math.cos(a), 0)); o = V((0, 0.02, 0)); petal(m, a, [o + q * 0.44 + V((0, 0, z1 + 0.02)), o + q * 0.56 + V((0, 0, z1 * 0.72)), o + q * 0.72 + V((0, 0, z1 * 0.42)), o + q * 0.98 + V((0, 0, 0.18))], 0.17, 0.25, CLOTH2, WING, GEM, 'hips', 1.15)
    links(m, [V((0.5 * math.sin(a), 0.02 - 0.5 * math.cos(a), HP.z * 0.62 - 0.1 * math.cos(a))) for a in np.linspace(0, math.tau, 17)], 'hips', 0.06, METAL); u, w = bh('upperarm.l'), bh('upperarm.r')
    links(m, [u + V((0.1, -0.1, 0.2)), CH + V((0.1, -0.34, 0.05)), SP + V((-0.12, -0.3, 0.05)), SP + V((-0.3, -0.12, -0.05))], 'chest', 0.05, METAL); links(m, [w + V((-0.12, -0.1, 0.2)), CH + V((-0.12, -0.34, 0.02)), SP + V((0.12, -0.3, 0.0)), SP + V((0.3, -0.12, -0.1))], 'chest', 0.05, METAL); links(m, [w + V((-0.2, 0, 0.3)), w + V((-0.4, -0.05, 0.05)), w + V((-0.3, -0.1, -0.35)), w + V((-0.05, -0.2, -0.45))], 'chest', 0.05, METAL)
    def paint(b):
        bn_ = b.horn(rgb(90, 88, 70), rgb(182, 178, 146), rgb(246, 244, 214)); mr = C3(b, ((40, 10, 24), (106, 34, 56), (166, 84, 104)), 4.0); gy = C3(b, ((34, 42, 58), (86, 104, 128), (150, 172, 192)), 3.0); a = np.arctan2(b.x, -b.y); gy = mix(gy, rgb(26, 24, 40), ss(0.55, 0.9, np.sin(a * 5 + 1.5)) * 0.6); ic = C3(b, ((60, 140, 160), (142, 214, 222), (226, 252, 252)), 3.0); gy = mix(gy, ic, ss(0.62, 0.2, b.z / (HP.z * 0.55)) * 0.8)
        return b.layer(mr, ((HEAD, sockets(b, m, bn_, (16, 14, 26))), (BONE, bn_), (CLAW, bn_), (CLOTH, mr), (FIN, mr), (CLOTH2, gy), (WING, ic), (PLATE, mix(MT(b, (44, 44, 56), (176, 178, 190)), rgb(120, 50, 74), ss(0.4, 0.7, b.g) * 0.35)), (TRIM, MT(b, (60, 56, 66), (200, 196, 204))), (METAL, MT(b, (30, 34, 40), (130, 140, 148))), (GEM, mix(rgb(70, 40, 190), rgb(206, 180, 255), b.g)), (GLOW, mix(rgb(60, 60, 220), rgb(120, 255, 130), b.g)), (MOUTH, rgb(10, 8, 16) * one(b)), (EYE, rgb(130, 226, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.92, glow=[EYE, GLOW, GEM], strength=0.7)


def orclord(name, old):
    m = Hero(KK, OUT, name, 'knight', 'orc', dye=dict(skin=(rgb(64, 44, 26), rgb(200, 156, 108)) if old else (rgb(112, 100, 116), rgb(240, 232, 238)), hair=(rgb(12, 12, 16), rgb(84, 84, 98)) if old else (rgb(140, 140, 150), rgb(248, 248, 250))), tuck=0.94 if old else 1.0, keep=(HAIR,), pad=0.55 if not old else 0.6, grip=0.6); tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.22, brow=1.1); hp = m.hp; [tg(hp(0.05 * s, -0.16, -0.12), (0.15 * s, -0.3, 1), 0.11, 0.03, BONE, rings=4) for s in (1, -1)]; [tg(hp(0.12 * s, 0.02, 0.0), (1 * s, 0.35, 0.55), 0.3, 0.085, HEAD, flat=0.35) for s in (1, -1)]
    if old:       # the helm, down over the eyes to a point, two horns; the plaits, bound in leather; no face but the jaw
        lathe(m, hp(0, 0.03, -0.02), (0, -0.05, 1), [(0, 0.17), (0.06, 0.19), (0.18, 0.18), (0.26, 0.1), (0.3, 0)], METAL, 'head', 14); plaque(m, [(-0.16, 0.16), (0.16, 0.16), (0.15, -0.02), (0.06, -0.12), (0, -0.2), (-0.06, -0.12), (-0.15, -0.02)], 1, hp(0, -0.25, 0).y, hp(0, -0.12, 0).y, METAL, 'head', m.HC); plaque(m, [(0, 0.12), (0.07, 0.04), (0.04, -0.08), (0, -0.14), (-0.04, -0.08), (-0.07, 0.04)], 1, hp(0, -0.29, 0).y, hp(0, -0.24, 0).y, TRIM, 'head', m.HC); [m.ball(hp(0.065 * s, -0.255, 0.02), (0.028, 0.012, 0.012), EYE, 'head', rot((0, 1, 0), 0.4 * s), 1) for s in (1, -1)]
        for s in (1, -1): hornat(m, [hp(0.15 * s, 0, 0.1), hp(0.34 * s, -0.03, 0.12), hp(0.44 * s, -0.08, -0.02)], 0.08, pid=METAL); P = [hp(0.12 * s, -0.1, -0.12), CH + V((0.17 * s, -0.42, 0.0)), SP + V((0.17 * s, -0.42, 0.05)), HP + V((0.17 * s, -0.42, 0.05))]; Q = [curve_(P, i / 15) for i in range(16)]; [m.ball(c, (0.075, 0.065, 0.075), HAIR, 'head' if i < 3 else 'chest' if i < 9 else 'spine', g=0.6, seg=8, rings=6) for i, c in enumerate(Q)]; ring(m.bits, Q[12], V((0, 0, 1)), 0.075, 0.09, 0.025, LEATHER, 'spine', sides=9); [tg(Q[14] + V((0.03 * k, 0, 0)), (0.2 * k, 0, -1), 0.28, 0.06, HAIR, 'spine', part=m.hair) for k in (-1, 0, 1)]
    else: mane(m, 0.34, 0.07, n=9, a0=1.6, cap=(0.13, 0.13, 0.12)); tg(hp(0, 0.1, 0.16), (0, 0.8, 0.5), 0.3, 0.08, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.2)
    armour(m, PLATE, TRIM, LEATHER); boots(m, PLATE, 0.82); m.belt(0.07, 0.17, PLATE, th=0.07); f = m.front(0, HP.z + 0.08) or HP
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.07, 0.08, PLATE, th=0.05, sides=12); rings(m, f'lowerarm.{x}', (0.05, 0.95), 0.085, 0.07, 0.03, TRIM, 12); m.cuff(f'lowerleg.{x}', -0.05, 0.95, 0.07, 0.05, PLATE, th=0.05, sides=12); k = bh(f'lowerleg.{x}'); f_ = bh(f'foot.{x}')
        if old:
            m.shell(s, x, (0.04, 0, 0.1), (0.31, 0.34, 0.2), PLATE, 0.3, 0.6, bone='chest'); plaque(m, [(-0.24, 0.0), (0.05, -0.02), (0.1, 0.3), (0.02, 0.5), (-0.14, 0.44), (-0.26, 0.24)], s, u.y - 0.32, u.y + 0.2, PLATE, 'chest', u); m.shell(s, x, (0.16, 0, -0.06), (0.26, 0.3, 0.14), PLATE, 0.7, 0.6); m.ball(u + V((0.2 * s, -0.3, 0.16)), (0.07, 0.04, 0.05), EYE, 'chest', g=1); [tg(u + V((0.24 * s, -0.12, 0.22 - 0.14 * i)), (1 * s, -0.1, 0.8 - 0.8 * i), 0.4, 0.11, METAL, 'chest' if i == 0 else f'upperarm.{x}', bend=V((0, 0, 1)), bendk=0.6) for i in range(3)]; m.ball(k + V((0, -0.2, 0.02)), (0.13, 0.07, 0.1), TRIM, f'lowerleg.{x}', g=0.7)
        else:
            if x == 'r': skullface(m, u + V((0.12 * s, -0.08, 0.14)), 0.36, (0.45 * s, -1, 0.1), 'chest', PLATE, EYE, 4, 0); ring(m.bits, u + V((0.06 * s, 0, 0.3)), V((0.6 * s, -0.2, 1)), 0.27, 0.07, 0.04, TRIM, 'chest', sides=16); m.shell(s, x, (0.2, 0, -0.1), (0.25, 0.3, 0.14), PLATE, 0.75, 0.5)
            else: m.shell(s, x, (0.04, 0, 0.12), (0.34, 0.36, 0.24), PLATE, 0.3, 0.6, bone='chest', seg=16); [ring(m.bits, u + V(((0.1 + 0.12 * i) * s, 0, 0.12 - 0.05 * i)), V((1 * s, 0, 0.35)), 0.3 - 0.03 * i, 0.05, 0.03, TRIM, 'chest', sides=16) for i in range(2)]; m.shell(s, x, (0.2, 0, -0.08), (0.25, 0.3, 0.14), PLATE, 0.75, 0.5)
            skullface(m, k + V((0, -0.2, 0.0)), 0.15, (0, -1, 0.1), f'lowerleg.{x}', TRIM, FIN, 2, 0); skullface(m, V((f_.x, f_.y - 0.4, 0.13)), 0.12, (0, -1, 0.2), f'toes.{x}', TRIM, FIN, 2, 0); c, d, r = m.on(f'lowerleg.{x}', 0.0); shag(m, c, r + 0.05, 12, 0.24, 0.11, f'lowerleg.{x}')
    if old:       # the red tabard and its fur, a gorget of red cloth at the breast
        N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.3, 0.07, CLOTH, 'chest', far=0.55); shag(m, CH + V((0, 0, 0.2)), 0.36, 16, 0.24, 0.12, 'chest', out=0.8); P = [f + V((0, -0.1 - 0.1 * t, -0.04 - 0.9 * t)) for t in np.linspace(0, 1, 7)]; N.panel(m.bits, P, 0.31, 0.035, CLOTH, 'hips', taper=-0.1); [m.ball(p + V((w * s, -0.015, 0)), (0.035, 0.03, 0.11), FUR, 'hips', g=0.8, seg=8, rings=6) for i, p in enumerate(P) for s in (1, -1) for w in (0.155 + 0.003 * i,)]; [m.ball(P[-1] + V((0.07 * j, -0.015, 0)), (0.05, 0.03, 0.045), FUR, 'hips', g=0.8, seg=8, rings=6) for j in range(-2, 3)]
    else: m.ball(f + V((0, -0.08, 0)), (0.12, 0.05, 0.1), TRIM, 'hips', g=0.9); [N.panel(m.bits, [p + q * (0.06 + 0.12 * t) + V((0, 0, -0.3 * t)) for t in np.linspace(0, 1, 4)], 0.2, 0.05, PLATE, 'hips' if abs(a) < 0.3 else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.12) for a in (-1.3, -0.62, 0, 0.62, 1.3) for p, q in (m.at(a, HP.z + 0.03),) if p is not None]
    # the axe
    hl = m.staff(-0.75, 1.02, 0.042, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0)
    if old: m.blade(hl, [(0.05, 0.3, 0.5), (0.06, 0.62, 0.42), (0.06, 0.56, 0.72), (0.06, 0.66, 1.06), (0.05, 0.3, 0.98)], METAL, th=0.07); m.blade(hl, [(-0.4, -0.05, 0.6), (-0.56, -0.06, 0.78), (-0.36, -0.05, 0.98)], METAL, th=0.06); m.ball(hl(0.2, 0.76, 0), (0.12, 0.12, 0.12), GLOW, 'hand.r', g=0.9)
    else:
        for q in (1, -1): B = [(0.06, 0.26, 0.5), (0.05, 0.56, 0.36), (0.05, 0.5, 0.6), (0.06, 0.38, 0.8), (0.05, 0.56, 1.02), (0.05, 0.62, 1.26), (0.06, 0.24, 1.04)]; m.blade(hl, B if q > 0 else [(-b_, -a, y) for a, b_, y in B], METAL, th=0.06); E_ = [(0.5, 0.6, 0.36), (0.44, 0.54, 0.6), (0.33, 0.43, 0.8), (0.5, 0.6, 1.02), (0.56, 0.67, 1.26)]; m.blade(hl, E_ if q > 0 else [(-b_, -a, y) for a, b_, y in E_], GLOW, th=0.03)
        skullface(m, hl(0, 0.94, 0), 0.12, hl(0, 0, 1) - hl(0, 0, 0), 'hand.r', TRIM, EYE, 2, 0); tg(hl(0, 1.0, 0), d, 0.42, 0.08, METAL, 'hand.r'); [cord(m, [hl(0.09 * math.cos(a0 + 5 * t), -0.5 + 1.1 * t, 0.09 * math.sin(a0 + 5 * t)) for t in np.linspace(0, 1, 9)], 0.022, GLOW, 'hand.r', n=26, sides=5) for a0 in (0, 3.14)]
    def paint(b):
        if old: pl = MT(b, (34, 34, 46), (128, 126, 142)); pl = mix(pl, rgb(206, 40, 32), (np.maximum(filigree(b, 3.0), 0) * 0.8 + ss(0.7, 0.9, b.noise(4.0, 2, 8)) * 0.3)); sk = C3(b, ((64, 44, 26), (140, 100, 62), (200, 156, 108))); tr = MT(b, (96, 18, 16), (226, 84, 62)); hr = HR3(b, ((120, 124, 116), (196, 200, 188), (246, 248, 238)))
        else: pl = MT(b, (40, 32, 56), (150, 138, 172)); sk = C3(b, ((112, 100, 116), (188, 176, 188), (240, 232, 238))); tr = MT(b, (84, 46, 20), (232, 172, 96)); hr = HR3(b, ((18, 16, 24), (50, 46, 62), (104, 98, 122)))
        lt = C3(b, ((26, 20, 32), (62, 52, 72), (108, 96, 118)))
        return b.layer(lt, ((LEGS, lt), (HEAD, facepaint(b, m, sk, rgb(40, 24, 34), rgb(70, 40, 50))), (HAIR, hr), (PLATE, pl), (TRIM, tr), (LEATHER, lt), (METAL, MT(b, (44, 46, 60), (196, 198, 212))), (CLOTH, C3(b, ((66, 6, 10), (140, 20, 26), (196, 66, 62)))), (FUR, HR3(b, ((150, 140, 126), (224, 216, 202), (255, 252, 246)))), (BONE, C3(b, ((140, 120, 84), (220, 204, 164), (250, 244, 220)))), (MOUTH, rgb(12, 4, 8) * one(b)), (GLOW, mix(rgb(210, 10, 24), rgb(255, 130, 120), b.g)), (FIN, rgb(255, 170, 40) * one(b)), (EYE, rgb(255, 60, 44) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.92, glow=[EYE, GLOW, FIN], strength=0.7)
@form
def saurfang(): orclord('Saurfang', False)
@form
def overlord(): orclord('Overlord', True)


def heap(name):
    def lumps(m, bl):       # the sewn heap over the body: a tall lopsided head-lump leaning to his right, a swell under it, the jowl out to his left
        H, C, S = m.HD, m.CH, m.SP; bl(H + V((-0.02, -0.02, 0.2)), 0.42, 1.0, 0.95, 1.05); bl(H + V((-0.08, 0.02, 0.56)), 0.33, 0.95, 0.9, 1.1); bl(H + V((-0.14, 0.05, 0.84)), 0.2, 1, 1, 1); bl(H + V((-0.4, -0.06, 0.1)), 0.28); bl(C + V((0.02, -0.12, -0.05)), 0.5, 1.1, 0.95, 1.0); bl(H + V((0.36, -0.12, 0.16)), 0.3, 1.2, 1, 1.0); bl(S + V((0.1, -0.16, -0.08)), 0.5, 1.0, 0.95, 1.0)
    m = Man(KK, OUT, name, leg=2.35, sh=0.66, arm=1.55, w=1.5, ak=1.15, lk=1.7, hk=1.7, fk=1.9, bend={'spine': 3, 'chest': 8, 'head': -10}, wide=1.95, belly=1.5, hump=1.2, waist=1.3, fingers=0, toes=3, spine=1.2, body_ratio=0.07, more=lumps); tg, HP, SP, CH, HD = unpack(m)
    def lid(hb): hb(0, 0.03, 0, 0.1)
    m.head((0, 0.1, 0.2), lid, 1.0); far = lambda a, z: m.at(a, z, far=2.6)
    skin = lambda x, z: m.front(x, z) or V((x, -0.4, z)); hz = HD.z
    def eyeball(c, r, pid, d=(0, -1, 0)):      # the ball, its iris and a slit; heavy lids round it
        c, d = V(c), V(d).normalized(); m.ball(c, r, BONE, 'head', g=0.9, seg=14, rings=10); q = d.to_track_quat('-Y', 'Z'); m.ball(c + d * r * 0.62, (r * 0.58, r * 0.46, r * 0.58), pid, 'head', q, 0.8); m.ball(c + d * r * 0.96, (r * 0.2, r * 0.16, r * 0.34), MOUTH, 'head', q, 0)
    # the great eye on his right cheek in its folds; the small weeping face at the top: one shut eye, a crooked mouth of teeth
    e = skin(-0.42, hz + 0.16); eyeball(e + V((0, 0.02, 0)), 0.13, GEM); [cord(m, [e + V((0.2 * math.cos(a), -0.05 - 0.04 * math.sin(a * 0 + 1), 0.13 * math.sin(a) * k)) for a in np.linspace(0, math.pi, 7)], 0.05, LID, 'head', n=12, sides=7) for k in (1, -1)]
    f = skin(-0.02, hz + 0.44); m.ball(f + V((0.0, 0.02, 0)), (0.17, 0.09, 0.12), MOUTH, 'head', rot((0, 1, 0), 0.5), 0.1); [cord(m, [f + V((0.2 * math.cos(a) * 1.0, -0.05, 0.15 * math.sin(a))) for a in np.linspace(0, math.tau, 13)], 0.035, FIN, 'head', n=24, sides=6)]
    for k in range(5): u = (k - 2) / 2; tg(f + V((0.13 * u, -0.07, 0.11 - 0.03 * u * u)), (0.05 * u, -0.15, -1), 0.1, 0.028, CLAW, rings=3); tg(f + V((0.12 * u, -0.07, -0.11 + 0.03 * u * u)), (0.05 * u, -0.15, 1), 0.09, 0.028, CLAW, rings=3)
    g = skin(0.16, hz + 0.62); m.ball(g + V((0, 0.0, 0)), (0.05, 0.03, 0.028), EYE, 'head', g=1); [cord(m, [g + V((-0.09, -0.02, 0.02 * k)), g + V((0, -0.05, 0.05 * k)), g + V((0.09, -0.01, 0.02 * k))], 0.028, LID, 'head', n=8, sides=6) for k in (1, -1)]
    # the jaw: a beast's mouth grown sideways out of his left cheek, red lips, yellow tusks both ways, an eye at the end of the lower lip
    o = HD + V((0.36, -0.36, 0.12)); m.ball(o + V((0.3, -0.05, 0.02)), (0.36, 0.2, 0.15), MOUTH, 'head', rot((0, 1, 0), -0.08), 0.1)
    U = [o + V((-0.12, -0.05, 0.12)), o + V((0.12, -0.14, 0.24)), o + V((0.42, -0.12, 0.27)), o + V((0.7, -0.04, 0.2))]; L = [o + V((-0.14, -0.08, 0.0)), o + V((0.1, -0.2, -0.18)), o + V((0.42, -0.2, -0.22)), o + V((0.78, -0.12, -0.1))]
    cord(m, U, lambda t: 0.13 - 0.03 * t, GUM, 'head', n=16, sides=9); cord(m, [p + V((0, -0.07, -0.08)) for p in U], 0.045, FIN, 'head', n=16, sides=7); cord(m, L, lambda t: 0.15 - 0.02 * t, GUM, 'head', n=16, sides=9); cord(m, [p + V((0, -0.08, 0.1)) for p in L], 0.05, FIN, 'head', n=16, sides=7); m.ball(o + V((0.26, 0.1, 0.05)), (0.42, 0.2, 0.26), LID, 'head', g=0.3)
    for i in range(6): t = 0.12 + 0.16 * i; p = curve_(U, t); q = curve_(L, t); tg(p + V((0, -0.1, -0.08)), (0.05, -0.1, -1), 0.17 + 0.07 * (i % 2), 0.05, CLAW, rings=4); tg(q + V((0, -0.11, 0.1)), (0.05, -0.1, 1), 0.2 + 0.08 * ((i + 1) % 2), 0.055, CLAW, rings=4)
    eyeball(L[3] + V((0.06, -0.04, 0.02)), 0.125, TUNIC, (0.75, -1, 0)); cord(m, [HD + V((0.1, -0.44, 0.0)), HD + V((0.13, -0.56, -0.25)), HD + V((0.16, -0.54, -0.52))], lambda t: 0.09 * (1 - 0.6 * t), LID, 'head', n=10, sides=8)
    c = HD + V((0.52, 0.02, 0.5)); m.ball(c + V((-0.1, 0.06, -0.12)), (0.3, 0.24, 0.26), GUM, 'head', g=0.3); cord(m, [c, c + V((0.18, -0.05, 0.14)), c + V((0.32, -0.12, 0.13))], lambda t: 0.1 * (1 - 0.35 * t), GUM, 'head', n=9, sides=8); [tg(c + V((0.06 * i, 0.05, 0.08 + 0.03 * i)), (0.1, 0.4, 1), 0.15, 0.05, HAIR, rings=3) for i in range(5)]; p = c + V((0.36, -0.14, 0.12)); m.ball(p, (0.1, 0.09, 0.08), GUM, 'head'); [tg(p + V((0.05, -0.02, 0.02 * k)), (1, -0.4, 0.35 * k), 0.15, 0.05, CLAW, rings=3) for k in (1, -1)]; m.ball(p + V((0.03, -0.08, 0.03)), 0.022, EYE, 'head', g=1)
    # odd arms: the right in green shell with a stump of a third above it and orange claws; the left shaggy, bone claws
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        if x == 'r':
            for t in (0.1, 0.45, 0.8): c, d, r = m.on('upperarm.r', t); m.ball(c, (0.2, r + 0.09, r + 0.09), PLATE, 'upperarm.r', g=0.5)
            m.cuff('lowerarm.r', 0.0, 0.9, 0.09, 0.12, PLATE, th=0.06, sides=11); [tg(m.on('lowerarm.r', 0.3 * i)[0] + V((0, 0, 0.2)), (-0.6, 0.1, 1), 0.2, 0.09, CLAW, 'lowerarm.r', rings=4) for i in range(4)]; P = [u + V((0.05, 0.15, 0.1)), u + V((-0.22, 0.1, 0.36)), u + V((-0.46, 0.0, 0.42)), u + V((-0.66, -0.06, 0.34))]; cord(m, P, lambda t: 0.13 * (1 - 0.35 * t), PLATE, 'chest', n=12, sides=8); [tg(P[3], (-1, -0.3 * k, -0.3), 0.2, 0.05, PLATE, 'chest', rings=4) for k in (-1, 0, 1)]
        else:
            for t, n in ((0.2, 11), (0.6, 11)):
                for bone in ('upperarm.l', 'lowerarm.l'): c, d, r = m.on(bone, t); [tg(c + V((0, math.sin(a) * r, math.cos(a) * r)), (0.5, math.sin(a) * 0.5, math.cos(a) * 0.5 - 0.5), 0.34, 0.14, HAIR, bone, part=m.hair, rings=4) for a in np.linspace(0, 6.28, n)[:-1]]
        for i, t in enumerate((0.45, 0.8)): c, d, r = m.on(f'lowerleg.{x}', t); shag(m, c, r + 0.01, 13, 0.3, 0.13, f'lowerleg.{x}', HAIR)
        c, d, r = m.on(f'upperleg.{x}', 0.6); shag(m, c, r, 13, 0.34, 0.15, f'upperleg.{x}', HAIR)
    m.claws(0.36, 0.085, n=3, spread=0.2, droop=0.9); m.toeclaws(0.13, 0.08, 3)
    # holes in the belly showing orange, and the stitches that hold him
    for a, z, r in ((-0.22, HP.z + 0.22, 0.13), (0.16, HP.z + 0.1, 0.1), (-0.5, SP.z + 0.3, 0.06)): p, q = far(a, z); p is not None and (m.ball(p + q * -0.02, (r * 1.25, 0.06, r), GLOW, 'hips', rot((0, 1, 0), 0.4), 0.7), cord(m, [p + q * 0.02 + V((r * 1.3 * math.cos(b_), 0, r * 1.05 * math.sin(b_))) for b_ in np.linspace(0, math.tau, 12)], 0.03, LID, 'hips', n=22, sides=6))
    for P, bo in (([(-0.9, CH.z + 0.1), (0.1, CH.z - 0.08)], 'chest'), ([(0.5, SP.z + 0.3), (0.42, HP.z)], 'spine'), ([(-0.95, SP.z + 0.1), (-0.8, HP.z)], 'spine'), ([(2.4, CH.z + 0.2), (3.6, SP.z)], 'chest')): seam(m, P, bo, n=9, r=0.018)
    COATS = {'festergut': (((96, 58, 36), (196, 148, 110), (238, 204, 164)), (40, 190, 180), (40, 190, 180)), 'rotface': (((66, 66, 50), (162, 154, 126), (220, 216, 184)), (190, 30, 30), (50, 90, 220))}
    def paint(b, C):
        sk = C3(b, C[0], 2.6); sk = mix(sk, rgb(150, 110, 100) * b.occ, ss(0.55, 0.75, b.noise(2.2, 3, 5)) * 0.4); br = HR3(b, ((30, 20, 14), (78, 54, 38), (134, 104, 78))); gn = C3(b, ((40, 48, 26), (104, 114, 70), (170, 176, 124))); lp = C3(b, ((78, 14, 26), (160, 54, 62), (222, 124, 116)))
        return b.layer(sk, ((LEGS, sk), (HEAD, sk), (LID, sk * 0.92), (GUM, mix(lp, br, ss(0.1, 0.6, b.up) * 0.7)), (HAIR, br), (PLATE, gn), (FIN, lp), (CLAW, C3(b, ((120, 84, 26), (222, 186, 100), (252, 238, 184)))), (BONE, rgb(246, 238, 214) * one(b)), (GEM, rgb(*C[1]) * one(b)), (TUNIC, rgb(*C[2]) * one(b)), (FUR, rgb(40, 24, 20) * one(b)), (GLOW, mix(rgb(170, 60, 14), rgb(255, 170, 70), b.g)), (MOUTH, rgb(26, 12, 10) * one(b)), (EYE, rgb(255, 236, 170) * one(b))))
    coated(m, lambda b, C: paint(b, C) * 0.92, COATS, 'festergut', glow=[EYE, GLOW], strength=0.35)
@form
def festergut(): heap('Festergut')


@form
def putricide():
    m = Hero(KK, OUT, 'Putricide', 'knight', 'deathless', dye=dict(skin=(rgb(96, 116, 100), rgb(236, 244, 228)), hair=(rgb(50, 18, 44), rgb(186, 120, 160)))); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):
        hb(0, 0.03, 0.1, 0.135, 0.92, 1.05, 1.15); hb(0, -0.05, -0.01, 0.1, 1.0, 0.95, 1.0); hb(0, -0.12, 0.055, 0.045, 1.8, 0.7, 0.6); hb(0, -0.17, 0.0, 0.03, 0.9, 1.1, 1.7); hb(0, -0.1, -0.2, 0.065, 1.05, 0.9, 0.8)
        for s in (1, -1): hb(0.052 * s, -0.135, 0.025, 0.03, 1.1, 0.8, 0.8, neg=True); hb(0.07 * s, -0.06, -0.12, 0.035, 0.7, 1, 1.8)
    m.head((0, -0.2, 0.12), sculpt, 1.35); hp = m.hp; m.ball(hp(0, -0.12, -0.115), (0.075, 0.06, 0.1), MOUTH, 'head', g=0); [tg(hp(0.03 * k, -0.155, -0.045), (0, 0, -1), 0.045, 0.02, BONE, rings=3) for k in (-1, 0, 1)]
    m.ball(hp(-0.055, -0.155, 0.03), (0.03, 0.014, 0.018), EYE, 'head', g=1); lathe(m, hp(0.06, -0.13, 0.035), (0.15, -1, 0.05), [(0, 0.075), (0.07, 0.085), (0.09, 0.075), (0.08, 0.055)], TRIM, 'head', 14); m.ball(hp(0.07, -0.2, 0.038), (0.06, 0.02, 0.06), GEM, 'head', g=0.9); ring(m.bits, hp(0, 0.02, 0.06), V((0, 0.1, 1)), 0.18, 0.035, 0.015, LEATHER, 'head', sides=16)
    for s in (1, -1):
        for k in range(9): tg(hp(0.13 * s, 0.05 - 0.012 * k, 0.1 - 0.02 * k), (1 * s, 0.25 - 0.05 * k, 0.28 - 0.1 * k), 0.4 + 0.07 * (k % 3), 0.034, HAIR, part=m.hair, rings=6, bend=V((0, 0, -1)), bendk=0.35)
        tg(hp(0.13 * s, 0.02, 0.0), (1 * s, 0.3, 0.3), 0.14, 0.06, HEAD, flat=0.4)
    for i in range(3): [tg(hp(0.075 * math.sin(a), -0.05 - 0.09 * math.cos(a), -0.23 - 0.03 * i), (0.2 * math.sin(a), -0.15, -1), 0.22 - 0.03 * i, 0.05, FUR, part=m.hair, flat=0.5, rings=4) for a in np.linspace(-1.3, 1.3, 7 - i)]
    # the coat: buttoned and belted at a narrow waist, a tall collar, split and flaring wide from the hip, darker inside
    N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.4, 0.03, CLOTH, 'chest', far=0.5); m.band(SP.z + 0.06, 0.34, CLOTH, 'spine', th=0.03); m.belt(0.1, 0.08, LEATHER, th=0.04)
    for s, x in SIDES: tg(HD + V((0.16 * s, 0.04, -0.1)), (0.7 * s, -0.1, 1), 0.36, 0.17, CLOTH, 'chest', flat=0.3); m.cuff(f'upperarm.{x}', 0.05, 1.0, 0.03, 0.05, FUR if x else CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 0.4, 0.05, 0.07, CLOTH); rings(m, f'lowerarm.{x}', (0.5, 0.65, 0.8, 0.95), 0.025, 0.09, 0.02, BONE, 11); c = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.4); m.ball(c, (0.14, 0.11, 0.075), BONE, f'hand.{x}'); rings(m, f'lowerleg.{x}', (0.35, 0.5, 0.65), 0.015, 0.07, 0.02, TRIM, 11)
    f = m.front(0, SP.z) or SP
    for i, z in enumerate((SP.z + 0.12, HP.z + 0.1, HP.z - 0.02)): p = m.front(0, z) or f; [(m.ball(p + V((0.05 * s, -0.07, 0)), (0.04, 0.02, 0.04), LEATHER, 'spine' if i == 0 else 'hips', g=0.9)) for s in (1, -1)]
    m.skirt(HP.z + 0.1, HP.z * 0.3, 0.26, 0.66, CLOTH, wave=0.07, folds=7, legs=0.85, rows=8, n=30, gap=0.35, flare=1.1); m.skirt(HP.z + 0.05, HP.z * 0.4, 0.2, 0.52, FIN, wave=0.03, folds=7, legs=0.85, rows=5, n=24, gap=0.5, name='lining')
    for a in (0.42, -0.42, 1.3, -1.3, 2.4, -2.4): q = V((math.sin(a), -math.cos(a), 0)); tg(q * 0.58 + V((0, 0, HP.z * 0.33)), q * 0.25 + V((0, 0, -1)), 0.3, 0.14, CLOTH, f"upperleg.{'l' if a > 0 else 'r'}", flat=0.25, rings=4)
    m.claws(0.38, 0.05, n=4, spread=0.1, pid=BONE); m.toeclaws(0.13, 0.05, 3, pid=TRIM)
    def paint(b):
        sk = C3(b, ((96, 116, 100), (178, 196, 176), (236, 244, 228))); gn = C3(b, ((34, 44, 20), (82, 100, 50), (144, 162, 98)), 3.0); wh = C3(b, ((116, 116, 90), (208, 208, 176), (250, 250, 228)))
        return b.layer(mix(wh, gn, ss(0.3, 0.1, b.front) * 0.6), ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(50, 60, 60), rgb(90, 60, 70))), (HAIR, HR3(b, ((50, 18, 44), (116, 56, 98), (186, 120, 164)))), (FUR, wh), (CLOTH, mix(gn, gn * 0.45, ss(0.75, 1.0, np.sin(np.arctan2(b.x, -b.y) * 11 + b.noise(2.0) * 3)) * 0.5)), (FIN, gn * 0.4), (LEATHER, C3(b, ((20, 20, 14), (54, 54, 42), (104, 104, 86)))), (TRIM, C3(b, ((96, 70, 30), (192, 156, 84), (240, 216, 150)))), (BONE, C3(b, ((120, 110, 80), (206, 196, 154), (248, 242, 212)))), (GEM, mix(rgb(40, 130, 150), rgb(190, 246, 250), b.g)), (MOUTH, rgb(50, 26, 20) * one(b)), (EYE, rgb(255, 224, 90) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.92, glow=[EYE, GEM], strength=0.5)


def jewel(m, p, k, bone, pid=GEM): p = V(p) + V((0, 0.055, 0)); m.bits.add([p + V(v) * k for v in ((0, -0.06, 0.13), (0.075, -0.03, 0), (0, -0.05, -0.15), (-0.075, -0.03, 0), (0, -0.09, 0.0), (0, 0.03, 0))], [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0), (1, 5, 0), (2, 5, 1), (3, 5, 2), (0, 5, 3)], pid, [0.8, 0.4, 0.2, 0.6, 1, 0], bone)
@form
def bloodprince():
    m = Hero(KK, OUT, 'Bloodprince', 'knight', 'bloodelf', dye=dict(skin=(rgb(40, 50, 82), rgb(178, 196, 222)), hair=(rgb(90, 100, 150), rgb(236, 242, 255))), light=(0.93, 0.96, 1.0), bare=True); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.12, brow=0.9, jaw=0.95, eye=(0.026, 0.01, 0.013)); hp = m.hp; longears(m, 1.0)
    for k in range(4): tg(hp(-0.036 + 0.024 * k, -0.17, -0.055), (0, -0.1, -1), 0.05, 0.015, BONE, rings=3)
    # the crown: a band low on the brow, a jewelled plate rising from it, a long horn each side up and in at the tip
    ring(m.bits, hp(0, 0.01, 0.11), V((0, 0.12, 1)), 0.175, 0.07, 0.025, TRIM, 'head', sides=16); jewel(m, hp(0, -0.17, 0.19), 0.55, 'head')
    for s in (1, -1):
        cord(m, [hp(0.15 * s, 0.0, 0.1), hp(0.28 * s, 0.02, 0.15), hp(0.34 * s, 0.03, 0.29), hp(0.27 * s, 0.02, 0.45)], lambda t: 0.055 * (1 - 0.8 * t ** 1.5), TRIM, 'head', n=15, sides=7, flat=0.6); cord(m, [hp(0.1 * s, -0.1, 0.14), hp(0.15 * s, -0.09, 0.23), hp(0.12 * s, -0.08, 0.31)], lambda t: 0.04 * (1 - 0.85 * t), TRIM, 'head', n=9, sides=6); [jewel(m, hp(a * s, -0.05, z), 0.32, 'head') for a, z in ((0.25, 0.13), (0.33, 0.29))]
        tg(hp(0.08 * s, -0.12, 0.1), (0.35 * s, -0.2, -1), 0.66, 0.085, HAIR, part=m.hair, flat=0.5, rings=8, bend=V((0.1 * s, -0.1, -1)), bendk=0.4)
    mane(m, 0.62, 0.085, n=11, a0=1.1, cap=(0.135, 0.145, 0.14))
    f = m.front(0, CH.z) or CH; cord(m, [bh('upperarm.l') + V((-0.1, -0.12, 0.12)), f + V((0.1, -0.06, 0.04)), f + V((0, -0.06, -0.02)), f + V((-0.1, -0.06, 0.04)), bh('upperarm.r') + V((0.1, -0.12, 0.12))], 0.035, TRIM, 'chest', n=20, sides=6); jewel(m, f + V((0, -0.08, -0.04)), 0.75, 'chest')
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.07), (0.24, 0.27, 0.13), PLATE, 0.2, 0.6, bone='chest'); m.shell(s, x, (0.13, 0, 0.0), (0.21, 0.24, 0.11), PLATE, 0.55, 0.6); m.shell(s, x, (0.2, 0, -0.08), (0.16, 0.2, 0.09), PLATE, 0.8, 0.6); [ring(m.bits, u + V(((0.04 + 0.1 * i) * s, 0, 0.12 - 0.06 * i)), V((0.7 * s, 0, 0.7 - 0.3 * i)), 0.22 - 0.02 * i, 0.035, 0.025, TRIM, 'chest' if i == 0 else f'upperarm.{x}', sides=14) for i in range(2)]; jewel(m, u + V((0.05 * s, -0.24, 0.08)), 0.85, 'chest'); tg(u + V((0.1 * s, 0.02, 0.14)), (0.6 * s, 0.1, 1), 0.26, 0.09, TRIM, 'chest', bend=V((0, 0, 1)), bendk=0.4)
        rings(m, f'lowerarm.{x}', (0.15, 0.3, 0.45, 0.6, 0.75, 0.9), 0.012, 0.07, 0.018, FUR, 12); N.panel(m.bits, [u + V((-0.02 * s, 0.2, 0.05)), u + V((0.02 * s, 0.32, -0.5)), u + V((0.0, 0.42, -1.05)), u + V((-0.02 * s, 0.46, -1.6))], 0.36, 0.03, CLOTH, 'chest', taper=0.1)
    # the sash wound low, a jewel in the knot, a pointed apron of three jewels, wrapped hip cloths over a long split skirt
    m.belt(0.14, 0.16, LEATHER, th=0.03); m.belt(0.02, 0.1, TRIM, th=0.05); q0 = m.front(0, HP.z + 0.04) or HP; jewel(m, q0 + V((0, -0.08, 0)), 0.85, 'hips'); m.skirt(HP.z + 0.04, 0.08, 0.23, 0.37, CLOTH, wave=0.06, folds=8, legs=0.75, rows=8, n=30, gap=0.12); m.skirt(HP.z + 0.03, HP.z * 0.42, 0.32, 0.41, FIN, wave=0.03, folds=4, legs=0.4, rows=5, n=26, gap=0.24)
    P = [q0 + V((0, -0.07 - 0.13 * t, -0.03 - (HP.z - 0.42) * t)) for t in np.linspace(0, 1, 9)]; P = [p + V((0, -0.07, 0)) for p in P]; W = (0.1, 0.15, 0.17, 0.19, 0.2, 0.17, 0.13, 0.07, 0.01); vs = [p + V((w * k, 0 if k else -0.02, 0)) for p, w in zip(P, W) for k in (-1, 0, 1)]; m.bits.add(vs + [v + V((0, 0.03, 0)) for v in vs], [t for i in range(8) for k in range(2) for t in ((i * 3 + k, i * 3 + k + 3, i * 3 + k + 4, i * 3 + k + 1), (27 + i * 3 + k, 27 + i * 3 + k + 1, 27 + i * 3 + k + 4, 27 + i * 3 + k + 3))] + [t for i in range(8) for t in ((i * 3, 27 + i * 3, 30 + i * 3, 3 + i * 3), (i * 3 + 2, i * 3 + 5, 32 + i * 3, 29 + i * 3))], TUNIC, [0.0, 1.0, 0.0] * 18, 'hips'); [cord(m, [p + V((w * s, -0.01, 0)) for p, w in zip(P, W)], 0.02, TRIM, 'hips', n=22, sides=5) for s in (1, -1)]; [jewel(m, P[i] + V((0, -0.03, 0)), 0.62, 'hips') for i in (2, 4, 6)]
    shoes(m, LEATHER, 1.15)
    COATS = {'princekeleseth': (((44, 42, 52), (112, 106, 116), (182, 174, 180)), ((32, 16, 9), (86, 46, 25), (146, 86, 52)), ((20, 11, 9), (56, 31, 22), (104, 66, 48)), ((44, 22, 12), (136, 72, 36)), ((190, 44, 0), (255, 124, 30)), ((96, 84, 92), (176, 164, 172), (226, 216, 222))), 'valanar': (((40, 50, 82), (110, 126, 164), (178, 196, 222)), ((8, 24, 40), (26, 62, 92), (74, 128, 160)), ((14, 18, 30), (36, 46, 66), (80, 94, 118)), ((36, 60, 74), (130, 176, 190)), ((30, 190, 200), (200, 255, 250)), ((90, 100, 150), (170, 182, 222), (236, 242, 255))), 'keleseth': (((88, 70, 56), (174, 150, 126), (232, 214, 190)), ((66, 12, 12), (142, 34, 30), (206, 94, 76)), ((26, 14, 12), (62, 38, 32), (112, 80, 66)), ((60, 66, 24), (170, 178, 84)), ((230, 90, 10), (255, 214, 120)), ((110, 108, 112), (196, 194, 200), (250, 248, 250))), 'taldaram': (((62, 56, 96), (132, 128, 176), (198, 196, 228)), ((84, 32, 8), (172, 74, 26), (232, 146, 80)), ((30, 16, 16), (70, 40, 34), (122, 80, 66)), ((80, 50, 30), (206, 156, 100)), ((235, 90, 10), (255, 210, 120)), ((66, 60, 100), (128, 120, 170), (200, 194, 232)))}
    def paint(b, C):
        m.wash = np.array(C[0][1], np.float32) / np.array(COATS['valanar'][0][1], np.float32)      # (each prince's own colour of skin)
        sk = muscle(b, m, C3(b, C[0], 4.0), rgb(*C[0][0]) * 0.7, 0.5); ro = C3(b, C[1], 3.0); dk = C3(b, C[2], 3.0); tr = MT(b, C[3][0], C[3][1]); return b.layer(sk, ((LEGS, dk), (HEAD, np.clip(b.src * m.wash, 0, 1)), (HAIR, HR3(b, C[5])), (CLOTH, dk), (FIN, ro), (TUNIC, mix(ro, tr, filigree(b, 5.0) * 0.6)), (PLATE, mix(MT(b, C[1][0], C[1][2]), tr, ss(0.12, 0.05, b.g) * 0.6)), (LEATHER, dk), (TRIM, tr), (FUR, C3(b, ((100, 92, 80), (176, 166, 150), (230, 222, 208)))), (BONE, rgb(240, 236, 220) * one(b)), (GEM, mix(rgb(*C[4][0]), rgb(*C[4][1]), b.g)), (MOUTH, rgb(10, 6, 14) * one(b)), (EYE, rgb(236, 246, 255) * one(b))))
    coated(m, lambda b, C: paint(b, C) * 0.92, COATS, 'valanar', glow=[EYE, GEM], strength=0.6)


@form
def lanathel():
    def bn(eb):
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.1 * s, 0.14, 0.15)); a.tail = c + V((0.75 * s, 0.2, 0.5)); a.parent = eb['chest']
    m = Man(KK, OUT, 'Lanathel', bones=bn, **{**LADY, 'leg': 3.25}); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.05, female=True, brow=0.6, jaw=0.85, eye=(0.022, 0.009, 0.012)); hp = m.hp; longears(m, 0.9)
    # the crown: a fan of seven steel blades behind her head, red between them, the middle one jewelled; a bird's beak of a circlet on her brow
    c = hp(0, 0.1, 0.05); star = []
    for k in range(7): a = (k - 3) * 0.44; L = (0.78, 0.64, 0.74, 0.56)[abs(k - 3)]; star += [(math.sin(a - 0.22) * 0.33, math.cos(a - 0.22) * 0.33), (math.sin(a) * L, math.cos(a) * L)]
    star += [(math.sin(3 * 0.44 + 0.22) * 0.33, math.cos(3 * 0.44 + 0.22) * 0.33), (0.16, -0.12), (-0.16, -0.12)]; slab(m, [(c.x + a, c.z + z) for a, z in star], c.y - 0.01, c.y + 0.05, PLATE, 'head', 0.97)
    for k in range(7):
        a = (k - 3) * 0.44; L = (0.86, 0.7, 0.82, 0.62)[abs(k - 3)]; d = V((math.sin(a), 0, math.cos(a))); n_ = V((math.cos(a), 0, -math.sin(a)))
        for q in (1, -1): cord(m, [c + d * 0.24 + n_ * 0.1 * q + V((0, -0.03, 0)), c + d * L * 0.55 + n_ * 0.085 * q + V((0, -0.05, 0)), c + d * L + V((0, -0.06, 0))], lambda t: 0.034 * (1 - 0.6 * t), TRIM, 'head', n=9, sides=6)
    jewel(m, c + V((0, -0.05, 0.42)), 1.35, 'head'); jewel(m, hp(0, -0.17, 0.12), 0.7, 'head'); [cord(m, [hp(0.02 * s, -0.17, 0.05), hp(0.11 * s, -0.13, 0.1), hp(0.2 * s, -0.02, 0.2), hp(0.26 * s, 0.0, 0.4)], lambda t: 0.036 * (1 - 0.7 * t), TRIM, 'head', n=12, sides=6) for s in (1, -1)]; [cord(m, [hp(0.12 * s, 0.0, -0.02), hp(0.2 * s, -0.03, 0.02), hp(0.24 * s, -0.04, 0.14)], lambda t: 0.04 * (1 - 0.7 * t), TRIM, 'head', n=8, sides=6) for s in (1, -1)]
    mane(m, 0.34, 0.08, n=9, a0=1.3, cap=(0.13, 0.14, 0.13)); plait(m, [hp(0.12, -0.04, -0.08), CH + V((0.17, -0.24, 0.02)), SP + V((0.15, -0.26, 0.05)), HP + V((0.16, -0.27, 0.05)), HP + V((0.16, -0.3, -0.3))], 0.05, ('head', 'chest', 'spine', 'hips'))
    for s, x in SIDES:
        # a wing: the arm up to a jewelled claw over her shoulder, the skin hanging from it in folds to a row of talons at her hip
        w = f'wing.{x}'; o = CH + V((0.12 * s, 0.16, 0.1)); T = CH + V((0.86 * s, 0.14, 0.74)); cord(m, [o, o + V((0.22 * s, 0.08, 0.22)), T], lambda t: 0.075 * (1 - 0.3 * t), BONE, w, n=11, sides=8); m.ball(T, (0.1, 0.09, 0.09), BONE, w, g=0.8); cord(m, [T + V((-0.08 * s, 0, -0.02)), T + V((0.1 * s, -0.04, 0.12)), T + V((0.4 * s, -0.1, 0.1)), T + V((0.62 * s, -0.14, -0.05))], lambda t: 0.085 * (1 - 0.9 * t), TRIM, w, n=11, sides=7, flat=0.6); jewel(m, T + V((0.12 * s, -0.09, 0.05)), 0.8, w)
        n = 6; E = [V((T.x + (0.0 + 0.09 * i) * s if i < 5 else T.x + 0.4 * s, CH.y + 0.36 - 0.13 * i, HP.z - 0.16 + 0.03 * (i % 2))) for i in range(n)]; E = [V(((0.28 + 0.21 * i) * s, CH.y + 0.36 - 0.08 * i, HP.z - 0.16 + 0.02 * i)) for i in range(n)]; top = [o.lerp(T, min(1, 0.25 + 0.17 * i)) + V((0, 0, 0.0)) for i in range(n)]; R = 9; vs, gs = [], []
        for off in (0, 0.05):
            for r_ in range(R):
                t = r_ / (R - 1)
                for i in range(2 * n - 1):
                    a_, b_ = i // 2, (i + 1) // 2; p = top[a_].lerp(top[b_], 0.5).lerp(E[a_].lerp(E[b_], 0.5), t) + V((0.1 * s * math.sin(math.pi * t), (0.07 * t if i % 2 else 0) + 0.05 * math.sin(math.pi * t) + off, (0.13 * t if i % 2 else 0))); vs.append(p); gs.append(0.55 if i % 2 else 1.0)
        N_ = 2 * n - 1; fs = [(r_ * N_ + i, r_ * N_ + i + 1, (r_ + 1) * N_ + i + 1, (r_ + 1) * N_ + i) for r_ in range(R - 1) for i in range(N_ - 1)]; o2 = R * N_; rim = [r_ * N_ for r_ in range(R)] + [(R - 1) * N_ + i for i in range(1, N_)] + [r_ * N_ + N_ - 1 for r_ in range(R - 2, -1, -1)] + list(range(N_ - 2, 0, -1)); m.bits.add(vs, fs + [tuple(o2 + j for j in f_[::-1]) for f_ in fs] + [(rim[k], o2 + rim[k], o2 + rim[(k + 1) % len(rim)], rim[(k + 1) % len(rim)]) for k in range(len(rim))], WING, gs, w)   # (closed round its edge, so both faces show)
        for i in range(n): cord(m, [top[i], top[i].lerp(E[i], 0.5) + V((0.1 * s, 0.03, 0)), E[i]], lambda t: 0.026 * (1 - 0.35 * t), BONE, w, n=9, sides=6); lathe(m, E[i] + V((0, 0, 0.05)), (0.05 * s, 0, -1), [(0, 0.03), (0.0, 0.06), (0.1, 0.055), (0.12, 0.035)], TRIM, w, 8); tg(E[i] + V((0, 0, -0.05)), (0.06 * s, -0.1, -1), 0.36, 0.055, TRIM, w, flat=0.55, rings=5, bend=V((-0.3 * s, 0, 0)), bendk=0.4)
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.012, 0.03, LEATHER, sides=12); m.cuff(f'lowerarm.{x}', 0.55, 1.0, 0.03, 0.07, TRIM, th=0.03, sides=12); m.shell(s, x, (0.0, 0, 0.02), (0.1, 0.12, 0.06), FIN, 0.4); p = m.front(0.1 * s, CH.z + 0.1); p and m.ball(p + V((0, 0.03, 0)), (0.115, 0.07, 0.1), FIN, 'chest', g=0.6)
    f = m.front(0, CH.z + 0.1) or CH; jewel(m, f + V((0, -0.08, 0.02)), 0.95, 'chest'); N.girdle(m.bits, m.btree, CH.z + 0.04, 0.0, 0.08, 0.02, FIN, 'chest', far=0.45)
    m.belt(0.02, 0.1, TRIM, th=0.04); m.skirt(HP.z + 0.06, 0.06, 0.29, 0.47, CLOTH, wave=0.08, folds=9, legs=0.6, rows=9, n=34, flare=1.25); [jewel(m, V((0, HP.y - (0.3 + 0.16 * t) - 0.05, HP.z + 0.02 - (HP.z - 0.45) * t)), 1.0 - 0.3 * t, 'hips') for t in np.linspace(0, 1, 5)]; [cord(m, [V((0.13 * s * (1 - 0.8 * t) + 0.02 * s * math.sin(t * 15), HP.y - (0.3 + 0.16 * t) - 0.02, HP.z + 0.04 - (HP.z - 0.3) * t)) for t in np.linspace(0, 1, 11)], 0.022, TRIM, 'hips', n=24, sides=5) for s in (1, -1)]
    h = bh('hand.r').lerp(bt('hand.r'), 0.8); jewel(m, h + V((-0.02, -0.02, -0.16)), 1.7, 'hand.r', GLOW); [tg(h + V((0, 0, -0.1)), (0.8 * math.cos(a), 0.8 * math.sin(a), 0.3), 0.2, 0.06, GLOW, 'hand.r', rings=4) for a in np.linspace(0, 6.28, 6)[:-1]]
    for c_, a, k in (('Idle', 5, 1), ('Running_A', 9, 1), ('1H_Melee_Attack_Chop', 24, 1), ('Hit_A', 12, 0.5), ('Death_A', -20, 0.25)): O.key(c_, lambda t, a=a, k=k: {f'wing.{x}': ((0, 1, 0), -s * a * O.S(t, k, 0)) for s, x in SIDES})
    def paint(b):
        sk = C3(b, ((74, 92, 88), (152, 172, 164), (214, 228, 216)), 4.0); rd = C3(b, ((74, 6, 10), (160, 22, 28), (222, 76, 66)), 3.0); rd = mix(rd, rgb(60, 4, 10), ss(0.5, 0.9, np.sin(np.arctan2(b.x, -b.y) * 14)) * 0.5); wg = b.hide(rgb(84, 84, 92), rgb(140, 138, 146), rgb(190, 186, 190), 3.0)
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(30, 40, 40), rgb(110, 20, 30))), (HAIR, HR3(b, ((18, 10, 12), (48, 30, 32), (96, 70, 70)))), (CLOTH, rd), (FIN, C3(b, ((70, 26, 10), (150, 70, 34), (214, 134, 84)))), (PLATE, C3(b, ((60, 14, 8), (130, 40, 22), (190, 90, 56)))), (WING, mix(wg * 0.75, wg, b.g)), (BONE, C3(b, ((76, 70, 66), (150, 142, 132), (214, 208, 196)))), (TRIM, MT(b, (74, 70, 72), (214, 210, 206))), (LEATHER, C3(b, ((36, 16, 10), (84, 44, 28), (140, 88, 62)))), (GEM, mix(rgb(90, 190, 10), rgb(232, 255, 90), b.g)), (GLOW, mix(rgb(120, 200, 10), rgb(240, 255, 120), b.g)), (MOUTH, rgb(20, 6, 8) * one(b)), (EYE, rgb(200, 255, 90) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.92, glow=[EYE, GEM, GLOW], strength=0.7)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
