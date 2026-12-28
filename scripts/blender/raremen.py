# The rare elites who are of a playable race and dressed like nobody else (Steve, 2026-12-28: WoW's missing rares, "4" of the gaps):
# each a player's figure (Hero, herokit.py) in the outfit of his own WoW picture, on dungeonmen.py's kit. The census: docs/rares.md.
#
#   HEROES=<models repo>/mobs python scripts/blender/raremen.py - <out dir> <form>
#
# A row is dungeonmen.py's `man(name, race, figure, wear, body, colours...)`.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dungeonmen as D
from dungeonmen import *
from dungeonmen import FORMS
FORMS.clear()
SKULL = 70; D.NAMES['SKULL'] = SKULL      # (skulls worn on the shoulders, apart from other bone)


# ---- Marks worked into cloth: 1 on the line, 0 off it. x across, z up from the middle of the mark ----
def line(d, w): return ss(w, w * 0.55, np.abs(d))
def seg2(x, z, a, b, w): t = np.clip(((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2), 0, 1); return ss(w, w * 0.55, np.hypot(x - a[0] - t * (b[0] - a[0]), z - a[1] - t * (b[1] - a[1])))
def anchor(x, z): return np.maximum.reduce([line(np.hypot(x, z - 0.1) - 0.026, 0.012), seg2(x, z, (0, 0.075), (0, -0.12), 0.014), seg2(x, z, (-0.055, 0.045), (0.055, 0.045), 0.012), line(np.hypot(x, (z + 0.03) * 1.1) - 0.1, 0.015) * (z < -0.045)])
def eye(x, z): return np.maximum.reduce([line(np.hypot(x, z * 1.9) - 0.095, 0.014), ss(0.034, 0.026, np.hypot(x, z)), line(np.hypot(x, (z - 0.02) * 1.5) - 0.125, 0.011) * (z > 0.05), *[seg2(x, z, (0.035 * i, -0.06), (0.055 * i, -0.16 + 0.03 * abs(i)), 0.01) for i in (-1, 0, 1)]])
def marked(base, col, mark, dz=-0.25, trim=None, w=0.17):      # a tabard with a mark on its breast, its edges bound
    def fn(b):
        z = b.z - b.man.CH.z - dz; o = mix(cloth(b, base), cloth(b, col), mark(b.x, z) * (b.y < 0)); return mix(o, cloth(b, trim or col), ss(0.018, 0.008, np.abs(b.ax - w)))
    return fn


def apron(base, front, trim, w=0.1, grow=0.1):      # a robe's front in another cloth, widening to the hem, its edge bound
    def fn(b): e = b.ax - w - grow * np.clip(b.man.HP.z + 0.1 - b.z, 0, 1); f = b.y < 0; return mix(np.where(f & (e < 0), cloth(b, front), cloth(b, base)), cloth(b, trim), ss(0.016, 0.007, np.abs(e)) * f)
    return fn
def chin(m, L=0.1, w=0.04, n=3): [m.tg(m.hp(w * a, -0.175 + 0.06 * a * a, -0.135 + 0.02 * a * a), (0.2 * a, -0.3, -1), L * (1 - 0.3 * a * a), 0.05, HAIR, part=m.hair, flat=0.6, rings=5, bend=V((0, 0.4, -1)), bendk=0.5) for a in np.linspace(-1, 1, n)]
def tache(m, L=0.1): [m.tg(m.hp(0.012 * s, -0.215, -0.072), (1 * s, -0.05, -0.45), L, 0.028, HAIR, part=m.hair, flat=0.6, rings=6, bend=V((0, 0, -1)), bendk=1.0) for s in (1, -1)]


def flared(m, pid, rim, k=1.0, gem=None):      # WoW's wide cloth shoulders: lapped plates, the edge kicked up
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.05), (0.21 * k, 0.24 * k, 0.12), pid, 0.3, 0.6, bone='chest')
        for i, (a, c, z) in enumerate(((0.2, 0.3, 0.02), (0.14, 0.36, 0.1))): slab(m, [(u.x + p * s, u.z + q + z) for p, q in ((-0.1, 0.02), (a, -0.06), (c, 0.02), (c - 0.02, 0.1), (a, 0.05), (-0.08, 0.13))][::s], u.y - (0.2 - 0.05 * i) * k, u.y + (0.2 - 0.05 * i) * k, pid if i == 0 else rim, 'chest', 0.8)
        if gem: m.ball(u + V((0.2 * s, -0.12, 0.13)), (0.07, 0.05, 0.05), gem, 'chest', g=0.9); m.ball(u + V((0.26 * s, 0.02, 0.17)), (0.06, 0.06, 0.04), gem, 'chest', g=0.9)
def sheets(m, pid, rim, k=1.0, n=2):      # hard leather shoulders, one sheet lapped over another, sloping out past the arm
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(n):
            q = 0.05 * i; P = [(-0.14, 0.12 + q), (0.12, 0.14 + q), (0.36 * k - 0.07 * i, 0.0 + q * 1.4), (0.34 * k - 0.07 * i, -0.1 + q * 1.4), (0.08, 0.05 + q), (-0.12, 0.04 + q)]; slab(m, [(u.x + a * s, u.z + c) for a, c in P][::s], u.y - 0.23 * k + 0.03 * i, u.y + 0.23 * k - 0.03 * i, pid, 'chest', 0.85)
            cord(m, [u + V((a * s, y, c)) for a, y, c in ((0.34 * k - 0.07 * i, -0.2 * k, -0.05 + q * 1.4), (0.37 * k - 0.07 * i, 0, -0.04 + q * 1.4), (0.34 * k - 0.07 * i, 0.2 * k, -0.05 + q * 1.4))], 0.02, rim, 'chest', n=7, sides=5)
        m.shell(s, x, (0.0, 0, 0.03), (0.2 * k, 0.24 * k, 0.12), pid, 0.3, 0.6, bone='chest')
def longbeard(m, L, w=0.16, pid=HAIR, n=7): [m.tg(m.hp(w * a, -0.17 + 0.1 * a * a, -0.12 + 0.05 * a * a), (0.12 * a, -0.35, -1), L * (1 - 0.35 * a * a), 0.1, pid, part=m.hair, flat=0.5, rings=8, bend=V((0, 0.35, -1)), bendk=0.5) for a in np.linspace(-1, 1, n)]
def plait(m, x, y0, L, pid=HAIR, tie=STRAP, bone='chest', r=0.05):      # a braid down the breast from beside the jaw, bound at the end
    a = m.hp(x, y0, -0.08); f = lambda z: (m.front(x * 0.95, z) or V((x, -0.2, z))) + V((0, -0.06, 0)); P = [a, a.lerp(f(a.z - L * 0.4), 0.7), f(a.z - L * 0.6), f(a.z - L)]
    cord(m, P, lambda t: r * (0.8 + 0.25 * abs(math.sin(t * 16))), pid, bone, n=17, sides=7); m.tg(P[-1], (0, -0.05, -1), 0.15, r * 1.5, pid, bone, rings=4); ring(m.bits, P[-1], V((0, 0, 1)), r * 0.75, 0.05, 0.018, tie, bone, sides=9); ring(m.bits, P[2], V((0, 0, 1)), r * 0.8, 0.04, 0.016, tie, bone, sides=9)
