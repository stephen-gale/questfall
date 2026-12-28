# The smaller dungeons' other bosses who are of a playable race (Steve, 2026-12-28: "Yes do all"): each a player's figure (Hero,
# herokit.py) in his own WoW outfit, on garrison.py's kit. The census, with what each was made from: docs/dungeon-bosses.md.
#
#   HEROES=<models branch>/mobs python scripts/blender/dungeonmen.py - <out dir> <form>
#
# A row is `man(name, race, figure, wear, body, colours...)`: `wear` lays his clothes and what he holds, `body` is the paint of his own arms,
# trunk, legs and hands (None: his skin), and the rest colour the clothes by what they're made of.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garrison import *
from garrison import FORMS as _G
from oldfolk import collar, front_panel, sleeves, mace, wand, stave, gown_, laces, crop, longhair, brows
from oldtrolls import crest, mask as skullmask, fringe, shoes2, wraps, pauldron, tatters
from enclavefolk import cloth as tabardcloth, bib, FL, crest as flamecrest
_G.clear(); FORMS = {}
CREST, VEST, SASH, CUFF, SOLE = 64, 65, 66, 67, 68      # (more of the clothes' own paints)
SCALES = 69
NAMES = dict(CREST=CREST, VEST=VEST, SASH=SASH, CUFF=CUFF, SOLE=SOLE, SCALES=SCALES)


def ramp(d, l): return (d, tuple((a + c) // 2 for a, c in zip(d, l)), l)
def cloth(b, c): return c(b) if callable(c) else C3(b, ramp(*c) if len(c) == 2 else c, 3.0)
def scroll(base, gold, k=9.0, w=0.12):      # a cloth worked all over in curling lines
    def fn(b): q = np.sin(b.x * k * 1.3 + 2.2 * np.sin(b.z * k * 0.9)) * np.cos(b.z * k + 1.7 * np.sin(b.x * k * 1.2 + b.y * 4)); return mix(cloth(b, base), rgb(*gold) * b.occ, ss(w, w * 0.4, np.abs(q)))
    return fn
def banded(base, other, k=16.0, w=0.35):      # torn stripes round a limb
    return lambda b: mix(cloth(b, base), cloth(b, other), ss(w, w + 0.12, np.sin(b.z * k + 3 * np.sin(b.x * 9 + b.y * 5))))
def edged(base, trim, z, h=0.03):      # a band along a skirt's hem, z off the ground, and a thinner one over it
    return lambda b: mix(cloth(b, base), cloth(b, trim), np.maximum(ss(h, h * 0.7, np.abs(b.z - z)), ss(h * 0.4, h * 0.2, np.abs(b.z - z - h * 2.4))))


def beard(m, L=0.3, pid=HAIR, w=0.15, full=True):      # from the jaw, longest at the chin; not full: a moustache's two long ends
    dy, dz = (0, 0) if m.race == 'orc' else (-0.07, -0.035)      # (a man's chin stands further out than an orc's jaw)
    [m.tg(m.hp(w * a, dy - 0.14 + 0.09 * a * a, dz - 0.13 + 0.03 * a * a), (0.25 * a, -0.35, -1), L * (1 - 0.45 * a * a), 0.085, pid, part=m.hair, flat=0.5, rings=7, bend=V((0, 0.4, -1)), bendk=0.6) for a in np.linspace(-1, 1, 7)] if full else None
    [m.tg(m.hp(0.015 * s, dy - 0.19, dz * 0.6 - 0.07), (0.9 * s, -0.25, -0.5), 0.17 if full else L, 0.045, pid, part=m.hair, flat=0.6, rings=6, bend=V((0, 0, -1)), bendk=0.9) for s in (1, -1)]


def man(name, race, fig, wear, body=(None, None, None, None), glow=(), light=None, split=0.0, under=None, seam=None, last=None, **q):      # split: his clothes open down the front this wide, on his skin or on `under`; seam: the edge's own colour; last: what's laid over it all
    hero = {k: q.pop(k) for k in ('dye', 'bald', 'keep', 'grip', 'bare', 'tuck', 'pad', 'without') if k in q}
    hero.setdefault('keep', (HAIR,)); hero['dye'] = {k: tuple(rgb(*c) for c in v) for k, v in hero.get('dye', {}).items()}
    def make():
        m, *_ = start(name.capitalize(), race, fig, light=light, **hero); wear(m)
        def paint(b):
            sk = flesh(b); sl, tr, lg, hd = (sk if c is None else cloth(b, c) for c in body)
            b.man = m; whole = coat(b, m, sl, tr, lg, hd)
            if split: whole = np.where((b.ax < split * (0.4 + 1.5 * np.clip(b.z - m.SP.z, 0, 1))) & (b.y < -0.03) & (b.z > m.SP.z) & (b.z < m.HD.z + 0.05), sk if under is None else cloth(b, under), whole)      # (open down the breast)
            if last: whole = last(b, m, whole)
            if seam: whole = mix(whole, cloth(b, seam), ss(0.022, 0.012, np.abs(b.ax - split * (0.4 + 1.5 * np.clip(b.z - m.SP.z, 0, 1)))) * ((b.y < -0.03) & (b.z > m.SP.z) & (b.z < m.HD.z)))
            legs = np.where(b.z < 0.09, sk, lg) if q.get('barefoot') else lg
            L = [(LEGS, legs), (HEAD, sk), (EYE, rgb(40, 40, 50) * one(b))]; D = dict(TRIM=((140, 88, 20), (252, 206, 104)), METAL=((88, 92, 104), (232, 236, 244)), WOOD=((58, 34, 18), (128, 82, 46), (186, 134, 88)), STRAP=((34, 22, 14), (86, 58, 38), (138, 100, 70)), LEATHER=((36, 24, 16), (92, 62, 42), (146, 106, 76)), CORD=((60, 38, 22), (138, 98, 60), (200, 156, 108)), BONE=((140, 124, 90), (222, 208, 170), (252, 246, 226)), FUR=((60, 60, 64), (150, 150, 156), (232, 232, 236)), GLOW=((120, 200, 230), (190, 236, 250), (240, 255, 255)), HAIR=((20, 16, 16), (60, 50, 50), (110, 96, 96)))
            D.update({k: v for k, v in q.items() if k.isupper()})
            for k, v in D.items():
                pid = NAMES.get(k, globals().get(k)); L.append((pid, cloth(b, v) if callable(v) else HR3(b, ramp(*v) if len(v) == 2 else v) if k in ('FUR', 'FEATHER', 'HAIR', 'CREST') else MT(b, *v) if len(v) == 2 and k in ('METAL', 'TRIM', 'SOLE') else cloth(b, v)))
            return b.layer(whole, tuple(L))
        m.paint(FORM, paint, glow=list(glow), strength=0.9 if glow else 0)
    FORMS[name] = make


# ---- What they wear ----
def plates(m, pid, rim, r=(0.21, 0.24, 0.13), lift=0.0, tip=0.0):      # one swept plate a shoulder, its rim rolled, a point at its end
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.06, 0, 0.05 + lift), r, pid, 0.35, 0.6, bone='chest'); ring(m.bits, u + V((0.1 * s, 0, 0.06 + lift)), V((0.75 * s, 0, 1)), r[1] * 0.93, 0.05, 0.025, rim, 'chest', sides=16)
        if tip: [m.tg(u + V((0.1 * s, 0.14 * j, 0.1 + lift)), (0.9 * s, 0.35 * j, 0.75), tip * (1 if j else 1.15), 0.12, pid, 'chest', flat=0.4, rings=5, bend=V((0, 0, 1)), bendk=0.4) for j in (-1, 0, 1)]
def bracers(m, pid, rim=None, t0=0.15, out=0.035): [(m.cuff(f'lowerarm.{x}', t0, 0.98, out, out + 0.01, pid, th=0.03), rim and rings(m, f'lowerarm.{x}', (t0 + 0.03, 0.93), out + 0.01, 0.04, 0.02, rim, 13)) for s, x in SIDES]
def armlets(m, pid, t=0.7, h=0.07): [rings(m, f'upperarm.{x}', (t,), 0.012, h, 0.024, pid, 13) for s, x in SIDES]
def shorts(m, pid, L=0.5, w=0.24, back=True): [N.panel(m.bits, [p + q * (0.04 + 0.06 * t) + V((0, 0, 0.04 - L * t)) for t in np.linspace(0, 1, 6)], w, 0.025, pid, 'hips', taper=0.05) for a in ((0, math.pi) if back else (0,)) for p, q in (m.at(a, m.HP.z + 0.06),) if p]
def jacket(m, pid, rim=None, far=0.42):      # a waistcoat open on the shirt, its edges braided
    vest(m, pid)
    if rim: [cord(m, [(m.front(x * s, z) or m.CH) + V((0, -0.05, 0)) for x, z in ((0.15, m.CH.z + 0.1), (0.1, m.CH.z - 0.08), (0.08, m.SP.z + 0.05))], 0.014, rim, 'chest', n=9, sides=5) for s in (1, -1)]
