# The old world's people, made again to WoW's own proportions (Steve, 2026-12-23: every older mob held against a large picture of its
# own; these had been KayKit's squat figures in WoW's clothes). Man (outkit.py) with citadelfolk.py's kit:
#
#   woodbandit  Defias Bandit: brown vest over an olive shirt, spiked steel shoulders, red mask, patched olive breeches, laced brown boots
#   footpad     Syndicate Rogue: near-black studded leathers and hood thrown back, dark breeches, tall cuffed boots, orange mask
#   bandit      Wastewander Thief: tan vest open at the throat, puffed ribbed shoulders, arms bound in grey cloth, no mask, a chin beard
#   banditmage  Defias Rogue Wizard: a black robe over blue-grey, a cowl of the same, wide cuffs, red mask, a wooden stave
#   shadowmage  Dalaran Wizard: violet robe, the city's eye in gold on the breast, long grey hair, a wand with a green stone
#   crusader    Scarlet Crusader: red plate and black mail, white tabard with the red flame, sword and round red shield
#   inquisitor  Scarlet Sorcerer: red robe with a dark skirt under a pointed panel, flared silver shoulders, a circlet
#   buccaneer   Bloodsail Swashbuckler: open white shirt, red breeches, grey cuffed boots, black gloves, a scimitar, a red kerchief
#
#   python scripts/blender/oldfolk.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from citadelfolk import *
from citadelfolk import FORMS as _C, tube, unpack
from outhalls import visage, facepaint, trunk
from herokit import Hero
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f

HOOD = 42
PINK = ((136, 84, 62), (222, 164, 130), (250, 208, 176))
MAN = dict(leg=3.15, sh=0.31, arm=1.42, w=0.94, ak=0.82, lk=0.8, hk=0.95, fk=1.0, toes=0, fingers=3, waist=0.95, wide=1.2, more=lambda m, bl: [bl(m.HP.lerp(m.CH, t), 0.185, 1.12, 0.84, 1) for t in (0.2, 0.4, 0.6)])
def flesh(b, c=PINK): s = getattr(K, 'SKIN', None); return b.hide(*s) if s else C3(b, c, 6.0)      # (a player's figure (herokit.py): its race's own)
def crop(m, L=0.24, n=9, a0=1.25):      # hair swept back off the brow to the nape
    mane(m, L, 0.07, n=n, a0=a0, cap=(0.13, 0.145, 0.13)); hp = m.hp; [m.tg(hp(0.028 * j, -0.105, 0.165 - 0.004 * j * j), (0.25 * j, 0.75, 0.75), 0.15, 0.05, HAIR, part=m.hair, flat=0.5, rings=6, bend=V((0, 0.6, -1)), bendk=1.6) for j in (-2.4, -1.2, 0, 1.2, 2.4)]; [m.ball(hp(0.125 * s, -0.01, -0.02), (0.018, 0.035, 0.07), HAIR, 'head', g=0.3) for s in (1, -1)]
def longhair(m, L, n=11): mane(m, L, 0.07, n=n, a0=1.05, cap=(0.125, 0.135, 0.12)); hp = m.hp; [m.tg(hp(0.13 * s, -0.09, 0.0), (0.05 * s, -0.12, -1), L * 1.1, 0.05, HAIR, part=m.hair, flat=0.55, rings=8, bend=V((0, 0, -1)), bendk=0.4) for s in (1, -1)]; [m.tg(hp(0.012 * s, -0.09 + 0.05 * j, 0.185), (1.0 * s, -0.75 + 0.5 * j, 0.1), 0.3, 0.085, HAIR, part=m.hair, flat=0.5, rings=8, bend=V((0.0, 0.1, -1)), bendk=1.7) for s in (1, -1) for j in (0, 1)]
def brows(m, pid=HAIR, w=0.075): [m.tg(m.hp(0.018 * s, -0.158, 0.05), (1 * s, 0.12, 0.28), w, 0.018, pid, sides=5, rings=4) for s in (1, -1)]
def ears(m): [m.ball(m.hp(0.135 * s, 0.01, 0.0), (0.02, 0.035, 0.05), HEAD, 'head') for s in (1, -1)]
def mask(m, L=0.36, pid=CLOTH):      # the kerchief over nose and mouth, a flat cloth from ear to ear hanging to a point below the chin
    # (its top edge lies under the eyes, which on a player's head are at -0.03 to 0.003, and rises only over the nose between them)
    hp = m.hp; R, C = 8, 13; top = lambda a: -0.046 + 0.012 * math.exp(-((a / 0.12) ** 2)); vs, gs = [], []
    for o in (0.0, -0.014):
        for i in range(R):
            t = i / (R - 1); w = 1.5 * (1 - 0.93 * max(0, (t - 0.3) / 0.7) ** 1.2)
            for j in range(C): u = 2 * j / (C - 1) - 1; a = u * w; r = (0.158 + 0.012 * math.sin(t * 7 + 3 * abs(u))) + o; ch = 0.035 * math.exp(-((a / 0.3) ** 2)) * (1 - abs(2 * t - 0.3)); vs.append(hp(math.sin(a) * r * 0.93, -math.cos(a) * (r * 1.08 + ch) + 0.0, top(a) * (1 - t) + (0.012 - L) * t)); gs.append(1 - 0.5 * t)
    f = [(i * C + j, i * C + j + 1, (i + 1) * C + j + 1, (i + 1) * C + j) for i in range(R - 1) for j in range(C - 1)]; q = R * C; rim = [j for j in range(C)] + [i * C + C - 1 for i in range(1, R)] + [(R - 1) * C + j for j in range(C - 2, -1, -1)] + [i * C for i in range(R - 2, 0, -1)]
    m.bits.add(vs, [x[::-1] for x in f] + [tuple(q + k for k in x) for x in f] + [(rim[k], rim[(k + 1) % len(rim)], q + rim[(k + 1) % len(rim)], q + rim[k]) for k in range(len(rim))], pid, gs, 'head'); ring(m.bits, hp(0, 0.03, -0.07), V((0, 0.05, 1)), 0.135, 0.05, 0.02, pid, 'head', sides=16)
def boots(m, pid, top, z=0.7, cuff=0.05, sole=LEATHER):      # to z of the shin, a cuff turned over at the top
    for s, x in SIDES:
        m.cuff(f'lowerleg.{x}', 1 - z, 1.02, 0.045, 0.028, pid, th=0.03, sides=13); m.cuff(f'lowerleg.{x}', 1 - z - 0.05, 1 - z + 0.13, 0.04 + cuff, 0.05, top, th=0.03, sides=13); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.075), (0.105, 0.225, 0.088), pid, f'toes.{x}', g=0.6); m.ball((f.x, f.y - 0.1, 0.02), (0.11, 0.232, 0.03), sole, f'toes.{x}', g=0.3)
def laces(m, bone, ts, out, pid=TRIM): [ring(m.bits, c, (d + V((0.12 * (-1) ** i, 0.1, 0))).normalized(), r + out, 0.022, 0.012, pid, bone, sides=12) for i, t in enumerate(ts) for c, d, r in (m.on(bone, t),)]
def buckle(m, dz=0.05, h=0.1, w=0.075): m.belt(dz, h, LEATHER, th=0.045); f = m.front(0, m.HP.z + dz + h * 0.5) or m.HP; m.ball(f + V((0, -0.055, 0)), (w, 0.022, w * 0.75), METAL, 'hips', g=0.95); m.ball(f + V((0, -0.068, 0)), (w * 0.55, 0.018, w * 0.4), LEATHER, 'hips', g=0.3)
def sword(m, L=0.95, w=0.062, guard=0.15, pid=METAL, curve=0.0):
    hl = m.staff(-0.14, 0.1, 0.024, LEATHER); m.ball(hl(0, -0.16, 0), 0.038, TRIM, 'hand.r'); m.blade(hl, [(-guard, guard, 0.09), (-guard * 0.9, guard * 0.9, 0.14)], TRIM, th=0.035); m.blade(hl, [(-w + curve * t * t, w * (1 + 0.6 * abs(curve) * 4 * t * (1 - t)) + curve * t * t, 0.14 + (L - 0.14) * t) for t in np.linspace(0, 0.82, 6)] + [(curve - 0.004, curve + 0.004, L)], pid, th=0.022); return hl
def tunic(m, pid, z0=-0.28, out=0.0, L=0.42, bone='chest'): N.girdle(m.bits, m.btree, m.CH.z + z0, out, L, 0.028, pid, bone, far=0.6)