def beastskull(m, k=1.0):      # a horned beast's skull over each shoulder, its jaws open outwards
    for s, x in SIDES:
        u = bh(f'upperarm.{x}') + V((0.1 * s, 0, 0.15)); m.shell(s, x, (0.02, 0, 0.03), (0.2, 0.23, 0.1), VEST, 0.3, 0.6, bone='chest'); m.ball(u + V((0.05 * s, 0, 0.02)), (0.16 * k, 0.15 * k, 0.11 * k), SKULL, 'chest', g=0.8, seg=14)
        m.tg(u + V((0.12 * s, 0, 0.04)), (1 * s, 0, 0.12), 0.33 * k, 0.15 * k, SKULL, 'chest', flat=0.55, sides=8, rings=7, bend=V((0, 0, -1)), bendk=0.55); m.tg(u + V((0.08 * s, 0, -0.06)), (1 * s, 0, -0.45), 0.26 * k, 0.1 * k, SKULL, 'chest', flat=0.5, rings=5, bend=V((0, 0, 1)), bendk=0.6)
        for q in (1, -1): m.ball(u + V((0.14 * s, 0.09 * q * k, 0.05)), (0.045, 0.03, 0.04), MOUTH, 'chest', g=0.1); m.tg(u + V((-0.02 * s, 0.11 * q, 0.06)), (-0.5 * s, 0.6 * q, 0.7), 0.22 * k, 0.055, SKULL, 'chest', rings=5, bend=V((s, 0, 0.4)), bendk=0.7); [m.tg(u + V(((0.2 + 0.07 * i) * s, 0.06 * q, 0.0)), (0.2 * s, 0, -1), 0.09, 0.024, SKULL, 'chest', rings=3) for i in range(3)]
def cleaver(m, side, k=1.0):
    hl = m.staff(-0.2, 0.62 * k, 0.028, WOOD, side); m.blade(hl, [(0.0, 0.3 * k, 0.28 * k), (0.0, 0.32 * k, 0.32 * k), (0.0, 0.31 * k, 0.58 * k), (0.0, 0.27 * k, 0.6 * k)], METAL, side=side, th=0.045); m.ball(hl(0, 0.64 * k, 0), 0.05, WOOD, f'hand.{side}')
    [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.05, 0.016, STRAP, f'hand.{side}', sides=9) for y in (-0.05, 0.05, 0.24 * k)]
def rod(m, gem=GLOW, L=0.5, y0=-0.32):      # a short staff ending in a cut stone held in metal
    hl = m.staff(y0, L, 0.026, WOOD); y = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, q, 0), y, 0.03, 0.05, 0.016, TRIM, 'hand.r', sides=9) for q in (y0 + 0.05, L - 0.1, L - 0.02)]
    lathe(m, hl(0, L - 0.02, 0), y, [(0, 0.03), (0.05, 0.075), (0.13, 0.085), (0.2, 0.05), (0.24, 0.0)], gem, 'hand.r', 6); [m.tg(hl(0.05 * math.cos(a), L - 0.04, 0.05 * math.sin(a)), hl(0.5 * math.cos(a), 1, 0.5 * math.sin(a)) - hl(0, 0, 0), 0.13, 0.035, TRIM, 'hand.r', rings=4) for a in (0.5, 2.6, 4.7)]; return hl


# ---- Painted on the wearer's own trunk (Steve, 2026-12-28: a tunic laid over it stood off like a barrel), so `bare` smooths the hero's badge and buckle away ----
def bibbed(col, trim=None, mark=None, w=0.15, neck=0.055, dz=-0.1, rim=0.018, back=True):      # a tabard's breast: up to the shoulders, open in a V at the throat
    def fn(b, m, whole):
        up = ss(m.CH.z - 0.05, m.HD.z - 0.03, b.z); W = w + 0.07 * up; v = np.where(b.y < 0, neck * np.clip((b.z - m.CH.z - 0.06) / 0.12, 0, 1.6), 0.0); on = (b.ax < W) & (b.ax >= v) & (b.z > m.HP.z - 0.02) & (b.z < m.HD.z + 0.03) & (b.ax < abs(bh('upperarm.l').x) + 0.02)
        if not back: on &= b.y < 0
        o = cloth(b, col)
        if mark is not None: o = mix(o, cloth(b, trim), mark(b.x, b.z - m.CH.z - dz) * (b.y < 0))
        if trim is not None: o = mix(o, cloth(b, trim), np.maximum(ss(rim, rim * 0.45, W - b.ax), ss(rim, rim * 0.45, b.ax - v) * (v > 0.004)))
        return np.where(on, o, whole)
    return fn
def lames(dark, zs, w=0.012):      # plate in bands: a dark line under each, a bright edge over it
    def fn(b, m, whole):
        trunk = (b.ax < abs(bh('upperarm.l').x) + 0.02) & (b.z > m.HP.z) & (b.z < m.HD.z); q = whole
        for z in zs: zz = m.CH.z + z + 0.25 * b.ax ** 2 * 4 * (b.y < 0); q = mix(q, cloth(b, dark), ss(w, w * 0.4, np.abs(b.z - zz)) * trunk); q = mix(q, np.clip(whole * 1.35 + 0.05, 0, 1), ss(w, w * 0.4, np.abs(b.z - zz - w * 1.6)) * trunk)
        return q
    return fn
def also(*fs):
    def fn(b, m, whole):
        for f in fs: whole = f(b, m, whole)
        return whole
    return fn
def booted(leg, boot, z=0.2): return lambda b: np.where(b.z < z, cloth(b, boot), cloth(b, leg))      # his own feet are shod to match
def hang(m, pid, L=0.62, w=0.19):      # a tabard's two tails
    for y in (-1, 1): q = m.at(0 if y < 0 else math.pi, m.HP.z + 0.06)[0] or m.HP; N.panel(m.bits, [q + V((0, y * (0.03 + 0.1 * t), 0.03 - L * t)) for t in np.linspace(0, 1, 7)], w, 0.025, pid, 'hips', taper=-0.1)
def bell(m, pid, rim, w=0.1): [m.cuff(f'upperarm.{x}', 0.45, 1.0, 0.025, 0.04, pid, th=0.03) or m.cuff(f'lowerarm.{x}', 0.0, 0.92, 0.035, w, pid, th=0.03, sides=13) or rings(m, f'lowerarm.{x}', (0.88,), w - 0.01, 0.045, 0.026, rim, 13) for s, x in SIDES]      # wide sleeves from low on the arm, clear of the neck
D.bell = bell


# ---- Outland ----
def _(m):      # Chief Engineer Lorthander: straight orange hair to the breast, a red robe with a dark brown front, wide dark shoulders lit red, the golden key
    robes(m, CLOTH, None, TRIM, 0.02, 0.08, 0.42); longhair(m, 0.36, 11); [plait(m, 0.13 * s, -0.06, 0.34, tie=HAIR) for s in (1, -1)]; flared(m, VEST, TRIM, 1.3, GLOW); collar(m, VEST, 0.18, 0.1, 0.02)
    N.panel(m.bits, [(m.front(0, z) or m.CH) + V((0, -0.03, 0)) for z in np.linspace(m.CH.z + 0.1, m.CH.z - 0.16, 5)], 0.1, 0.02, VEST, 'chest', taper=0.7); clasp(m, VEST, 0.03, 0.13, TRIM); bracers(m, SASH, TRIM, 0.5); shoes(m, SOLE); chin(m, 0.08, 0.012, 2)
    hl = m.staff(-0.25, 0.42, 0.04, FIN); o = hl(0, 0, 0); y = hl(0, 1, 0) - o; [ring(m.bits, hl(0, q, 0), y, r, h, 0.03, p, 'hand.r', sides=12) for q, r, h, p in ((0.3, 0.05, 0.06, SASH2), (0.62, 0.1, 0.14, FIN), (0.72, 0.09, 0.1, SASH2), (0.84, 0.1, 0.1, FIN))]; m.staff(0.4, 1.1, 0.03, SASH2)
    tube(m, [hl(0, 0.4, 0), hl(-0.3, 0.5, 0), hl(-0.42, 0.75, 0), hl(-0.32, 1.02, 0), hl(0.0, 1.14, 0), hl(0.14, 1.22, 0), hl(0.16, 1.38, 0), hl(0.0, 1.48, 0), hl(-0.14, 1.4, 0)], lambda t: 0.055 - 0.012 * t, FIN, 'hand.r', n=30, sides=8)