def buttons(m, pid, n=5, x=0.0, r=0.018): [m.ball((m.front(x, z) or m.CH) + V((0, -0.025, 0)), r, pid, 'chest', g=1, seg=7, rings=5) for z in np.linspace(m.CH.z + 0.06, m.HP.z + 0.16, n)]
def robes(m, pid=CLOTH, sleeve=None, rim=TRIM, w=0.12, z1=0.08, r1=0.44):
    gown_(m, z1, r1, pid=pid); bell(m, sleeve or pid, rim, w)
def orb(m, side='r', r=0.09): c = N.slot(side)(0, 0.1, 0); m.ball(c, r, GLOW, f'hand.{side}', g=1)
def scimitar(m, L=0.95, k=1.0):      # broad and hooked, for a big hand
    hl = m.staff(-0.14, 0.1, 0.026, LEATHER); m.ball(hl(0, -0.16, 0), 0.04, TRIM, 'hand.r'); m.blade(hl, [(-0.13, 0.13, 0.09), (-0.12, 0.12, 0.14)], TRIM, th=0.035); m.blade(hl, [(-0.05 + 0.26 * t * t - 0.05 * t, (0.05 + 0.12 * math.sin(math.pi * min(1, t * 1.05))) * k + 0.26 * t * t - 0.05 * t, 0.14 + (L - 0.14) * t) for t in np.linspace(0, 0.9, 8)] + [(0.24, 0.26, L)], METAL, th=0.024); return hl
def dagger(m, side='r', L=0.5, k=1.0):
    hl = N.slot(side); N.haft(m.bits, hl, -0.12, 0.08, 0.022, LEATHER, f'hand.{side}'); m.blade(hl, [(-0.09, 0.09, 0.07), (-0.08, 0.08, 0.11)], TRIM, side=side, th=0.03); m.blade(hl, [(-0.05 * k * (1 - t ** 3), 0.05 * k * (1 - t ** 3), 0.11 + (L - 0.11) * t) for t in np.linspace(0, 0.98, 6)], METAL, side=side, th=0.02)
def bigmaul(m, k=1.0, y0=-0.35, y1=0.62):
    hl = m.staff(y0, y1, 0.032, WOOD); y = hl(0, 1, 0) - hl(0, 0, 0); x = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.24 * k, y1, 0), x, [(0, 0.0), (0, 0.13 * k), (0.03, 0.15 * k), (0.1 * k, 0.15 * k), (0.13 * k, 0.12 * k), (0.35 * k, 0.12 * k), (0.38 * k, 0.15 * k), (0.45 * k, 0.15 * k), (0.48 * k, 0.13 * k), (0.48 * k, 0.0)], METAL, 'hand.r', 8); ring(m.bits, hl(0, y1, 0), x, 0.12 * k, 0.05, 0.02, TRIM, 'hand.r', sides=8)
def topknot(m, L=0.3, pid=HAIR): m.ball(m.hp(0, 0.06, 0.18), (0.05, 0.05, 0.06), pid, 'head', g=0.4); [m.tg(m.hp(0.01 * i, 0.07, 0.2), (0.35 * math.sin(i * 1.3), 0.35 + 0.3 * math.cos(i * 1.3), 1), L, 0.06, pid, part=m.hair, flat=0.5, rings=6, bend=V((0, 0.3, -1)), bendk=0.8) for i in range(6)]
def beads(m, pid=TRIM, r=0.2): cord(m, [(m.front(x, m.CH.z + z) or m.CH) + V((0, -0.035, 0)) for x, z in ((-r, 0.12), (-r * 0.5, -0.03), (0, -0.08), (r * 0.5, -0.03), (r, 0.12))], 0.02, pid, 'chest', n=13, sides=6)


# ---- Ragefire Chasm to Razorfen Kraul ----
def _(m): robes(m, CLOTH, CUFF, SASH, 0.05); beard(m, 0.34, CREST, 0.06); plates(m, FIN, TRIM, (0.2, 0.22, 0.12), 0.03, 0.2); vest(m, VEST); clasp(m, LEATHER, 0.05, 0.12, METAL); front_panel(m, SASH, 0.05, 0.85); topknot(m, 0.36, CREST); shoes(m, SOLE); [m.tg(m.hp(0, -0.13, -0.2), (0, -0.2, -1), 0.3, 0.05, CREST, part=m.hair)]; hl = mace(m, 0.6, 0.7, spikes=False); m.tg(hl(0, 0.62, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.2, 0.1, METAL, 'hand.r')
man('jergosh', 'orc', 'knight', _, (None, ((50, 16, 10), (104, 40, 26)), ((26, 20, 18), (70, 58, 50)), None), dye=dict(skin=((92, 88, 30), (226, 218, 128)), hair=((30, 8, 48), (110, 50, 150))), CLOTH=edged(((24, 18, 16), (62, 50, 42), (104, 86, 72)), ((80, 14, 8), (150, 44, 26)), 0.13), CUFF=((54, 16, 10), (118, 44, 28)), SASH=((80, 18, 10), (156, 56, 32)), VEST=((60, 14, 8), (140, 46, 30)), FIN=((60, 48, 96), (170, 150, 210)), CREST=((30, 8, 48), (70, 26, 104), (130, 70, 180)), SOLE=((60, 40, 100), (110, 160, 170)), METAL=((40, 46, 40), (150, 160, 140)))

FANG = scroll(((62, 34, 84), (122, 82, 148), (170, 130, 192)), (222, 176, 40)); FANGLEG = scroll(((62, 34, 84), (122, 82, 148), (170, 130, 192)), (222, 176, 40), 6.0, 0.1)
def fang(m, boot=True, w=0.62):      # the Druids of the Fang: violet leathers worked in gold, bare arms, gold-cuffed boots
    bracers(m, CUFF, TRIM, 0.35); m.belt(0.04, 0.08, SASH, th=0.035); [ring(m.bits, m.on(f'lowerleg.{x}', t)[0], m.on(f'lowerleg.{x}', t)[1], m.on(f'lowerleg.{x}', t)[2] + 0.03, 0.05, 0.025, TRIM, f'lowerleg.{x}', sides=13) for s, x in SIDES for t in ((0.15, 0.55) if boot else ())]
    if boot: [m.cuff(f'lowerleg.{x}', 0.12, 0.6, 0.06, 0.03, SOLE, th=0.03) for s, x in SIDES]
FANGS = dict(CUFF=((70, 40, 96), (150, 104, 176)), SASH=((60, 34, 16), (168, 112, 48)), SOLE=scroll(((74, 48, 10), (164, 116, 30), (224, 176, 70)), (70, 40, 20), 12.0, 0.2), barefoot=True, split=0.06)
GOLDEYE = (1.0, 0.86, 0.45)
def _(m): fang(m); laces_ = [m.ball((m.front(0, z) or m.CH) + V((0, -0.02, 0)), (0.06, 0.014, 0.014), TRIM, 'chest', g=1, seg=8, rings=5) for z in np.linspace(m.CH.z, m.SP.z + 0.04, 3)]; hl = m.staff(-0.62, 0.72, 0.034, WOOD, wob=0.05); rings_ = [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.036, 0.05, 0.014, CLOTH, 'hand.r', sides=9) for y in (-0.1, 0.0, 0.1, 0.2)]
man('anacondra', 'nightelf', 'rogue', _, (None, FANG, FANGLEG, None), light=GOLDEYE, dye=dict(hair=((120, 126, 140), (244, 248, 252)), skin=((132, 72, 132), (232, 176, 222))), **FANGS, CLOTH=((10, 80, 70), (60, 180, 150)), WOOD=((90, 60, 26), (188, 140, 78)))
def _(m): fang(m); beard(m, 0.16, HAIR, 0.05); beard(m, 0.24, HAIR, 0.15, False); armlets(m, LEATHER, 0.6); clasp(m, LEATHER, 0.04, 0.1, METAL); [m.ball((m.front(0, z) or m.CH) + V((0, -0.02, 0)), (0.06, 0.014, 0.014), TRIM, 'chest', g=1, seg=8, rings=5) for z in np.linspace(m.CH.z, m.SP.z + 0.04, 3)]; hl = m.staff(-0.2, 0.42, 0.028, WOOD); lathe(m, hl(0, 0.4, 0), hl(0, 1, 0) - hl(0, 0, 0), [(0, 0.03), (0.06, 0.09), (0.18, 0.1), (0.24, 0.0)], TRIM, 'hand.r', 7)
man('cobrahn', 'nightelf', 'knight', _, (None, FANG, FANGLEG, None), light=GOLDEYE, dye=dict(hair=((8, 70, 76), (70, 190, 186)), skin=((142, 66, 100), (244, 170, 196))), **FANGS, HAIR=((4, 54, 60), (16, 112, 116), (80, 190, 186)), LEATHER=((14, 12, 20), (60, 54, 70)))
def _(m): fang(m); topknot(m, 0.26); beard(m, 0.11, HAIR, 0.05); [cord(m, [m.hp(0.12 * s, -0.05, 0.0), m.hp(0.17 * s, -0.12, -0.2), (m.front(0.15 * s, m.CH.z) or m.CH) + V((0, -0.05, 0)), (m.front(0.13 * s, m.SP.z + 0.05) or m.SP) + V((0, -0.05, 0))], lambda t: 0.05 - 0.015 * t, HAIR, 'head' if False else 'chest', n=12, sides=7) for s in (1, -1)]; waraxe(m, 1.15, -0.3, 0.7, True)
man('pythas', 'nightelf', 'knight', _, (None, FANG, scroll(((14, 80, 36), (52, 158, 78), (110, 208, 120)), (118, 60, 150), 5.0, 0.14), None), light=GOLDEYE, dye=dict(hair=((4, 70, 36), (48, 200, 112)), skin=((110, 56, 104), (216, 146, 206))), **FANGS, HAIR=((4, 60, 32), (16, 130, 70), (70, 214, 130)))
def _(m): fang(m, False); plates(m, VEST, TRIM, (0.2, 0.22, 0.11), 0.05, 0.34); crest(m, 0.17, 13, 0.1); beard(m, 0.2, HAIR, 0.08); longhair(m, 0.3, 9); [m.cuff(f'lowerleg.{x}', 0.1, 0.95, 0.03, 0.02, SOLE, th=0.025) for s, x in SIDES]; [m.cuff(f'lowerarm.{x}', 0.0, 0.98, 0.03, 0.02, SOLE, th=0.025) for s, x in SIDES]; hl = waraxe(m, 1.5, -0.5, 0.74)
man('serpentis', 'nightelf', 'knight', _, (None, FANG, FANGLEG, None), light=GOLDEYE, dye=dict(hair=((4, 84, 76), (40, 214, 180)), skin=((66, 74, 112), (172, 180, 214))), **{**FANGS, 'SOLE': banded(((150, 44, 8), (230, 90, 30)), ((8, 90, 40), (50, 180, 90)), 26.0)}, VEST=FANG, HAIR=((4, 74, 66), (16, 150, 128), (80, 226, 196)))