def rogue(name, cut):
    m = Hero(KK, OUT, name, 'knight', 'human', dye=dict(hair=(rgb(44, 24, 12), rgb(150, 96, 56)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.12, brow=0.75, jaw=1.15, eye=(0.018, 0.008, 0.011)); hp = m.hp; crop(m, 0.4 if cut != 'defias' else 0.26); brows(m); ears(m)
    if cut != 'thief': mask(m)
    else: [tg(hp(0.03 * k, -0.165, -0.12), (0.12 * k, -0.25, -1), 0.13, 0.05, HAIR, part=m.hair, rings=5) for k in (-1, 0, 1)]; [tg(hp(0.012 * s, -0.175, -0.05), (0.8 * s, 0, -0.4), 0.075, 0.018, HAIR, rings=4) for s in (1, -1)]
    # the vest: laid over breast and back, laced down the front, a collar standing at the neck
    f = m.front(0, CH.z - 0.05) or CH; lathe(m, HD + V((0, 0.03, -0.1)), V((0, -0.2, 1)), [(0, 0.24), (0.06, 0.2), (0.13, 0.185), (0.13, 0.16)], FIN, 'chest', 18); z0 = SP.z + 0.02
    for i in range(6): z = CH.z + 0.1 - 0.095 * i; p = m.front(0, z); p and [m.ball(p + V((0.03 * s, -0.012, 0)), (0.026, 0.012, 0.009), TRIM, 'chest' if z > CH.z - 0.16 else 'spine', rot((0, 1, 0), 0.5 * s), 1) for s in (1, -1)]
    buckle(m); [m.ball(p + q * 0.045, (0.065, 0.04, 0.07), LEATHER, 'hips', g=0.6) for a in (-1.15, 1.2) for p, q in (m.at(a, HP.z + 0.06),) if p is not None]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        if cut == 'defias':
            m.shell(s, x, (0.07, 0, 0.05), (0.2, 0.22, 0.15), METAL, 0.35, 0.65); m.shell(s, x, (0.15, 0, -0.04), (0.17, 0.2, 0.09), METAL, 0.6, 0.6); [tg(u + V(((0.05 + 0.1 * i) * s, 0.09 * j, 0.17 - 0.055 * i - 0.03 * abs(j))), ((0.2 + 0.35 * i) * s, 0.35 * j, 1), 0.15, 0.06, METAL, f'upperarm.{x}', rings=4) for i in range(3) for j in ((-1, 1) if i % 2 else (-1.3, 0, 1.3))]
            m.cuff(f'lowerarm.{x}', 0.12, 0.98, 0.035, 0.05, FIN, th=0.03); laces(m, f'lowerarm.{x}', (0.2, 0.9), 0.055, LEATHER)
        elif cut == 'syndicate':
            for i, (ox, oz, q) in enumerate(((0.03, 0.04, 1.0), (0.12, -0.01, 0.92), (0.2, -0.07, 0.84))): m.shell(s, x, (ox, 0, oz), (0.18 * q, 0.21 * q, 0.1 * q), FIN, 0.4, 0.6)
            m.cuff(f'lowerarm.{x}', 0.1, 1.05, 0.075, 0.035, FIN, th=0.03); m.cuff(f'lowerarm.{x}', 0.05, 0.2, 0.07, 0.085, TRIM, th=0.025); [m.ball(u + V((0.1 * s + 0.05 * s * i, -0.18, 0.1 - 0.05 * i)), 0.02, METAL, f'upperarm.{x}', g=1, seg=8, rings=5) for i in range(3)]
        else:
            [ring(m.bits, u + V((0.14 * s, 0, 0)), V((1 * s, 0, -0.15 + 0.5 * i)), 0.215 - 0.02 * abs(i), 0.06, 0.035, TUNIC, f'upperarm.{x}', sides=15, bulge=0.03) for i in (-1, 0, 1)]; m.shell(s, x, (0.09, 0, 0.0), (0.2, 0.22, 0.19), TUNIC, 0.4, 0.3)
            for bone, a, b_, n in ((f'lowerarm.{x}', 0.02, 0.95, 6), (f'upperarm.{x}', 0.72, 0.98, 2)): laces(m, bone, np.linspace(a, b_, n), 0.012, CLOTH2); [ring(m.bits, c, (d + V((0.15 * (-1) ** i, 0.12, 0))).normalized(), r + 0.022, 0.075, 0.02, CLOTH2, bone, sides=12, bulge=0.01) for i, t in enumerate(np.linspace(a, b_, n)) for c, d, r in (m.on(bone, t),)]
        # breeches gathered in folds over the boot, patched at the thigh
        c, d, r = m.on(f'lowerleg.{x}', 0.16); m.ball(c, (r + 0.045, r + 0.05, 0.13), TUNIC2, f'lowerleg.{x}', g=0.4)
        if cut == 'defias': c, d, r = m.on(f'upperleg.{x}', 0.55 if s > 0 else 0.4); m.ball(c + V((0.02 * s, -r - 0.002, 0)), (0.06, 0.014, 0.08), LEATHER, f'upperleg.{x}', rot((0, 1, 0), 0.3 * s), 0.7)
    boots(m, FIN, FIN if cut != 'syndicate' else TRIM, 0.62 if cut != 'thief' else 0.5, 0.045); [laces(m, f'lowerleg.{x}', (0.5, 0.64, 0.78, 0.92), 0.045, LEATHER) for x in 'lr']
    if cut == 'syndicate': m.ball(HD + V((0, 0.13, -0.06)), (0.2, 0.13, 0.12), FIN, 'chest', g=0.35)      # the hood, thrown back
    sword(m, {'defias': 0.92, 'syndicate': 0.6, 'thief': 0.68}[cut], 0.058, 0.13)
    C = dict(defias=dict(hair=((38, 20, 14), (96, 56, 38), (160, 104, 72)), mask=((70, 8, 10), (164, 26, 30), (226, 80, 70)), vest=((50, 24, 12), (124, 66, 34), (184, 114, 66)), shirt=((52, 46, 14), (120, 108, 44), (178, 164, 84)), legs=((46, 44, 12), (112, 108, 38), (170, 164, 76)), trim=((96, 84, 60), (214, 196, 150))),
             syndicate=dict(hair=((14, 12, 14), (42, 38, 44), (92, 86, 98)), mask=((140, 60, 6), (236, 128, 22), (255, 190, 84)), vest=((22, 24, 36), (56, 60, 80), (110, 116, 144)), shirt=((24, 26, 38), (60, 64, 84), (112, 118, 144)), legs=((22, 26, 32), (54, 60, 72), (98, 106, 122)), trim=((60, 66, 96), (156, 164, 196))),
             thief=dict(hair=((14, 14, 18), (44, 42, 50), (96, 92, 104)), mask=((70, 60, 30), (140, 122, 74), (190, 172, 118)), vest=((80, 68, 36), (164, 144, 90), (218, 200, 142)), shirt=((92, 78, 40), (178, 156, 98), (230, 212, 154)), legs=((70, 56, 24), (148, 122, 66), (204, 178, 112)), trim=((90, 40, 24), (190, 100, 66))))[cut]
    gl = abs(bh('lowerarm.l').x); hx = abs(bh('hand.l').x)
    def paint(b):
        sk = flesh(b); q = {k: C3(b, v, 3.0) for k, v in C.items() if len(v) == 3}; le = C3(b, ((22, 14, 10), (62, 42, 30), (116, 84, 60))); a = np.arctan2(b.x, -b.y)
        # the shirt under the vest; the vest open in a V at the throat; bare arms below the sleeve; gloves
        vest = mix(q['vest'], q['vest'] * 0.5, ss(0.05, 0.02, np.abs(np.abs(a) - 0.55)) * 0.7); body = np.where(b.ax > 0.2 + 0.03, q['shirt'], vest); deep = {'defias': 0.32, 'syndicate': 0.16, 'thief': 0.8}[cut]; body = mix(body, sk if cut == 'thief' else q['shirt'], ss(0.015, -0.015, b.ax - deep * (b.z - CH.z + (0.1 if cut != 'thief' else 0.12))) * (b.y < 0)); body = np.where(b.ax > gl - (0.1 if cut != 'thief' else 0.16), sk, body); body = np.where(b.z > HD.z + 0.02, sk, body); body = np.where(b.ax > hx - 0.03, sk if cut == 'defias' else le, body); body = np.where(b.z < HP.z + 0.05, q['legs'], body)
        st = MT(b, (74, 80, 96), (226, 232, 240)); lg = mix(q['legs'], q['legs'] * 0.62, ss(0.4, 0.9, np.sin(b.z * 34 + b.x * 12)) * 0.3)
        return b.layer(body, ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(84, 46, 34), rgb(160, 84, 74))), (HAIR, HR3(b, C['hair'])), (CLOTH, mix(q['mask'], q['mask'] * 0.6, ss(0.5, 0.95, np.sin(b.z * 70 + a * 3)) * 0.35)), (CLOTH2, C3(b, ((66, 74, 70), (138, 146, 138), (196, 202, 192)))), (TUNIC, q['shirt']), (TUNIC2, lg), (FIN, q['vest']), (LEATHER, le), (TRIM, MT(b, *C['trim'])), (METAL, st), (EYE, rgb(60, 50, 44) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[], strength=0)
TUNIC2 = 33
@form
def woodbandit(): rogue('Woodbandit', 'defias')
@form
def footpad(): rogue('Footpad', 'syndicate')
@form
def bandit(): rogue('Bandit', 'thief')



ROBE = dict(leg=3.1, sh=0.3, arm=1.42, w=0.9, ak=0.78, lk=0.45, hk=0.95, fk=0.95, toes=0, fingers=3, waist=0.98)
WOMAN = {**LADY, 'fingers': 3}
def front_panel(m, pid, w, L, off=0.32, z=0.05, taper=-0.1, tip=0.0, th=0.03):      # a strip down the middle of a skirt, laid on its cloth
    HP = m.HP; ps = []
    for t in np.linspace(0, 1, 8):
        zz = HP.z + z - L * t; loc = None
        for e in m.extra:
            h = K.hit(K.surface([e]), V((0, -4, zz)), V((0, 1, 0)))[0]; loc = h if h and (loc is None or h.y < loc.y) else loc
        ps.append(V((0, (loc.y if loc else HP.y - off) - 0.022, zz)))
    N.panel(m.bits, ps, w, th, pid, 'hips', taper=taper)
def collar(m, pid, r=0.2, h=0.12, out=0.03): lathe(m, m.HD + V((0, 0.03, -0.1)), V((0, -0.15, 1)), [(0, r + 0.05), (h * 0.5, r), (h, r + out), (h, r + out - 0.03), (h * 0.5, r - 0.03)], pid, 'chest', 18)
def sleeves(m, pid, trim=None, out=0.15, up=0.03):
    for s, x in SIDES:
        m.cuff(f'upperarm.{x}', 0.05, 1.02, up, up + 0.02, pid, th=0.03); m.cuff(f'lowerarm.{x}', 0.0, 0.94, up + 0.01, out, pid, th=0.03, sides=14); trim and rings(m, f'lowerarm.{x}', (0.86,), out - 0.02, 0.08, 0.03, trim, 14)
def stave(m, y0=-1.0, y1=0.75, r=0.03, pid=LEATHER): return m.staff(y0, y1, r, pid, wob=0.02)
def wand(m, gem=GEM):      # a short dark rod, a green crystal held in claws
    hl = m.staff(-0.2, 0.42, 0.028, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); lathe(m, hl(0, 0.42, 0), d, [(0, 0.03), (0.08, 0.085), (0.24, 0.1), (0.42, 0.0)], gem, 'hand.r', 7); [m.tg(hl(0.05 * math.cos(a), 0.36, 0.05 * math.sin(a)), hl(math.cos(a) * 0.6, 1, math.sin(a) * 0.6) - hl(0, 0, 0), 0.2, 0.045, METAL, 'hand.r', bend=d, bendk=0.8, rings=5) for a in np.linspace(0, 6.28, 4)[:-1]]; return hl
def mace(m, L=0.62, k=1.0, pid=METAL, spikes=True):
    hl = m.staff(-0.18, L, 0.028, LEATHER); c = hl(0, L, 0); m.ball(c, 0.1 * k, pid, 'hand.r', g=0.8); m.ball(hl(0, -0.2, 0), 0.04, pid, 'hand.r')
    if spikes:
        for i in range(14): z = 1 - 2 * (i + 0.5) / 14; q = math.sqrt(1 - z * z); a = 2.4 * i; d = V((q * math.cos(a), q * math.sin(a), z)); m.tg(c + d * 0.07 * k, d, 0.13 * k, 0.05 * k, pid, 'hand.r', rings=3, sides=5)
    return hl
def shield(m, P, pid, rim, z=0.0, th=0.05, k=1.0, boss=True):      # on the left arm, its face outwards
    h = bh('lowerarm.l').lerp(bt('lowerarm.l'), 0.75); d = (bt('lowerarm.l') - bh('lowerarm.l')).normalized(); n = V((0.75, -0.66, 0.05)).normalized(); up = V((0, 0, 1)); sd = up.cross(n).normalized(); c = h + n * 0.17 + V((0, 0, z)); N_ = len(P)
    def lay(q, o, b): return [c + (sd * p[0] + up * p[1]) * k * q + n * (o + b * (1 - (p[0] ** 2 + p[1] ** 2) * 1.5)) for p in P]
    vs = lay(1, -0.02, 0) + lay(1, th, 0) + lay(0.86, th + 0.01, 0) + [c + n * (th + 0.07)] + [c - n * 0.02]; a = 3 * N_
    m.bits.add(vs, [(i, (i + 1) % N_, N_ + (i + 1) % N_, N_ + i) for i in range(N_)] + [(N_ + i, N_ + (i + 1) % N_, 2 * N_ + (i + 1) % N_, 2 * N_ + i) for i in range(N_)] + [((i + 1) % N_, i, a + 1) for i in range(N_)], rim, 0.75, 'lowerarm.l')
    m.bits.add(lay(0.86, th + 0.01, 0) + [c + n * (th + 0.075)], [(i, (i + 1) % N_, N_) for i in range(N_)], pid, [0.35] * N_ + [0.9], 'lowerarm.l'); boss and m.ball(c + n * (th + 0.07), (0.08, 0.08, 0.08), rim, 'lowerarm.l', g=0.9)
def hoodcap(m, pid, open_=0.17):      # a close hood: skull to shoulders, its edge a roll round the face
    hp = m.hp; lathe(m, hp(0, 0.06, -0.2), (0, 0.03, 1), [(0, 0.2), (0.1, 0.185), (0.26, 0.178), (0.38, 0.13), (0.45, 0.0)], pid, 'head', 14); [tube(m, [hp(0.12 * s, -0.08, -0.2), hp(0.14 * s, -0.11, 0.02), hp(0.09 * s, -0.125, 0.17), hp(0.0, -0.115, 0.235)], 0.036, pid, 'head', n=11, sides=7) for s in (1, -1)]
def gown_(m, z1=0.06, r1=0.5, pid=CLOTH, w=0.05, folds=8, z0=0.1, r0=0.31):      # nothing under it but the shoes
    nolegs(m); m.skirt(m.HP.z + z0, z1, r0, r1, pid, wave=w, folds=folds, legs=0.7, rows=8, n=30, flare=1.15)


@form
def banditmage():
    m = Hero(KK, OUT, 'Banditmage', 'knight', 'human', dye=dict(hair=(rgb(140, 140, 150), rgb(248, 248, 250)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.1, brow=0.75, jaw=1.1, eye=(0.018, 0.008, 0.011)); hp = m.hp; mane(m, 0.42, 0.08, n=11, a0=0.95, cap=(0.135, 0.145, 0.135)); brows(m); mask(m, 0.3, TUNIC)
    # the cowl round his neck in folds, falling to a strip down the breast that carries on below the belt
    lathe(m, HD + V((0, 0.03, -0.17)), V((0, -0.1, 1)), [(0, 0.3), (0.08, 0.27), (0.15, 0.2), (0.24, 0.19), (0.24, 0.155), (0.1, 0.16)], CLOTH2, 'chest', 18); [ring(m.bits, HD + V((0, -0.02 - 0.02 * i, -0.06 - 0.055 * i)), V((0, -0.3, 1)), 0.2 + 0.03 * i, 0.05, 0.03, CLOTH2, 'chest', sides=18, bulge=0.02) for i in range(2)]
    f = m.front(0, CH.z - 0.1) or CH; N.panel(m.bits, [V((0, (m.front(0, z) or f).y - 0.03, z)) for z in np.linspace(HD.z - 0.12, HP.z + 0.12, 7)], 0.17, 0.03, CLOTH2, 'chest'); N.girdle(m.bits, m.btree, CH.z - 0.12, 0.004, 0.44, 0.022, CLOTH, 'chest', far=0.6)
    sleeves(m, CLOTH, CLOTH2, 0.15); gown_(m, 0.09, 0.45); [m.belt(dz, 0.09, CLOTH2, off=0.02, th=0.075) for dz in (0.05, 0.16)]; f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.11, 0.03)), (0.08, 0.02, 0.08), METAL, 'hips', g=0.8); shoes(m, CLOTH2, 1.0); stave(m, -0.95, 0.72)
    def paint(b):
        bk = C3(b, ((16, 13, 14), (48, 42, 44), (98, 88, 88)), 3.0); bl = C3(b, ((52, 60, 88), (112, 126, 164), (176, 188, 216)), 3.0); sk = flesh(b); bk = mix(bk, bk * 0.5, ss(0.5, 1, np.sin(np.arctan2(b.x, -b.y) * 16)) * 0.5)
        return b.layer(np.where(b.ax > abs(bh('hand.l').x) - 0.04, sk, bk), ((LEGS, bk), (HEAD, facepaint(b, m, sk, rgb(84, 46, 34), rgb(160, 84, 74))), (HAIR, HR3(b, ((92, 102, 130), (160, 174, 204), (222, 230, 246)))), (CLOTH, mix(bk, bl, np.clip(ss(0.22, 0.18, b.z) + ss(0.105, 0.095, b.ax) * (b.y < 0) * (b.z < HP.z + 0.2), 0, 1))), (CLOTH2, bl), (TUNIC, C3(b, ((60, 8, 10), (148, 24, 28), (214, 72, 64)))), (METAL, MT(b, (66, 74, 100), (190, 200, 226))), (LEATHER, C3(b, ((60, 44, 24), (136, 108, 68), (196, 170, 122)))), (EYE, rgb(50, 44, 44) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def shadowmage():
    m = Hero(KK, OUT, 'Shadowmage', 'mage', 'human', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.04, female=True, brow=0.4, jaw=0.85, eye=(0.022, 0.009, 0.012)); hp = m.hp; longhair(m, 0.42, 11); N.girdle(m.bits, m.btree, CH.z - 0.05, 0.0, 0.42, 0.02, CLOTH2, 'chest', far=0.45)
    f = m.front(0, CH.z) or CH; Y = lambda x, z: (m.front(x, z) or f).y - 0.032      # the eye of the city on her breast, in gold cord
    for s in (1, -1): cord(m, [V((0.16 * s, Y(0.16 * s, CH.z - 0.0), CH.z - 0.0)), V((0.08 * s, Y(0.08 * s, CH.z + 0.06), CH.z + 0.06)), V((0, Y(0, CH.z + 0.075), CH.z + 0.075))], 0.013, TRIM, 'chest', n=9, sides=5); cord(m, [V((0.16 * s, Y(0.16 * s, CH.z), CH.z)), V((0.08 * s, Y(0.08 * s, CH.z - 0.055), CH.z - 0.055)), V((0, Y(0, CH.z - 0.065), CH.z - 0.065))], 0.013, TRIM, 'chest', n=9, sides=5); cord(m, [V((0.06 * s, Y(0.06 * s, CH.z - 0.08), CH.z - 0.08)), V((0.05 * s, Y(0.05 * s, CH.z - 0.2), CH.z - 0.2))], 0.013, TRIM, 'chest', n=5, sides=5); cord(m, [HD + V((0.15 * s, -0.06, -0.06)), V((0.12 * s, Y(0.12 * s, CH.z + 0.14), CH.z + 0.14)), V((0, Y(0, CH.z + 0.11), CH.z + 0.11))], 0.02, TRIM, 'chest', n=10, sides=5)
    cord(m, [V((0, Y(0, CH.z - 0.08), CH.z - 0.08)), V((0, Y(0, CH.z - 0.25), CH.z - 0.25))], 0.013, TRIM, 'chest', n=5, sides=5); m.ball(V((0, Y(0, CH.z), CH.z)), (0.032, 0.015, 0.032), TRIM, 'chest', g=1)
    for s, x in SIDES: m.shell(s, x, (0.03, 0, 0.05), (0.15, 0.17, 0.1), CLOTH, 0.35); m.shell(s, x, (0.1, 0, 0.02), (0.09, 0.13, 0.05), TRIM, 0.7)
    sleeves(m, CLOTH, TRIM, 0.09, 0.016); m.belt(0.06, 0.15, CLOTH2, off=0.02, th=0.06); gown_(m, 0.05, 0.4, w=0.03, r0=0.25); front_panel(m, TRIM, 0.24, 0.32, z=0.08, taper=0.9); shoes(m, CLOTH2, 0.9); wand(m)
    def paint(b):
        dk = C3(b, ((22, 8, 38), (58, 28, 86), (112, 68, 150)), 3.0); vi = C3(b, ((62, 10, 92), (124, 34, 164), (186, 96, 216)), 3.0); gd = MT(b, (104, 56, 14), (242, 186, 84)); sk = flesh(b, ((120, 80, 70), (208, 160, 142), (244, 208, 190))); vi = mix(vi, dk, ss(0.17, 0.2, b.ax)); hd = np.where(b.ax > abs(bh('hand.l').x) - 0.04, sk, np.where(b.z > HD.z - 0.06, sk, vi)); return b.layer(hd, ((LEGS, dk * 0.9), (HEAD, facepaint(b, m, sk, rgb(70, 40, 60), rgb(150, 60, 80))), (HAIR, HR3(b, ((74, 72, 82), (150, 148, 160), (214, 212, 222)))), (CLOTH, mix(dk, gd, np.exp(-((b.z - 0.24) / 0.02) ** 2) * 0.8 + ss(0.13, 0.11, b.z) * 0.5)), (CLOTH2, vi), (TRIM, gd), (METAL, MT(b, (36, 40, 60), (130, 150, 170))), (LEATHER, C3(b, ((20, 16, 34), (54, 46, 78), (104, 94, 134)))), (GEM, mix(rgb(10, 130, 30), rgb(150, 255, 150), b.g)), (EYE, rgb(50, 60, 90) * one(b))))
    m.paint(FORM, paint, glow=[GEM], strength=0.45)


@form
def crusader():
    m = Hero(KK, OUT, 'Crusader', 'knight', 'human', dye=dict(hair=(rgb(44, 24, 12), rgb(150, 96, 56)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.12, brow=0.8, jaw=1.2, eye=(0.018, 0.008, 0.011)); hp = m.hp; crop(m, 0.2, 7, 1.6); brows(m); ears(m)
    [tg(hp(0.024 * j, -0.13 + 0.008 * abs(j), -0.115), (0.1 * j, -0.35, -1), 0.17 - 0.02 * abs(j), 0.06, HAIR, part=m.hair, rings=5) for j in range(-3, 4)]; [m.ball(hp(0.1 * s, -0.06, -0.09), (0.035, 0.06, 0.06), HAIR, 'head', g=0.4) for s in (1, -1)]; [tg(hp(0.01 * s, -0.175, -0.045), (0.9 * s, 0.05, -0.5), 0.08, 0.024, HAIR, rings=4) for s in (1, -1)]
    collar(m, TRIM, 0.17, 0.08, 0.0); f = m.front(0, CH.z - 0.02) or CH; flame(m, V((0, f.y - 0.05, CH.z - 0.16)), 0.27, TUNIC, 'chest')
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.07), (0.21, 0.25, 0.14), PLATE, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.13, 0, -0.02), (0.18, 0.23, 0.1), PLATE, 0.65, 0.6); [m.ball(u + V((0.13 * s, y, 0.18 - abs(y) * 0.4)), 0.022, METAL, 'chest', g=1, seg=8, rings=5) for y in (-0.13, 0, 0.13)]
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.045, 0.045, PLATE, th=0.035); rings(m, f'lowerarm.{x}', (0.1, 0.9), 0.05, 0.045, 0.025, TRIM, 13); m.cuff(f'lowerleg.{x}', -0.06, 0.96, 0.045, 0.035, PLATE, th=0.035); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.11, 0.0)), (0.09, 0.05, 0.09), PLATE, f'lowerleg.{x}', g=0.8); m.ball(k + V((0, -0.12, -0.24)), (0.045, 0.02, 0.05), METAL, f'lowerleg.{x}', g=1)
    shoes(m, PLATE, 1.05); m.belt(0.04, 0.12, PLATE, th=0.05); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.055, 0)), (0.07, 0.03, 0.06), METAL, 'hips', g=1); N.panel(m.bits, [V((0, HP.y - 0.24 - 0.1 * t, HP.z + 0.06 - 0.7 * t)) for t in np.linspace(0, 1, 7)], 0.27, 0.03, CLOTH, 'hips', taper=-0.15); [N.panel(m.bits, [p + q * (0.05 + 0.08 * t) + V((0, 0, -0.3 * t)) for t in np.linspace(0, 1, 4)], 0.19, 0.025, PLATE, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.2) for a in (-1.35, -0.85, 0.85, 1.35) for p, q in (m.at(a, HP.z + 0.05),) if p is not None]
    sword(m, 0.98, 0.07, 0.16); shield(m, [(0.42 * math.sin(a), 0.42 * math.cos(a)) for a in np.linspace(0, math.tau, 19)[:-1]], PLATE, METAL)
    def paint(b):
        rd = MT(b, (92, 10, 8), (232, 74, 46)); wh = C3(b, ((150, 140, 128), (226, 220, 208), (255, 252, 246)), 3.0); gd = MT(b, (140, 88, 20), (252, 206, 104)); sk = flesh(b); mail = mix(C3(b, ((20, 20, 24), (58, 58, 66), (114, 114, 126))), rgb(170, 170, 182), ss(0.35, 0.8, np.sin(b.z * 62 + b.x * 40) * np.sin(b.z * 62 - b.x * 40)) * 0.55); tab = mix(wh, gd, ss(0.012, 0.004, np.abs(b.ax - 0.115)) * (b.z < HP.z) + ss(0.015, 0.005, np.abs(b.ax - 0.16)) * (b.z > HP.z) * (b.y < 0)); return b.layer(np.where(b.z > HD.z + 0.02, sk, np.where(b.ax > abs(bh('hand.l').x) - 0.04, rd, mix(mail, tab, ss(0.2, 0.19, b.ax - 0.1 * ss(HP.z + 0.3, HP.z + 0.05, b.z)) * (b.z > HP.z)))), ((LEGS, mail), (HEAD, facepaint(b, m, sk, rgb(84, 40, 30), rgb(150, 74, 64))), (HAIR, HR3(b, ((92, 30, 10), (172, 74, 34), (230, 134, 78)))), (CLOTH, tab), (TUNIC, C3(b, ((110, 8, 8), (206, 30, 22), (250, 96, 60)))), (PLATE, rd), (TRIM, gd), (LEATHER, C3(b, ((50, 18, 10), (110, 46, 28), (170, 88, 58)))), (METAL, MT(b, (92, 92, 104), (242, 242, 248))), (EYE, rgb(60, 60, 60) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)
def flame(m, c, k, pid, bone):      # the Crusade's flame: a broad foot, five tongues, the middle one highest
    pts = [(-0.3, 0.0), (0.3, 0.0), (0.42, 0.22), (0.46, 0.56), (0.3, 0.4), (0.26, 0.78), (0.12, 0.6), (0.02, 1.0), (-0.12, 0.62), (-0.26, 0.78), (-0.3, 0.4), (-0.46, 0.56), (-0.42, 0.22)]; n = len(pts); vs = [c + V((x * k, o, z * k)) for o in (0.02, -0.012) for x, z in pts] + [c + V((0, -0.02, 0.3 * k))]
    m.bits.add(vs, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)], pid, 0.6, bone)