SASH2 = 71; D.NAMES['SASH2'] = SASH2
man('lorthander', 'bloodelf', 'knight', _, (None, ((92, 10, 10), (186, 26, 22), (238, 86, 64)), ((44, 18, 16), (92, 40, 34)), None), glow=(GLOW,), dye=dict(hair=((150, 50, 8), (255, 160, 60)), skin=((168, 96, 74), (255, 204, 172))), HAIR=((140, 48, 8), (228, 104, 28), (255, 176, 84)), CLOTH=apron(edged(((78, 8, 10), (150, 20, 20), (206, 62, 52)), ((120, 96, 110), (190, 164, 176)), 0.2, 0.02), scroll(((38, 16, 18), (78, 38, 38), (120, 72, 70)), (150, 112, 118), 13.0, 0.1), ((120, 96, 110), (190, 164, 176)), 0.09), VEST=scroll(((38, 16, 18), (78, 38, 38), (120, 72, 70)), (150, 112, 118), 13.0, 0.1), SASH=((60, 14, 14), (128, 30, 28), (180, 76, 66)), TRIM=((90, 70, 82), (184, 160, 172)), GLOW=((200, 20, 10), (255, 70, 40), (255, 190, 150)), FIN=((150, 90, 20), (255, 206, 104)), SASH2=((40, 60, 120), (150, 170, 230)), SOLE=((34, 24, 28), (92, 74, 80)), bare=True, last=bibbed(((90, 10, 12), (196, 30, 26), (244, 100, 74)), ((96, 70, 84), (168, 140, 156)), None, 0.13, 0.05))

TEALGLOW = lambda b: mix(cloth(b, ((14, 18, 26), (36, 46, 60), (72, 88, 106))), rgb(60, 190, 180) * b.occ, ss(0.5, 0.85, np.sin(b.x * 13 + 1.5 * np.sin(b.z * 9)) * np.cos(b.z * 11 + b.x * 3)))
def _(m):      # Doomsayer Jurim: a bare blue-grey giant of a draenei, beasts' skulls for shoulders, chains on his breast, a black kilt lit teal
    beastskull(m, 1.2); straps(m, STRAP); m.skirt(m.HP.z + 0.1, 0.05, 0.28, 0.42, CLOTH, wave=0.04, folds=8, legs=0.75, rows=8, n=28, flare=1.05); m.belt(0.02, 0.16, VEST, th=0.05); [m.tg((m.front(0.07 * i, m.HP.z + 0.02) or m.HP) + V((0, -0.05, -0.0)), (0.1 * i, -0.2, -1), 0.11, 0.045, BONE, 'hips', rings=3) for i in range(-3, 4)]
    [m.ball(p + q * 0.05, (0.1, 0.03, 0.06), GLOW, 'hips', g=0.7) for a in (-0.45, 0.45) for p, q in (m.at(a, m.HP.z + 0.1),) if p]; [rings(m, f'upperarm.{x}', (0.62, 0.78), 0.012, 0.05, 0.02, STRAP, 13) for s, x in SIDES]; [m.ball((m.front(0.13 * s, m.CH.z + 0.04) or m.CH) + V((0, -0.02, 0)), (0.05, 0.016, 0.08), GLOW, 'chest', g=0.6) for s in (1, -1)]
    m.tg(m.hp(0, -0.1, 0.13), (0, 0.1, 1), 0.2, 0.075, FUR, 'head', rings=6, flat=0.6); m.tg(m.hp(0, -0.17, 0.11), (0, 0.55, 1), 0.16, 0.07, FUR, 'head', rings=6, flat=0.5); [m.tg(m.hp(0.075 * s, -0.14 + 0.08 * j, 0.115), (0.15 * s, 0.9 + 0.2 * j, 1), 0.085, 0.045, FUR, 'head', rings=5, flat=0.5) for s in (1, -1) for j in range(3)]
    [[m.tg(m.hp((0.128 - 0.03 * j) * s, -0.085 - 0.05 * j, -0.06), (0.05 * s, -0.2, -1), 0.2 - 0.05 * j, 0.035, FUR, 'head', rings=6, bend=V((0, 0.4, -1)), bendk=0.5) for j in range(2)] for s in (1, -1)]
man('jurim', 'draenei', 'knight', _, (None, None, ((14, 18, 26), (40, 50, 64)), None), bare=True, without=('Beard', 'Crest'), glow=(GLOW,), light=(0.75, 0.95, 1.0), dye=dict(skin=((44, 60, 88), (150, 176, 208)), hair=((30, 60, 80), (110, 160, 176))), CLOTH=TEALGLOW, FUR=((40, 62, 88), (112, 146, 176), (176, 206, 214)), VEST=((14, 18, 28), (40, 50, 68), (90, 106, 130)), STRAP=((12, 14, 20), (38, 44, 58), (92, 102, 122)), BONE=((120, 116, 50), (206, 200, 120), (246, 242, 186)), SKULL=((112, 106, 44), (204, 198, 116), (250, 246, 184)), GLOW=((10, 90, 100), (50, 180, 176), (170, 246, 232)), METAL=((60, 70, 90), (170, 190, 210)), MOUTH=((10, 10, 14), (26, 26, 34)))

def cured(m, k=1.0):      # great round shoulders of cured hide, thick pale rims, steel plates and spikes strapped on them
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.13, 0, 0.12), (0.29 * k, 0.32 * k, 0.22 * k), VEST, 0.45, 0.6, bone='chest'); n = V((0.5 * s, 0, 1)).normalized(); c = u + V((0.13 * s, 0, 0.13)); w = V((n.z, 0, -n.x))
        cord(m, [c + w * math.cos(a) * 0.31 * k + V((0, math.sin(a) * 0.34 * k, 0)) + n * (0.05 + 0.03 * math.sin(3 * a)) for a in np.linspace(0, math.tau, 17)], 0.05 * k, FUR, 'chest', n=33, sides=7)
        m.shell(s, x, (0.2, 0, 0.26), (0.17 * k, 0.22 * k, 0.1 * k), METAL, 0.45, 0.6, bone='chest'); [m.tg(c + n * 0.24 * k + w * 0.07 * i + V((0, 0.13 * j, 0)), n + V((0.2 * s, 0.3 * j, 0)), 0.17 * k, 0.09 * k, METAL, 'chest', rings=4) for i, j in ((0, -1), (0, 1), (0.6, 0))]
