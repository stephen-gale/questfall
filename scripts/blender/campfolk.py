# The people of the zones' small camps that the mob census had missed, each a player's figure (Hero, herokit.py) in WoW's own outfit for
# that very name, never another mob's recoloured (Steve, 2026-12-28: "blight falconer missing iconic hood"). What each must show, part by
# part, from its large picture: scripts/wow-maps/looks.txt.
#
#   HEROES=<models branch>/mobs python scripts/blender/campfolk.py - <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from raremen import tache, chin
from cityfolk import *
from cityfolk import FORMS as _C, man as _folk
from dungeonmen import man as man_, jacket, buttons
from oldfolk import bared, straggle, boots, laces, mask, hoodcap
from oldtrolls import wraps, tatters
_C.clear(); FORMS = _C
RED2, SKULL_ = 73, 74; CHAIN_, SKIN2_ = 75, 76; NAMES.update(RED2=RED2, SKULL_=SKULL_, CHAIN_=CHAIN_, SKIN2_=SKIN2_)


def man(name, race, fig, wear, body=(None, None, None, None), hairs=None, skin=None, **q):      # cityfolk.py's, with every clip kept
    dye = q.pop('dye', {}); hairs and (dye.setdefault('hair', hair(*hairs)), q.setdefault('HAIR', c(*hairs))); skin and dye.setdefault('skin', hair(*skin)); man_(name, race, fig, wear, body, dye=dye, **q)


# ---- What they wear, besides cityfolk.py's ----
cowl = D.closehood
def combed(m, L, n=11, front=True):      # long hair swept straight back off the brow and lying down his back and neck
    mane(m, L, 0.075, n=n, a0=1.05, cap=(0.133, 0.145, 0.13)); hp = m.hp; [m.tg(hp(0.13 * s, -0.05 + 0.05 * j, 0.03), (0.06 * s, -0.05, -1), L * (0.95 - 0.1 * j), 0.055, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0, -1)), bendk=0.4) for s in (1, -1) for j in ((0, 1) if front else (1,))]; [m.tg(hp(0.03 * j, -0.11, 0.155 - 0.004 * j * j), (0.12 * j, 0.6, 0.75), 0.22, 0.055, HAIR, part=m.hair, flat=0.5, rings=6, bend=V((0.1 * j, 0.6, -1)), bendk=1.5) for j in (-2.4, -1.2, 0, 1.2, 2.4)]
def witchhat(m, pid, band, brim=0.31, tall=0.32):      # a wide brim, a tall crown bent at its point
    hp = m.hp; ax = V((0, 0.12, 1)); lathe(m, hp(0, 0.0, 0.085), ax, [(0, 0.0), (0.0, brim * 0.6), (-0.012, brim), (0.012, brim + 0.006), (0.03, brim * 0.62), (0.055, 0.172), (0.13, 0.16), (tall * 0.55, 0.105), (tall * 0.8, 0.055)], pid, 'head', 20); m.tg(hp(0, 0.045, 0.085 + tall * 0.72), (0.12, 0.25, 1), tall * 0.42, 0.12, pid, 'head', rings=7, bend=V((0.4, 0.8, 0.1)), bendk=0.8); ring(m.bits, hp(0, 0.008, 0.165), ax, 0.166, 0.055, 0.016, band, 'head', sides=20)
def skullbuckle(m, p, r, pid=BONE, bone='hips', d=V((0, -1, 0))):      # a small skull hung on a belt
    m.ball(p, (r, r * 0.8, r), pid, bone, g=0.9); m.ball(p + V((0, 0, -r * 0.95)), (r * 0.6, r * 0.55, r * 0.5), pid, bone, g=0.6); sd = d.cross(V((0, 0, 1))).normalized(); [m.ball(p + d * r * 0.68 + sd * r * 0.4 * s + V((0, 0, -r * 0.05)), (r * 0.27, r * 0.27, r * 0.27), MOUTH, bone, g=0) for s in (1, -1)]
def round_plate(m, pid, rim, r=0.12, dz=0.09, y=-0.06):      # a great round plate at the belt, ring in ring
    f = (m.front(0, m.HP.z + dz) or m.HP) + V((0, y, 0)); m.ball(f, (r, 0.03, r), pid, 'hips', g=0.7, seg=16); [ring(m.bits, f + V((0, -0.026 + 0.01 * i, 0)), V((0, -1, 0)), r * k, 0.02, 0.014, rim, 'hips', sides=18) for i, k in enumerate((0.42, 0.95))]; m.ball(f + V((0, -0.03, 0)), (r * 0.25, 0.02, r * 0.25), rim, 'hips', g=1)
def braces(m, pid, buck=None):      # two straps over the shoulders from the belt
    for s in (1, -1):
        cord(m, [m.CH + V((0.11 * s, 0.2, 0.0)), m.HD + V((0.14 * s, 0.1, -0.08)), m.HD + V((0.15 * s, -0.04, -0.09)), (m.front(0.12 * s, m.CH.z + 0.06) or m.CH) + V((0, -0.02, 0)), (m.front(0.1 * s, m.CH.z - 0.12) or m.CH) + V((0, -0.022, 0)), (m.front(0.09 * s, m.HP.z + 0.12) or m.HP) + V((0, -0.022, 0))], 0.032, pid, 'chest', n=18, sides=6, flat=0.5)
        if buck: ring(m.bits, (m.front(0.12 * s, m.CH.z + 0.05) or m.CH) + V((0, -0.045, 0)), V((0, -1, 0)), 0.036, 0.018, 0.014, buck, 'chest', sides=8)
def bandolier(m, pid, s=1, r=0.04): cord(m, [m.HD + V((0.17 * s, 0.17, -0.1)), m.HD + V((0.2 * s, -0.02, -0.06)), (m.front(0.15 * s, m.CH.z + 0.05) or m.CH) + V((0, -0.03, 0)), (m.front(0.0, m.CH.z - 0.14) or m.CH) + V((0, -0.035, 0)), (m.front(-0.18 * s, m.HP.z + 0.1) or m.HP) + V((0, -0.035, 0))], r, pid, 'chest', n=18, sides=6, flat=0.45)
def mallet(m, k=1.0, head=METAL, y1=0.5):      # a workman's, a drum of a head across a short haft
    hl = m.staff(-0.2, y1, 0.028, WOOD); x = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.17 * k, y1, 0), x, [(0, 0.0), (0, 0.085 * k), (0.03, 0.1 * k), (0.31 * k, 0.1 * k), (0.34 * k, 0.085 * k), (0.34 * k, 0.0)], head, 'hand.r', 9); return hl
def fan_rake(m):      # a claw of bent tines on a haft
    hl = m.staff(-0.35, 0.62, 0.026, WOOD); [tube(m, [hl(0, 0.58, 0), hl(0.055 * j, 0.74, 0), hl(0.07 * j, 0.84, 0.03), hl(0.075 * j, 0.86, 0.13)], lambda t: 0.018 * (1.15 - 0.7 * t), METAL, 'hand.r', n=8, sides=5) for j in (-1.5, -0.5, 0.5, 1.5)]
def anchor(x, z): ax = np.abs(x); r = np.hypot(x, z + 0.01); return np.clip(ss(0.018, 0.011, ax) * (z > -0.11) * (z < 0.09) + ss(0.021, 0.013, np.abs(r - 0.095)) * (z < -0.03) + ss(0.018, 0.011, np.abs(np.hypot(x, z - 0.115) - 0.027)) + ss(0.017, 0.01, np.abs(z - 0.055)) * (ax < 0.065), 0, 1)
def lion(x, z): a = np.arctan2(x, z); r = np.hypot(x, z); k = 0.012 * np.cos(a * 9); return np.clip(ss(0.1 + k, 0.09 + k, r) - ss(0.018, 0.01, np.hypot(np.abs(x) - 0.032, z - 0.014)) - ss(0.01, 0.005, np.abs(np.hypot(x, z + 0.03) - 0.03)) * (z < -0.03) - ss(0.007, 0.003, np.abs(r - 0.066)) * (np.cos(a * 9) > 0) * 0.8 + ss(0.0, 0.01, 0.05 - np.abs(x)) * (z > 0.1) * (z < 0.125 + 0.018 * np.cos(x * 125)), 0, 1)      # Stormwind's: a maned head, crowned
def eyemark(x, z): r = np.hypot(x, z); lid = np.abs(z) - (0.062 - 5.0 * x * x); ray = lambda a, n, f: ss(0.013, 0.007, np.abs(x * np.cos(a) + z * np.sin(a))) * (r > n) * (r < f) * (z < 0); return np.clip(ss(0.013, 0.007, np.abs(lid)) * (np.abs(x) < 0.115) + ss(0.012, 0.006, np.abs(r - 0.03)) + ray(0, 0.085, 0.17) + ray(0.5, 0.085, 0.14) + ray(-0.5, 0.085, 0.14), 0, 1)      # the Kirin Tor's eye and its rays
def flamemark(x, z): ax = np.abs(x); h = 0.1 * (1 - ax / 0.1) + 0.045 * np.cos(ax * 95); return ss(0.0, 0.01, h - z) * ss(-0.075, -0.065, z) * ss(0.105, 0.095, ax + 0.35 * np.clip(-z - 0.02, 0, 1))      # the Scarlet flame
def surcoat(base, ink, mark, side, gold=None, w=0.25, k=1.25, up=-0.085):      # a tabard painted on the breast and back, its edges bound, its badge on the chest; `side`: what shows past it
    def fn(b):
        t = b.z - b.man.CH.z; ww = w * (1 - 0.55 * np.clip(t - 0.02, 0, 0.3) / 0.3); o = mix(cloth(b, base), cloth(b, ink), mark(b.x / k, (t - up) / k) * (b.y < 0)); g = cloth(b, gold or GOLDC); o = mix(o, g, np.clip(ss(0.02, 0.012, np.abs(b.ax - ww + 0.02)) + ss(0.015, 0.008, np.abs(b.z - b.man.HD.z + 0.15 - 0.6 * b.ax)) * (b.y < 0), 0, 1)); return np.where(b.ax < ww, o, flesh(b) if side is None else cloth(b, side))
    return fn