def _(m): straps(m, STRAP); f = m.front(0, m.CH.z - 0.1) or m.CH; m.ball(f + V((0, -0.06, 0)), (0.08, 0.02, 0.07), TRIM, 'chest', g=1); m.ball(f + V((0, -0.07, 0)), (0.05, 0.02, 0.04), STRAP, 'chest', g=0.2); bracers(m, SASH, TRIM, 0.45); clasp(m, STRAP, 0.05, 0.08, CLOTH); [m.ball(bh(f'lowerleg.{x}') + V((0, -0.12, 0.0)), (0.11, 0.05, 0.1), CLOTH, f'lowerleg.{x}', g=0.7) for s, x in SIDES]; scimitar(m, 1.0, 1.1)
man('smite', 'tauren', 'knight', _, (None, None, ((24, 24, 28), (58, 60, 66), (94, 96, 104)), None), dye=dict(skin=((16, 18, 20), (118, 124, 126)), hair=((6, 6, 8), (60, 62, 68))), STRAP=((16, 14, 16), (46, 42, 46), (84, 78, 82)), SASH=((20, 14, 40), (60, 48, 96)), CLOTH=((30, 30, 34), (74, 76, 84), (120, 122, 130)), TRIM=((120, 104, 60), (226, 210, 156)))

def _(m): [m.tg(m.hp(0.012 * s, -0.25, -0.085), (0.95 * s, -0.2, -0.35), 0.13, 0.05, HAIR, part=m.hair, flat=0.6, rings=5, bend=V((0, 0, -1)), bendk=0.6) for s in (1, -1)]; beard(m, 0.09, HAIR, 0.04); buttons(m, TRIM); m.belt(0.03, 0.13, SASH, th=0.04); [m.ball(p + q * 0.045, (0.04, 0.02, 0.04), METAL, 'hips', g=1) for a in (-0.9, -0.45, 0, 0.45, 0.9) for p, q in (m.at(a, m.HP.z + 0.1),) if p]; boots(m, LEATHER, LEATHER, 0.6, 0.06); [m.cuff(f'lowerleg.{x}', 0.18, 0.36, 0.05, 0.06, CUFF, th=0.03) for s, x in SIDES]; bracers(m, CLOTH, CLOTH, 0.6, 0.03); mace(m, 0.5, 1.0, FIN, False); m.ball(N.slot('r')(0, 0.62, 0), 0.06, METAL, 'hand.r', g=1)
man('silverlaine', 'human', 'knight', _, (((130, 134, 142), (226, 228, 230)), ((50, 14, 6), (108, 36, 20), (156, 70, 46)), ((12, 60, 26), (40, 128, 62), (92, 176, 108)), None), bald=True, split=0.13, under=((130, 128, 122), (220, 218, 208)), seam=((120, 84, 30), (220, 180, 100)), HAIR=((90, 88, 86), (160, 158, 154), (222, 220, 214)), dye=dict(hair=((70, 68, 66), (200, 198, 194)), skin=((110, 88, 76), (222, 196, 176))), VEST=((70, 16, 6), (150, 48, 26), (200, 92, 60)), SASH=((30, 24, 44), (84, 74, 104)), LEATHER=((30, 32, 36), (84, 88, 94)), CUFF=((70, 26, 84), (150, 84, 164)), CLOTH=((110, 104, 90), (200, 192, 172)), FIN=((110, 20, 6), (240, 92, 40)))
def _(m): longhair(m, 0.26, 9); beard(m, 0.15, HAIR, 0.11); pads(m, METAL, SASH, (0.24, 0.26, 0.15)); m.belt(0.03, 0.09, SASH, th=0.04); limbs(m, METAL, SASH); shoes(m, METAL, 1.05); tassets(m, METAL, 0.2, (-1.3, 1.3)); collar(m, METAL, 0.17, 0.06, 0.0); sword(m, 0.85, 0.06, 0.13, curve=0.12); shield(m, KITE, METAL, SASH)
STEEL = ((92, 96, 118), (170, 176, 196), (232, 236, 246))
man('springvale', 'human', 'knight', _, (STEEL, STEEL, STEEL, ((60, 62, 80), (150, 154, 176))), dye=dict(hair=((130, 60, 14), (250, 176, 80))), SASH=((22, 30, 92), (66, 80, 168), (130, 144, 220)), HAIR=((110, 48, 10), (196, 104, 32), (250, 180, 90)), METAL=((110, 114, 136), (240, 242, 250)))
def _(m): robes(m, CLOTH, CUFF, TRIM, 0.05); beard(m, 0.12, HAIR, 0.06); plates(m, FIN, METAL, (0.2, 0.23, 0.12), 0.04, 0.26); clasp(m, VEST, 0.06, 0.15, METAL); longhair(m, 0.3, 9); shoes(m, LEATHER); ring(m.bits, m.hp(0, 0.0, 0.06), V((0, 0.05, 1)), 0.158, 0.035, 0.012, LEATHER, 'head', sides=16); bigmaul(m, 0.95, -0.3, 0.52); orb(m, 'l', 0.07)
man('lorgusjett', 'human', 'knight', _, (((18, 20, 26), (60, 64, 74)), ((40, 8, 28), (104, 34, 66), (146, 70, 104)), ((16, 16, 20), (52, 52, 60)), None), glow=(GLOW,), split=0.06, under=((120, 122, 128), (222, 224, 228)), seam=((130, 136, 150), (232, 236, 244)), dye=dict(hair=((14, 14, 18), (70, 72, 82))), CLOTH=edged(((18, 20, 26), (54, 58, 68), (96, 102, 116)), ((130, 136, 150), (226, 230, 238)), 0.16), CUFF=((30, 34, 40), (80, 88, 100)), VEST=((34, 8, 26), (92, 32, 62)), FIN=((26, 28, 34), (84, 90, 100)), TRIM=((130, 136, 150), (232, 236, 244)), HAIR=((10, 10, 14), (38, 38, 46), (90, 92, 104)), LEATHER=((10, 10, 14), (44, 44, 54)), GLOW=((70, 80, 230), (130, 150, 255), (220, 230, 255)))
def _(m): robes(m, CLOTH, CUFF, SASH, 0.05); beard(m, 0.36, CREST, 0.07); [(m.shell(s, x, (0.1, 0, 0.08), (0.27, 0.27, 0.19), FIN, 0.35, 0.6, bone='chest'), m.shell(s, x, (0.11, -0.05, 0.12), (0.2, 0.24, 0.16), SASH, 0.35, 0.8, bone='chest'), [m.tg(bh(f'upperarm.{x}') + V((0.12 * s, 0.17 * j, 0.14)), (0.8 * s, 0.5 * j, 0.9), 0.34, 0.12, FIN, 'chest', flat=0.35, rings=6, bend=V((0, 0, 1)), bendk=0.5) for j in (-1, 0, 1)]) for s, x in SIDES]; clasp(m, VEST, 0.05, 0.13, TRIM); front_panel(m, SASH, 0.04, 0.8); topknot(m, 0.2); orb(m, 'r', 0.08); orb(m, 'l', 0.08); m.staff(-0.7, 0.5, 0.028, LEATHER)
man('kelris', 'orc', 'knight', _, (None, ((50, 8, 28), (108, 28, 60)), ((40, 28, 20), (86, 66, 50)), None), split=0.07, under=((170, 180, 200), (244, 248, 255)), CREST=((22, 6, 40), (60, 30, 100), (120, 70, 170)), glow=(GLOW,), dye=dict(skin=((54, 62, 28), (150, 160, 92)), hair=((22, 6, 40), (96, 50, 140))), CLOTH=edged(((34, 22, 16), (76, 56, 40), (118, 92, 70)), ((110, 12, 60), (210, 50, 130)), 0.14), CUFF=((54, 8, 28), (122, 28, 66)), VEST=((58, 8, 30), (128, 28, 70)), FIN=((50, 74, 72), (116, 160, 148), (176, 210, 196)), SASH=((120, 50, 130), (226, 140, 230)), GLOW=((40, 200, 170), (120, 250, 220), (230, 255, 250)))