def _(m):      # Mekthorg the Wild: a red fel orc, bald, bare to the waist, great hide shoulders rimmed pale, steel bracers, a long dark kilt, a notched cleaver lit red
    cured(m); bracers(m, METAL, STRAP, 0.05, 0.05); [m.tg(m.on(f'lowerarm.{x}', t)[0] + V((0.0, 0, 0.09)), (0.7 * s, 0, 1), 0.14, 0.06, METAL, f'lowerarm.{x}', rings=4) for s, x in SIDES for t in (0.25, 0.7)]; m.skirt(m.HP.z + 0.1, 0.03, 0.29, 0.4, CLOTH, wave=0.03, folds=7, legs=0.8, rows=8, n=28, flare=1.05); m.belt(0.03, 0.13, METAL, th=0.05); front_panel(m, LEATHER, 0.13, 0.62, tip=0.4); shoes(m, SOLE, 1.05); brows(m, HAIR, 0.08)
    hl = m.staff(-0.3, 0.16, 0.03, STRAP); m.blade(hl, [(-0.05, 0.05, 0.14), (-0.06, 0.12, 0.2), (-0.04, 0.24, 0.42), (-0.05, 0.27, 0.66), (0.0, 0.3, 0.86), (0.1, 0.3, 1.06), (0.26, 0.28, 1.2)], METAL, th=0.04); [m.blade(hl, [(0.03, 0.06, y), (0.05, 0.13, y + 0.04), (0.1, 0.15, y + 0.1)], GLOW, th=0.05) for y in (0.36, 0.52, 0.68, 0.84)]; ring(m.bits, hl(0, -0.3, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.05, 0.05, 0.02, METAL, 'hand.r', sides=9)
man('mekthorg', 'orc', 'knight', _, (None, None, ((40, 10, 10), (92, 26, 24)), None), bare=True, bald=True, glow=(GLOW,), light=(1.0, 0.8, 0.3), dye=dict(skin=((112, 16, 10), (240, 96, 72)), hair=((30, 10, 10), (90, 40, 36))), HAIR=((40, 12, 10), (90, 30, 26), (150, 70, 60)), VEST=((50, 20, 16), (112, 54, 42), (166, 98, 80)), FUR=((130, 120, 120), (212, 204, 202), (250, 246, 244)), METAL=((66, 68, 84), (196, 200, 218)), STRAP=((30, 30, 38), (74, 74, 90), (130, 132, 152)), CLOTH=edged(((40, 18, 16), (82, 42, 36), (126, 78, 68)), ((60, 62, 80), (150, 154, 176)), 0.2), LEATHER=scroll(((50, 32, 16), (106, 74, 44), (156, 120, 80)), (150, 150, 166), 8.0, 0.1), GLOW=((190, 20, 8), (255, 80, 30), (255, 200, 120)), SOLE=((40, 12, 10), (120, 40, 34)))

# ---- Northrend ----
def breastplate(b, m, whole):      # navy leather over the breast, a pale edge under it, the waist bare
    tr = (b.ax < abs(bh('upperarm.l').x) + 0.02) & (b.z < m.HD.z - 0.02); z = b.z - m.CH.z + 0.1 + 0.03 * np.cos(b.x * 22); neck = (b.y < 0) & (b.ax < 0.9 * np.clip(b.z - m.CH.z - 0.08, 0, 1))
    o = np.where((tr & (z > 0) & ~neck), cloth(b, scroll(((18, 26, 50), (46, 62, 104), (96, 116, 158)), (150, 168, 200), 11.0, 0.07)), whole); o = np.where((b.z < m.HP.z + 0.17) & (b.z > m.HP.z) & (b.ax < 0.4), cloth(b, ((14, 18, 34), (40, 50, 80), (78, 90, 120))), o); return mix(o, cloth(b, ((90, 100, 122), (176, 186, 206))), ss(0.016, 0.007, np.abs(z)) * tr)
def _(m):      # Syreian the Bonecarver: navy leathers and a deep hood, steel bosses on her shoulders, a bare middle, skulls at her hips, scale to the knee, bone bow
    hoodcap(m, FEATHER); pads(m, VEST, METAL, (0.19, 0.22, 0.12), False); [m.ball((m.front(0.17 * s, m.CH.z + 0.12) or m.CH) + V((0, -0.04, 0)), (0.05, 0.022, 0.05), METAL, 'chest', g=1) for s in (1, -1)]; fr = [m.tg((m.front(0.035 * i, m.CH.z - 0.11) or m.CH) + V((0, -0.02, 0)), (0, -0.1, -1), 0.09, 0.03, METAL, 'chest', rings=3) for i in range(-3, 4)]
    m.belt(0.02, 0.14, VEST, th=0.04); m.ball((m.front(0, m.HP.z + 0.09) or m.HP) + V((0, -0.05, 0)), (0.075, 0.025, 0.06), METAL, 'hips', g=0.9); bracers(m, SASH, STRAP, 0.05); armlets(m, STRAP, 0.72); boots(m, SOLE, SOLE, 0.75, 0.04, SOLE); [m.cuff(f'upperleg.{x}', 0.35, 1.0, 0.02, 0.02, SCALES, th=0.02) for s, x in SIDES]
    for a in (-0.85, -0.55, 0.85):      # skulls hung from the belt
        p, q = m.at(a, m.HP.z - 0.02); c = (p or m.HP) + q * 0.07; m.ball(c, (0.065, 0.06, 0.07), SKULL, 'hips', g=0.8); m.ball(c + q * 0.015 + V((0, 0, -0.06)), (0.04, 0.04, 0.035), SKULL, 'hips', g=0.7); t = V((q.y, -q.x, 0)); [m.ball(c + q * 0.052 + t * 0.025 * j, (0.018, 0.018, 0.02), MOUTH, 'hips', g=0) for j in (1, -1)]
    quiver(m); bow(m); hl = N.slot('l'); [m.tg(hl(0.03, y, 0), hl(1, 0.7 * (1 if y > 0 else -1), 0) - hl(0, 0, 0), 0.2, 0.06, WOOD, 'hand.l', rings=4) for y in (-0.6, -0.42, -0.24, 0.24, 0.42, 0.6)]
man('syreian', 'human', 'rogue', _, (None, None, ((20, 26, 44), (54, 66, 96), (96, 112, 146)), ((16, 18, 26), (48, 52, 66))), dye=dict(skin=((120, 76, 54), (222, 170, 138)), hair=((20, 16, 18), (70, 58, 56))), FEATHER=((16, 24, 60), (44, 60, 116), (92, 112, 170)), VEST=scroll(((22, 30, 52), (56, 72, 108), (104, 124, 164)), (126, 146, 182), 11.0, 0.08), SASH=((14, 18, 34), (40, 48, 74), (78, 90, 120)), STRAP=((14, 16, 24), (44, 48, 62), (90, 96, 112)), SCALES=lambda b: cloth(b, ((40, 44, 56), (104, 112, 130), (176, 184, 200))) * (0.7 + 0.45 * ss(-0.2, 0.7, np.sin(b.x * 70) * np.sin(b.z * 70))), SOLE=((36, 34, 48), (88, 84, 104)), SKULL=((110, 106, 100), (196, 192, 184), (242, 240, 234)), WOOD=((100, 106, 120), (186, 192, 206), (244, 246, 252)), METAL=((92, 92, 104), (216, 218, 228)), MOUTH=((10, 10, 14), (26, 26, 34)), bare=True, last=breastplate)

# ---- The old world ----
KULTIRAS = ((8, 62, 22), (26, 130, 46), (96, 196, 104)); WHITEPLATE = ((120, 126, 134), (206, 212, 218), (252, 254, 255)); GILT = ((150, 110, 20), (232, 186, 60), (255, 236, 150))
def _(m):      # Watch Commander Zalaphil: white plate edged in green, the green tabard with a gold anchor, a scimitar and a steel shield
    crop(m, 0.16, 9, 1.0); chin(m, 0.07, 0.12, 9); tache(m, 0.09); hang(m, CLOTH, 0.62, 0.19); collar(m, STRAP, 0.17, 0.08, 0.0); pads(m, METAL, FIN, (0.25, 0.27, 0.16)); limbs(m, METAL, FIN); clasp(m, METAL, 0.03, 0.11, METAL)
    [(ring(m.bits, bh(f'upperarm.{x}') + V((0.14 * s, 0, -0.02)), V((0.85 * s, 0, 0.75)), 0.235, 0.06, 0.03, FIN, 'chest', sides=16), m.cuff(f'lowerleg.{x}', -0.08, 0.2, 0.07, 0.05, FIN, th=0.03), m.ball(bh(f'lowerleg.{x}') + V((0, -0.14, 0.02)), (0.09, 0.05, 0.1), METAL, f'lowerleg.{x}', g=0.9)) for s, x in SIDES]; shoes(m, METAL, 1.05); scimitar(m, 1.0, 0.9); shield(m, ROUND(0.36, 8), SHIELD, METAL)
man('zalaphil', 'human', 'knight', _, (WHITEPLATE, KULTIRAS, WHITEPLATE, ((30, 30, 34), (84, 84, 90))), dye=dict(hair=((150, 90, 20), (250, 204, 110))), HAIR=((150, 88, 18), (226, 162, 60), (255, 222, 140)), CLOTH=marked(KULTIRAS, GILT, anchor, w=0.15), FIN=KULTIRAS, SHIELD=((80, 90, 116), (150, 162, 190), (214, 222, 240)), STRAP=((26, 26, 30), (76, 78, 86), (140, 144, 152)), METAL=((130, 136, 146), (252, 254, 255)), bare=True, last=bibbed(KULTIRAS, GILT, anchor))

MAGENTA = ((64, 6, 62), (136, 22, 124), (200, 88, 186))
def _(m):      # a Dalaran Spellscribe: bald to the crown, grey at the sides, the magenta tabard with its gold eye over a dark robe, a wand with a red stone
    gown_(m, 0.08, 0.4, pid=VEST, r0=0.26); bell(m, VEST, FIN, 0.07); m.belt(0.07, 0.1, STRAP, th=0.05); m.ball((m.front(0, m.HP.z + 0.12) or m.HP) + V((0, -0.06, 0)), (0.05, 0.02, 0.045), FIN, 'hips', g=0.9); front_panel(m, FIN, 0.1, 0.2, tip=0.8); chin(m, 0.07, 0.03); tache(m, 0.1); brows(m); shoes(m, SOLE)
    [m.tg(m.hp(0.145 * math.sin(a), 0.02 - 0.145 * math.cos(a), 0.05), (0.2 * math.sin(a), 0.25, -1), 0.24, 0.05, HAIR, part=m.hair, flat=0.4, rings=5) for a in np.linspace(1.3, math.tau - 1.3, 12)]; rod(m, GLOW, 0.42, -0.2)
man('spellscribe', 'human', 'knight', _, (((26, 28, 26), (66, 68, 64), (108, 110, 104)), MAGENTA, ((26, 28, 26), (66, 68, 64)), None), bald=True, glow=(GLOW,), dye=dict(hair=((74, 74, 76), (190, 190, 192)), skin=((130, 78, 50), (226, 170, 128))), HAIR=((70, 70, 72), (140, 140, 142), (206, 206, 208)), CLOTH=marked(MAGENTA, GILT, eye, -0.22, w=0.155), VEST=edged(((24, 26, 24), (60, 62, 58), (100, 102, 96)), ((96, 20, 60), (190, 90, 140)), 0.15), FIN=((90, 20, 58), (170, 60, 116), (224, 140, 180)), STRAP=((10, 14, 18), (34, 40, 48), (70, 78, 88)), TRIM=((90, 26, 20), (200, 110, 80)), GLOW=((190, 20, 14), (255, 96, 70), (255, 214, 190)), SOLE=((30, 28, 28), (84, 80, 80)), bare=True, last=bibbed(MAGENTA, GILT, eye))

MOSSY = ((56, 78, 40), (124, 150, 88), (190, 210, 146))
def trollish(m, up=0.8): m.ball(m.hp(0, 0, 0), (0.001, 0.001, 0.001), HEAD, 'head')
def _(m):      # Veyzhak the Cannibal: pale green, a tall red crest, planks for shoulders, a string of teeth, two bloodied cleavers
    crest(m, 0.44, 13, 0.08); [plank(m, s, x) for s, x in SIDES]; [m.tg((m.front(0.05 * i, m.CH.z + 0.0 - 0.09 * (1 - (i / 4) ** 2)) or m.CH) + V((0, -0.03, 0)), (0.05 * i, -0.2, -1), 0.1, 0.034, BONE, 'chest', rings=3) for i in range(-4, 5)]; cord(m, [(m.front(0.05 * i, m.CH.z - 0.09 * (1 - (i / 4) ** 2)) or m.CH) + V((0, -0.025, 0)) for i in range(-4, 5)], 0.02, STRAP, 'chest', n=17, sides=5)
    m.belt(0.03, 0.09, BONE, th=0.035); [wraps(m, f'lowerarm.{x}', 0.35, 0.95, 5, STRAP) for s, x in SIDES]; [wraps(m, f'lowerleg.{x}', 0.1, 0.8, 5, STRAP) for s, x in SIDES]; beard(m, 0.17, HEAD, 0.05); cleaver(m, 'r'); cleaver(m, 'l')
BOARD = V((0.62, 0, -0.78)).normalized()      # (which way his shoulder boards slope, on his left)
def plank(m, s, x):      # a box of weathered boards over each shoulder, steep, its sides planked too, bound at both ends
    u = bh(f'upperarm.{x}'); d, n = V((BOARD.x * s, 0, BOARD.z)), V((-BOARD.z * s, 0, BOARD.x)); c = u + n * 0.02 + d * 0.03
    def board(y0, y1, a0, a1, o0, o1):
        q = [c + d * a + n * o + V((0, y, 0)) for a in (a0, a1) for o, y in ((o0, y0), (o0, y1), (o1, y1), (o1, y0))]; f = [(0, 1, 2, 3), (7, 6, 5, 4)] + [(k, 4 + k, 4 + (k + 1) % 4, (k + 1) % 4) for k in range(4)]
        m.bits.add(q, f if s < 0 else [t[::-1] for t in f], WOOD, [0.75, 0.75, 1, 1] * 2, 'chest')
    for i, (a, e) in enumerate(((-0.24, 0.3), (-0.27, 0.27), (-0.23, 0.31))): board(-0.21 + 0.142 * i, -0.075 + 0.142 * i, a, e, 0.09, 0.16)
    for y in (-0.21, 0.175): board(y, y + 0.035, -0.22, 0.26, -0.08, 0.09)
    for a in (-0.15, 0.18): board(-0.225, 0.225, a, a + 0.045, 0.155, 0.18)
    [feather(m, u + V((0.2 * s, 0.1 * j, -0.17)), (0.5 * s, 0.2 * j, -1), 0.24, 'chest', 0.09) for j in (-1, 0, 1)]
def grained(b):      # old grey-green boards: grain along the slope, darker streaks, a knot, a dark notch cut in each
    u = bh('upperarm.l'); t = (b.ax - u.x) * BOARD.x + (b.z - u.z) * BOARD.z; o = (b.ax - u.x) * -BOARD.z + (b.z - u.z) * BOARD.x; y = b.y - u.y; w = np.where(np.abs(y) > 0.2, o, y) + 0.012 * np.sin(t * 17 + y * 9)
    k = 0.5 + 0.5 * np.sin(w * 150 + 2.2 * np.sin(t * 6 + w * 21)); g = 0.5 + 0.5 * np.sin(w * 61 + 1.7 * np.sin(t * 9)); c = mix(rgb(150, 140, 86), rgb(204, 194, 132), g); c = mix(c, rgb(92, 82, 44), ss(0.35, 0.05, k) * 0.75)
    knot = np.hypot((t + 0.09) / 1.5, w - 0.06); c = mix(c, rgb(84, 70, 38), ss(0.03, 0.018, knot) * 0.8); c = mix(c, rgb(70, 62, 36), np.maximum(ss(0.24, 0.3, t), ss(-0.2, -0.27, t)) * 0.6)
    notch = (np.abs(y) < 0.075 * (1 - (t - 0.04) / 0.12)) & (t > 0.04) & (t < 0.16) & (o > 0.1); return np.where(notch[...], rgb(34, 28, 20), c * (0.72 + 0.28 * b.occ))
TORN = banded(((90, 54, 24), (150, 100, 56), (200, 156, 106)), ((56, 70, 40), (110, 128, 84)), 14.0)
BLOODY = lambda b: mix(MT(b, (96, 116, 116), (222, 238, 234)), rgb(96, 12, 12), ss(0.25, 0.75, 0.5 * np.sin(b.x * 43 + 3 * np.sin(b.z * 31 + b.y * 13)) + 0.5 * np.sin(b.y * 57 + 3 * np.sin(b.x * 23 + b.z * 17)) + 0.35 * np.sin(b.z * 120 + b.x * 60)) * 0.9)
man('veyzhak', 'troll', 'knight', _, (None, None, TORN, None), bare=True, barefoot=True, light=(1.0, 0.9, 0.4), dye=dict(skin=((56, 78, 40), (196, 216, 156)), hair=((90, 6, 10), (240, 60, 60))), HAIR=((84, 4, 8), (176, 14, 22), (240, 74, 74)), WOOD=grained, FEATHER=((20, 60, 56), (64, 120, 110), (140, 190, 176)), STRAP=((22, 28, 40), (58, 70, 92), (104, 118, 140)), SASH=((70, 54, 16), (140, 116, 48), (194, 170, 98)), METAL=BLOODY, BONE=((130, 134, 96), (214, 218, 176), (250, 252, 226)), last=lambda b, m, w: np.where(((b.ax > 0.1) & (b.ax < 0.2) & (b.z > m.HP.z + 0.05) & (b.z < m.HD.z)), cloth(b, ((60, 8, 10), (130, 24, 26), (180, 70, 60))), w))
ZEK = lambda b: mix(cloth(b, ((14, 12, 16), (40, 36, 44), (82, 76, 88))), cloth(b, ((90, 6, 10), (178, 18, 24), (236, 76, 70))), ss(0.55, 0.75, np.sin(b.ax * 26 + 2 * np.sin(b.z * 14))))
def _(m):      # Zekkis: a bone-pale yellow-green dead troll, a red crest, black leathers slashed in red, one great shoulder of bone and quills, a long bone spear
    crest(m, 0.46, 13, 0.08); vest(m, VEST); m.belt(0.02, 0.09, SASH, th=0.045); [m.tg((m.front(0.05 * i, m.CH.z - 0.02 - 0.05 * (1 - (i / 3) ** 2)) or m.CH) + V((0, -0.05, 0)), (0.08 * i, -0.3, -0.8), 0.09, 0.04, BONE, 'chest', rings=3) for i in range(-3, 4)]
    m.shell(1, 'l', (0.05, 0, 0.05), (0.22, 0.24, 0.13), VEST, 0.35, 0.6, bone='chest'); m.shell(-1, 'r', (0.05, 0, 0.09), (0.29, 0.29, 0.2), BONE, 0.35, 0.7, bone='chest'); u = bh('upperarm.r'); ring(m.bits, u + V((-0.08, 0, 0.1)), V((-0.6, 0, 1)), 0.27, 0.06, 0.03, SASH, 'chest', sides=16)
    [m.tg(u + V((-0.24, 0.05 * j, -0.0 - 0.03 * abs(j))), (-0.8, 0.12 * j, -0.75), 0.24, 0.045, VEST, 'chest', rings=5, bend=V((0.4, 0, -1)), bendk=0.5) for j in range(-3, 4)]; [m.tg(u + V((-0.02, 0.1 * j, 0.24)), (0.1, 0.1 * j, 1), 0.26, 0.05, SASH, 'chest', rings=5) for j in (-1, 1)]
    bracers(m, SASH, BONE, 0.45); [m.cuff(f'upperleg.{x}', 0.45, 1.05, 0.03, 0.04, VEST, th=0.03) for s, x in SIDES]; [rings(m, f'lowerleg.{x}', (0.1,), 0.04, 0.09, 0.03, SASH, 13) for s, x in SIDES]; hl = m.staff(-0.8, 1.05, 0.03, BONE); m.blade(hl, [(-0.07, 0.07, 1.0), (-0.055, 0.055, 1.14), (-0.02, 0.02, 1.4), (-0.004, 0.004, 1.5)], METAL, th=0.035); lathe(m, hl(0, 0.94, 0), hl(0, 1, 0) - hl(0, 0, 0), [(0, 0.03), (0.04, 0.06), (0.1, 0.055), (0.13, 0.03)], TRIM, 'hand.r', 8)
man('zekkis', 'troll', 'knight', _, (None, ZEK, None, ((90, 60, 40), (160, 116, 86))), bare=True, barefoot=True, light=(1.0, 0.9, 0.4), dye=dict(skin=((96, 90, 30), (232, 226, 146)), hair=((120, 8, 8), (255, 70, 50))), HAIR=((110, 6, 6), (208, 22, 18), (255, 96, 76)), VEST=ZEK, SASH=((84, 6, 10), (170, 20, 24), (230, 80, 72)), BONE=((130, 122, 66), (220, 212, 150), (254, 250, 210)), METAL=((130, 128, 90), (250, 248, 214)), TRIM=((120, 106, 40), (226, 212, 130)))

# ---- The dungeons ----
def _(m):      # Azshir the Sleepless: long black hair and a drooping moustache, a white shirt open to the belt, dark trousers bound at the knee, a chained lantern
    longhair(m, 0.34, 11); tache(m, 0.17); chin(m, 0.07, 0.02); brows(m); clasp(m, STRAP, 0.03, 0.12, METAL); [m.cuff(f'upperarm.{x}', 0.0, 1.0, 0.03, 0.05, CLOTH, th=0.03) or m.cuff(f'lowerarm.{x}', 0.0, 0.85, 0.05, 0.09, CLOTH, th=0.03) or rings(m, f'lowerarm.{x}', (0.9,), 0.03, 0.06, 0.02, CLOTH, 13) for s, x in SIDES]
    boots(m, SOLE, STRAP, 0.72, 0.04, SOLE); [rings(m, f'lowerleg.{x}', (0.05, 0.2), 0.045, 0.06, 0.03, STRAP, 13) for s, x in SIDES]; dagger(m, 'r', 0.5, 1.4); hl = N.slot('l'); m.ball(hl(0.12, -0.05, 0), (0.05, 0.09, 0.12), METAL, 'hand.l', g=0.5)
man('azshir', 'human', 'knight', _, (((130, 132, 150), (222, 224, 236)), ((150, 152, 170), (236, 238, 248)), ((22, 24, 32), (64, 68, 84)), None), split=0.11, seam=((110, 112, 130), (180, 182, 200)), dye=dict(hair=((10, 8, 14), (52, 44, 58)), skin=((150, 110, 90), (238, 200, 172))), HAIR=((10, 8, 14), (34, 28, 40), (74, 64, 84)), CLOTH=((130, 132, 152), (216, 218, 232), (250, 250, 255)), STRAP=((20, 22, 32), (60, 64, 80), (110, 114, 132)), SOLE=((22, 22, 28), (70, 70, 82)), bare=True)
def _(m):      # Bruegal Ironknuckle: a bald dwarf, a navy beard to his belt bound in silver, a red-brown harness edged in fleece, ochre breeches, black boots
    longbeard(m, 0.5, 0.075, HAIR, 3); [plait(m, 0.105 * s, -0.17, 0.26, tie=METAL, r=0.04) for s in (1, -1)]; ring(m.bits, m.hp(0, -0.3, -0.47), V((0, 0, 1)), 0.055, 0.07, 0.025, METAL, 'chest', sides=12); brows(m, HAIR, 0.08); tache(m, 0.12)
    m.belt(0.04, 0.12, VEST, th=0.045); [m.ball(p + q * 0.05, 0.03, METAL, 'hips', g=1) for a in (-0.8, -0.5, 0.5, 0.8) for p, q in (m.at(a, m.HP.z + 0.1),) if p]
    bracers(m, VEST, FUR, 0.35, 0.05); shoes(m, SOLE, 1.05); boots(m, SOLE, SOLE, 0.6, 0.04, SOLE); [m.cuff(f'lowerleg.{x}', 0.28, 0.5, 0.06, 0.06, VEST, th=0.03) for s, x in SIDES]
man('bruegal', 'dwarf', 'knight', _, (None, None, booted(((104, 64, 10), (190, 128, 36), (232, 178, 88)), ((8, 8, 12), (30, 30, 38), (58, 58, 70))), None), bald=True, without=('Beard',), dye=dict(skin=((150, 84, 60), (244, 182, 148)), hair=((10, 12, 30), (54, 60, 104))), HAIR=((10, 12, 32), (32, 38, 74), (84, 92, 134)), VEST=((66, 20, 10), (136, 54, 30), (190, 100, 70)), FUR=((150, 144, 140), (222, 218, 214), (252, 250, 248)), SOLE=((8, 8, 12), (44, 44, 54)), METAL=((130, 134, 146), (244, 246, 252)), bare=True, last=lambda b, m, w: np.where((b.ax > 0.1) & (b.ax < 0.21) & (b.z > m.HP.z) & (b.z < m.HD.z), np.where((b.ax < 0.125) | (b.ax > 0.185), cloth(b, ((150, 144, 140), (222, 218, 214), (252, 250, 248))), cloth(b, ((66, 20, 10), (136, 54, 30), (190, 100, 70)))), np.where((b.z < m.HP.z + 0.16) & (b.z > m.HP.z) & (b.ax < 0.4), cloth(b, ((66, 20, 10), (136, 54, 30), (190, 100, 70))), w)))
def _(m):      # Deathsworn Captain: brown hair and beard, silver plate in lames edged in gold, a long straight sword
    crop(m, 0.18, 9, 1.0); chin(m, 0.08, 0.12, 9); tache(m, 0.09); pads(m, METAL, TRIM, (0.25, 0.27, 0.15)); limbs(m, METAL, TRIM); [m.cuff(f'upperarm.{x}', 0.5, 0.95, 0.03, 0.03, METAL, th=0.03) or m.cuff(f'upperleg.{x}', 0.45, 1.0, 0.04, 0.05, METAL, th=0.03) for s, x in SIDES]; collar(m, METAL, 0.17, 0.09, 0.0); [m.shell(s, x, (0.17, 0, -0.1), (0.17, 0.22, 0.09), METAL, 0.7, 0.6) for s, x in SIDES]; [m.belt(dz, 0.06, METAL, th=0.04) for dz in (0.13, 0.2)]; m.belt(0.03, 0.08, STRAP, th=0.045); tassets(m, METAL, 0.15, w=0.12); shoes(m, METAL, 1.05); hl = sword(m, 1.2, 0.075, 0.16)
man('deathsworn', 'human', 'knight', _, (STEEL, STEEL, STEEL, ((60, 62, 74), (156, 160, 176))), dye=dict(hair=((60, 34, 16), (170, 116, 70)), skin=((130, 90, 70), (224, 180, 150))), HAIR=((54, 30, 14), (116, 74, 42), (176, 124, 80)), METAL=((116, 120, 134), (246, 248, 254)), TRIM=((130, 92, 30), (232, 188, 100)), STRAP=((60, 30, 26), (124, 74, 60), (172, 120, 100)), bare=True, last=lames(((40, 42, 52), (84, 88, 104)), (0.06, -0.02, -0.1, -0.18)))
def _(m):      # Hearthsinger Forresten: long black hair in two bound plaits, a black beard, leathers of green and gold with violet at the shoulders, flared cuffs and boots
    longhair(m, 0.3, 11); [plait(m, 0.13 * s, -0.08, 0.42, tie=STRAP) for s in (1, -1)]; chin(m, 0.09, 0.08, 5); tache(m, 0.11); flared(m, FIN, TRIM, 0.95); vest(m, VEST); m.belt(0.02, 0.11, STRAP, th=0.045); m.ball((m.front(0, m.HP.z + 0.07) or m.HP) + V((0, -0.06, 0)), (0.06, 0.025, 0.05), TRIM, 'hips', g=0.9)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.05, 0.6, 0.16, 0.04, VEST, th=0.03); rings(m, f'lowerarm.{x}', (0.07,), 0.15, 0.05, 0.025, SASH, 13); m.cuff(f'lowerleg.{x}', 0.05, 0.9, 0.1, 0.04, SOLE, th=0.03); rings(m, f'lowerleg.{x}', (0.06,), 0.1, 0.05, 0.025, SASH, 13)
    shoes(m, SOLE); dagger(m, 'r', 0.6, 1.3)