GOLDC = c(222, 168, 52)
def belted(tr, belt, buckle=None, h=0.055): return lambda b: (lambda d, o: np.where(d < h, mix(cloth(b, belt), MT(b, *(buckle or STEEL_)), (np.clip(ss(0.075, 0.068, b.ax) * ss(0.05, 0.044, d), 0, 1) - np.clip(ss(0.045, 0.038, b.ax) * ss(0.026, 0.02, d), 0, 1)) * (b.y < 0)), o * (1 - 0.35 * ss(h + 0.02, h, d))))(np.abs(b.z - b.man.SP.z - 0.087), flesh(b) if tr is None else tr(b) if callable(tr) else cloth(b, tr))      # the belt the body wears, painted and buckled
def chest(low, belt=None, buckle=None, tone=1.0):      # a bare breast with its muscle painted in, his trousers up to the waist
    def fn(b):
        t = b.z - b.man.CH.z; ax = b.ax; f = b.y < 0; ln = lambda d, w=0.012: ss(w, w * 0.3, np.abs(d)); q = ln(ax, 0.009) * (t < 0.06) * (t > -0.3) + ln(t + 0.055 - 0.35 * (ax - 0.11) ** 2 / 0.11 - 0.0, 0.014) * (ax < 0.21) * (ax > 0.01) + sum(ln(t + z, 0.009) * (ax < 0.1) for z in (0.135, 0.2)) * 0.7 + ln(ax - 0.11, 0.01) * (t < -0.09) * (t > -0.28) * 0.6
        return np.where(b.z < b.man.SP.z + 0.05, cloth(b, low), mix(flesh(b), flesh(b) * np.array([0.6, 0.5, 0.47, 1.0])[:flesh(b).shape[-1]], np.clip(q, 0, 1) * 0.6 * f * tone))
    return belted(fn, belt, buckle) if belt is not None else fn
def flank(low): return lambda b: np.where(b.z < b.man.SP.z + 0.05, cloth(b, low), flesh(b))
def bared_(cl, z=-0.07): return lambda b: np.where(b.z < b.man.CH.z + z, cloth(b, cl), flesh(b))      # bare arms, his flanks clothed
def skirts(m, L=0.42, w=0.25, pid=CLOTH): [N.panel(m.bits, [p + q * (0.02 + 0.07 * t) + V((0, 0, -(L + 0.16) * t)) for t in np.linspace(0, 1, 6)], w, 0.025, pid, 'hips', taper=0.1) for a in (0, math.pi) for p, q in (m.at(a, m.SP.z + 0.04),) if p]      # its two ends hanging from the belt, before and behind
def hem(base, w=0.155, gold=None): return lambda b: mix(cloth(b, base), cloth(b, gold or GOLDC), np.clip(ss(0.024, 0.016, np.abs(b.ax - w + 0.018)), 0, 1))
def lapped(m, pid, rim, n=3, r=0.21, k=1.0, out=0.03):      # shoulder plates lapped one under the next, each edge bound close
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(n): m.shell(s, x, (out + 0.06 * i, 0, 0.09 - 0.065 * i), ((r - 0.012 * i) * k, (r + 0.03 - 0.012 * i) * k, 0.115 * k), pid, 0.25 + 0.2 * i, 0.55, bone='chest'); m.shell(s, x, (out + 0.012 + 0.06 * i, 0, 0.072 - 0.065 * i), ((r + 0.004 - 0.012 * i) * k, (r + 0.036 - 0.012 * i) * k, 0.1 * k), rim, 0.25 + 0.2 * i, 0.55, bone='chest')
def to(cl, frac=0.0, low=None): return lambda b: np.where(b.ax < bh('lowerarm.l').x + frac, cloth(b, cl), flesh(b) if low is None else cloth(b, low))      # sleeves to the elbow, or so far past it
def patched(base, patch, z=0.0): return lambda b: mix(cloth(b, base), cloth(b, patch), ss(0.075, 0.06, np.hypot((b.ax - bh('lowerleg.l').x) * 0.9, b.z - bh('lowerleg.l').z - z)) * (b.y < 0))      # worn through at the knee
def scaled(base, dark, k=46.0): return lambda b: mix(cloth(b, base), cloth(b, dark), ss(0.55, 0.95, np.abs(np.sin(b.z * k)) * 0.6 + 0.4 * np.abs(np.sin(b.x * k + 1.57 * (np.floor(b.z * k / np.pi) % 2)))))      # small lapped scales
def swirled(base, a, b2, k=8.0):      # a cloth worked in bands of two colours that curl
    def fn(b): q = np.sin(b.x * k * 1.2 + 2.4 * np.sin(b.z * k * 0.8)) * np.cos(b.z * k * 0.9 + 1.9 * np.sin(b.ax * k)); o = mix(cloth(b, base), cloth(b, a), ss(0.2, 0.45, q)); return mix(o, cloth(b, b2), ss(-0.45, -0.7, q))
    return fn
def falcon(m, pid=PLUME, beak=BONE):      # the plague falcon, perched on his left shoulder
    u = bh('upperarm.l') + V((0.07, -0.02, 0.17)); m.ball(u + V((0, 0.0, 0.1)), (0.062, 0.075, 0.1), pid, 'chest', g=0.5); m.ball(u + V((0, -0.05, 0.215)), (0.046, 0.055, 0.05), pid, 'chest', g=0.8); m.tg(u + V((0, -0.095, 0.215)), (0, -1, -0.15), 0.06, 0.03, beak, 'chest', rings=4, bend=V((0, 0, -1)), bendk=1.0); [m.ball(u + V((0.034 * s, -0.082, 0.228)), 0.011, EYE, 'chest', g=1) for s in (1, -1)]
    [m.tg(u + V((0.05 * s, 0.01 + 0.02 * i, 0.15)), (0.25 * s, 0.55, -0.9), 0.2 - 0.03 * i, 0.07, pid, 'chest', flat=0.35, rings=5) for s in (1, -1) for i in (0, 1)]; [m.tg(u + V((0.02 * j, 0.06, 0.03)), (0.2 * j, 0.8, -0.7), 0.17, 0.05, pid, 'chest', flat=0.3, rings=4) for j in (-1, 0, 1)]; [m.tg(u + V((0.03 * s + 0.012 * j, -0.03, 0.02)), (0.1 * j, -0.6, -0.5), 0.06, 0.016, beak, 'chest', rings=3) for s in (1, -1) for j in (-1, 0, 1)]
def tank(m, pid, glow=GLOW, trim=TRIM):      # a brewer's cask strapped to the back, its pipe standing up behind the head
    o = m.CH + V((0, 0.33, 0.06)); lathe(m, o - V((0, 0, 0.24)), V((0, 0.05, 1)), [(0, 0.0), (0.02, 0.11), (0.08, 0.145), (0.4, 0.145), (0.46, 0.1), (0.47, 0.0)], pid, 'chest', 12); [ring(m.bits, o + V((0, 0.0, z)), V((0, 0.05, 1)), 0.15, 0.035, 0.018, trim, 'chest', sides=14) for z in (-0.15, 0.13)]; [m.ball(o + V((0.13 * s, -0.0, 0.02)), (0.035, 0.06, 0.09), glow, 'chest', g=1) for s in (1, -1)]
    tube(m, [o + V((0.05, 0.02, 0.2)), o + V((0.16, 0.02, 0.42)), o + V((0.24, 0.0, 0.62))], lambda t: 0.036 + 0.018 * t, pid, 'chest', n=8, sides=8); ring(m.bits, o + V((0.24, 0.0, 0.62)), V((0.2, 0, 1)), 0.055, 0.05, 0.02, trim, 'chest', sides=9)


FORSAKEN_LIGHT = (0.95, 0.9, 0.3); SKYBLUE = (0.35, 0.8, 1.0); GOLDEN = shine(214, 160, 56)

def _(m):      # Blight Falconer
    cowl(m, CLOTH, 0.09, CREST); [m.ball(m.HD + V((0.2 * s, -0.17, -0.1)), (0.05, 0.035, 0.05), CREST, 'chest', g=0.9) for s in (1, -1)]; quiver(m); cape(m, SASH, 0.8, 0.36); falcon(m)
    m.belt(0.02, 0.1, LEATHER, th=0.045); round_plate(m, METAL, CREST, 0.125, 0.13); [skullbuckle(m, p + q * 0.075, 0.062, BONE, 'hips', q) for a in (-0.95, 0.95) for p, q in (m.at(a, m.HP.z + 0.03),) if p]
    for s, x in SIDES: wraps(m, f'lowerarm.{x}', 0.05, 0.95, 5, STRAP, 0.018, 0.07); m.cuff(f'lowerarm.{x}', 0.78, 1.05, 0.03, 0.05, SASH, th=0.03); m.cuff(f'lowerleg.{x}', -0.05, 0.9, 0.045, 0.03, METAL, th=0.03); m.ball(bh(f'lowerleg.{x}') + V((0, -0.11, 0.02)), (0.08, 0.05, 0.1), METAL, f'lowerleg.{x}', g=0.9); rings(m, f'upperleg.{x}', (0.3, 0.42), 0.025, 0.05, 0.02, CREST, 13)
    shoes(m, SOLE, 1.0); dagger(m, 'r', 0.5, 1.3); dagger(m, 'l', 0.5, 1.3)