def _(m): straps(m, STRAP); clasp(m, STRAP, 0.04, 0.14, TRIM); shorts(m, SASH, 0.52, 0.27); bracers(m, STRAP, METAL, 0.25); topknot(m, 0.24, CREST); [m.shell(1 if x == 'l' else -1, x, (0.08, 0, 0.08), (0.24, 0.25, 0.17), LEATHER, 0.35, 0.6, bone='chest') for x in ('r',)]; ring(m.bits, bh('upperarm.r') + V((-0.12, 0, 0.1)), V((-0.7, 0, 1)), 0.235, 0.05, 0.025, WOOD, 'chest', sides=14); dagger(m, 'r', 0.55, 1.2); dagger(m, 'l', 0.55, 1.2)
man('targorr', 'orc', 'knight', _, dye=dict(skin=((26, 30, 34), (102, 108, 114)), hair=((8, 8, 10), (50, 50, 56))), bare=True, barefoot=True, STRAP=((44, 26, 14), (104, 68, 42), (156, 112, 78)), LEATHER=((46, 28, 14), (98, 64, 38), (146, 106, 70)), TRIM=((90, 58, 30), (190, 140, 80)), SASH=scroll(((46, 24, 50), (94, 60, 96)), (190, 150, 60), 11.0, 0.2), CREST=((6, 6, 8), (26, 26, 30), (64, 64, 72)))
def _(m): topknot(m, 0.16); m.belt(0.02, 0.13, STRAP, th=0.045); [m.ball(p + q * 0.05, (0.022, 0.018, 0.022), METAL, 'hips', g=1, seg=7, rings=5) for a in np.linspace(-1.5, 1.5, 9) for p, q in (m.at(a, m.HP.z + 0.09),) if p]; bracers(m, CLOTH, None, 0.2, 0.05); [furry(m, f'lowerarm.{x}', t, 0.1, 10, 0.07, 0.6) for s, x in SIDES for t in (0.18, 0.75)]; boots(m, SOLE, CLOTH, 0.7, 0.06, SOLE); [furry(m, f'lowerleg.{x}', t, 0.13, 11, 0.08, 0.6) for s, x in SIDES for t in (0.2, 0.62)]; [furry(m, f'upperarm.{x}', 0.12, 0.16, 11, 0.09) for s, x in SIDES]; hammer(m, 0.9); shield(m, ROUND(0.36), SHIELD, METAL)
man('deepfury', 'dwarf', 'knight', _, (None, ((36, 26, 30), (86, 68, 72)), ((38, 24, 28), (92, 66, 72)), None), dye=dict(skin=((44, 46, 62), (138, 142, 164)), hair=((8, 8, 18), (62, 64, 96))), VEST=((36, 24, 28), (84, 62, 66), (128, 102, 106)), CLOTH=((40, 46, 14), (96, 106, 36), (150, 158, 76)), SOLE=((20, 50, 14), (58, 108, 38)), FUR=((110, 118, 130), (196, 204, 212), (246, 250, 252)), HAIR=((8, 8, 18), (26, 28, 50), (70, 74, 108)), SHIELD=((70, 46, 22), (136, 98, 56), (186, 146, 96)), METAL=((90, 96, 112), (226, 232, 244)))
def _(m): longhair(m, 0.3, 10); cord(m, [(m.front(0, z) or m.CH) + V((0, -0.04, 0)) for z in np.linspace(m.CH.z + 0.1, m.HP.z + 0.14, 5)], 0.022, TRIM, 'chest', n=9, sides=5); [buttons(m, TRIM, 4, 0.09 * s, 0.014) for s in (1, -1)]; collar(m, VEST, 0.16, 0.1, 0.02); m.belt(0.03, 0.1, SASH, th=0.045); f = m.front(0, m.HP.z + 0.08) or m.HP; m.ball(f + V((0, -0.055, 0)), (0.075, 0.025, 0.055), TRIM, 'hips', g=1); m.ball(f + V((0, -0.07, 0)), (0.045, 0.02, 0.035), FIN, 'hips', g=0.6); bracers(m, CUFF, TRIM, 0.72, 0.03); boots(m, SOLE, LEATHER, 0.62, 0.06, SOLE); dagger(m, 'r', 0.5, 1.5)
man('dextren', 'human', 'knight', _, (((22, 16, 16), (60, 46, 44)), ((38, 14, 12), (88, 42, 34), (130, 72, 60)), ((32, 30, 22), (84, 78, 62), (120, 112, 92)), None), dye=dict(hair=((8, 8, 12), (66, 68, 80)), skin=((140, 116, 110), (250, 226, 216))), VEST=((38, 14, 12), (92, 42, 34), (136, 74, 62)), CUFF=((26, 16, 16), (66, 48, 46)), SASH=((18, 26, 40), (56, 74, 100)), LEATHER=((54, 36, 14), (122, 86, 40), (166, 126, 72)), SOLE=((52, 22, 10), (124, 62, 34), (172, 100, 62)), FIN=((110, 20, 20), (220, 90, 80)), HAIR=((6, 6, 10), (28, 28, 36), (76, 78, 92)))

def _(m):
    jacket(m, VEST); [m.ball((m.front(0.02 * (-1) ** i, z) or m.CH) + V((0, -0.02, 0)), (0.05, 0.012, 0.012), CORD, 'chest', g=1, seg=8, rings=5) for i, z in enumerate(np.linspace(m.CH.z + 0.04, m.SP.z + 0.1, 3))]
    m.belt(0.03, 0.14, SASH, th=0.045); m.ball((m.front(0, m.HP.z + 0.1) or m.HP) + V((0, -0.06, 0)), (0.09, 0.03, 0.075), METAL, 'hips', g=1); m.ball((m.front(0, m.HP.z + 0.1) or m.HP) + V((0, -0.085, 0)), (0.05, 0.02, 0.04), SASH, 'hips', g=0.3); [m.ball(p + q * 0.05, (0.03, 0.02, 0.03), TRIM, 'hips', g=1) for a in (-1.2, -0.75, 0.75, 1.2) for p, q in (m.at(a, m.HP.z + 0.1),) if p]
    bracers(m, VEST, None, 0.55, 0.03); boots(m, SOLE, SOLE, 0.6, 0.08, SOLE); [m.cuff(f'lowerleg.{x}', 0.1, 0.3, 0.06, 0.1, CUFF, th=0.03) for s, x in SIDES]
    lathe(m, m.hp(0, 0.02, 0.115), V((0, 0.05, 1)), [(0, 0.17), (0.02, 0.185), (0.1, 0.17), (0.16, 0.11), (0.18, 0.0)], CREST, 'head', 18)      # a cocked hat, its brim turned up and white-edged
    for i in range(24):
        a, b_ = (math.tau * k / 24 for k in (i, i + 1)); P = [(m.hp(math.sin(q) * r * (1 + 0.32 * abs(math.sin(q)) ** 3), 0.02 - math.cos(q) * r, z + 0.055 * abs(math.sin(q)) + (0.05 if r > 0.2 else 0) * math.cos(q) ** 2)) for q in (a, b_) for r, z in ((0.17, 0.125), (0.245, 0.19))]; m.bits.add([P[0], P[1], P[3], P[2]] + [q + V((0, 0, 0.014)) for q in (P[0], P[1], P[3], P[2])], [(3, 2, 1, 0), (4, 5, 6, 7)], CREST, 0.5, 'head')
    cord(m, [m.hp(math.sin(q) * 0.245 * (1 + 0.32 * abs(math.sin(q)) ** 3), 0.02 - math.cos(q) * 0.245, 0.19 + 0.055 * abs(math.sin(q)) + 0.05 * math.cos(q) ** 2) for q in np.linspace(0, math.tau, 19)], 0.014, FIN, 'head', n=37, sides=6)
    m.ball(m.hp(0, -0.2, 0.185), (0.04, 0.02, 0.036), FIN, 'head', g=1); m.ball(m.hp(0, -0.205, 0.15), (0.024, 0.016, 0.016), FIN, 'head', g=1); [m.ball(m.hp(0.015 * s, -0.218, 0.185), 0.011, CREST, 'head', g=0) for s in (1, -1)]; [m.tg(m.hp(-0.06 * s, -0.2, 0.135), (s, 0, 0.45), 0.13, 0.018, FIN, 'head', rings=4) for s in (1, -1)]
    scimitar(m, 0.8, 0.8)