man('forresten', 'human', 'knight', _, (((60, 60, 22), (120, 116, 50)), ((70, 72, 26), (138, 132, 60)), ((92, 84, 34), (170, 156, 84), (214, 202, 130)), ((90, 80, 34), (176, 158, 84))), dye=dict(hair=((14, 10, 10), (64, 50, 46)), skin=((140, 92, 70), (232, 184, 152))), HAIR=((14, 10, 10), (42, 32, 30), (84, 68, 64)), VEST=((60, 66, 22), (126, 128, 54), (180, 178, 98)), FIN=((56, 24, 66), (110, 58, 122), (166, 110, 176)), TRIM=((130, 104, 30), (236, 206, 104)), SASH=((120, 40, 16), (200, 88, 44), (240, 146, 96)), SOLE=((84, 72, 24), (180, 156, 74)), STRAP=((50, 34, 18), (110, 80, 46), (166, 130, 84)), bare=True, last=bibbed(scroll(((60, 40, 20), (118, 84, 44), (172, 134, 82)), (226, 190, 96), 12.0, 0.1), ((130, 104, 30), (236, 206, 104)), None, 0.12, 0.04))
def _(m):      # Miner Johnson: cropped black hair, a moustache and chin beard, a dark brown jerkin yoked in bone with a green-jewelled girdle, wide olive trousers, a steel pick
    chin(m, 0.08, 0.025); tache(m, 0.12); brows(m); cord(m, [(m.at(a, m.CH.z + 0.02)[0] or m.CH) + V((0, -0.03 * math.cos(a), 0)) for a in np.linspace(-1.5, 1.5, 11)], 0.034, BONE, 'chest', n=21, sides=6); collar(m, BONE, 0.17, 0.05, 0.0); [m.ball((m.front(0.06 * i, m.CH.z + 0.09) or m.CH) + V((0, -0.03, 0)), (0.02, 0.014, 0.034), BONE, 'chest', g=1) for i in (-1, 0, 1)]
    m.belt(0.02, 0.15, BONE, th=0.05); f = m.front(0, m.HP.z + 0.1) or m.HP; [m.ball(f + V((0.085 * i, -0.06 + 0.012 * abs(i), 0)), (0.05 - 0.016 * abs(i), 0.022, 0.05 - 0.016 * abs(i)), GEM, 'hips', g=0.9) for i in (-1, 0, 1)]; [N.panel(m.bits, [p + q * (0.05 + 0.05 * t) + V((0, 0, -0.1 * t)) for t in np.linspace(0, 1, 4)], 0.1, 0.025, VEST, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.4) for a in (-0.8, 0.8) for p, q in (m.at(a, m.HP.z + 0.05),) if p]
    bracers(m, VEST, BONE, 0.4, 0.05); shoes(m, SOLE); [m.cuff(f'upperleg.{x}', 0.1, 1.0, 0.05, 0.07, CLOTH, th=0.03) or m.cuff(f'lowerleg.{x}', -0.05, 0.62, 0.1, 0.05, CLOTH, th=0.03) or rings(m, f'lowerleg.{x}', (0.62,), 0.045, 0.045, 0.022, BONE, 13) for s, x in SIDES]
    hl = m.staff(-0.3, 0.62, 0.032, WOOD); y = hl(0, 0.6, 0); [cord(m, [y, hl(0.22 * q, 0.6, 0), hl(0.44 * q, 0.46, 0)], lambda t: 0.06 * (1 - 0.88 * t), METAL, 'hand.r', n=9, sides=7) for q in (1, -1)]; m.ball(y, (0.06, 0.06, 0.07), METAL, 'hand.r', g=0.7)