man('falconer', 'human', 'knight', _, (bared_(c(60, 58, 68)), lambda b: np.where(b.z > b.man.SP.z + 0.13, cloth(b, c(46, 56, 78)), scaled(c(112, 92, 72), c(46, 38, 34))(b)), scaled(c(92, 76, 64), c(36, 32, 34)), c(40, 60, 96)), bald=True, light=SKYBLUE, skin=(84, 138, 206), CLOTH=c(88, 102, 136), CREST=c(122, 138, 168), SASH=c(38, 38, 48), METAL=shine(104, 128, 176), LEATHER=c(74, 58, 48), STRAP=c(112, 90, 70), PLUME=c(122, 140, 48), SOLE=c(34, 34, 42), FEATHER=c(60, 62, 74), BONE=c(206, 196, 178), TRIM=shine(120, 130, 160), bare=True)

def _(m):      # Damned Apothecary
    witchhat(m, CLOTH, SASH); chin(m, 0.13, 0.03); tache(m, 0.09); [m.tg(m.hp(0.142 * s, 0.03, 0.02), (0.1 * s, 0.2, -1), 0.2, 0.05, HAIR, part=m.hair, flat=0.5, rings=5) for s in (1, -1)]
    gown_(m, 0.07, 0.42, w=0.04); lapped(m, VEST, SASH, 3, 0.2); collar(m, SASH, 0.16, 0.09, 0.03); front_panel(m, SASH, 0.03, 0.12); f = m.front(0, m.HP.z + 0.16) or m.HP; m.ball(f + V((0, -0.03, 0.0)), (0.1, 0.03, 0.1), SASH, 'spine', g=0.7); [m.tg((m.front(0, m.CH.z + 0.02) or m.CH) + V((0, -0.03, 0)), (0.8 * j, -0.1, 0.6 if i else -0.5), 0.13, 0.035, SASH, 'chest', flat=0.5, rings=5) for j in (-1, 1) for i in (0, 1)]; N.panel(m.bits, [(m.front(0, z) or m.CH) + V((0, -0.028, 0)) for z in np.linspace(m.CH.z + 0.1, m.HP.z + 0.2, 6)], 0.05, 0.02, SASH, 'chest')
    for s, x in SIDES: m.cuff(f'upperarm.{x}', 0.55, 0.9, 0.03, 0.05, VEST, th=0.03); m.cuff(f'lowerarm.{x}', -0.1, 0.7, 0.035, 0.06, CLOTH, th=0.03); m.cuff(f'lowerarm.{x}', 0.55, 0.92, 0.075, 0.1, SASH, th=0.03, sides=14)
    shoes(m, SOLE); orb(m, 'r', 0.085)
man('apothecary', 'human', 'knight', _, (c(66, 48, 44), c(66, 48, 44), None, c(34, 32, 42)), bald=True, skin=(168, 146, 134), light=(0.7, 0.5, 1.0), hairs=(26, 22, 26), glow=(GLOW,), CLOTH=edged(c(70, 50, 46), c(122, 108, 192), 0.13, 0.06), VEST=c(104, 78, 86), SASH=c(122, 108, 196), SOLE=c(36, 34, 46), GLOW=((20, 170, 150), (70, 240, 210), (220, 255, 245)), bare=True)

def _(m):      # Scourge Technician
    for s in (1, -1): [m.tg(m.hp(0.12 * s, 0.03 + 0.05 * j, 0.03 + 0.03 * i), (1 * s, 0.25 * j - 0.1, 0.25 - 0.25 * i), 0.24 - 0.03 * j, 0.06, HAIR, part=m.hair, flat=0.5, rings=6, bend=V((0, 0, -1)), bendk=0.5) for i in (-1, 0, 1) for j in (0, 1)]
    spectacles(m, GLASS, TRIM, 0.055, one=1); ring(m.bits, m.hp(0, 0.0, 0.0), V((0.1, 0.03, 1)), 0.152, 0.022, 0.01, STRAP, 'head', sides=16); tank(m, METAL); jacket(m, CLOTH); collar(m, CLOTH, 0.17, 0.08, 0.05); m.skirt(m.HP.z + 0.14, 0.12, 0.25, 0.46, CLOTH, wave=0.06, folds=6, legs=0.7, rows=8, n=28, gap=0.75, flare=1.15); m.belt(0.05, 0.08, STRAP, th=0.04)
    for z in (m.SP.z + 0.1, m.HP.z + 0.17, m.HP.z + 0.06): f = m.front(0, z) or m.HP; [ring(m.bits, f + V((0.04 * j, -0.06, 0)), V((0, -1, 0)), 0.032, 0.02, 0.014, BONE, 'spine', sides=10) for j in (-1, 1)]; cord(m, [f + V((-0.12, -0.03, 0)), f + V((0, -0.05, 0)), f + V((0.12, -0.03, 0))], 0.012, BONE, 'spine', n=6, sides=5)
    for s, x in SIDES: bared(m, f'lowerarm.{x}', 0.15, 0.7, 0.04); tatters(m, CLOTH, 0.62, 'upperarm', 7, 0.1); m.cuff(f'lowerarm.{x}', 0.6, 0.98, 0.03, 0.09, CLOTH, th=0.025); bared(m, f'lowerleg.{x}', 0.1, 0.6, 0.045)
    hl = N.slot('r'); lathe(m, hl(0, 0.02, 0), hl(0, 1, 0) - hl(0, 0, 0), [(0, 0.03), (0.04, 0.08), (0.12, 0.09), (0.19, 0.035), (0.27, 0.04), (0.27, 0.0)], GLOW, 'hand.r', 9)
man('technician', 'deathless', 'knight', _, (c(164, 172, 140), lambda b: np.where((b.ax < 0.1) & (b.y < 0), flesh(b), cloth(b, c(72, 80, 56))), lambda b: np.where(b.z < bh('lowerleg.l').z + 0.05, flesh(b), cloth(b, c(58, 64, 48))), None), bald=True, skin=(164, 172, 140), hairs=(112, 56, 104), barefoot=True, light=FORSAKEN_LIGHT, glow=(GLOW, GLASS), CLOTH=c(76, 84, 58), STRAP=c(50, 46, 36), METAL=shine(92, 108, 98), TRIM=shine(130, 120, 90), BONE=c(212, 196, 160), GLASS=((40, 150, 190), (110, 220, 250), (230, 255, 255)), GLOW=((60, 180, 30), (130, 240, 70), (230, 255, 190)), bare=True)

def _(m):      # Dalaran Worker
    crop(m, 0.16, 9); chin(m, 0.08, 0.1, 9); tache(m, 0.09); skirts(m, 0.42); [rings(m, f'lowerarm.{x}', (0.62,), 0.012, 0.05, 0.022, FUR, 13) for s, x in SIDES]; boots(m, SOLE, SOLE, 0.92, 0.03, STRAP); [laces(m, f'lowerleg.{x}', (0.2, 0.4, 0.6, 0.8), 0.05, CORD) for s, x in SIDES]; mallet(m, 0.8)
man('dalaranworker', 'human', 'knight', _, (to(c(226, 224, 224), 0.16), belted(surcoat(c(98, 40, 140), GOLDC, eyemark, c(226, 224, 224)), c(98, 58, 34)), c(176, 140, 88), None), hairs=(112, 46, 26), CLOTH=hem(c(98, 40, 140)), FUR=c(228, 226, 226), LEATHER=c(98, 60, 34), SOLE=c(120, 56, 34), STRAP=c(60, 36, 24), CORD=c(204, 176, 130), TRIM=GOLDEN, METAL=STEEL_, bare=True)

def _(m):      # Blood Elf Surveyor
    combed(m, 0.36); circlet(m, TRIM, FIN, 0.1, 0.035); gown_(m, 0.05, 0.36, w=0.03, z0=0.31, r0=0.235); m.belt(0.27, 0.06, TRIM, th=0.06); m.tg((m.front(0, m.HP.z + 0.3) or m.HP) + V((0, -0.08, 0.05)), (0, -0.1, -1), 0.16, 0.09, TRIM, 'hips', flat=0.3, rings=5)
    [m.ball((m.front(0.075 * s, m.CH.z - 0.045) or m.CH) + V((0, 0.005, 0)), (0.082, 0.06, 0.07), VEST, 'chest', g=0.9) for s in (1, -1)]; [ring(m.bits, (m.front(0.075 * s, m.CH.z - 0.045) or m.CH) + V((0, -0.052, 0)), V((0.1 * s, -1, 0.1)), 0.036, 0.018, 0.012, TRIM, 'chest', sides=12) for s in (1, -1)]; [rings(m, f'lowerarm.{x}', (0.85,), 0.012, 0.05, 0.018, TRIM, 13) for s, x in SIDES]; shoes(m, VEST, 0.85)
man('surveyor', 'bloodelf', 'mage', _, (None, lambda b: (lambda t: np.where((t < 0.02 + 0.6 * np.clip(b.ax - 0.05, 0, 0.1)) & (t > -0.13), mix(cloth(b, c(178, 34, 28)), cloth(b, GOLDC), ss(0.016, 0.008, np.abs(t + 0.12))), mix(flesh(b), cloth(b, c(178, 34, 28)), ss(0.02, 0.012, np.abs(b.ax - 0.1)) * (t > 0))))(b.z - b.man.CH.z), None, None), hairs=(226, 176, 84), CLOTH=edged(c(172, 34, 28), c(230, 214, 190), 0.06), VEST=c(178, 34, 28), TRIM=GOLDEN, FIN=((10, 120, 50), (50, 210, 100), (190, 255, 200)), bare=True)