man('greenskin', 'goblin', 'knight', _, (((60, 14, 4), (170, 54, 18), (214, 96, 46)), ((60, 14, 4), (170, 54, 18), (214, 96, 46)), ((44, 46, 52), (108, 110, 116), (150, 152, 158)), None), split=0.1, dye=dict(skin=((40, 60, 14), (128, 150, 52))), VEST=((60, 14, 4), (170, 54, 18), (214, 96, 46)), SASH=((6, 34, 96), (32, 100, 186), (90, 160, 230)), CREST=((12, 14, 40), (38, 42, 88), (76, 82, 134)), FIN=((176, 176, 184), (250, 250, 252)), SOLE=((14, 14, 16), (44, 44, 48), (84, 84, 90)), CUFF=((36, 36, 42), (190, 192, 200)), CORD=((140, 110, 60), (220, 190, 120)))


# ---- The Scarlet Monastery to the Sunken Temple ----
CRIMSON = ((60, 8, 22), (132, 28, 48), (190, 70, 88)); SCARLET = ((92, 8, 10), (190, 24, 24), (240, 84, 66))
def upto(cl, bone='lowerarm.l', d=0.0):      # sleeves to the elbow, his own arm below
    return lambda b: np.where(b.ax < bh(bone).x + d, cloth(b, cl), flesh(b))
def crusade(m, plate=False):      # the Crusade's white tabard edged in gold, its flame on the breast; bound wrists and a red belt
    tabard(m, CLOTH, 0.62, 0.25); flamecrest(m, 0.25); clasp(m, SASH, 0.03, 0.12)
    if plate: return
    for s, x in SIDES: rings(m, f'upperarm.{x}', (0.35, 0.62), 0.03, 0.12, 0.035, VEST, 13); rings(m, f'upperarm.{x}', (0.9,), 0.03, 0.05, 0.025, STRAP, 13); rings(m, f'lowerarm.{x}', (0.45, 0.58), 0.02, 0.05, 0.02, FUR, 13); m.cuff(f'lowerarm.{x}', 0.66, 1.05, 0.025, 0.03, SASH, th=0.03)
    [m.cuff(f'lowerleg.{x}', -0.1, 0.8, 0.03, 0.03, SOLE, th=0.03) for s, x in SIDES]; [rings(m, f'lowerleg.{x}', (0.15, 0.45, 0.75), 0.035, 0.1, 0.03, SOLE, 13) for s, x in SIDES]; shoes(m, SOLE)
MONK = dict(CLOTH=lambda b: tabardcloth(b, b.man), TUNIC=FL, VEST=CRIMSON, SASH=((80, 12, 12), (170, 36, 30), (226, 98, 78)), SOLE=((52, 6, 16), (112, 20, 34), (164, 56, 66)), FUR=((130, 120, 118), (206, 196, 190), (244, 238, 232)), last=bib)
def _(m): crusade(m); hoodcap(m, FEATHER); m.belt(0.0, 0.01, SASH); mace(m, 0.62, 0.9)
man('vishas', 'human', 'knight', _, (upto(CRIMSON), CRIMSON, CRIMSON, None), dye=dict(skin=((58, 34, 24), (150, 100, 72)), hair=((14, 10, 10), (50, 40, 38))), **MONK, FEATHER=((50, 4, 10), (120, 16, 22), (172, 50, 50)), bald=True)
def _(m):
    crusade(m); beard(m, 0.15, HAIR, 0.05, False); brows(m); [m.tg(m.hp(0.142 * math.sin(a), 0.02 - 0.142 * math.cos(a), 0.05), (0.25 * math.sin(a), 0.25, -1), 0.17, 0.05, HAIR, part=m.hair, flat=0.4, rings=5) for a in np.linspace(1.35, math.tau - 1.35, 11)]      # (bald on top, a fringe from ear to ear)
    hl = m.staff(-0.55, 0.75, 0.026, WOOD); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.06, 0.014, STRAP, 'hand.r', sides=9) for y in (-0.5, -0.1, 0.1, 0.7)]
man('loksey', 'human', 'knight', _, (upto(CRIMSON), CRIMSON, CRIMSON, None), dye=dict(hair=((44, 28, 18), (120, 88, 62))), bald=True, **MONK, HAIR=((40, 26, 16), (92, 64, 42), (142, 108, 78)))
def _(m):
    gown_(m, 0.1, 0.46, pid=VEST, w=0.05); tabard(m, CLOTH, 0.02, 0.25); flamecrest(m, 0.22); clasp(m, SASH, 0.04, 0.12, TRIM); front_panel(m, CUFF, 0.17, 0.95); [m.cuff(f'upperarm.{x}', -0.05, 0.95, 0.03, 0.06, VEST, th=0.03) for s, x in SIDES]; [rings(m, f'lowerarm.{x}', (0.72, 0.84, 0.95), 0.02, 0.05, 0.02, p, 11) for s, x in SIDES for p in (SASH,)]
    lathe(m, m.hp(0, 0.03, 0.1), V((0, 0.06, 1)), [(0, 0.17), (0.02, 0.185), (0.1, 0.18), (0.12, 0.17), (0.34, 0.2), (0.36, 0.19), (0.36, 0.0)], CREST, 'head', 18); [ring(m.bits, m.hp(0, 0.03 + z * 0.06, z), V((0, 0.06, 1)), r, 0.04, 0.02, TRIM, 'head', sides=18) for z, r in ((0.13, 0.187), (0.42, 0.2))]      # his tall cap, banded in gold
    N.panel(m.bits, [m.hp(0, -0.17, 0.2), m.hp(0, -0.19, 0.42)], 0.06, 0.02, TRIM, 'head')
man('fairbanks', 'deathless', 'mage', _, (None, SCARLET, None, None), dye=dict(skin=((84, 92, 70), (212, 214, 184)), hair=((20, 16, 14), (60, 52, 46))), **{**MONK, 'VEST': ((56, 6, 30), (116, 20, 56), (168, 56, 92)), 'SASH': ((60, 40, 30), (130, 98, 70), (190, 156, 116))}, CUFF=((40, 4, 4), (92, 14, 12), (136, 40, 34)), CREST=((80, 6, 10), (156, 18, 26), (214, 70, 66)), light=(0.95, 0.9, 0.3), barefoot=True, bald=True, keep=())
def _(m):
    crusade(m, True); longhair(m, 0.28, 10); beard(m, 0.13, HAIR, 0.08); beard(m, 0.13, HAIR, 0.1, False); ring(m.bits, m.hp(0, 0.0, 0.085), V((0, 0.05, 1)), 0.162, 0.07, 0.016, FIN, 'head', sides=16)
    for s, x in SIDES:      # tall red wings of plate on the shoulders, gold along their edges
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.05), (0.23, 0.25, 0.13), FIN, 0.35, 0.6, bone='chest'); slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.13, 0.08), (0.3, -0.06), (0.36, 0.06), (0.14, 0.2), (-0.02, 0.46), (-0.1, 0.36))][::s], u.y - 0.11, u.y + 0.11, FIN, 'chest', 0.85); cord(m, [u + V((a * s, 0, c)) for a, c in ((0.36, 0.06), (0.14, 0.2), (-0.02, 0.46))], 0.022, TRIM, 'chest', n=9, sides=5)
        m.cuff(f'lowerarm.{x}', 0.2, 0.95, 0.05, 0.03, FIN, th=0.03); m.cuff(f'lowerarm.{x}', 0.12, 0.34, 0.13, 0.05, FIN, th=0.03); rings(m, f'lowerarm.{x}', (0.13, 0.9), 0.05, 0.05, 0.022, TRIM, 13); m.cuff(f'upperleg.{x}', 0.72, 1.05, 0.05, 0.08, FIN, th=0.03); m.cuff(f'lowerleg.{x}', -0.05, 0.95, 0.045, 0.045, SOLE, th=0.03); rings(m, f'lowerleg.{x}', (0.0, 0.9), 0.05, 0.05, 0.024, TRIM, 13)
    shoes(m, FIN, 1.05); bigmaul(m, 1.0)
man('mograine', 'human', 'knight', _, (((110, 74, 40), (196, 150, 98), (240, 206, 152)), SCARLET, ((96, 64, 34), (178, 134, 84), (226, 188, 134)), SCARLET), dye=dict(hair=((110, 44, 10), (232, 150, 66))), **{**MONK, 'SOLE': scroll(SCARLET, (240, 170, 80), 12.0, 0.2)}, FIN=SCARLET, HAIR=((92, 38, 10), (178, 92, 34), (238, 164, 84)))
RUNED = scroll(((30, 18, 10), (74, 48, 30), (116, 82, 54)), (206, 142, 56), 12.0, 0.11)
def _(m):
    robes(m, CLOTH, VEST, TRIM, 0.03, 0.1, 0.42); front_panel(m, FIN, 0.12, 0.85); beard(m, 0.17, HAIR, 0.14); vest(m, VEST); clasp(m, SASH, 0.05, 0.13, TRIM); shoes(m, SOLE, 1.05)
    for s, x in SIDES:      # broad leather shoulders, a horn of copper curling up at the neck
        pauldron(m, s, x, VEST, TRIM, 0.8); u = bh(f'upperarm.{x}'); m.tg(u + V((-0.02 * s, 0, 0.2)), (-0.15 * s, 0, 1), 0.42, 0.16, SOLE, 'chest', flat=0.4, rings=6, bend=V((0.25 * s, 0, 1)), bendk=0.5); m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.04, 0.05, FIN, th=0.03)
    hammer(m, 1.05)