man('minerjohnson', 'human', 'knight', _, (None, ((28, 18, 14), (72, 50, 40)), booted(((44, 52, 8), (104, 116, 28), (150, 160, 72)), ((26, 20, 20), (50, 40, 38), (78, 64, 62))), None), dye=dict(hair=((8, 8, 14), (48, 50, 64)), skin=((130, 84, 50), (228, 178, 124))), HAIR=((8, 8, 14), (28, 30, 42), (66, 70, 90)), CLOTH=((44, 52, 8), (104, 116, 28), (150, 160, 72)), VEST=((26, 16, 12), (66, 44, 36), (108, 80, 68)), BONE=((116, 112, 86), (194, 190, 158), (240, 238, 212)), GEM=((8, 80, 24), (40, 180, 70), (170, 250, 180)), SOLE=((26, 20, 20), (78, 64, 62)), METAL=((100, 116, 124), (226, 240, 244)), bare=True, last=lambda b, m, w: mix(w, cloth(b, ((116, 112, 86), (194, 190, 158), (240, 238, 212))), ss(0.024, 0.014, b.ax) * (b.y < 0) * (b.z > m.HP.z) * (b.z < m.CH.z)))
IRON = ((18, 16, 24), (52, 48, 62), (118, 112, 132))
REDHIDE = ((84, 16, 6), (168, 52, 22), (222, 112, 60))
def _(m):      # Tsu'zee: teal hair to the waist, a feathered dark bodice, a long pale gown under a dark overskirt drawn back, blue stones, gold shoulders
    longhair(m, 0.55, 12); gown_(m, 0.05, 0.42, pid=CLOTH, w=0.03); flared(m, FIN, TRIM, 0.8); [feather(m, (m.at(a, m.CH.z + 0.0)[0] or m.CH) + V((0, 0, 0.0)), (0.6 * math.sin(a), -0.6 * math.cos(a), -1), 0.2, 'chest', 0.1) for a in np.linspace(-1.5, 1.5, 9)]; m.ball((m.front(0, m.CH.z + 0.03) or m.CH) + V((0, -0.05, 0)), (0.035, 0.02, 0.04), GLOW, 'chest', g=0.9)
    m.belt(0.02, 0.12, VEST, th=0.045); m.ball((m.front(0, m.HP.z + 0.07) or m.HP) + V((0, -0.07, 0)), (0.06, 0.025, 0.085), GLOW, 'hips', g=0.8); [rings(m, f'lowerarm.{x}', (0.5,), 0.03, 0.06, 0.03, FIN, 13) or m.cuff(f'lowerarm.{x}', 0.5, 0.95, 0.03, 0.06, FIN, th=0.03) or m.cuff(f'upperarm.{x}', 0.1, 0.9, 0.02, 0.03, VEST, th=0.02) for s, x in SIDES]; shoes(m, SOLE); dagger(m, 'r', 0.45); dagger(m, 'l', 0.45)