def _(m):      # Theramore Deserter
    combed(m, 0.24); chin(m, 0.1, 0.03); tache(m, 0.11); skirts(m, 0.42); [m.ball((m.front(0.12 * s, m.CH.z + 0.07) or m.CH) + V((0, -0.02, 0)), (0.035, 0.025, 0.035), LEATHER, 'chest', g=1) for s in (1, -1)]
    for s, x in SIDES:
        [m.shell(s, x, (0.04 + 0.06 * i, 0, 0.09 - 0.07 * i), ((0.23 if s > 0 else 0.18) - 0.01 * i, (0.25 if s > 0 else 0.2) - 0.01 * i, 0.13), (LEATHER, STRAP, LEATHER)[i], 0.3 + 0.2 * i, 0.6, bone='chest') for i in range(3 if s > 0 else 2)]; wraps(m, f'lowerarm.{x}', 0.35, 0.95, 4, FUR, 0.016, 0.07); wraps(m, f'upperarm.{x}', 0.6, 0.95, 2, FUR, 0.012, 0.07); wraps(m, f'upperleg.{x}', 0.05, 0.5, 3, FUR, 0.02, 0.08)
    boots(m, SOLE, CUFF, 0.75, 0.05, STRAP); [m.cuff(f'lowerleg.{x}', 0.0, 0.4, 0.07, 0.09, CUFF, th=0.03) for s, x in SIDES]; mallet(m, 0.7, TRIM)
man('deserter', 'human', 'knight', _, (bared_(c(120, 104, 80)), belted(surcoat(c(228, 226, 220), GOLDC, anchor, c(120, 104, 80)), c(150, 150, 160)), None, None), hairs=(96, 92, 94), CLOTH=hem(c(228, 226, 220)), FUR=c(150, 132, 100), CUFF=c(122, 100, 56), LEATHER=c(112, 72, 44), STRAP=c(82, 56, 40), SOLE=c(122, 86, 54), METAL=shine(166, 170, 182), TRIM=GOLDEN, bare=True)

def _(m):      # Tirisfal Farmer
    crop(m, 0.12, 9); chin(m, 0.09, 0.03); tache(m, 0.09); braces(m, LEATHER, METAL); [rings(m, f'upperarm.{x}', (0.78,), 0.02, 0.05, 0.024, FUR, 13) for s, x in SIDES]; boots(m, SOLE, SOLE, 0.72, 0.03, LEATHER)
    [N.panel(m.bits, [p + V((0, -0.03, 0.05)), p + V((0, -0.035, -0.05))], 0.1, 0.015, SASH, f'upperleg.{x}') for s, x in SIDES for c_, d, r in (m.on(f'upperleg.{x}', 0.75),) for p in (c_ + V((0.01 * s, -r, 0)),)]; fan_rake(m)
man('tirisfalfarmer', 'human', 'knight', _, (lambda b: np.where((b.ax < bh('upperarm.l').x + 0.2) & (b.z > b.man.CH.z - 0.06), cloth(b, c(226, 220, 206)), np.where(b.z < b.man.CH.z - 0.06, cloth(b, c(60, 88, 158)), flesh(b))), belted(lambda b: (lambda t: np.where((b.ax < 0.05 + 0.5 * np.clip(t, 0, 0.2)) & (t > 0.0) & (b.y < 0), flesh(b), np.where((t < 0.05 - 0.9 * np.clip(b.ax - 0.17, 0, 1)), mix(cloth(b, c(60, 88, 158)), cloth(b, c(96, 134, 200)), ss(0.012, 0.006, np.abs(np.abs(b.x) + np.abs(t + 0.1) - 0.09)) * (b.y < 0)), cloth(b, c(226, 222, 216)))))(b.z - b.man.CH.z), c(104, 66, 38), GOLDEN), c(98, 96, 54), None), hairs=(28, 24, 26), CLOTH=c(64, 88, 136), FUR=c(228, 222, 208), LEATHER=c(98, 64, 38), SOLE=c(92, 60, 38), SASH=c(140, 122, 74), METAL=STEEL_, bare=True)

def _(m):      # Unyielding Footman
    crop(m, 0.12, 9); chin(m, 0.08, 0.04); tache(m, 0.08); skirts(m, 0.44); limbs(m, VEST, TRIM); [(m.cuff(f'lowerleg.{x}', -0.02, 0.95, 0.05, 0.035, VEST, th=0.03), rings(m, f'lowerleg.{x}', (0.05, 0.9), 0.055, 0.05, 0.024, TRIM, 13)) for s, x in SIDES]; shoes(m, TRIM, 1.05); sword(m, 0.85); shield(m, KITE, CREST, TRIM)
man('unyieldingfootman', 'deathless', 'knight', _, (c(158, 34, 34), belted(surcoat(c(230, 226, 220), GOLDC, lion, c(158, 34, 34)), c(150, 30, 34), GOLDEN), c(150, 34, 34), shine(150, 120, 60)), hairs=(62, 56, 58), skin=(164, 168, 168), light=(0.9, 0.95, 1.0), CLOTH=hem(c(230, 226, 220)), SASH=c(150, 34, 34), VEST=shine(72, 94, 116), TRIM=GOLDEN, CREST=c(52, 82, 150), METAL=STEEL_, bare=True)

def _(m):      # Scourged Footman
    skirts(m, 0.46); cape(m, SASH, 0.95, 0.4); m.tg(m.hp(0.0, -0.17, -0.09), (0.05, -0.4, -1), 0.13, 0.045, FIN, 'head', flat=0.4, rings=6, bend=V((0, 0, -1)), bendk=0.7); lapped(m, METAL, SASH, 3, 0.215)
    for s, x in SIDES:
        bared(m, f'lowerarm.{x}', -0.05, 0.35, 0.045); m.cuff(f'lowerarm.{x}', 0.42, 1.02, 0.05, 0.04, METAL, th=0.03); rings(m, f'lowerarm.{x}', (0.45, 0.95), 0.055, 0.05, 0.022, SASH, 13); bared(m, f'upperleg.{x}', 0.75, 1.0, 0.05); m.cuff(f'lowerleg.{x}', 0.2, 1.0, 0.05, 0.035, METAL, th=0.03); rings(m, f'lowerleg.{x}', (0.25,), 0.055, 0.07, 0.024, SASH, 13)
    sword(m, 0.85); shield(m, KITE, SASH, TRIM)
man('scourgedfootman', 'deathless', 'knight', _, (None, belted(surcoat(c(34, 58, 134), GOLDC, lion, c(96, 98, 110)), c(120, 124, 140), GOLDEN), lambda b: np.where(b.z > bh('lowerleg.l').z + 0.1, cloth(b, c(176, 178, 188)), flesh(b)), c(60, 58, 70)), bald=True, skin=(150, 164, 152), light=(0.9, 0.95, 0.8), barefoot=True, CLOTH=hem(c(34, 58, 134)), SASH=c(56, 58, 140), METAL=shine(196, 198, 206), TRIM=GOLDEN, FIN=c(150, 56, 80), BONE=c(206, 190, 160), bare=True)

def _(m):      # Agitated Orc Spirit
    for s in (1, -1): m.ball(m.hp(0.085 * s, 0.03, 0.115), (0.045, 0.045, 0.045), HAIR, 'head', g=0.4); [m.tg(m.hp(0.095 * s, 0.03, 0.135), (0.9 * s * math.cos(q) * 0.6 + 0.4 * s, 0.7 * math.sin(q), 0.9), 0.17, 0.05, HAIR, part=m.hair, flat=0.5, rings=5, bend=V((0, 0, -1)), bendk=0.8) for q in np.linspace(0, math.tau, 6)[:-1]]
    [cord(m, [(m.front(0.05 * a, z) or m.CH) + V((0, -0.02, 0)), (m.front(-0.05 * a, z - 0.05) or m.CH) + V((0, -0.02, 0))], 0.01, CORD, 'chest', n=5, sides=5) for z in np.linspace(m.CH.z + 0.06, m.SP.z + 0.1, 4) for a in (1, -1)]
    for s, x in SIDES: u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.05), (0.2, 0.22, 0.13), LEATHER, 0.35, 0.6, bone='chest'); m.shell(s, x, (0.11, 0, -0.02), (0.17, 0.2, 0.1), LEATHER, 0.65, 0.6); rings(m, f'upperarm.{x}', (0.75,), 0.015, 0.09, 0.02, SASH, 13); m.cuff(f'lowerarm.{x}', 0.62, 1.05, 0.03, 0.05, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.62,), 0.03, 0.05, 0.02, SASH, 13); rings(m, f'upperleg.{x}', (0.6,), 0.02, 0.09, 0.022, SASH, 13); boots_ = m.cuff(f'lowerleg.{x}', -0.1, 1.0, 0.04, 0.03, SOLE, th=0.03); laces(m, f'lowerleg.{x}', (0.1, 0.35, 0.6), 0.045, CORD)
    hatchet(m)
man('nagrandspirit', 'orc', 'mage', _, (bared_(c(46, 42, 40)), belted(lambda b: np.where((b.ax < 0.07) & (b.y < 0) & (b.z > b.man.SP.z + 0.1), flesh(b), np.where(b.z < b.man.SP.z + 0.03, cloth(b, c(98, 78, 66)), cloth(b, c(46, 42, 40)))), c(150, 40, 30), shine(210, 200, 190)), c(98, 78, 66), None), bald=True, hairs=(38, 32, 40), skin=(116, 142, 52), barefoot=True, VEST=c(48, 44, 42), LEATHER=c(168, 122, 84), STRAP=c(110, 70, 46), SASH=c(158, 44, 32), SOLE=c(116, 74, 46), CORD=c(200, 170, 126), FUR=c(230, 222, 214), METAL=STEEL_)