man('galgann', 'dwarf', 'knight', _, (None, RUNED, ((26, 16, 12), (60, 42, 32), (96, 70, 54)), ((60, 26, 18), (132, 66, 44), (186, 110, 76))), bald=True, light=(1.0, 0.3, 0.1), dye=dict(skin=((30, 32, 38), (122, 126, 136)), hair=((130, 30, 4), (255, 130, 40))), split=0.05, CLOTH=edged(((30, 18, 14), (62, 42, 32), (98, 72, 56)), ((150, 80, 20), (230, 156, 70)), 0.2), VEST=RUNED, FIN=((76, 14, 6), (160, 44, 22), (214, 90, 54)), SASH=RUNED, SOLE=((60, 32, 14), (146, 86, 40), (210, 146, 82)), HAIR=((120, 26, 4), (222, 74, 14), (255, 150, 60)))

# Zul'Farrak's and the Atal'ai's: lean and barefoot, a fan of hair up from the brow and a ruff of it round the jaw.
def ruff(m, L=0.24): [m.tg(m.hp(0.125 * s, -0.05 + 0.05 * j, -0.05 - 0.035 * i), (0.9 * s, -0.25 + 0.3 * j, -0.35 - 0.35 * i), L * (1 - 0.12 * i), 0.07, HAIR, part=m.hair, flat=0.45, rings=5, bend=V((0, 0, -1)), bendk=0.5) for s in (1, -1) for i in range(3) for j in (0, 1)]
def leafcrest(m, L=0.46): crest(m, L, 13, 0.1); ruff(m)
def bones(m, pid=BONE, n=4, w=0.13): [m.tg((m.front(w * s, m.CH.z + 0.08 - 0.07 * i) or m.CH) + V((0, -0.03, 0)), (-1 * s, -0.1, -0.25), w * 0.95, 0.03, pid, 'chest', rings=5, sides=6) for i in range(n) for s in (1, -1)]      # ribs of bone laced across the breast
def grid(base, gold, k=30.0): return lambda b: mix(cloth(b, base), cloth(b, gold), np.maximum(ss(0.82, 0.95, np.abs(np.sin(b.x * k * 0.55))), ss(0.82, 0.95, np.abs(np.sin(b.z * k * 0.5)))))
def draped(cl, straw=((52, 40, 24), (126, 104, 66), (196, 172, 120))):      # a drape drawn back from the front on an underskirt of straw
    def fn(b): d = b.man.HP.z + 0.1 - b.z; st = cloth(b, straw) * (0.72 + 0.38 * ss(-0.3, 0.8, np.sin(np.arctan2(b.x, -b.y) * 60))); return np.where(((b.y < 0) & (b.ax < 0.05 + 0.34 * d)) | (b.z < 0.4), st, cloth(b, cl))
    return fn
def skirted(m, straw=True, panel=True):
    gown_(m, 0.24, 0.42, w=0.05, r0=0.25); shoes2(m)
    if straw: fringe(m, FUR, 0.4, 30, 0.28, w=0.07)
    if panel: front_panel(m, CREST, 0.12, 0.5, taper=-0.25)
STRAW = dict(FUR=((50, 38, 24), (120, 98, 62), (190, 166, 116)), CREST=((74, 60, 34), (152, 134, 88), (220, 206, 156)))
def _(m):
    leafcrest(m); bones(m); clasp(m, STRAP, 0.04, 0.09, BONE); [cord(m, [m.HD + V((0.1 * s, -0.1, -0.03)), (m.front(0.14 * s, m.CH.z) or m.CH) + V((0, -0.03, 0)), (m.front(0.13 * s, m.SP.z + 0.05) or m.SP) + V((0, -0.03, 0))], 0.03, STRAP, 'chest', n=9, sides=6) for s in (1, -1)]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.1, 0.9, 0.05, 0.05, CUFF, th=0.03); furry(m, f'lowerarm.{x}', 0.1, 0.12, 12, 0.08, 0.7); [rings(m, f'lowerarm.{x}', (t,), 0.055, 0.05, 0.02, BONE, 11) for t in (0.35, 0.6, 0.85)]; m.cuff(f'lowerleg.{x}', 0.35, 0.95, 0.04, 0.05, CUFF, th=0.03); furry(m, f'lowerleg.{x}', 0.22, 0.17, 13, 0.1, 0.6); [rings(m, f'lowerleg.{x}', (t,), 0.055, 0.05, 0.02, BONE, 11) for t in (0.55, 0.85)]
    stave(m, -0.6, 0.7, 0.032, WOOD); hl = N.slot('r'); m.ball(hl(0, 0.72, 0), (0.075, 0.08, 0.09), BONE, 'hand.r', g=0.7); [m.tg(hl(0.03 * j, 0.66, 0), hl(0.6 * j, -0.5, 0.2) - hl(0, 0, 0), 0.24, 0.06, HAIR, 'hand.r', flat=0.4, rings=4) for j in (-1, 0, 1)]
man('antusul', 'troll', 'knight', _, (None, None, lambda b: np.where(b.z < 0.62, flesh(b), cloth(b, ((40, 26, 8), (96, 72, 26), (146, 120, 60)))), None), barefoot=True, bare=True, dye=dict(skin=((92, 60, 60), (222, 186, 170)), hair=((140, 36, 4), (255, 130, 40))), HAIR=((150, 40, 6), (226, 90, 20), (255, 164, 70)), STRAP=((30, 24, 18), (72, 60, 46), (118, 102, 80)), CUFF=((28, 24, 20), (66, 58, 48), (112, 100, 84)), FUR=((90, 60, 34), (170, 126, 80), (226, 188, 136)), BONE=((130, 122, 100), (216, 210, 186), (250, 246, 230)))
SCALY = grid(((96, 40, 8), (190, 98, 26), (236, 154, 66)), ((60, 22, 4), (120, 52, 14)))
def _(m):
    leafcrest(m); vest(m, SCALES); m.belt(0.03, 0.12, SASH, th=0.035)
    for s, x in SIDES:      # shoulders of orange scale, a toothed rim standing out from them
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.07), (0.23, 0.24, 0.13), SCALES, 0.35, 0.6, bone='chest'); [m.tg(u + V(((0.16 - 0.03 * abs(j)) * s, 0.1 * j, 0.05)), (1 * s, 0.35 * j, 0.12), 0.27 - 0.03 * abs(j), 0.11, FIN, 'chest', flat=0.35, rings=5) for j in (-2, -1, 0, 1, 2)]
        m.cuff(f'lowerarm.{x}', 0.25, 1.05, 0.03, 0.05, CUFF, th=0.03); rings(m, f'lowerarm.{x}', (0.28, 0.6, 0.98), 0.045, 0.05, 0.022, SOLE, 13); rings(m, f'lowerleg.{x}', (0.55,), 0.02, 0.09, 0.025, SOLE, 13)
    waraxe(m, 0.95, -0.25, 0.6)
ORANGES = banded(((96, 38, 6), (196, 92, 22), (238, 146, 62)), ((10, 90, 44), (44, 176, 98)), 13.0, 0.55)
man('theka', 'troll', 'knight', _, (None, SCALY, lambda b: np.where(b.z < 0.3, flesh(b), cloth(b, ORANGES)), None), split=0.07, barefoot=True, bare=True, dye=dict(skin=((86, 74, 82), (214, 200, 204)), hair=((40, 96, 6), (176, 232, 60))), HAIR=((36, 90, 6), (96, 168, 24), (184, 236, 80)), SCALES=SCALY, SASH=((60, 24, 6), (130, 60, 20), (180, 100, 46)), FIN=((140, 64, 8), (236, 142, 34), (255, 204, 100)), CUFF=((96, 38, 6), (196, 92, 22), (238, 146, 62)), SOLE=((8, 80, 38), (36, 158, 86), (100, 214, 140)))
def _(m):
    skullmask(m, HAIR, 0.0); ruff(m, 0.26); vest(m, VEST); bones(m, BONE, 3, 0.1); robes_ = gown_(m, 0.12, 0.46, w=0.04, r0=0.25); shoes2(m); m.belt(0.04, 0.12, SASH, th=0.04); front_panel(m, FIN, 0.36, 0.9, taper=-0.15, tip=0.12)
    for s, x in SIDES: pauldron(m, s, x, WOOD, STRAP, 0.95); u = bh(f'upperarm.{x}'); [m.tg(u + V((0.34 * s, 0.07 * j, 0.0)), (0.5 * s, 0.2 * j, -1), 0.24, 0.06, FUR, 'chest', flat=0.35, rings=5) for j in (-1, 0, 1)]; m.cuff(f'lowerarm.{x}', 0.3, 0.9, 0.03, 0.03, CUFF, th=0.025); rings(m, f'lowerarm.{x}', (0.32, 0.6, 0.88), 0.035, 0.04, 0.02, TRIM, 12)
    stave(m, -0.7, 0.6, 0.032, WOOD); hl = N.slot('r'); m.ball(hl(0, 0.68, 0), (0.09, 0.09, 0.11), BONE, 'hand.r', g=0.7); [m.ball(hl(0.035 * s, 0.7, 0.075), (0.02, 0.02, 0.02), MOUTH, 'hand.r', g=0) for s in (1, -1)]; [m.tg(hl(0.02 * j, 0.62, 0), hl(0.5 * j, -0.6, 0.1) - hl(0, 0, 0), 0.26, 0.06, FUR, 'hand.r', flat=0.4, rings=4) for j in (-1, 0, 1)]