def drawn(b): dk = cloth(b, ((14, 18, 44), (38, 48, 88), (80, 96, 140))); pale = cloth(b, ((110, 110, 132), (190, 190, 210), (240, 240, 250))); return np.where((b.y < 0)[...] & (b.ax < 0.09 + 0.16 * np.clip(b.man.HP.z - b.z, 0, 1)), mix(pale, pale * 0.8, ss(0.6, 0.9, np.sin(b.x * 40))), dk)
man('tsuzee', 'nightelf', 'rogue', _, (None, ((16, 20, 46), (44, 52, 90)), ((16, 20, 46), (44, 52, 90)), None), glow=(GLOW,), dye=dict(skin=((120, 100, 160), (226, 206, 244)), hair=((6, 60, 70), (60, 176, 176))), HAIR=((4, 56, 64), (18, 116, 122), (90, 190, 190)), CLOTH=drawn, VEST=((12, 16, 40), (34, 42, 78), (74, 86, 128)), FEATHER=((14, 20, 50), (40, 54, 104), (90, 110, 168)), FIN=((120, 74, 60), (200, 146, 120), (244, 206, 180)), GLOW=((20, 80, 150), (80, 160, 230), (210, 240, 255)), TRIM=((150, 110, 50), (244, 210, 140)), SOLE=((30, 30, 56), (84, 84, 120)), bare=True)
FIRE = lambda b: mix(cloth(b, ((130, 26, 6), (226, 74, 16), (255, 140, 60))), cloth(b, ((180, 110, 10), (250, 190, 50), (255, 236, 150))), ss(0.35, 0.6, np.sin(b.x * 18 + 2 * np.sin(b.z * 10)) * np.sin(b.z * 13 + b.x * 5)))
ROSE = ((78, 24, 50), (150, 70, 104), (206, 134, 164)); CRIM = ((70, 8, 24), (140, 26, 52), (196, 84, 108))
def _(m):      # Dark Iron Ambassador: ashen, a white beard to his belt, a rose robe with a crimson apron edged in violet, wide pink shoulders, a green crystal
    robes(m, CLOTH, FIN, SASH, 0.11, 0.1, 0.45); longhair(m, 0.2, 11); longbeard(m, 0.4, 0.1, HAIR, 5); brows(m, HAIR, 0.08); tache(m, 0.13); flared(m, FIN, TRIM, 1.15); ring(m.bits, m.hp(0, 0.0, 0.09), V((0, 0.05, 1)), 0.165, 0.05, 0.018, LEATHER, 'head', sides=16); m.belt(0.03, 0.13, STRAP, th=0.05); m.ball((m.front(0, m.HP.z + 0.09) or m.HP) + V((0, -0.08, 0)), (0.1, 0.025, 0.06), TRIM, 'hips', g=0.9); shoes(m, SOLE); rod(m, GLOW, 0.3, -0.12)