TEALS = c(34, 142, 116); AMBER = c(206, 124, 34); NIGHT = c(30, 32, 46)
def _(m):      # Fel Corrupter
    cowl(m, SASH, 0.06, CLOTH); mask(m, 0.22, SASH)
    for s in (1, -1): d = V((0.3 * s, -1, 0)).normalized(); c_ = m.hp(0.062 * s, -0.168, -0.004); ring(m.bits, c_, d, 0.052, 0.03, 0.018, TRIM, 'head', sides=14); m.ball(c_ + d * 0.012, (0.044, 0.018, 0.044), GLOW, 'head', g=1)
    [m.tg(m.hp(0.03 * j, -0.2, -0.08), (0.06 * j, -0.3, -1), 0.09, 0.03, FIN, 'head', flat=0.5, rings=4) for j in (-1, 0, 1)]; m.tg(m.hp(0, -0.17, 0.12), (0, -0.4, 1), 0.13, 0.07, FIN, 'head', flat=0.4, rings=5)
    robes(m, CLOTH, CLOTH, FIN, 0.05, 0.06, 0.38); [cord(m, [(m.front(0.18 * s, m.CH.z + 0.08) or m.CH) + V((0, -0.05, 0)), (m.front(0.09 * s, m.CH.z - 0.05) or m.CH) + V((0, -0.05, 0)), (m.front(0.0, m.CH.z + 0.02) or m.CH) + V((0, -0.055, 0))], 0.02, TRIM, 'chest', n=9, sides=5) for s in (1, -1)]; m.ball((m.front(0, m.CH.z) or m.CH) + V((0, -0.06, 0)), (0.04, 0.025, 0.05), EMBLEM, 'chest', g=1); clasp(m, VEST, 0.04, 0.1, FIN); front_panel(m, RED2, 0.09, 0.95)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.06), (0.24, 0.26, 0.16), VEST, 0.35, 0.6, bone='chest'); ring(m.bits, u + V((0.1 * s, 0, 0.05)), V((0.75 * s, 0, 1)), 0.25, 0.05, 0.024, SASH, 'chest', sides=16); g_ = u + V((0.13 * s, -0.25, 0.07)); m.ball(g_, (0.085, 0.05, 0.095), FEATHER, 'chest', g=0.9); m.ball(g_ + V((0.0, -0.045, 0)), (0.018, 0.012, 0.06), SASH, 'chest', g=0)
        for dx, dy, z, L in ((0.06, 0.06, 0.17, 0.26), (0.17, 0.02, 0.14, 0.25), (0.25, 0.05, 0.05, 0.2)):      # banded horns, curling in at their points
            Q = [u + V(((dx + 0.11 * math.sin(q * 2.5)) * s, dy - 0.03 * q, z + L * math.sin(q * 1.8))) for q in np.linspace(0, 1, 7)]; [tube(m, [a_, b_], lambda t, k=k: 0.05 - 0.0065 * (k + t), FIN if k % 2 == 0 else SASH, 'chest', n=2, sides=7) for k, (a_, b_) in enumerate(zip(Q, Q[1:]))]
        rings(m, f'lowerarm.{x}', (0.2, 0.5), 0.06, 0.05, 0.022, FIN, 13); m.tg(m.on(f'lowerarm.{x}', 0.1)[0] + V((0.03 * s, 0.08, 0.05)), (0.5 * s, 0.5, 0.8), 0.2, 0.09, FIN, f'lowerarm.{x}', flat=0.4, rings=5)
    shoes(m, SASH, 0.95); mace(m, 0.55, 0.9, METAL)
man('felcorrupter', 'human', 'mage', _, (lambda b: np.where(b.z < b.man.CH.z - 0.07, swirled(AMBER, NIGHT, TEALS, 13.0)(b), cloth(b, NIGHT)), belted(swirled(AMBER, NIGHT, TEALS, 13.0), AMBER, shine(60, 190, 150)), None, NIGHT), bald=True, glow=(GLOW, EMBLEM), CLOTH=swirled(AMBER, TEALS, NIGHT, 13.0), VEST=swirled(AMBER, c(150, 74, 24), TEALS, 10.0), SASH=NIGHT, FIN=c(40, 176, 132), FEATHER=c(110, 210, 60), TRIM=GOLDEN, RED2=swirled(c(120, 40, 20), AMBER, TEALS, 9.0), METAL=shine(56, 62, 66), GLOW=((210, 60, 0), (255, 140, 20), (255, 230, 140)), EMBLEM=((230, 200, 40), (255, 236, 110), (255, 255, 220)))

MAROON = c(94, 36, 48)
def _(m):      # Wyrmcult Hewer
    crop(m, 0.09, 9); tache(m, 0.16); ring(m.bits, m.hp(0, 0.0, 0.1), V((0, 0.08, 1)), 0.163, 0.085, 0.018, CLOTH, 'head', sides=18); [m.tg(m.hp(0.03 * s, 0.17, 0.09), (0.25 * s, 0.5, -1), 0.2, 0.05, CLOTH, 'head', flat=0.4, rings=4) for s in (1, -1)]
    ruffle(m, FUR, 0.18, 0.1, 18, 0.75, 0.17, -0.09); cord(m, [(m.front(0.0, z) or m.CH) + V((0, -0.02, 0)) for z in (m.CH.z + 0.08, m.CH.z - 0.1, m.SP.z)], 0.012, STRAP, 'chest', n=6, sides=5)
    for s, x in SIDES:
        furry(m, f'upperarm.{x}', 0.12, 0.17, 12, 0.095, 0.5); rings(m, f'upperarm.{x}', (0.6, 0.72), 0.01, 0.03, 0.016, STRAP, 13); m.cuff(f'lowerarm.{x}', 0.25, 1.0, 0.045, 0.05, CLOTH, th=0.03); furry(m, f'lowerarm.{x}', 0.2, 0.13, 13, 0.08, 0.6); furry(m, f'lowerarm.{x}', 0.85, 0.08, 12, 0.06, 0.5); laces(m, f'lowerarm.{x}', (0.5, 0.68), 0.055, CREST)
        m.cuff(f'lowerleg.{x}', 0.1, 0.95, 0.05, 0.04, CLOTH, th=0.03); furry(m, f'lowerleg.{x}', -0.02, 0.15, 13, 0.09, 0.55); furry(m, f'lowerleg.{x}', 0.72, 0.1, 13, 0.08, 0.5); laces(m, f'lowerleg.{x}', (0.4, 0.58), 0.055, CREST); furry(m, f'upperleg.{x}', 0.2, 0.13, 12, 0.09, 0.45)
    [m.tg(p + q * 0.03 + V((0, 0, 0.06)), (0.4 * q.x, 0.4 * q.y, -1), 0.15 + 0.03 * (i % 2), 0.09, FUR, 'hips', flat=0.4, rings=4) for i, a in enumerate(np.linspace(0, math.tau, 17)[:-1]) for p, q in (m.at(a, m.HP.z + 0.08),) if p]
    shoes(m, SOLE, 1.0); sword(m, 1.0, 0.05)
man('wyrmculthewer', 'human', 'knight', _, (lambda b: np.where((b.ax > bh('upperarm.l').x + 0.05) & (b.ax < bh('lowerarm.l').x), flesh(b), cloth(b, MAROON)), MAROON, MAROON, MAROON), hairs=(28, 22, 24), skin=(186, 132, 100), CLOTH=c(100, 40, 52), FUR=c(150, 146, 140), CREST=c(230, 222, 206), STRAP=c(50, 22, 30), SOLE=c(38, 34, 40), METAL=STEEL_, LEATHER=c(70, 46, 34), bare=True)