def masked(b): m = b.man; z = b.z - m.HP.z + 0.42; r = np.hypot(b.x * 1.25, z); return mix(cloth(b, ((96, 16, 6), (204, 58, 26), (240, 116, 70))), cloth(b, ((40, 12, 8), (92, 34, 24))), ss(0.25, 0.7, np.sin(r * 46 + 1.5 * np.cos(np.arctan2(b.x, z) * 4))) * ss(0.24, 0.2, r))
man('zumrah', 'troll', 'knight', _, (None, None, None, None), barefoot=True, bare=True, dye=dict(skin=((78, 78, 84), (206, 206, 204)), hair=((0, 80, 52), (40, 206, 140))), HAIR=((0, 76, 50), (16, 146, 100), (80, 220, 166)), CLOTH=((26, 10, 8), (62, 28, 22), (96, 50, 40)), FIN=masked, VEST=((60, 34, 16), (128, 82, 46), (180, 128, 80)), SASH=((16, 18, 24), (46, 50, 62), (84, 90, 104)), CUFF=((22, 18, 30), (58, 50, 70), (100, 90, 114)), STRAP=((44, 28, 16), (94, 64, 40), (140, 104, 70)), WOOD=((82, 56, 30), (160, 120, 74), (212, 174, 122)), FUR=((90, 92, 100), (190, 194, 200), (244, 246, 248)), BONE2=((150, 140, 116), (226, 220, 200), (252, 250, 240)), LEATHER=((36, 24, 16), (78, 54, 36), (120, 90, 64)))
def _(m):
    crest(m, 0.42, 12, 0.08); ring(m.bits, m.hp(0, 0.0, 0.1), V((0, 0.05, 1)), 0.165, 0.055, 0.02, TRIM, 'head', sides=16); m.ball(m.hp(0, -0.17, 0.1), (0.035, 0.02, 0.03), GLOW, 'head', g=1); vest(m, STRAP); m.shell(1, 'l', (0, 0, -9), (0.01, 0.01, 0.01), VEST) if 0 else None; m.belt(0.03, 0.09, TRIM, th=0.035); m.ball((m.front(0, m.SP.z + 0.08) or m.SP) + V((0, -0.03, 0)), (0.06, 0.02, 0.055), CREST, 'chest', g=0.8)
    for s, x in SIDES:      # shoulders thick with blue-black feathers behind a gilt band, plate to the knee, feathered boots of orange hide
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.07), (0.21, 0.24, 0.13), VEST, 0.35, 0.6, bone='chest'); ring(m.bits, u + V((0.05 * s, 0, 0.1)), V((1 * s, 0, 0.5)), 0.2, 0.06, 0.03, TRIM, 'chest', sides=16); [m.tg(u + V((0.12 * s, 0.17 * math.sin(a), 0.07 + 0.13 * math.cos(a))), (0.9 * s, 0.8 * math.sin(a), 0.6 * math.cos(a) - 0.1), 0.3, 0.1, FUR, 'chest', flat=0.35, rings=5, bend=V((0, 0, -1)), bendk=0.4) for a in np.linspace(-1.9, 1.9, 9)]
        m.cuff(f'lowerarm.{x}', 0.15, 1.02, 0.07, 0.04, VEST, th=0.03); rings(m, f'lowerarm.{x}', (0.17, 0.95), 0.06, 0.04, 0.02, METAL, 13); furry(m, f'lowerleg.{x}', 0.15, 0.2, 12, 0.09, 0.8); m.cuff(f'lowerleg.{x}', 0.2, 0.95, 0.05, 0.05, SOLE, th=0.03)
    sword(m, 0.9, 0.07, 0.13, curve=0.22)
NIGHT = lambda b: MT(b, (24, 30, 44), (150, 168, 196))
man('nekrum', 'troll', 'knight', _, (None, NIGHT, NIGHT, NIGHT), barefoot=True, bare=True, dye=dict(skin=((82, 84, 70), (212, 208, 182)), hair=((10, 14, 50), (70, 88, 170))), HAIR=((10, 14, 46), (32, 44, 104), (84, 100, 176)), VEST=NIGHT, STRAP=((20, 24, 36), (54, 62, 82), (100, 112, 138)), FUR=((8, 14, 34), (28, 42, 82), (72, 94, 146)), SOLE=((86, 44, 10), (178, 106, 32), (226, 158, 74)), TRIM=((120, 62, 16), (238, 170, 80)), CREST=((110, 40, 40), (210, 120, 110)), GLOW=((20, 90, 130), (60, 170, 210), (170, 240, 255)))
GREENS = grid(((70, 80, 28), (146, 156, 72), (200, 206, 124)), ((38, 48, 14), (84, 96, 36)))
def _(m):
    leafcrest(m); beard(m, 0.13, SOLE, 0.05); vest(m, SCALES); skirted(m); m.belt(0.06, 0.1, SASH, th=0.035); m.ball((m.front(0, m.HP.z + 0.13) or m.HP) + V((0, -0.05, 0)), (0.07, 0.025, 0.05), FIN, 'hips', g=1)
    for s, x in SIDES: u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.06), (0.22, 0.24, 0.13), CREST, 0.35, 0.6, bone='chest'); [m.tg(u + V(((0.02 + 0.12 * i) * s, 0, 0.16 - 0.05 * i)), ((0.3 + 0.5 * i) * s, 0, 1), 0.3, 0.12, CREST, 'chest', flat=0.45, rings=6, bend=V((-0.4 * s, 0, 1)), bendk=0.6) for i in range(3)]; rings(m, f'upperarm.{x}', (0.6, 0.78, 0.95), 0.012, 0.06, 0.018, STRAP, 12); m.cuff(f'lowerarm.{x}', 0.4, 0.95, 0.03, 0.03, CREST, th=0.025); rings(m, f'lowerarm.{x}', (0.42, 0.7, 0.92), 0.035, 0.04, 0.02, SASH, 12)
    stave(m, -0.7, 0.55, 0.03, WOOD); hl = N.slot('r'); m.ball(hl(0, 0.63, 0), (0.09, 0.09, 0.11), BONE, 'hand.r', g=0.7); [m.ball(hl(0.035 * s, 0.65, 0.075), 0.022, GLOW, 'hand.r', g=0) for s in (1, -1)]; [m.tg(hl(0.07 * s, 0.68, 0), hl(0.8 * s, 0.6, 0) - hl(0, 0, 0), 0.2, 0.045, BONE, 'hand.r', rings=6) for s in (1, -1)]
man('sezzziz', 'troll', 'knight', _, (None, GREENS, None, None), split=0.07, barefoot=True, bare=True, glow=(GLOW,), dye=dict(skin=((92, 74, 80), (222, 200, 196)), hair=((40, 96, 6), (176, 232, 60))), HAIR=((36, 90, 6), (96, 168, 24), (184, 236, 80)), CLOTH=draped(((8, 60, 30), (36, 122, 72), (94, 180, 122))), SCALES=GREENS, SASH=((62, 34, 14), (132, 82, 38), (186, 130, 74)), FIN=((110, 44, 10), (206, 108, 40), (246, 170, 96)), SOLE=((4, 40, 50), (16, 92, 106), (70, 150, 160)), **STRAW, GLOW=((40, 160, 60), (120, 240, 120), (220, 255, 210)))
VELVET = scroll(((26, 20, 48), (62, 54, 98), (104, 96, 146)), (70, 140, 140), 11.0, 0.13)
def _(m):
    longhair(m, 0.42, 11); ring(m.bits, m.hp(0, 0.0, 0.1), V((0, 0.05, 1)), 0.16, 0.05, 0.018, TRIM, 'head', sides=16); [m.tg(m.hp(0.03 * j, 0.0, 0.17), (0.35 * j, 0.15, 1), 0.2, 0.08, HAIR, part=m.hair, flat=0.5, rings=5) for j in (-1, 0, 1)]; skirted(m); m.belt(0.06, 0.08, SASH, th=0.03); [m.cuff(f'lowerarm.{x}', 0.35, 0.95, 0.02, 0.025, CUFF, th=0.022) for s, x in SIDES]; [rings(m, f'upperarm.{x}', (0.3,), 0.02, 0.1, 0.025, CUFF, 12) for s, x in SIDES]
    stave(m, -0.7, 0.6, 0.028, WOOD); hl = N.slot('r'); m.ball(hl(0, 0.68, 0), 0.075, GLOW, 'hand.r', g=1); [m.tg(hl(0.06 * s, 0.58, 0), hl(0.35 * s, 1, 0) - hl(0, 0, 0), 0.24, 0.04, TRIM, 'hand.r', rings=6, bend=hl(-1 * s, 0.4, 0) - hl(0, 0, 0), bendk=0.8) for s in (1, -1)]