man('darkironambassador', 'dwarf', 'knight', _, (((84, 66, 92), (156, 130, 160)), ROSE, ROSE, ((14, 12, 14), (50, 46, 50))), without=('Beard',), glow=(GLOW,), light=(1.0, 0.25, 0.1), dye=dict(skin=((52, 50, 58), (156, 152, 164)), hair=((150, 156, 150), (246, 250, 244))), HAIR=((140, 148, 138), (220, 226, 214), (254, 255, 250)), CLOTH=apron(lambda b: mix(cloth(b, ROSE), cloth(b, CRIM), ss(0.3, -0.5, b.z - b.man.HP.z)), CRIM, ((70, 44, 110), (134, 100, 180), (190, 160, 226)), 0.09, 0.14), VEST=lambda b: mix(cloth(b, CRIM), cloth(b, ((70, 44, 110), (134, 100, 180), (190, 160, 226))), ss(0.02, 0.008, np.abs(b.ax - 0.155))), FIN=((86, 66, 94), (158, 128, 160), (214, 190, 214)), SASH=((66, 44, 104), (130, 98, 174), (186, 158, 222)), TRIM=((130, 24, 48), (240, 130, 150)), LEATHER=((130, 180, 200), (190, 226, 240), (240, 252, 255)), STRAP=((8, 14, 20), (30, 42, 52), (66, 82, 94)), GLOW=((10, 140, 20), (40, 230, 60), (190, 255, 190)), WOOD=((44, 30, 70), (96, 76, 130), (150, 130, 184)), SOLE=((40, 30, 30), (104, 88, 86)), bare=True)
def _(m):      # Dustwraith: a dark-skinned troll, long white hair and beard, black-brown leathers, layered dark shoulders bound in bronze, long gauntlets and boots, claws of bone
    longhair(m, 0.4, 11); crest(m, 0.12, 9, 0.07); longbeard(m, 0.3, 0.1, HAIR, 5); straps(m, STRAP); sheets(m, FIN, TRIM, 1.05, 2); m.belt(0.03, 0.09, STRAP, th=0.045); m.ball((m.front(0, m.HP.z + 0.07) or m.HP) + V((0, -0.06, 0)), (0.05, 0.02, 0.045), TRIM, 'hips', g=0.9); [m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.07, 0.03, SOLE, th=0.03) or rings(m, f'lowerarm.{x}', (0.06, 0.85), 0.06, 0.07, 0.03, TRIM, 13) or rings(m, f'upperarm.{x}', (0.6,), 0.01, 0.06, 0.02, STRAP, 13) for s, x in SIDES]
    [m.cuff(f'lowerleg.{x}', 0.05, 0.85, 0.08, 0.02, SOLE, th=0.03) or rings(m, f'lowerleg.{x}', (0.06,), 0.08, 0.07, 0.03, TRIM, 13) for s, x in SIDES]; [[m.tg(N.slot(x)(0.05, 0.05 * j, 0.0), N.slot(x)(1, 0.35 * j, 0) - N.slot(x)(0, 0, 0), 0.24, 0.05, BONE, f'hand.{x}', rings=5, bend=V((0, 0, 1)), bendk=0.5) for j in (-1.4, 0, 1.4)] for s, x in SIDES]
man('dustwraith', 'troll', 'knight', _, (None, ((20, 14, 16), (54, 42, 44)), ((22, 12, 12), (62, 34, 30), (108, 62, 50)), ((44, 26, 32), (96, 64, 72))), barefoot=True, light=(1.0, 0.75, 0.4), dye=dict(skin=((60, 44, 50), (160, 132, 136)), hair=((150, 152, 156), (250, 250, 252))), HAIR=((146, 150, 154), (218, 222, 224), (252, 254, 255)), VEST=((16, 12, 16), (46, 36, 42), (88, 74, 82)), FIN=((26, 20, 30), (68, 56, 74), (120, 106, 128)), STRAP=((30, 24, 22), (84, 70, 62), (150, 134, 118)), TRIM=((84, 64, 34), (190, 160, 104)), SOLE=((40, 22, 26), (110, 74, 80)), BONE=((140, 134, 130), (220, 216, 212), (252, 250, 248)), bare=True)


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else list(FORMS)): D.FORM = f; FORMS[f]()