@form
def inquisitor():
    m = Hero(KK, OUT, 'Inquisitor', 'knight', 'human', dye=dict(hair=(rgb(44, 24, 12), rgb(150, 96, 56)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.12, brow=0.75, jaw=1.15, eye=(0.02, 0.009, 0.012)); hp = m.hp; ears(m); brows(m)
    m.ball(hp(0, 0.03, 0.09), (0.143, 0.155, 0.125), HAIR, 'head', g=0.35, seg=16, rings=10); [tg(hp(0.028 * i, -0.09 + 0.055 * j, 0.17), (0.18 * i, -0.1 + 0.12 * j, 1), 0.13, 0.06, HAIR, part=m.hair, flat=0.7, rings=4, profile=lambda t: 1 - 0.5 * t ** 3) for i in range(-3, 4) for j in range(4)]      # hair stood up flat on top
    [ring(m.bits, hp(0.05 * s, -0.17, 0.02), V((0.25 * s, -1, 0)), 0.034, 0.016, 0.01, TRIM, 'head', sides=12) for s in (1, -1)]; ring(m.bits, hp(0, 0.0, 0.085), V((0, -0.1, 1)), 0.158, 0.035, 0.014, TRIM, 'head', sides=16)
    N.girdle(m.bits, m.btree, CH.z - 0.08, 0.0, 0.5, 0.028, CLOTH, 'chest', far=0.6); lathe(m, HD + V((0, 0.03, -0.16)), V((0, -0.12, 1)), [(0, 0.25), (0.06, 0.235), (0.13, 0.185), (0.24, 0.23), (0.24, 0.2), (0.1, 0.16)], METAL, 'chest', 18); f = m.front(0, CH.z) or CH; [cord(m, [V((-0.075, f.y - 0.035, z)), V((0, f.y - 0.055, z - 0.02)), V((0.075, f.y - 0.035, z))], 0.013, METAL, 'chest', n=7, sides=5) for z in CH.z + np.array((0.06, 0.0, -0.06))]
    for s, x in SIDES:       # shoulders swept up and out to points, gold flourishes on steel
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.07), (0.2, 0.22, 0.12), METAL, 0.2, 0.6, bone='chest')
        for j, (dy, L) in enumerate(((-0.12, 0.36), (0.02, 0.46), (0.15, 0.34))): cord(m, [u + V((0.0, dy, 0.1)), u + V((0.18 * s, dy * 1.2, 0.17)), u + V((L * s, dy * 1.4, 0.2 + L * 0.35))], lambda t: 0.15 * (1 - 0.95 * t ** 1.5), METAL, 'chest', n=11, sides=8, flat=0.5); cord(m, [u + V((0.02 * s, dy - 0.04, 0.17)), u + V((0.18 * s, dy * 1.2 - 0.04, 0.23)), u + V((L * 0.8 * s, dy * 1.4 - 0.02, 0.22 + L * 0.28))], 0.016, TRIM, 'chest', n=9, sides=5)
        rings(m, f'upperarm.{x}', (0.78,), 0.035, 0.1, 0.02, CLOTH2, 14)
    sleeves(m, CLOTH, CLOTH2, 0.17); m.belt(0.07, 0.15, TUNIC, off=0.02, th=0.075); f = m.front(0, HP.z + 0.14) or HP; m.ball(f + V((0, -0.105, 0)), (0.06, 0.025, 0.05), TRIM, 'hips', g=1); gown_(m, 0.1, 0.46, FIN); shoes(m, CLOTH, 1.0); wand(m)
    def paint(b):
        rd = C3(b, ((70, 4, 6), (168, 20, 22), (230, 74, 60)), 3.0); bn = C3(b, ((44, 14, 6), (112, 46, 18), (172, 90, 48)), 3.0); st = MT(b, (58, 56, 84), (206, 206, 226)); gd = MT(b, (150, 84, 14), (255, 204, 88)); sk = flesh(b, ((134, 76, 46), (220, 150, 106), (250, 200, 158))); pw = b.ax - np.minimum(0.17, 0.9 * (b.z - 0.3)); wh = mix(C3(b, ((110, 92, 88), (202, 186, 180), (244, 234, 228))), rd, ss(0.2, 0.7, filigree(b, 5.0)) * 0.7); return b.layer(np.where(b.z > HD.z, sk, np.where(b.ax > abs(bh('hand.l').x) + 0.05, sk, rd)), ((LEGS, bn), (HEAD, facepaint(b, m, sk, rgb(84, 40, 26), rgb(150, 74, 60))), (HAIR, HR3(b, ((130, 40, 8), (214, 92, 30), (255, 166, 88)))), (CLOTH, rd), (CLOTH2, wh), (TUNIC, C3(b, ((120, 36, 10), (214, 84, 34), (250, 150, 88)))), (FIN, mix(mix(mix(bn, st, np.exp(-((b.z - 0.2) / 0.022) ** 2)), st, ss(0.012, 0.0, pw) * (b.y < 0)), rd, ss(-0.022, -0.03, pw) * (b.y < 0))), (TRIM, gd), (METAL, st), (LEATHER, C3(b, ((20, 16, 34), (54, 46, 78), (104, 94, 134)))), (GEM, mix(rgb(10, 130, 30), rgb(150, 255, 150), b.g)), (EYE, rgb(255, 210, 120) * one(b))))
    m.paint(FORM, paint, glow=[GEM], strength=0.45)