def _(m):      # Kirin'Var Apprentice
    combed(m, 0.34); braces(m, LEATHER, TRIM); m.belt(0.0, 0.08, LEATHER, th=0.045); m.belt(0.1, 0.12, LEATHER, th=0.045); m.ball((m.front(0, m.HP.z + 0.04) or m.HP) + V((0, -0.06, 0)), (0.085, 0.03, 0.045), TRIM, 'hips', g=1); ring(m.bits, (m.front(0, m.HP.z + 0.17) or m.HP) + V((0, -0.06, 0)), V((0, -1, 0)), 0.055, 0.03, 0.02, TRIM, 'hips', sides=4); [m.cuff(f'lowerarm.{x}', 0.72, 1.08, 0.025, 0.035, CUFF, th=0.03) for s, x in SIDES]; boots(m, SOLE, SOLE, 0.85, 0.04, STRAP); [rings(m, f'lowerleg.{x}', (0.45, 0.62), 0.05, 0.05, 0.022, STRAP, 13) for s, x in SIDES]
    hl = mallet(m, 0.8, FUR); hl = N.slot('l'); N.haft(m.bits, hl, -0.05, 0.2, 0.016, WOOD, 'hand.l'); m.tg(hl(0, 0.2, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.12, 0.05, GLOW, 'hand.l', rings=5)
man('kirinvar', 'human', 'knight', _, (None, lambda b: np.where((b.ax < 0.4 * np.clip(b.z - b.man.CH.z + 0.02, 0, 1) + 0.0) & (b.y < 0) & (b.z > b.man.CH.z - 0.02), flesh(b), cloth(b, c(232, 228, 218))), c(178, 142, 74), None), hairs=(130, 56, 28), glow=(GLOW,), FUR=c(234, 230, 220), LEATHER=c(126, 82, 38), CUFF=c(196, 148, 60), SOLE=c(158, 122, 62), STRAP=c(108, 74, 38), TRIM=GOLDEN, GLOW=((220, 80, 20), (255, 170, 60), (255, 245, 190)), bare=True)

def _(m):      # Onslaught Deckhand
    combed(m, 0.3); ring(m.bits, m.hp(0, 0.0, 0.08), V((0, 0.05, 1)), 0.163, 0.06, 0.016, CREST, 'head', sides=18); skirts(m, 0.46); [rings(m, f'upperarm.{x}', (0.85,), 0.02, 0.05, 0.024, FUR, 13) for s, x in SIDES]; boots(m, SOLE, SOLE, 0.72, 0.035, STRAP)
    hl = m.staff(-0.2, 0.05, 0.026, WOOD); lathe(m, hl(0, 0.05, 0), hl(0, 1, 0) - hl(0, 0, 0), [(0, 0.03), (0.04, 0.05), (0.3, 0.06), (0.48, 0.045), (0.52, 0.0)], WOOD, 'hand.r', 9)
man('deckhand', 'human', 'knight', _, (to(c(226, 224, 222)), belted(surcoat(c(234, 232, 226), c(206, 20, 20), flamemark, c(214, 214, 214)), c(116, 52, 32), GOLDEN), lambda b: mix(cloth(b, c(112, 44, 46)), cloth(b, c(74, 34, 40)), ss(0.3, 0.6, np.sin(b.z * 40))), None), hairs=(88, 44, 28), CLOTH=hem(c(234, 232, 226)), CREST=c(150, 168, 206), SASH=c(120, 56, 34), FUR=c(228, 226, 224), TRIM=GOLDEN, SOLE=c(58, 52, 58), STRAP=c(36, 30, 32), bare=True)

def _(m):      # Forgotten Peasant
    combed(m, 0.32); chin(m, 0.09, 0.03); tache(m, 0.13); boots(m, SOLE, SOLE, 0.75, 0.035, STRAP)
    [[m.tg((c_ + V((0.03 * j, -r - 0.015, 0.05))), (0.3 * j, -0.3, -1), 0.1, 0.05, SASH, f'upperleg.{x}', flat=0.4, rings=3) for j in (-1, 0, 1)] for s, x in SIDES for c_, d, r in (m.on(f'upperleg.{x}', 0.95),)]; mallet(m, 0.95, METAL, 0.55)
man('forgottenpeasant', 'human', 'knight', _, (lambda b: mix(flank(c(62, 52, 66))(b), cloth(b, c(110, 40, 34)), ss(0.35, 0.6, np.abs(np.sin(b.ax * 30 + 2 * np.sin(b.y * 22)))) * (b.ax > bh('lowerarm.l').x - 0.1)), chest(c(62, 52, 66), c(50, 42, 44)), patched(c(62, 52, 66), c(190, 150, 100)), None), hairs=(26, 22, 24), bare=True, LEATHER=c(60, 46, 40), SOLE=c(76, 58, 50), STRAP=c(118, 56, 44), SASH=c(200, 170, 130), METAL=shine(176, 172, 160))

def _(m):      # Cursed Marine: a drowned soldier of Kul Tiras, green and steel, an anchor on his breast (drawn see-through: models.ts)
    R = 0.225; foot = m.hp(0, 0.0, -0.21); skin = lambda x, z, e=0.0: V((foot.x + x, foot.y - (max(0.0, R * R - x * x)) ** 0.5 - e, m.hp(0, 0, z).z)); top = lambda z, x=0, y=0: foot + V((x, y, 0.49 + z))      # the helm's face at x, z; its point
    lathe(m, m.hp(0, 0.0, -0.21), (0, 0.0, 1), [(0, 0.0), (0, 0.17), (0.05, 0.2), (0.14, R), (0.26, R - 0.004), (0.35, 0.18), (0.43, 0.11), (0.5, 0.035), (0.51, 0.0)], METAL, 'head', 22)      # a tall steel helm, drawn to a point
    [m.ball(skin(0.03 * i, 0.024 + 0.0045 * abs(i), -0.012), (0.026, 0.024, 0.026), FIN, 'head', g=0.05) for i in range(-4, 5)]; m.ball(skin(0, -0.1, -0.012), (0.03, 0.026, 0.11), FIN, 'head', g=0.05)      # its slit, like a T
    for s in (1, -1): cord(m, [skin(x * s, z, 0.002) for x, z in ((0.0, 0.03), (0.06, 0.058), (0.135, 0.085), (0.15, 0.045), (0.125, -0.005), (0.052, -0.02), (0.036, -0.1), (0.045, -0.17))], 0.0125, SASH, 'head', n=25, sides=5); m.ball(skin(0.062 * s, 0.024, 0.006), (0.024, 0.008, 0.008), GLOW, 'head', g=1); [m.ball(skin(0.1 * s, z, 0.0), (0.012, 0.01, 0.012), LEATHER, 'head', g=0.3) for z in (-0.06, -0.1, -0.14)]
    m.tg(skin(0, 0.085, -0.005), (0, -0.05, -1), 0.15, 0.03, METAL, 'head', flat=0.8, rings=5, profile=lambda t: 1 - 0.45 * t)      # the guard down his nose
    lathe(m, top(-0.015), (0, 0.04, 1), [(0, 0.0), (0.0, 0.05), (0.07, 0.036), (0.075, 0.05), (0.095, 0.05), (0.095, 0.0)], TRIM, 'head', 12)
    m.tg(top(0.07), (0, 0.1, 1), 0.22, 0.062, SASH, 'head', rings=9, bend=V((0, 0.5, 1)), bendk=0.3, profile=lambda t: 0.55 + 2.9 * t - 3.4 * t ** 2); [m.tg(top(0.13, 0.03 * j, 0.03), (0.12 * j, 0.6, 0.25), 0.3 - 0.03 * abs(j), 0.045, SASH, 'head', rings=8, bend=V((0, 0.35, -1)), bendk=1.1, profile=lambda t: 0.8 + 1.2 * t - 1.9 * t ** 2) for j in (-1, 0, 1)]      # his plume, its tail falling behind
    z0 = m.SP.z + 0.087
    for y, a in ((-1, 0), (1, math.pi)): p = m.at(a, z0 - 0.04)[0] or m.SP; [N.panel(m.bits, [p + V((0, y * (0.03 + e + 0.11 * t), -0.56 * t)) for t in np.linspace(0, 1, 7)], w, th, q, 'hips', taper=0.04) for w, th, q, e in ((0.25, 0.02, TRIM, 0.0), (0.23, 0.026, CLOTH, 0.004))]
    for a in np.linspace(0, math.tau, 13)[:-1]:      # his belt of steel roundels, the greatest before
        p, q = m.at(a, z0); r = 0.052 if a == 0 else 0.036
        if p: m.ball(p + q * 0.03, (max(r * abs(q.y), 0.018), max(r * abs(q.x), 0.018), r), METAL, 'spine', g=0.95); ring(m.bits, p + q * 0.036, q, r, 0.016, 0.01, LEATHER, 'spine', sides=12)
    ring(m.bits, m.HD + V((0, 0.0, -0.05)), V((0, -0.15, 1)), 0.15, 0.06, 0.028, SASH, 'chest', sides=16)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')      # square plates, broad and tipped up at the outer corner: green next the neck, steel beyond, riveted
        for P, y, q, g in ((((-0.1, 0.04), (-0.08, 0.15), (0.06, 0.2), (0.4, 0.135), (0.45, -0.05), (0.2, -0.03)), 0.225, SASH, 0.8), (((0.03, 0.02), (0.03, 0.2), (0.08, 0.225), (0.37, 0.16), (0.42, -0.02), (0.2, 0.0)), 0.25, METAL, 0.9)): slab(m, [(u.x + a * s, u.z + c_) for a, c_ in P][::s], u.y - y, u.y + y, q, 'chest', g)
        m.ball(u + V((0.13 * s, 0, 0.0)), (0.17, 0.19, 0.12), METAL, 'chest', g=0.6); [m.ball(u + V((a * s, y * 0.25, 0.09)), (0.02, 0.014, 0.02), TRIM, 'chest', g=1) for a in (0.09, 0.34) for y in (1, -1)]
        m.cuff(f'upperarm.{x}', 0.35, 0.98, 0.03, 0.03, METAL, th=0.03); m.cuff(f'lowerarm.{x}', 0.18, 0.98, 0.075, 0.035, METAL, th=0.035); rings(m, f'lowerarm.{x}', (0.22,), 0.066, 0.075, 0.022, SASH, 14); rings(m, f'lowerarm.{x}', (0.92,), 0.036, 0.05, 0.02, SASH, 14); [m.ball(c_ + V((0, -r - 0.055, 0)), (0.034, 0.012, 0.01), LEATHER, f'lowerarm.{x}', g=0.6) for t in (0.42, 0.62) for c_, d, r in (m.on(f'lowerarm.{x}', t),)]
        m.cuff(f'upperleg.{x}', 0.2, 0.86, 0.035, 0.03, METAL, th=0.03); rings(m, f'upperleg.{x}', (0.66, 0.84), 0.034, 0.045, 0.018, SASH, 14); m.ball(bh(f'lowerleg.{x}') + V((0, -0.1, 0.0)), (0.085, 0.055, 0.08), METAL, f'lowerleg.{x}', g=0.9)
        m.cuff(f'lowerleg.{x}', 0.18, 1.0, 0.06, 0.035, METAL, th=0.035); rings(m, f'lowerleg.{x}', (0.2, 0.34), 0.056, 0.045, 0.02, SASH, 14)
    shoes(m, METAL, 1.08)
    hl = N.slot('r'); N.haft(m.bits, hl, -0.11, 0.08, 0.02, WOOD, 'hand.r'); ax = hl(0, 1, 0) - hl(0, 0, 0); lathe(m, hl(0, 0.05, 0), ax, [(0, 0.1), (0.03, 0.094), (0.062, 0.06), (0.078, 0.02)], TRIM, 'hand.r', 14); m.ball(hl(0, -0.13, 0), (0.028, 0.028, 0.028), TRIM, 'hand.r', g=1); tube(m, [hl(0, 0.1 + 0.95 * t, 0) for t in np.linspace(0, 1, 7)], lambda t: 0.02 * (1.1 - 0.8 * t), METAL, 'hand.r', n=8, sides=5)      # a rapier with a brass cup
MARINE, PLATE_ = c(24, 128, 40), shine(186, 190, 192)
man('cursedmarine', 'human', 'knight', _, (PLATE_, belted(surcoat(MARINE, GOLDC, anchor, PLATE_, GOLDC, w=0.2), c(120, 122, 128), None), PLATE_, lambda b: mix(cloth(b, c(38, 40, 44)), cloth(b, c(104, 108, 114)), ss(0.2, 0.8, np.sin(b.x * 190) * np.sin(b.y * 190)))), bald=True, without=('Hair', 'Beard'), skin=(150, 154, 158), tuck=0.72, glow=(GLOW,), bare=True, CLOTH=MARINE, FIN=c(44, 32, 26), SASH=c(20, 118, 38), METAL=PLATE_, TRIM=GOLDEN, LEATHER=c(74, 78, 84), WOOD=c(60, 44, 36), GLOW=((120, 170, 150), (180, 230, 205), (235, 255, 245)))

def _(m):      # Leprous Servant
    [m.tg(m.hp(0.115 * s, -0.115, -0.05), (0.5 * s, -0.1, -1), 0.12, 0.05, HAIR, part=m.hair, flat=0.5, rings=5) for s in (1, -1)]
    for s in (1, -1): [m.tg(m.hp(0.13 * s, -0.04 + 0.05 * j, 0.05 - 0.07 * i), (1 * s, 0.2 * j, 0.55 - 0.7 * i), 0.18, 0.07, HAIR, part=m.hair, flat=0.5, rings=6) for i in range(3) for j in (0, 1)]; [m.tg(m.hp((0.03 + 0.035 * i) * s, -0.17 + 0.012 * i, 0.04), ((0.5 + 0.5 * i) * s, -0.45, 0.7), 0.15, 0.055, HAIR, part=m.hair, flat=0.6, rings=5) for i in range(3)]
    m.ball(m.hp(0, 0.02, 0.05), (0.19, 0.19, 0.175), SKIN2_, 'head', g=0.4); jacket(m, CLOTH); buttons(m, TRIM, 3, 0.07, 0.014); bandolier(m, SASH, -1, 0.045); o = (m.at(0.95, m.HP.z)[0] or m.HP) + V((0.09, -0.02, -0.02)); slab(m, [(o.x - 0.07, o.z - 0.14), (o.x + 0.1, o.z - 0.14), (o.x + 0.1, o.z + 0.06), (o.x - 0.07, o.z + 0.06)], o.y - 0.08, o.y + 0.08, SASH, 'hips', 0.9); slab(m, [(o.x - 0.08, o.z - 0.03), (o.x + 0.11, o.z - 0.03), (o.x + 0.11, o.z + 0.08), (o.x - 0.08, o.z + 0.08)], o.y - 0.095, o.y + 0.08, LEATHER, 'hips', 0.9)
    m.belt(0.04, 0.07, LEATHER, th=0.045); m.ball((m.front(0, m.HP.z + 0.07) or m.HP) + V((0, -0.055, 0)), (0.06, 0.02, 0.035), TRIM, 'hips', g=1); m.skirt(m.HP.z + 0.05, 0.16, 0.27, 0.36, CLOTH, wave=0.05, folds=5, legs=0.5, rows=5, n=26, gap=0.4, flare=1.1)
    for s, x in SIDES: rings(m, f'upperarm.{x}', (0.8,), 0.02, 0.05, 0.024, FUR, 13); wraps(m, f'lowerarm.{x}', 0.05, 0.7, 4, CUFF, 0.018, 0.07); [m.tg(m.on(f'lowerarm.{x}', 0.4)[0] + V((0.08 * s, 0.05 * j, 0)), (0.7 * s, 0.3 * j, -0.7), 0.12, 0.05, HAIR, f'lowerarm.{x}', flat=0.4, rings=4) for j in (-1, 0, 1)]; f = bh(f'foot.{x}'); ring(m.bits, V((f.x, f.y - 0.17, 0.13)), V((0, -0.6, 1)), 0.045, 0.02, 0.014, TRIM, f'toes.{x}', sides=4)
    shoes(m, SOLE, 1.1)
man('leprousservant', 'gnome', 'knight', _, (c(214, 200, 184), lambda b: np.where((b.ax < 0.09) & (b.y < 0), cloth(b, c(200, 186, 170)), cloth(b, c(84, 54, 40))), c(188, 176, 120), None), bald=True, without=('Beard',), SKIN2_=lambda b: flesh(b), hairs=(74, 98, 110), skin=(196, 134, 82), light=(0.95, 0.85, 0.4), CLOTH=c(80, 50, 38), FUR=c(214, 200, 186), SASH=c(142, 78, 36), LEATHER=c(104, 58, 30), CUFF=c(206, 188, 130), TRIM=shine(210, 170, 110), SOLE=c(72, 38, 34), bare=True)

LEAF_ = c(62, 104, 44)
def _(m):      # Darnassian Scout
    cowl(m, CLOTH, 0.03, STRAP); mask(m, 0.24, VEST); m.belt(0.03, 0.09, CREST, th=0.045); [m.ball(p + q * 0.05, (0.02, 0.014, 0.024), TRIM, 'hips', g=1) for a in (-0.9, -0.5, 0, 0.5, 0.9) for p, q in (m.at(a, m.HP.z + 0.075),) if p]; m.ball((m.front(0, m.CH.z + 0.1) or m.CH) + V((0, -0.05, 0)), (0.035, 0.025, 0.045), FUR, 'chest', g=1)
    for s, x in SIDES: rings(m, f'upperarm.{x}', (0.85,), 0.02, 0.05, 0.024, SASH, 13); m.cuff(f'lowerarm.{x}', 0.45, 1.03, 0.035, 0.03, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.48,), 0.035, 0.06, 0.02, CREST, 13); rings(m, f'upperleg.{x}', (0.5,), 0.02, 0.07, 0.022, CREST, 13); m.cuff(f'upperleg.{x}', 0.6, 1.05, 0.03, 0.04, LEATHER, th=0.03)
    boots(m, SOLE, CUFF, 0.72, 0.04, SOLE); [m.cuff(f'lowerleg.{x}', 0.12, 0.42, 0.06, 0.085, CUFF, th=0.03) for s, x in SIDES]; hl = sword(m, 0.9, 0.055, 0.15); m.ball(hl(0, 0.11, 0), (0.035, 0.035, 0.035), GLOW, 'hand.r', g=1)