man('velratha', 'troll', 'mage', _, (None, VELVET, None, None), barefoot=True, bare=True, glow=(GLOW,), dye=dict(skin=((92, 74, 70), (224, 196, 184)), hair=((0, 60, 110), (40, 200, 236))), HAIR=((0, 56, 104), (10, 122, 178), (76, 210, 240)), CLOTH=draped(((34, 32, 62), (82, 80, 128), (130, 130, 178))), CUFF=VELVET, SASH=((24, 18, 44), (58, 48, 90), (100, 90, 136)), TRIM=((40, 56, 110), (150, 180, 230)), **STRAW, GLOW=((30, 110, 200), (90, 190, 250), (220, 246, 255)))
def _(m):
    crest(m, 0.42, 12, 0.08); beard(m, 0.13, SOLE, 0.05); vest(m, VEST); bones(m, BONE, 3, 0.1); robes(m, CLOTH, CUFF, STRAP, 0.03, 0.14, 0.42); [m.cuff(f'lowerarm.{x}', 0.15, 1.05, 0.1, 0.03, CUFF, th=0.03) for s, x in SIDES]; [rings(m, f'lowerarm.{x}', (0.8,), 0.045, 0.08, 0.025, STRAP, 13) for s, x in SIDES]; m.belt(0.05, 0.08, STRAP, th=0.035); front_panel(m, FIN, 0.12, 0.5, taper=-0.3, tip=0.1); shoes2(m)
    for s, x in SIDES: u = bh(f'upperarm.{x}'); m.shell(s, x, (0.07, 0, 0.08), (0.24, 0.26, 0.15), CREST, 0.35, 0.6, bone='chest'); m.shell(s, x, (0.08, -0.04, 0.12), (0.18, 0.22, 0.13), FIN, 0.35, 0.8, bone='chest'); [m.tg(u + V((0.13 * s, 0.15 * j, 0.13)), (0.9 * s, 0.4 * j, 0.75), 0.28, 0.1, CREST, 'chest', flat=0.5, rings=6, bend=V((0, 0, 1)), bendk=0.4) for j in (-1, 0, 1)]
    stave(m, -0.75, 0.6, 0.032, WOOD); hl = N.slot('r'); m.ball(hl(0, 0.68, 0), (0.085, 0.09, 0.1), BONE, 'hand.r', g=0.7); [m.ball(hl(0.035 * s, 0.7, 0.07), 0.02, GLOW, 'hand.r', g=0) for s in (1, -1)]; [m.tg(hl(0.05 * j, 0.74, 0), hl(0.5 * j, 1, 0) - hl(0, 0, 0), 0.22, 0.06, HAIR, 'hand.r', flat=0.4, rings=5) for j in (-1, 0, 1)]
PURPLE = ((44, 20, 72), (96, 52, 136), (152, 100, 188))
man('jammalan', 'troll', 'knight', _, (None, ((46, 26, 14), (104, 68, 42), (156, 112, 76)), None, ((24, 44, 96), (62, 100, 164), (120, 158, 212))), split=0.07, barefoot=True, bare=True, glow=(GLOW,), dye=dict(skin=((104, 92, 62), (232, 218, 176)), hair=((12, 16, 66), (76, 90, 190))), HAIR=((10, 14, 58), (34, 44, 120), (86, 100, 190)), CLOTH=lambda b: mix(cloth(b, ((30, 24, 66), (68, 58, 122), (112, 100, 168))), cloth(b, ((52, 30, 14), (118, 78, 44), (170, 126, 82))), np.maximum(ss(0.03, 0.022, np.abs(b.ax - 0.1 - 0.12 * (b.man.HP.z - b.z))) * (b.y < 0), ss(0.035, 0.028, np.abs(b.z - 0.26)))), VEST=((46, 26, 14), (104, 68, 42), (156, 112, 76)), CUFF=PURPLE, FIN=((76, 24, 100), (152, 70, 176), (208, 136, 222)), STRAP=((52, 30, 14), (118, 78, 44), (170, 126, 82)), CREST=((40, 62, 66), (98, 130, 134), (160, 190, 190)), SOLE=((60, 6, 40), (130, 24, 88), (186, 76, 142)), GLOW=((130, 30, 160), (216, 110, 240), (250, 210, 255)))


# Razorfen's two in harness: the quilboar's own body (oldhides.py) under plates, one great spike to a shoulder and a banner on the back.
def boarlord(name, plate, scale):
    from oldhides import quilboar_
    def boss(m):
        for s, x in SIDES:
            u = bh(f'upperarm.{x}'); m.shell(s, x, (0.12, 0, 0.13), (0.3, 0.32, 0.24), VEST, 0.35, 0.6, bone='chest'); ring(m.bits, u + V((0.14 * s, 0, 0.1)), V((0.4 * s, 0, 1)), 0.31, 0.07, 0.03, TRIM, 'chest', sides=16); m.tg(u + V((0.17 * s, 0, 0.33)), (0.12 * s, 0, 1), 0.46, 0.13, BONE, 'chest', rings=6); m.ball(u + V((0.17 * s, -0.31, 0.17)), (0.09, 0.05, 0.1), METAL, 'chest', g=1, seg=4, rings=3)
            m.cuff(f'lowerarm.{x}', 0.05, 0.75, 0.05, 0.06, VEST, th=0.035, sides=10); rings(m, f'lowerarm.{x}', (0.08, 0.72), 0.06, 0.05, 0.02, TRIM, 13); m.cuff(f'upperleg.{x}', 0.35, 1.0, 0.045, 0.1, SCALES, th=0.035, sides=15); m.cuff(f'upperarm.{x}', 0.35, 0.95, 0.03, 0.04, SCALES, th=0.025, sides=13)
        vest(m, SCALES, 1.2, 0.5); m.belt(0.04, 0.11, VEST, th=0.05); m.shell(1, 'l', (0, 0, -9), (0.01, 0.01, 0.01), VEST, 0.3, 0.6, bone='chest') if 0 else None
        ring(m.bits, m.hp(0, -0.02, 0.13), V((0, -0.35, 1)), 0.2, 0.09, 0.03, VEST, 'head', sides=16); m.tg(m.hp(0, -0.17, 0.2), (0, -0.55, 1), 0.27, 0.1, BONE, 'head', rings=5)
        p = m.CH + V((0, 0.3, -0.1)); cord(m, [p, p + V((0, 0.06, 0.8)), p + V((0, 0.08, 1.5))], 0.035, WOOD, 'chest', n=7, sides=7); m.tg(p + V((0, 0.08, 1.45)), (0, 0, 1), 0.4, 0.12, VEST, 'chest', flat=0.35, rings=6); [m.tg(p + V((0, 0.06, 1.42)), (s, 0, 0.35 * j), 0.26, 0.05, CORD, 'chest', rings=4) for s in (1, -1) for j in (1, -1)]
        waraxe(m, 1.15, -0.35, 0.7)
    def coat(b, o):
        sc = cloth(b, scale); a = np.arctan2(b.x, -b.y); sc = sc * (0.72 + 0.4 * ss(-0.2, 0.7, np.sin(a * 22) * np.sin(b.z * 46))); o = np.where(((b.pid == LEGS) | (b.pid == 1))[..., None] & (b.ax < hand) & (b.z < m_hp + 0.55) & (b.z > 0.42), sc, o)
        return over(b, o, (VEST, cloth(b, plate)), (SCALES, sc), (TRIM, MT(b, (80, 34, 20), (214, 140, 90))), (BONE, HR3(b, ((110, 80, 54), (212, 180, 140), (250, 236, 212)))), (METAL, MT(b, (130, 128, 134), (250, 248, 244))), (WOOD, C3(b, ((30, 20, 16), (74, 52, 40), (120, 90, 70)))), *own)
    m_hp, hand = 1.32, 0.95; return boss, coat, quilboar_
own = ()
def jargba(): boss, coat, q = boarlord('Jargba', ((26, 10, 10), (74, 32, 30), (120, 64, 56)), ((30, 8, 10), (92, 34, 26), (146, 72, 46))); q('Jargba', False, boss, coat)
def ramtusk():
    global own
    boss, coat, q = boarlord('Ramtusk', ((50, 18, 10), (112, 52, 32), (168, 98, 66)), ((56, 18, 8), (138, 64, 32), (196, 116, 64)))
    q('Ramtusk', False, boss, lambda b, o: over(b, coat(b, np.where(((b.pid == HEAD) | (b.pid == 1))[..., None], np.clip(o * rgb(1.45 * 255, 1.12 * 255, 1.05 * 255), 0, 1), o)), (HAIR, HR3(b, ((60, 36, 32), (150, 104, 92), (220, 184, 168))))))
from oldchiefs import over      # noqa: E402
FORMS.update(jargba=jargba, ramtusk=ramtusk)


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else FORMS): globals().__setitem__('FORM', f); FORMS[f]()