@form
def buccaneer():
    m = Hero(KK, OUT, 'Buccaneer', 'knight', 'human', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.12, brow=0.8, jaw=1.2, eye=(0.018, 0.008, 0.011)); hp = m.hp; crop(m, 0.14, 7, 1.7); brows(m); ears(m)
    ring(m.bits, hp(0, 0.01, 0.095), V((0, -0.06, 1)), 0.156, 0.07, 0.018, TUNIC, 'head', sides=16); [tg(hp(0.05 + 0.03 * j, 0.15, 0.07), (0.3 + 0.4 * j, 0.6, -1), 0.24, 0.08, TUNIC, flat=0.3, rings=6) for j in (0, 1)]      # the raider's kerchief, knotted behind
    [cord(m, [HD + V((0.05 * s, 0.13, 0.02)), HD + V((0.17 * s, 0.02, 0.0)), HD + V((0.14 * s, -0.13, -0.09)), CH + V((0.1 * s, -0.24, 0.08)), CH + V((0.03 * s, -0.25, -0.14))], lambda t: 0.055 * (1 - 0.7 * t), CLOTH, 'chest', n=14, sides=6, flat=0.5) for s in (1, -1)]
    for s, x in SIDES: m.shell(s, x, (0.05, 0, 0.0), (0.18, 0.2, 0.13), CLOTH, 0.4); m.cuff(f'upperarm.{x}', 0.15, 1.05, 0.03, 0.07, CLOTH, th=0.03); c, d, r = m.on(f'lowerarm.{x}', 0.2); m.ball(c, (0.2, r + 0.07, r + 0.07), CLOTH, f'lowerarm.{x}', g=0.5); m.cuff(f'lowerarm.{x}', 0.42, 0.55, 0.05, 0.04, CLOTH, th=0.03); m.cuff(f'lowerarm.{x}', 0.55, 1.05, 0.04, 0.02, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.6,), 0.05, 0.05, 0.02, LEATHER, 13)
    boots(m, FIN, FIN, 0.55, 0.05, FIN); [lathe(m, c + d * 0.0, d, [(-0.03, r + 0.02), (-0.06, r + 0.09), (0.03, r + 0.13), (0.15, r + 0.1), (0.16, r + 0.03)], FIN, f'lowerleg.{x}', 14) for x in 'lr' for c, d, r in (m.on(f'lowerleg.{x}', 0.42),)]
    m.belt(0.03, 0.11, METAL, th=0.04); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.05, 0)), (0.075, 0.025, 0.06), METAL, 'hips', g=1); [cord(m, [m.at(a, HP.z + 0.05)[0] + m.at(a, HP.z + 0.05)[1] * 0.04, HP + V((0.25 * math.copysign(1, a), -0.16, -0.12)), HP + V((0.33 * math.copysign(1, a), 0.05, -0.02))], 0.022, TRIM, 'hips', n=9, sides=5) for a in (-0.6, 0.6)]
    hl = m.staff(-0.14, 0.1, 0.024, LEATHER); m.ball(hl(0, -0.16, 0), 0.04, METAL, 'hand.r'); m.blade(hl, [(-0.12, 0.13, 0.09), (-0.11, 0.12, 0.13)], TRIM, th=0.04); m.blade(hl, [(-0.05, 0.05, 0.13), (-0.02, 0.085, 0.3), (0.0, 0.14, 0.5), (0.0, 0.2, 0.66), (0.03, 0.23, 0.76), (0.12, 0.22, 0.86), (0.24, 0.245, 0.98)], METAL, th=0.025)
    def paint(b):
        wh = C3(b, ((140, 142, 160), (222, 224, 234), (255, 255, 255)), 3.0); rd = C3(b, ((62, 6, 4), (158, 26, 20), (222, 82, 62)), 3.0); sk = flesh(b, ((126, 72, 48), (208, 144, 106), (244, 196, 158))); ch = mix(sk, rgb(110, 66, 44), ss(0.5, 0.75, b.noise(16.0, 3, 4)) * ss(0.08, 0.02, b.ax) * 0.6); op = ss(0.02, -0.01, b.ax - 0.03 - 0.3 * (b.z - (CH.z - 0.2))) * (b.y < 0) * (b.z > CH.z - 0.26); body = mix(wh, ch, op); body = np.where(b.z > HD.z - 0.02, sk, body); body = np.where(b.z < HP.z + 0.06, rd, body); gy = C3(b, ((40, 42, 44), (98, 102, 106), (164, 168, 170))); lt = C3(b, ((18, 18, 20), (50, 50, 56), (102, 102, 112))); body = np.where(b.ax > abs(bh('hand.l').x) - 0.04, lt, body)
        return b.layer(body, ((LEGS, mix(gy, mix(rd, rd * 0.6, ss(0.5, 1, np.sin(b.z * 26 + b.x * 14)) * 0.3), ss(0.35, 0.36, b.z))), (HEAD, mix(facepaint(b, m, sk, rgb(74, 42, 30), rgb(150, 80, 64)), rgb(70, 50, 44), ss(HD.z + 0.15, HD.z + 0.09, b.z) * 0.3)), (HAIR, HR3(b, ((14, 12, 14), (42, 36, 38), (88, 80, 82)))), (CLOTH, mix(wh, ch, op * (b.g < 2) * ss(0.0, 0.1, b.ax * 0 + 1) * (b.ax < 0.2) * 0.98)), (TUNIC, C3(b, ((76, 6, 18), (170, 24, 44), (228, 82, 90)))), (FIN, gy), (LEATHER, lt), (TRIM, MT(b, (120, 70, 24), (232, 170, 90))), (METAL, MT(b, (92, 92, 104), (242, 242, 248))), (EYE, rgb(60, 50, 44) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)



# The Twilight's Hammer (duskzealot, duskdoomsayer), the Shadow Council (pactwarlock, pactenforcer), the Cult (necromancer) and the
# Forsaken (deathstalker, plaguebrewer), after Twilight Fire Guard, Twilight Master, Jaedenar Warlock and Enforcer, WoW's
# Necromancer, Deathstalker Erland and Apothecary.
DEAD = dict(leg=2.95, sh=0.3, arm=1.62, w=0.82, ak=0.62, lk=0.6, hk=1.05, fk=1.0, toes=0, fingers=3, waist=0.72, wide=1.25, hump=0.35, bend={'spine': 8, 'chest': 14, 'head': -20})
def bared(m, bone, t0, t1, r, pid=BONE):      # where the flesh has gone: two bones and a knuckle at each end
    a, d, q = m.on(bone, t0); b, _, _ = m.on(bone, t1); u = d.cross(V((0, 1, 0.2))).normalized(); [tube(m, [a + u * r * k, a.lerp(b, 0.5) + u * r * 0.7 * k, b + u * r * k], 0.03, pid, bone, n=6, sides=6) for k in (1, -1)]; [m.ball(p, r * 1.5, pid, bone, g=0.7, seg=9, rings=7) for p in (a, b)]
def corpseface(m, k=1.1):      # sunk cheeks, lower jaw hanging, bare teeth
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.14, 0.9, 1.02, 1.05); hb(0, -0.05, -0.01, 0.095, 0.95, 1.0, 1.15); hb(0, -0.105, 0.05, 0.05, 1.8, 0.8, 0.7); hb(0, -0.15, 0.0, 0.022, 0.8, 1.0, 1.5); hb(0, -0.09, -0.185, 0.05, 1.25, 1.1, 0.75); hb(0, -0.02, -0.13, 0.05, 1.5, 1, 1)
        for s in (1, -1): hb(0.07 * s, -0.09, -0.02, 0.036, 1.1, 1, 0.8); hb(0.05 * s, -0.15, 0.022, 0.036, 1.2, 0.9, 0.85, neg=True); hb(0.075 * s, -0.07, -0.08, 0.038, 0.8, 1, 1.2, neg=True); hb(0.055 * s, -0.04, -0.14, 0.03)
    m.head((0, -0.06, 0.19), sculpt, k, voxel=0.0095, ratio=0.19, smooth=2); m.eyes(0.05, 0.022, (0.019, 0.009, 0.01), -0.2); hp = m.hp; m.ball(hp(0, -0.09, -0.115), (0.05, 0.055, 0.045), MOUTH, 'head'); [m.tg(hp(0.017 * j, -0.145 + 0.004 * j * j, z), (0, -0.1, d), 0.034, 0.013, BONE, rings=3, sides=5) for j in (-2, -1, 0, 1, 2) for z, d in ((-0.072, -1), (-0.16, 1))]
def straggle(m, pts, L, w=0.05): [m.tg(m.hp(x, y, z), (dx, 0.3, -0.5), L * (0.8 + 0.4 * (i % 3) / 2), w, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0, -1)), bendk=1.0) for i, (x, y, z, dx) in enumerate(pts)]
CROWNLESS = [(0.125 * math.sin(a), 0.03 - 0.12 * math.cos(a), 0.1, 0.8 * math.sin(a)) for a in np.linspace(1.3, math.tau - 1.3, 11)]