man('darnassianscout', 'nightelf', 'knight', _, (to(LEAF_), lambda b: np.where(b.z > b.man.SP.z + 0.04, cloth(b, LEAF_), cloth(b, c(122, 68, 34))), LEAF_, None), bald=True, skin=(190, 138, 158), light=(1.0, 0.85, 0.4), glow=(GLOW,), CLOTH=c(74, 82, 44), VEST=c(62, 58, 36), SASH=LEAF_, CUFF=c(112, 164, 52), CREST=c(100, 108, 116), LEATHER=c(164, 96, 34), SOLE=c(102, 60, 38), STRAP=c(156, 148, 90), FUR=c(206, 190, 180), METAL=shine(196, 212, 190), GLOW=((20, 150, 70), (60, 230, 120), (210, 255, 220)), bare=True)

PURPLE = c(112, 34, 112); GREENS = c(38, 132, 40)
def _(m):      # Enslaved Servant
    skullbuckle(m, (m.front(0, m.SP.z + 0.1) or m.SP) + V((0, -0.045, 0)), 0.045, TRIM)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.04, 0.05, CLOTH, th=0.03); rings(m, f'lowerarm.{x}', (0.38, 0.95), 0.045, 0.05, 0.022, SASH, 13); m.cuff(f'lowerleg.{x}', 0.3, 0.95, 0.04, 0.03, CLOTH, th=0.03); rings(m, f'lowerleg.{x}', (0.32,), 0.045, 0.1, 0.026, SASH, 13); [ring(m.bits, a + V((0, -0.0, 0)), (d + V((0.3 * j, 0.25, 0))).normalized(), r + 0.052, 0.04, 0.016, SASH, f'lowerleg.{x}', sides=13) for t in (0.55, 0.78) for j in (-1, 1) for a, d, r in (m.on(f'lowerleg.{x}', t),)]; [m.ball(a + V((0, -r - 0.07, 0)), (0.03, 0.014, 0.02), TRIM, f'lowerleg.{x}', g=1) for t in (0.42, 0.6, 0.78) for a, d, r in (m.on(f'lowerleg.{x}', t),)]
    mallet(m, 0.9)
man('enslavedservant', 'human', 'knight', _, (flank(c(52, 46, 54)), chest(c(52, 46, 54), PURPLE, GOLDEN), c(52, 46, 54), None), bald=True, bare=True, barefoot=True, CLOTH=GREENS, SASH=PURPLE, TRIM=GOLDEN, METAL=STEEL_, hairs=(70, 50, 40))