@form
def duskzealot():
    m = Hero(KK, OUT, 'Duskzealot', 'rogue', 'nightelf'); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.06, female=True, brow=0.5, jaw=0.9, eye=(0.026, 0.011, 0.014)); hp = m.hp; longears(m, 1.15); brows(m, HAIR, 0.16); mane(m, 0.16, 0.07, n=9, a0=1.3, cap=(0.13, 0.145, 0.14))
    for s in (1, -1): P = [hp(0.12 * s, 0.02, -0.08), CH + V((0.16 * s, -0.17, 0.16)), CH + V((0.13 * s, -0.24, -0.08))]; Q = [curve_(P, i / 8) for i in range(9)]; [m.ball(c, (0.05, 0.045, 0.055), HAIR, 'chest', g=0.6, seg=8, rings=6) for c in Q]; ring(m.bits, Q[7], V((0, 0, 1)), 0.055, 0.05, 0.015, TRIM, 'chest', sides=9)      # two plaits, bound
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.06), (0.16, 0.2, 0.11), CLOTH, 0.3, 0.6, bone='chest'); [cord(m, [u + V((-0.02 * s, dy, 0.1)), u + V((0.13 * s, dy * 1.2, 0.17)), u + V((L * s, dy * 1.4, 0.16 + 0.35 * L))], lambda t: 0.1 * (1 - 0.94 * t ** 1.5), CLOTH if j % 2 else TRIM, 'chest', n=9, sides=7, flat=0.45) for j, (dy, L) in enumerate(((-0.11, 0.3), (0.0, 0.38), (0.12, 0.3)))]
        m.cuff(f'lowerarm.{x}', 0.25, 1.0, 0.03, 0.02, LEATHER, th=0.025); rings(m, f'lowerarm.{x}', (0.28, 0.95), 0.03, 0.04, 0.02, TRIM, 12); c, d, r = m.on(f'lowerleg.{x}', 0.12); lathe(m, c, d, [(-0.05, r + 0.05), (0.02, r + 0.075), (0.16, r + 0.05), (0.17, r + 0.02)], CLOTH, f'lowerleg.{x}', 14)
    boots(m, TRIM, CLOTH, 0.8, 0.04); m.belt(0.03, 0.1, LEATHER, th=0.035); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.045, 0)), (0.055, 0.02, 0.05), TRIM, 'hips', g=1)
    mace(m, 0.55, 0.95); shield(m, [(0, 0.46), (0.2, 0.42), (0.34, 0.2), (0.31, -0.12), (0.16, -0.42), (0, -0.56), (-0.16, -0.42), (-0.31, -0.12), (-0.34, 0.2), (-0.2, 0.42)], BONE, METAL, boss=False)
    def paint(b):
        rd = C3(b, ((74, 8, 6), (168, 34, 16), (232, 96, 44)), 3.0); fire = mix(rd, rgb(255, 150, 40), ss(0.62, 0.78, b.noise(5.0, 3, 4)) * 0.85); vi = C3(b, ((30, 8, 22), (78, 22, 52), (132, 58, 92)), 3.0); og = MT(b, (150, 54, 8), (255, 176, 66)); sk = C3(b, [q * 255 for q in K.SKIN], 5.0); body = np.where(b.ax > 0.2, sk, np.where(b.z > CH.z + 0.1, sk, np.where(b.z > SP.z + 0.1, vi, og))); body = np.where(b.z < HP.z + 0.08, fire, body)
        return b.layer(body, ((LEGS, fire), (HEAD, facepaint(b, m, sk, rgb(150, 30, 70), rgb(140, 40, 90))), (HAIR, HR3(b, ((30, 12, 84), (76, 40, 168), (136, 98, 222)))), (CLOTH, fire), (TRIM, og), (LEATHER, vi), (METAL, MT(b, (88, 86, 88), (226, 220, 210))), (BONE, mix(C3(b, ((132, 100, 78), (206, 176, 148), (246, 226, 202))), rgb(250, 240, 226), ss(0.6, 0.9, b.g) * 0.5)), (EYE, rgb(230, 244, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def duskdoomsayer():
    m = Hero(KK, OUT, 'Duskdoomsayer', 'knight', 'deathless'); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); corpseface(m, 1.1); hp = m.hp; [tg(hp(0.02 * j, -0.1, -0.21), (0.2 * j, -0.2, -1), 0.16, 0.035, HAIR, rings=5) for j in (-1, 0, 1)]
    ring(m.bits, hp(0, 0.015, 0.1), V((0, -0.05, 1)), 0.15, 0.085, 0.022, CLOTH, 'head', sides=16); [ring(m.bits, hp(0, 0.015, 0.1 + dz), V((0, -0.05, 1)), 0.158, 0.018, 0.022, TRIM, 'head', sides=16) for dz in (-0.04, 0.045)]; [tg(hp(0.12 * s, 0.04, 0.06), (0.3 * s, 0.4, -1), 0.24, 0.05, HAIR, part=m.hair) for s in (1, -1)]
    f = m.front(0, CH.z) or CH; N.girdle(m.bits, m.btree, CH.z - 0.06, 0.0, 0.42, 0.022, TUNIC, 'chest', far=0.5); [tg(CH + V((0.035 * j, -0.2, 0.17)), (0.12 * j, -0.25, -1), 0.34 - 0.04 * abs(j), 0.055, TRIM, 'chest', flat=0.4) for j in range(-2, 3)]
    for s, x in SIDES:       # a shoulder of cloth set up on edge, framed in gold, a horn at each end
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.06), (0.18, 0.2, 0.12), TUNIC, 0.3, 0.5, bone='chest'); P = [(0.0, 0.08), (0.24, 0.0), (0.42, 0.28), (0.3, 0.36), (0.06, 0.32)]; slab(m, [(u.x + a * s, u.z + c) for a, c in P][::s], u.y - 0.17, u.y + 0.17, CLOTH, 'chest', 0.9); Q = [u + V((a * s, 0, c)) for a, c in P]; [cord(m, [Q[i] + V((0, dy, 0)), Q[(i + 1) % 5] + V((0, dy, 0))], 0.026, TRIM, 'chest', n=3, sides=6) for i in range(5) for dy in (-0.17, 0.17)]; [cord(m, [Q[i] + V((0, 0, 0)), Q[i] + V((0.08 * s, 0, 0.12)), Q[i] + V((0.05 * s, 0, 0.26))], lambda t: 0.055 * (1 - 0.9 * t), TRIM, 'chest', n=7, sides=6) for i in (2, 4)]
        m.cuff(f'upperarm.{x}', 0.2, 0.72, 0.04, 0.075, TUNIC, th=0.03); bared(m, f'upperarm.{x}', 0.82, 1.0, 0.03); m.cuff(f'lowerarm.{x}', 0.35, 0.98, 0.04, 0.12, CLOTH, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.55, 0.72, 0.9), 0.09, 0.045, 0.02, TRIM, 14)
    m.claws(0.16, 0.05, n=3, spread=0.1, pid=BONE); m.belt(0.06, 0.14, LEATHER, off=0.01, th=0.05); m.ball((m.front(0, HP.z + 0.13) or HP) + V((0, -0.08, 0)), (0.07, 0.02, 0.055), TRIM, 'hips', g=1); gown_(m, 0.08, 0.72, w=0.02, r0=0.25); shoes(m, HEAD, 0.9); m.toeclaws(0.12, 0.06, 3, pid=BONE)
    def paint(b):
        vi = C3(b, ((62, 4, 74), (142, 26, 156), (208, 88, 214)), 3.0); gd = MT(b, (120, 62, 10), (246, 184, 84)); bn = C3(b, ((38, 14, 24), (88, 40, 48), (142, 84, 80)), 3.0); bl = C3(b, ((40, 38, 70), (88, 86, 132), (144, 144, 190)), 3.0); sk = C3(b, ((92, 90, 112), (178, 176, 194), (230, 230, 240)), 5.0); p = b.ax / np.maximum(0.05, (HP.z + 0.1 - b.z) * 0.24 + 0.1); cl = mix(vi, bl, ss(0.72, 0.75, p) * ss(1.5, 1.47, p) * (b.y < 0) * (b.z < HP.z + 0.2)); cl = mix(cl, gd, np.clip(ss(0.05, 0.03, np.abs(p - 0.73)) + ss(0.05, 0.03, np.abs(p - 1.49)), 0, 1) * (b.y < 0) * (b.z < HP.z + 0.2) + ss(0.13, 0.11, b.z))
        return b.layer(np.where((b.z < CH.z) & (b.ax < 0.26), bn, sk), ((LEGS, vi), (HEAD, facepaint(b, m, sk, rgb(40, 34, 56), rgb(80, 70, 90))), (HAIR, HR3(b, ((150, 150, 160), (214, 214, 222), (255, 255, 255)))), (CLOTH, cl), (TUNIC, bn), (LEATHER, C3(b, ((30, 14, 14), (72, 40, 34), (122, 80, 66)))), (TRIM, gd), (BONE, C3(b, ((130, 122, 112), (212, 206, 194), (250, 246, 238)))), (MOUTH, rgb(26, 8, 14) * one(b)), (EYE, rgb(255, 214, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def pactwarlock():
    m = Hero(KK, OUT, 'Pactwarlock', 'mage', 'orc', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.02, female=True); hoodcap(m, HOOD); m.ball(HD + V((0, 0.02, -0.05)), (0.2, 0.17, 0.09), HAIR, 'chest', g=0.4)
    N.girdle(m.bits, m.btree, CH.z - 0.1, 0.0, 0.34, 0.022, TUNIC, 'chest', far=0.45); [cord(m, [CH + V((0.13 * s, -0.2, 0.12)), (m.front(0, CH.z - 0.14) or CH) + V((0, -0.04, 0)), SP + V((0.12 * s, -0.17, 0.05))], 0.018, TRIM, 'chest', n=9, sides=5) for s in (1, -1)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.05), (0.17, 0.19, 0.1), TUNIC, 0.35, 0.5, bone='chest'); [cord(m, [u + V((0.02 * s, dy, 0.09)), u + V((0.16 * s, dy, 0.13)), u + V((L * s, dy * 1.2, z))], lambda t: 0.055 * (1 - 0.93 * t), TRIM, 'chest', n=8, sides=6) for dy, L, z in ((-0.12, 0.3, 0.26), (0.0, 0.34, 0.2), (0.12, 0.3, 0.26), (-0.04, 0.24, 0.32))]; rings(m, f'upperarm.{x}', (0.6,), 0.012, 0.1, 0.02, TUNIC, 12)
        m.cuff(f'lowerarm.{x}', 0.1, 1.02, 0.04, 0.02, FIN, th=0.025); lathe(m, *m.on(f'lowerarm.{x}', 0.0)[:2], [(0, 0.12), (0.0, 0.155), (0.12, 0.13), (0.12, 0.1)], CLOTH2, f'lowerarm.{x}', 14)
    m.belt(0.06, 0.14, TUNIC, off=0.02, th=0.05); m.ball((m.front(0, HP.z + 0.13) or HP) + V((0, -0.085, 0)), (0.06, 0.02, 0.05), TRIM, 'hips', g=1); gown_(m, 0.07, 0.42, w=0.03, r0=0.27); shoes(m, HEAD, 0.9)
    hl = m.staff(-0.3, 0.3, 0.026, BONE); m.ball(hl(0, 0.36, 0), (0.09, 0.09, 0.11), METAL, 'hand.r', g=0.6); [tg(hl(0.05 * math.cos(a), 0.36, 0.05 * math.sin(a)), hl(math.cos(a), 0.7, math.sin(a)) - hl(0, 0, 0), 0.16, 0.06, METAL, 'hand.r', rings=4) for a in np.linspace(0, 6.28, 6)[:-1]]; m.ball(hl(0, -0.32, 0), 0.045, TRIM, 'hand.r')
    def paint(b):
        ye = C3(b, ((130, 70, 8), (226, 150, 34), (255, 214, 110)), 3.0); og = C3(b, ((96, 26, 6), (190, 78, 26), (244, 142, 76)), 3.0); wh = C3(b, ((130, 134, 110), (212, 218, 190), (250, 252, 234)), 3.0); dk = C3(b, ((30, 8, 6), (80, 24, 18), (138, 62, 46)), 3.0); sk = C3(b, [q * 255 for q in K.SKIN], 5.0); d = HP.z - b.z; cl = mix(ye, wh, ss(0.02, 0.0, b.ax - 0.03 - 0.09 * d) * (b.y < 0) * (d > 0.4)); lobe = b.ax - 0.17 * np.sqrt(np.clip(1 - ((d - 0.12) / 0.62) ** 2, 0, 1)) * (d < 0.74); cl = np.where(((lobe < 0) & (b.y < 0)), og, cl); cl = mix(cl, og, ss(0.012, 0.004, np.abs(b.ax - 0.16 - 0.1 * d)) * (b.y < 0)); cl = np.where((b.z < 0.3), np.where((b.z < 0.15), wh, og * 0.85), cl)
        body = np.where(b.z < CH.z - 0.1, dk, sk); body = np.where(b.ax > 0.2, sk, body); body = np.where(b.z < HP.z + 0.1, ye, body); return b.layer(body, ((LEGS, np.where(b.z < 0.1, sk, ye)), (HEAD, facepaint(b, m, sk, rgb(60, 50, 20), rgb(110, 90, 50))), (HAIR, C3(b, ((30, 18, 14), (74, 52, 42), (124, 94, 78)), 3.0)), (HOOD, C3(b, ((30, 18, 14), (74, 52, 42), (124, 94, 78)), 3.0)), (CLOTH, cl), (CLOTH2, wh), (TUNIC, dk), (FIN, og), (TRIM, MT(b, (140, 66, 16), (255, 200, 110))), (BONE, C3(b, ((140, 116, 74), (222, 204, 154), (252, 244, 212)))), (METAL, MT(b, (34, 36, 30), (130, 134, 116))), (EYE, rgb(255, 110, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


@form
def pactenforcer():
    m = Hero(KK, OUT, 'Pactenforcer', 'knight', 'orc', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.2, brow=1.0); hp = m.hp; [tg(hp(0.05 * s, -0.16, -0.12), (0.15 * s, -0.3, 1), 0.1, 0.028, BONE, rings=4) for s in (1, -1)]; [tg(hp(0.12 * s, 0.02, 0.0), (1 * s, 0.35, 0.55), 0.28, 0.08, HEAD, flat=0.35) for s in (1, -1)]
    ring(m.bits, hp(0, 0.09, 0.2), V((0, 0.4, 1)), 0.05, 0.06, 0.02, LEATHER, 'head', sides=10); [tg(hp(0.02 * j, 0.09, 0.22), (0.3 * j, 0.5, 1), 0.28, 0.06, HAIR, part=m.hair, bend=V((0, 0.4, -1)), bendk=1.6, rings=7) for j in (-2, -1, 0, 1, 2)]      # the topknot; the red beard to his breast
    [tg(hp(0.035 * j, -0.13 + 0.01 * abs(j), -0.13), (0.12 * j, -0.3, -1), 0.44 - 0.05 * abs(j), 0.085, HAIR, part=m.hair, rings=8, bend=V((0, 0.2, -1)), bendk=0.6) for j in range(-3, 4)]; [m.ball(hp(0.11 * s, -0.04, -0.09), (0.04, 0.07, 0.07), HAIR, 'head', g=0.4) for s in (1, -1)]
    N.girdle(m.bits, m.btree, SP.z + 0.08, 0.0, 0.3, 0.03, TUNIC, 'spine', far=0.7); [cord(m, [HD + V((0.17 * s, 0.05, -0.02)), CH + V((0.22 * s, -0.3, 0.1)), SP + V((0.12 * s, -0.27, 0.12))], lambda t: 0.09, TUNIC, 'chest', n=11, sides=7, flat=0.4) for s in (1, -1)]
    for s, x in SIDES:       # square shoulders of quilted hide, bound in dark bands
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.08), (0.3, 0.33, 0.2), CLOTH, 0.25, 0.55, bone='chest', seg=16); P = [(-0.18, 0.1), (0.16, 0.05), (0.34, -0.06), (0.36, 0.12), (0.2, 0.31), (-0.14, 0.36)]; slab(m, [(u.x + a * s, u.z + c) for a, c in P][::s], u.y - 0.27, u.y + 0.27, CLOTH, 'chest', 0.86); [cord(m, [u + V((a0 * s, dy, c0)), u + V((a1 * s, dy, c1))], 0.03, TRIM, 'chest', n=3, sides=6) for dy in (-0.27, 0.27) for a0, c0, a1, c1 in ((-0.14, 0.36, 0.2, 0.31), (0.2, 0.31, 0.36, 0.12), (0.36, 0.12, 0.33, -0.05))]
        rings(m, f'upperarm.{x}', (0.8,), 0.015, 0.08, 0.025, LEATHER, 13); m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.045, 0.035, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.1, 0.5, 0.9), 0.05, 0.05, 0.02, FIN, 13); [m.ball(c + V((0, -r - 0.06, 0)), 0.024, METAL, f'lowerarm.{x}', g=1, seg=7, rings=5) for t in (0.3, 0.7) for c, d, r in (m.on(f'lowerarm.{x}', t),)]
    boots(m, LEATHER, LEATHER, 0.9, 0.05); [m.ball((bh(f'foot.{x}').x, bh(f'foot.{x}').y - 0.31, 0.085), (0.1, 0.09, 0.075), METAL, f'toes.{x}', g=0.8) for x in 'lr']; m.belt(0.05, 0.14, LEATHER, th=0.06); f = m.front(0, HP.z + 0.12) or HP; m.ball(f + V((0, -0.07, 0)), (0.12, 0.025, 0.065), METAL, 'hips', g=1); m.ball(f + V((0, -0.085, 0)), (0.08, 0.02, 0.035), LEATHER, 'hips', g=0.2)
    hl = mace(m, 0.6, 1.25, spikes=False); [tg(hl(0.11 * math.cos(a), 0.6, 0.11 * math.sin(a)), hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0), 0.1, 0.07, FIN, 'hand.r', rings=3) for a in np.linspace(0, 6.28, 7)[:-1]]
    def paint(b):
        sk = C3(b, [q * 255 for q in K.SKIN], 5.0); og = C3(b, ((70, 20, 6), (152, 62, 26), (212, 116, 66)), 3.0); og = mix(og, og * 0.45, ss(0.07, 0.03, np.abs(np.mod(b.z * 5.5 + 0.4 * np.sin(b.x * 14), 1) - 0.5))); dk = C3(b, ((40, 12, 10), (98, 36, 28), (152, 76, 60)), 3.0); lt = C3(b, ((16, 16, 20), (46, 44, 52), (98, 94, 108))); return b.layer(np.where(b.z < HP.z + 0.1, og, sk), ((LEGS, np.where(b.z < 0.4, lt, og)), (HEAD, facepaint(b, m, sk, rgb(60, 50, 10), rgb(110, 90, 40))), (HAIR, HR3(b, ((44, 10, 8), (110, 34, 24), (180, 82, 60)))), (CLOTH, C3(b, ((78, 50, 20), (164, 122, 62), (220, 182, 112)), 3.0)), (TRIM, MT(b, (62, 58, 92), (168, 164, 206))), (TUNIC, dk), (LEATHER, lt), (FIN, MT(b, (100, 34, 20), (220, 110, 70))), (BONE, C3(b, ((150, 130, 90), (230, 216, 170), (255, 248, 224)))), (METAL, MT(b, (74, 76, 92), (222, 224, 234))), (EYE, rgb(255, 90, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


@form
def necromancer():
    m = Hero(KK, OUT, 'Necromancer', 'mage', 'human', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.04, female=True, brow=0.4, jaw=0.85, eye=(0.024, 0.01, 0.013)); hp = m.hp; hoodcap(m, HOOD); lathe(m, hp(0, 0.06, -0.3), (0, 0, 1), [(0, 0.24), (0.1, 0.2), (0.2, 0.18)], HAIR, 'chest', 14)
    [cord(m, [HD + V((0.12 * s, -0.02, -0.05)), CH + V((0.1 * s, -0.235, 0.08)), (m.front(0.06 * s, CH.z - 0.2) or CH) + V((0, -0.02, 0)), HP + V((0.06 * s, -0.24, 0.2))], lambda t: 0.055, CLOTH2, 'chest', n=14, sides=6, flat=0.4) for s in (1, -1)]
    for s, x in SIDES:       # a shoulder of blades, dark steel edged pale
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.05), (0.16, 0.19, 0.1), METAL, 0.35, 0.6, bone='chest'); [cord(m, [u + V((0.0, dy, 0.1)), u + V((0.15 * s, dy * 1.2, 0.14 + z)), u + V((0.3 * s, dy * 1.5, 0.12 + 2 * z))], lambda t: 0.08 * (1 - 0.94 * t ** 1.4), METAL, 'chest', n=8, sides=6, flat=0.4) for dy, z in ((-0.12, 0.04), (0.0, 0.09), (0.12, 0.05), (-0.06, -0.02))]
        m.cuff(f'upperarm.{x}', 0.1, 0.95, 0.018, 0.03, HAIR, th=0.02); m.cuff(f'lowerarm.{x}', 0.2, 1.02, 0.02, 0.05, HAIR, th=0.02); rings(m, f'lowerarm.{x}', (0.1,), 0.02, 0.09, 0.02, CLOTH2, 12); rings(m, f'lowerarm.{x}', (0.9,), 0.05, 0.06, 0.02, TRIM, 13)
    [m.belt(dz, 0.05, LEATHER if i % 2 else TRIM, off=0.015, th=0.045) for i, dz in enumerate((0.05, 0.11, 0.17))]; gown_(m, 0.07, 0.4, w=0.02, r0=0.25); shoes(m, HAIR, 0.85)
    hl = m.staff(-0.85, 0.85, 0.028, BONE); d = hl(0, 1, 0) - hl(0, 0, 0); m.ball(hl(0, 0.86, 0), 0.07, METAL, 'hand.r', g=0.7); lathe(m, hl(0, 0.88, 0), d, [(0, 0.05), (0.08, 0.1), (0.36, 0.0)], METAL, 'hand.r', 5); [tg(hl(0, 0.84, 0), hl(q, 0.9, 0) - hl(0, 0, 0), 0.22, 0.045, METAL, 'hand.r', bend=d, bendk=1.0) for q in (1, -1)]; ring(m.bits, hl(0, 0.6, 0), d, 0.03, 0.08, 0.016, TRIM, 'hand.r', sides=9)
    h = bh('hand.l').lerp(bt('hand.l'), 1.0); [cord(m, [h + V((0.05, 0.17 * math.cos(a), 0.17 * math.sin(a))) for a in np.linspace(a0, a0 + 2.6, 6)], lambda t: 0.035 * math.sin(math.pi * t) + 0.004, GLOW, 'hand.l', n=12, sides=6) for a0 in (0.2, 3.3)]; m.ball(h + V((0.05, 0, 0)), 0.06, GLOW, 'hand.l', g=0.9)
    def paint(b):
        gd = C3(b, ((104, 58, 8), (196, 130, 34), (246, 196, 96)), 3.0); rd = C3(b, ((50, 4, 6), (130, 18, 20), (194, 62, 54)), 3.0); ol = C3(b, ((52, 46, 14), (118, 106, 46), (176, 164, 88)), 3.0); wh = rgb(214, 220, 214); bl = C3(b, ((14, 14, 22), (42, 42, 60), (90, 92, 120)), 3.0); sk = C3(b, ((66, 104, 92), (140, 190, 172), (206, 236, 222)), 5.0); cl = mix(gd, ol, ss(0.1, 0.095, b.ax) * (b.y < 0)); cl = mix(cl, wh, ss(0.012, 0.006, np.abs(b.ax - 0.1)) * (b.y < 0)); key = ss(0.012, 0.006, np.abs(np.abs(b.z - 0.36) - 0.07)) * (b.ax < 0.09) * (b.y < 0); cl = mix(cl, wh, key); cl = np.where((b.z < 0.17), mix(bl, wh, ss(0.012, 0.006, np.abs(b.z - 0.16))), cl)
        body = np.where((b.ax < 0.05 + 0.25 * (b.z - (CH.z - 0.2))) & (b.y < 0) & (b.z > CH.z - 0.2), 1, 0); body = np.where(body == 1, sk, gd); body = np.where(b.z > HD.z - 0.05, sk, body); body = np.where(b.ax > 0.24, rd, body); return b.layer(body, ((LEGS, gd), (HEAD, facepaint(b, m, sk, rgb(30, 60, 60), rgb(70, 40, 60))), (HAIR, rd), (HOOD, rd), (CLOTH, cl), (CLOTH2, mix(ol, wh, ss(0.8, 0.95, b.g))), (LEATHER, bl), (TRIM, MT(b, (110, 112, 120), (232, 234, 236))), (METAL, MT(b, (36, 36, 48), (164, 164, 180))), (BONE, C3(b, ((90, 124, 104), (170, 204, 180), (226, 246, 230)))), (GLOW, mix(rgb(30, 160, 10), rgb(180, 255, 90), b.g)), (EYE, rgb(150, 255, 230) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)


@form
def deathstalker():
    m = Hero(KK, OUT, 'Deathstalker', 'knight', 'deathless'); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); corpseface(m, 1.1); hp = m.hp; straggle(m, CROWNLESS[1:-1], 0.24); [tg(hp(0.02 * j, 0.0, 0.2), (0.4 * j, 0.7, 0.1), 0.2, 0.05, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0) for j in (-1, 0, 1)]
    N.girdle(m.bits, m.btree, CH.z - 0.06, 0.0, 0.34, 0.022, TUNIC, 'chest', far=0.5)
    for s, x in SIDES:
        cord(m, [HD + V((0.14 * s, 0.1, -0.03)), HD + V((0.17 * s, -0.03, 0.0)), (m.front(0.16 * s, CH.z + 0.1) or CH) + V((0, -0.035, 0)), (m.front(0.16 * s, CH.z - 0.05) or CH) + V((0, -0.02, 0))], lambda t: 0.06, TUNIC, 'chest', n=12, sides=6, flat=0.45); ring(m.bits, (m.front(0.16 * s, CH.z + 0.1) or CH) + V((0, -0.065, 0)), V((0, -1, 0.2)), 0.045, 0.02, 0.014, METAL, 'chest', sides=10); u = bh(f'upperarm.{x}'); tg(u + V((0.05 * s, 0.05, 0.1)), (0.8 * s, 0.4, 0.8), 0.14, 0.06, BONE, 'chest', rings=4)
        bared(m, f'upperarm.{x}', 0.86, 1.0, 0.035); bared(m, f'lowerarm.{x}', 0.05, 0.4, 0.035); m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.045, 0.035, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.48, 0.95), 0.05, 0.045, 0.02, TRIM, 12); [m.ball(c + V((0, -r - 0.05, 0)), 0.018, METAL, f'lowerarm.{x}', g=1, seg=6, rings=5) for c, d, r in (m.on(f'lowerarm.{x}', 0.7),)]
        bared(m, f'lowerleg.{x}', -0.02, 0.3, 0.04); m.cuff(f'lowerleg.{x}', 0.4, 1.0, 0.05, 0.03, LEATHER, th=0.03); rings(m, f'lowerleg.{x}', (0.42, 0.7), 0.055, 0.05, 0.02, TRIM, 13); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.05, 0.09), (0.095, 0.17, 0.085), TRIM, f'foot.{x}', g=0.6)
    m.claws(0.13, 0.05, n=3, spread=0.1, pid=BONE); m.toeclaws(0.13, 0.055, 4, pid=BONE); m.belt(0.03, 0.12, METAL, th=0.045); f = m.front(0, HP.z + 0.09) or HP; m.ball(f + V((0, -0.05, 0)), (0.055, 0.02, 0.055), BONE, 'hips', g=1)
    for x in 'rl': hl = m.staff(-0.12, 0.1, 0.024, LEATHER, side=x); m.blade(hl, [(-0.03, 0.05, 0.1), (-0.04, 0.12, 0.16), (-0.03, 0.17, 0.34), (0.02, 0.2, 0.5), (0.16, 0.18, 0.6)], METAL, side=x, th=0.022)
    def paint(b):
        sk = C3(b, ((70, 102, 124), (152, 188, 206), (220, 240, 248)), 5.0); pu = C3(b, ((26, 14, 30), (72, 42, 78), (128, 88, 134)), 3.0); gy = C3(b, ((34, 36, 48), (84, 88, 108), (140, 146, 166)), 3.0); bone = C3(b, ((120, 92, 44), (210, 180, 112), (250, 234, 184))); body = np.where((b.z < CH.z - 0.06) & (b.ax < 0.27), gy, sk); body = np.where(b.z < SP.z + 0.05, C3(b, ((16, 18, 26), (44, 48, 62), (90, 96, 116))), body); body = np.where(b.z < HP.z + 0.08, pu, body); body = np.where((b.ax > abs(bh('lowerarm.l').x) - 0.02) & (b.ax < abs(bh('hand.l').x) - 0.1), bone * 0.8, body)
        lg = mix(pu, pu * 0.5, ss(0.06, 0.03, np.abs(np.mod(b.z * 5, 1) - 0.5))); lg = np.where((b.z < bh('lowerleg.l').z - 0.02), bone * 0.8, lg); lg = np.where(b.z < 0.12, sk, lg); return b.layer(body, ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(50, 40, 90), rgb(90, 60, 90))), (HAIR, HR3(b, ((14, 22, 20), (42, 56, 50), (92, 110, 100)))), (TUNIC, gy), (LEATHER, C3(b, ((22, 14, 24), (60, 42, 62), (110, 86, 112)))), (TRIM, C3(b, ((40, 24, 50), (104, 74, 118), (166, 134, 178)))), (METAL, MT(b, (84, 92, 104), (226, 234, 240))), (BONE, bone), (MOUTH, rgb(70, 14, 22) * one(b)), (EYE, rgb(200, 220, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


@form
def magus():      # the Bloodsail Mage: long black hair, a black robe with a scarlet panel and gold edging, scarlet sleeves flared at the wrist, gold-edged shoulders
    m = Hero(KK, OUT, 'Magus', 'mage', 'human', dye=dict(hair=(rgb(10, 10, 14), rgb(74, 72, 86))), keep=(HAIR,)); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.04, female=True, brow=0.4, jaw=0.85, eye=(0.022, 0.009, 0.012)); longhair(m, 0.42, 11)
    N.girdle(m.bits, m.btree, CH.z - 0.05, 0.0, 0.42, 0.02, CLOTH2, 'chest', far=0.45)
    for s in (1, -1): cord(m, [HD + V((0.12 * s, -0.04, -0.05)), (m.front(0.1 * s, CH.z + 0.08) or CH) + V((0, -0.035, 0)), (m.front(0.03 * s, CH.z - 0.16) or CH) + V((0, -0.035, 0))], lambda t: 0.024, TRIM, 'chest', n=12, sides=6, flat=0.5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.06), (0.17, 0.19, 0.09), CLOTH2, 0.4, bone='chest'); ring(m.bits, u + V((0.07 * s, 0, 0.05)), V((0.5 * s, 0, 1)), 0.185, 0.035, 0.022, TRIM, 'chest', sides=16)
        [cord(m, [u + V((0.02 * s, dy, 0.1)), u + V((0.14 * s, dy * 1.1, 0.16)), u + V((0.25 * s, dy * 1.3, 0.26))], lambda t: 0.034 * (1 - 0.9 * t), TRIM, 'chest', n=7, sides=6) for dy in (-0.09, 0.09)]
    sleeves(m, TUNIC, TRIM, 0.1, 0.018); m.belt(0.05, 0.14, TRIM, off=0.02, th=0.05); m.ball((m.front(0, HP.z + 0.12) or HP) + V((0, -0.08, 0)), (0.055, 0.02, 0.05), GEM, 'hips', g=1)
    gown_(m, 0.05, 0.42, w=0.025, r0=0.25); shoes(m, LEATHER, 0.9)
    hl = stave(m, -0.85, 0.75); m.ball(hl(0, 0.84, 0), 0.075, GEM, 'hand.r', g=1); [tg(hl(0.04 * math.cos(a), 0.74, 0.04 * math.sin(a)), hl(math.cos(a), 0.9, math.sin(a)) - hl(0, 0, 0), 0.17, 0.03, LEATHER, 'hand.r', rings=5, bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=1.4) for a in (0.5, 2.6, 4.7)]
    def paint(b):
        bk = C3(b, ((18, 12, 14), (50, 38, 42), (100, 82, 86)), 3.0); rd = C3(b, ((84, 8, 10), (182, 28, 30), (238, 88, 72)), 3.0); gd = MT(b, (112, 64, 14), (250, 200, 92)); sk = flesh(b); hem = np.exp(-((b.z - 0.2) / 0.022) ** 2) + ss(0.12, 0.1, b.z)
        body = np.where(b.ax > abs(bh('hand.l').x) - 0.04, sk, np.where(b.z > HD.z - 0.08, sk, np.where(b.ax > 0.24, rd, bk))); return b.layer(body, ((LEGS, bk), (HEAD, facepaint(b, m, sk, rgb(50, 34, 40), rgb(160, 50, 60))), (HAIR, HR3(b, ((12, 12, 16), (36, 34, 44), (86, 82, 100)))), (CLOTH, mix(mix(mix(bk, rd, ss(0.012, 0.0, b.ax - 0.1 - 0.06 * (HP.z - b.z)) * (b.y < 0)), gd, ss(0.014, 0.006, np.abs(b.ax - 0.1 - 0.06 * (HP.z - b.z))) * (b.y < 0)), gd, np.clip(hem, 0, 1) * 0.9)), (CLOTH2, mix(bk, rd, ss(0.1, 0.08, b.ax) * (b.y < 0) * (b.z < CH.z + 0.3))), (TUNIC, mix(rd, gd, np.clip(hem, 0, 1) * (b.z < HP.z) * 0.9)), (TRIM, gd), (LEATHER, C3(b, ((48, 28, 14), (112, 74, 42), (172, 126, 80)))), (GEM, mix(rgb(20, 150, 130), rgb(170, 255, 226), b.g)), (EYE, rgb(60, 50, 44) * one(b))))
    m.paint(FORM, paint, glow=[GEM], strength=0.5)


@form
def gravewarden():      # the Deathguard: a violet hood, a grey shaggy mantle, spiked pale shoulders, scale mail, violet bracers and tabard, a cleaver
    m = Hero(KK, OUT, 'Gravewarden', 'knight', 'deathless'); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); corpseface(m, 1.1); hoodcap(m, HOOD)
    lathe(m, HD + V((0, 0.03, -0.24)), V((0, -0.08, 1)), [(0, 0.36), (0.09, 0.31), (0.17, 0.2)], FUR, 'chest', 20); [tg(HD + V((0.3 * math.sin(a), 0.03 - 0.25 * math.cos(a), -0.2)), (0.35 * math.sin(a), -0.35 * math.cos(a), -1), 0.2 + 0.08 * (i % 2), 0.11, FUR, 'chest', part=m.hair, flat=0.45, rings=5) for i, a in enumerate(np.linspace(0, math.tau, 15)[:-1])]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.07, 0, 0.06), (0.2, 0.23, 0.13), METAL, 0.4, 0.65); m.shell(s, x, (0.15, 0, -0.03), (0.17, 0.2, 0.08), METAL, 0.6, 0.6); [tg(u + V(((0.05 + 0.1 * i) * s, 0.02, 0.17 - 0.05 * i)), ((0.15 + 0.5 * i) * s, 0, 1), 0.24 - 0.05 * i, 0.055, BONE, f'upperarm.{x}', rings=4) for i in (0, 1)]
        m.cuff(f'upperarm.{x}', 0.4, 1.0, 0.02, 0.025, SCALE_, th=0.02); bared(m, f'lowerarm.{x}', -0.02, 0.3, 0.035); m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.055, 0.035, TUNIC, th=0.03); rings(m, f'lowerarm.{x}', (0.38, 0.62, 0.95), 0.06, 0.045, 0.02, LEATHER, 12)
        bared(m, f'lowerleg.{x}', -0.04, 0.28, 0.04); m.cuff(f'upperleg.{x}', 0.1, 0.92, 0.025, 0.045, SCALE_, th=0.025, sides=13); m.cuff(f'lowerleg.{x}', 0.4, 1.0, 0.05, 0.03, TUNIC, th=0.03); rings(m, f'lowerleg.{x}', (0.42,), 0.06, 0.07, 0.022, METAL, 13)
    m.claws(0.13, 0.05, n=3, spread=0.1, pid=BONE); m.toeclaws(0.13, 0.055, 4, pid=BONE); m.belt(0.03, 0.12, LEATHER, th=0.045); f = m.front(0, HP.z + 0.09) or HP; m.ball(f + V((0, -0.055, 0)), (0.07, 0.022, 0.06), METAL, 'hips', g=1); front_panel(m, TUNIC, 0.17, 0.42, off=0.26, z=0.03, taper=0.0)
    hl = m.staff(-0.2, 0.62, 0.028, LEATHER); m.blade(hl, [(-0.05, 0.05, 0.36), (-0.06, 0.24, 0.38), (-0.06, 0.27, 0.56), (-0.05, 0.25, 0.76), (0.02, 0.2, 0.82)], METAL, th=0.035); m.ball(hl(0, 0.42, 0), 0.045, TRIM, 'hand.r')
    def paint(b):
        sk = C3(b, ((86, 112, 100), (176, 200, 184), (232, 244, 230)), 5.0); vi = C3(b, ((30, 16, 48), (82, 50, 116), (142, 104, 178)), 3.0); bone = C3(b, ((120, 92, 44), (204, 178, 118), (248, 234, 190))); a = np.arctan2(b.x, -b.y); st = MT(b, (70, 74, 96), (216, 218, 234))
        sc = np.abs(np.mod(b.z * 13, 1) - np.abs(np.sin(a * 9 + math.pi * 0.5 * np.floor(b.z * 13)))); mail = mix(C3(b, ((40, 46, 62), (108, 118, 142), (184, 194, 214)), 3.0), rgb(26, 28, 42), ss(0.35, 0.05, sc) * 0.75)
        body = np.where(b.z < SP.z + 0.06, vi, C3(b, ((70, 66, 72), (150, 146, 152), (214, 212, 216)))); body = np.where(b.z < HP.z + 0.06, mail, body); body = np.where((b.ax > 0.24) & (b.z > HP.z), mail, body); body = np.where((b.ax > abs(bh('lowerarm.l').x) - 0.03), bone * 0.85, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.04, C3(b, ((28, 20, 36), (66, 50, 80), (112, 92, 130))), body)
        lg = np.where(b.z < bh('lowerleg.l').z - 0.02, bone * 0.85, mail); lg = np.where(b.z < 0.12, sk, lg)
        return b.layer(body, ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(40, 44, 40), rgb(90, 80, 90))), (HOOD, vi), (FUR, b.fur(rgb(92, 86, 96), rgb(176, 170, 180), rgb(238, 234, 240))), (SCALE_, mail), (TUNIC, vi), (LEATHER, C3(b, ((22, 18, 32), (56, 50, 74), (106, 98, 130)))), (TRIM, C3(b, ((70, 40, 20), (140, 88, 48), (200, 146, 92)))), (METAL, st), (BONE, bone), (MOUTH, rgb(50, 16, 24) * one(b)), (EYE, rgb(255, 244, 130) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)