def _(m):      # Converted Hero: a Blood Elf in red and black leather, a hood, shoulders that smoulder
    [m.tg(m.hp(0.09 * s, -0.12, 0.0), (0.12 * s, -0.25, -1), 0.4, 0.075, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0, -1)), bendk=0.8) for s in (1, -1)]; cowl(m, CLOTH, 0.08, TRIM); [m.tg(m.hp(0.09 * s, 0.0, 0.2), (0.5 * s, 0.1, 1), 0.26, 0.05, CREST, 'head', rings=5, bend=V((-0.4 * s, 0, 1)), bendk=0.6) for s in (1, -1)]; cape(m, CLOTH, 0.95, 0.38)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.06, 0, 0.07), (0.25, 0.27, 0.16), VEST, 0.35, 0.6, bone='chest'); ring(m.bits, u + V((0.11 * s, 0, 0.06)), V((0.75 * s, 0, 1)), 0.255, 0.06, 0.026, TRIM, 'chest', sides=16); m.ball(u + V((0.12 * s, -0.05, 0.2)), (0.09, 0.1, 0.06), GLOW, 'chest', g=1); [m.tg(u + V((0.1 * s, 0.09 * j, 0.2)), (0.4 * s, 0.25 * j, 1), 0.2, 0.07, GLOW, 'chest', flat=0.5, rings=5, bend=V((-0.4 * s, 0, 1)), bendk=0.5) for j in (-1, 0, 1)]; [m.tg(u + V((0.24 * s, 0.1 * j, 0.02)), (1 * s, 0.2 * j, 0.1), 0.17, 0.08, CREST, 'chest', rings=4) for j in (-1, 1)]
        m.cuff(f'upperarm.{x}', 0.5, 0.95, 0.03, 0.04, SASH, th=0.03); m.cuff(f'lowerarm.{x}', 0.1, 1.0, 0.045, 0.04, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.14, 0.55, 0.92), 0.05, 0.05, 0.022, TRIM, 13); m.cuff(f'lowerleg.{x}', -0.1, 0.9, 0.05, 0.035, SASH, th=0.03); rings(m, f'lowerleg.{x}', (-0.05, 0.85), 0.055, 0.06, 0.024, TRIM, 13); a, d, r = m.on(f'lowerleg.{x}', 0.35); m.ball(a + V((0, -r - 0.05, 0)), (0.045, 0.025, 0.08), FIN, f'lowerleg.{x}', g=1)
    jacket(m, SASH, TRIM); [cord(m, [(m.front(x, z) or m.CH) + V((0, -0.03, 0)) for x in (-0.17, 0, 0.17)], 0.02, TRIM, 'chest', n=7, sides=5) for z in (m.SP.z + 0.08, m.SP.z + 0.17)]; m.belt(0.02, 0.1, METAL, th=0.045); ring(m.bits, (m.front(0, m.HP.z + 0.07) or m.HP) + V((0, -0.06, 0)), V((0, -1, 0)), 0.055, 0.03, 0.02, TRIM, 'hips', sides=8); front_panel(m, SASH, 0.06, 0.22); shoes(m, LEATHER, 1.0); sword(m, 0.72, 0.05, 0.09, curve=0.16)
man('convertedelf', 'bloodelf', 'knight', _, (c(74, 32, 30), lambda b: np.where((b.ax < 0.12) & (b.z > b.man.CH.z - 0.08), cloth(b, c(66, 96, 40)), cloth(b, c(134, 30, 28))), c(50, 38, 40), c(150, 34, 30)), bald=False, hairs=(196, 176, 150), light=(0.4, 1.0, 0.5), glow=(GLOW,), CLOTH=c(104, 34, 34), VEST=c(140, 78, 38), SASH=c(142, 30, 28), LEATHER=c(60, 40, 38), CREST=c(150, 90, 84), FIN=((20, 110, 20), (70, 200, 50), (210, 255, 170)), TRIM=shine(200, 130, 50), METAL=shine(130, 130, 142), GLOW=((200, 20, 10), (255, 80, 30), (255, 220, 120)), bare=True)

def _(m):      # Converted Hero: a Troll shaman bound across the breast in great chains
    P = lambda s: [m.CH + V((0.22 * s, 0.22, 0.16)), m.HD + V((0.27 * s, 0.0, -0.02)), (m.front(0.17 * s, m.CH.z + 0.04) or m.CH) + V((0, -0.06, 0)), (m.front(0.0, m.CH.z - 0.12) or m.CH) + V((0, -0.075, 0)), (m.front(-0.18 * s, m.HP.z + 0.2) or m.HP) + V((0, -0.06, 0)), m.CH + V((-0.24 * s, 0.05, -0.32))]
    for s in (1, -1):
        Q = [curve_([V(q) for q in P(s)], i / 11) for i in range(12)]
        for i, (a, b_) in enumerate(zip(Q, Q[1:])): d = (b_ - a).normalized(); n = V((0, -1, 0.1)) if i % 2 else d.cross(V((0, -1, 0))); ring(m.bits, (a + b_) / 2, (n - d * n.dot(d)).normalized(), 0.055, 0.045, 0.03, CHAIN_, 'chest', sides=8)
    [[m.tg(bh(f'upperarm.{x}') + V((0.08 * s, 0.13 * math.sin(a), 0.1)), (0.9 * s, 0.8 * math.sin(a), 0.1), 0.3, 0.1, FUR, 'chest', flat=0.4, rings=5, bend=V((0, 0, -1)), bendk=0.6) for a in np.linspace(-1.3, 1.3, 6)] for s, x in SIDES]; gown_(m, 0.12, 0.38, z0=0.02, r0=0.25); m.belt(0.02, 0.12, SASH, th=0.045); [m.tg(p + q * 0.05 + V((0, 0, 0.03)), (0.3 * q.x, 0.3 * q.y, -1), 0.26, 0.08, FUR, 'hips', flat=0.3, rings=4) for a in np.linspace(0, math.tau, 13)[:-1] for p, q in (m.at(a, m.HP.z + 0.04),) if p]; [bracers(m, SASH, METAL, 0.3)]; mace(m, 0.6, 1.05, METAL); shield(m, ROUND(0.3), METAL, SASH)
SPIRIT = c(74, 130, 176)
man('convertedtroll', 'troll', 'knight', _, (None, None, None, None), hairs=(120, 180, 214), skin=(96, 150, 196), light=(0.7, 1.0, 0.5), bare=True, barefoot=True, CLOTH=scaled(c(60, 100, 160), c(26, 48, 92), 34.0), FUR=c(150, 190, 220), SASH=c(52, 84, 120), METAL=shine(110, 170, 190), CHAIN_=shine(66, 78, 96), WOOD=c(60, 90, 110))

def _(m):      # Servant of Drakuru
    [m.ball(m.hp(0.052 * s, -0.17, 0.085), (0.024, 0.014, 0.014), GLOW, 'head', g=1) for s in (1, -1)]
    [m.tg(m.hp(0.01 * j, 0.0, 0.18), (0.2 * j, 0.2, 1), 0.09, 0.03, HAIR, part=m.hair, rings=4) for j in (-2, -1, 0, 1, 2)]; m.tg(m.hp(0.0, -0.21, -0.075), (0.1, -0.5, -1), 0.17, 0.06, FIN, 'head', flat=0.35, rings=7, bend=V((0.2, 0, -1)), bendk=0.8); [N.panel(m.bits, [(m.front(0.09 * s, m.CH.z - 0.02 - 0.07 * i) or m.CH) + V((-0.05 * s, -0.012, 0.01)), (m.front(0.09 * s, m.CH.z - 0.02 - 0.07 * i) or m.CH) + V((0.05 * s, -0.012, -0.02))], 0.03, 0.012, RED2, 'chest') for i in range(3) for s in (1, -1)]
    [m.tg(p + q * 0.012 + V((0, 0, 0.0)), (0.1 * q.x, 0.1 * q.y, -1), 0.13 + 0.04 * (i % 2), 0.1, CLOTH, 'hips', flat=0.3, rings=4) for i, a in enumerate(np.linspace(0, math.tau, 11)[:-1]) for p, q in (m.at(a, m.HP.z + 0.05),) if p]; m.belt(0.02, 0.06, CLOTH, th=0.03)
    for s, x in SIDES:
        bared(m, f'lowerarm.{x}', 0.0, 0.4, 0.05); tatters(m, SKIN2_, 0.92, 'upperarm', 8, 0.13); m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.045, 0.04, SKIN2_, th=0.03); [m.tg(m.on(f'lowerarm.{x}', 0.46)[0] + V((0.06 * math.sin(a), 0.06 * math.cos(a), 0)), (0.6 * math.sin(a), 0.6 * math.cos(a), 0.9), 0.1, 0.05, SKIN2_, f'lowerarm.{x}', flat=0.3, rings=3) for a in np.linspace(0, math.tau, 7)[:-1]]; bared(m, f'lowerleg.{x}', 0.0, 0.5, 0.055); tatters(m, SKIN2_, 0.95, 'upperleg', 8, 0.13); [m.tg(m.on(f'lowerleg.{x}', 0.5)[0] + V((0, 0.05 * j, 0.0)), (0.7 * s, 0.4 * j, 0.8), 0.13, 0.05, BONE, f'lowerleg.{x}', rings=4) for j in (-1, 1)]
DROW = lambda b: mix(flesh(b), cloth(b, c(46, 48, 108)), ss(0.1, 0.55, b.ax) * 0.75)
man('servantdrakuru', 'troll', 'knight', _, (DROW, lambda b: mix(flesh(b), cloth(b, c(46, 60, 118)), ss(0.02, -0.2, b.z - b.man.CH.z)), c(50, 48, 104), c(44, 40, 92)), bald=True, hairs=(28, 26, 34), skin=(82, 134, 146), light=(0.7, 1.0, 0.2), bare=True, barefoot=True, without=('Hair',), glow=(GLOW,), GLOW=((40, 150, 0), (130, 250, 30), (230, 255, 170)), CLOTH=c(62, 48, 52), RED2=c(150, 50, 56), FIN=c(170, 130, 50), BONE=c(196, 142, 126), SKIN2_=c(52, 52, 112))


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else FORMS): D.__dict__['FORM'] = f; globals()['FORM'] = f; FORMS[f]()