SCALE_ = 43

@form
def plaguebrewer():
    m = Hero(KK, OUT, 'Plaguebrewer', 'knight', 'deathless'); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); corpseface(m, 1.1); hp = m.hp; straggle(m, CROWNLESS[2:-2], 0.4, 0.06); ring(m.bits, hp(0, 0.0, 0.05), V((0, 0.1, 1)), 0.152, 0.025, 0.012, LEATHER, 'head', sides=16); [cord(m, [hp(0.0, -0.165, 0.06), hp(0.06 * s, -0.16, 0.06), hp(0.13 * s, -0.08, 0.0)], 0.013, LEATHER, 'head', n=8, sides=5) for s in (1, -1)]; cord(m, [hp(0, -0.17, 0.05), hp(0, -0.09, 0.2), hp(0, 0.05, 0.22)], 0.013, LEATHER, 'head', n=9, sides=5)
    N.girdle(m.bits, m.btree, CH.z - 0.06, 0.0, 0.36, 0.022, CLOTH, 'chest', far=0.5); lathe(m, HD + V((0, 0.02, -0.12)), V((0, -0.2, 1)), [(0, 0.24), (0.1, 0.17), (0.14, 0.14)], CLOTH, 'chest', 16); [tg(CH + V((0.09 * j, -0.24 + 0.02 * abs(j), 0.02 - 0.02 * abs(j))), (0.1 * j, -0.15, -1), 0.12, 0.09, METAL, 'chest', flat=0.35, rings=4) for j in (-2, -1, 0, 1, 2)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.06), (0.2, 0.23, 0.14), FIN, 0.4, 0.6, bone='chest'); ring(m.bits, u + V((0.05 * s, 0, 0.08)), V((0.7 * s, 0, 1)), 0.21, 0.04, 0.025, METAL, 'chest', sides=16); [tg(u + V(((0.04 + 0.08 * i) * s, 0.09 * j, 0.19 - 0.05 * i)), ((0.25 + 0.35 * i) * s, 0.4 * j, 1), 0.2, 0.05, METAL, 'chest', rings=4) for i in range(3) for j in (-1, 0.0, 1)]
        m.cuff(f'upperarm.{x}', 0.35, 1.02, 0.015, 0.02, TUNIC, th=0.02); rings(m, f'upperarm.{x}', (0.5,), 0.02, 0.07, 0.02, FIN, 12); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.02, 0.03, TUNIC, th=0.02); rings(m, f'lowerarm.{x}', (0.72,), 0.045, 0.03, 0.02, METAL, 13); c, d, r = m.on(f'lowerarm.{x}', 0.72); jewel(m, c + V((0, -r - 0.07, 0)), 0.45, f'lowerarm.{x}')
    m.claws(0.14, 0.05, n=3, spread=0.1, pid=BONE); m.belt(0.06, 0.14, METAL, off=0.01, th=0.04); gown_(m, 0.07, 0.66, w=0.05, folds=7, r0=0.25); f = V((0, HP.y - 0.33, HP.z + 0.1)); skullhead_(m, f); shoes(m, HEAD, 0.9); m.toeclaws(0.1, 0.055, 4, pid=BONE)
    # a flask of the plague, held ready
    hl = N.slot('r'); d = hl(0, 1, 0) - hl(0, 0, 0); lathe(m, hl(0, 0.0, 0), d, [(-0.1, 0.0), (-0.1, 0.06), (0.0, 0.12), (0.12, 0.1), (0.2, 0.04), (0.3, 0.04)], GLOW, 'hand.r', 12); lathe(m, hl(0, 0.3, 0), d, [(0, 0.05), (0.07, 0.045), (0.07, 0)], LEATHER, 'hand.r', 9)
    def paint(b):
        bk = C3(b, ((16, 14, 28), (46, 42, 66), (96, 90, 124)), 3.0); vi = C3(b, ((48, 8, 54), (112, 32, 116), (176, 86, 176)), 3.0); st = MT(b, (62, 62, 84), (206, 206, 226)); sk = C3(b, ((70, 86, 48), (150, 172, 108), (212, 226, 168)), 5.0); d = HP.z - b.z; p = b.ax - (0.08 + 0.26 * d); q = (d > 0.12) & (d < HP.z * 0.66) & (b.y < 0); cl = np.where(((p < 0) & q), vi, bk); cl = mix(cl, st, np.clip(ss(0.035, 0.02, np.abs(p)) * q + ss(0.035, 0.02, np.abs(d - HP.z * 0.66 + 0.5 * b.ax * 0.3)) * (p < 0) * (b.y < 0), 0, 1)); body = np.where(b.z > HD.z - 0.02, sk, bk); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body)
        return b.layer(body, ((LEGS, np.where(b.z < 0.12, sk * 0.8, bk)), (HEAD, facepaint(b, m, sk, rgb(40, 44, 24), rgb(90, 60, 50))), (HAIR, HR3(b, ((26, 22, 34), (70, 62, 84), (124, 116, 142)))), (CLOTH, np.where(b.z > HP.z + 0.12, vi, cl)), (TUNIC, bk), (FIN, C3(b, ((70, 30, 12), (156, 86, 46), (210, 142, 92)))), (LEATHER, C3(b, ((14, 12, 14), (40, 34, 38), (86, 78, 82)))), (METAL, st), (BONE, C3(b, ((120, 104, 60), (204, 188, 130), (246, 238, 196)))), (GEM, mix(rgb(90, 20, 170), rgb(220, 140, 255), b.g)), (GLOW, mix(rgb(40, 150, 20), rgb(190, 250, 90), b.g)), (MOUTH, rgb(60, 14, 14) * one(b)), (EYE, rgb(255, 226, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GEM], strength=0.55)
def skullhead_(m, c, k=0.09):      # a small steel skull on the belt
    m.ball(c, (k, k * 0.7, k * 0.95), METAL, 'hips', g=0.9); m.ball(c + V((0, -0.03, -0.075)), (k * 0.6, k * 0.5, k * 0.5), METAL, 'hips', g=0.8); [m.ball(c + V((0.036 * s, -0.055, 0.0)), (0.024, 0.016, 0.026), MOUTH, 'hips') for s in (1, -1)]


if __name__ == '__main__': FORMS[sys.argv[-1]]()
