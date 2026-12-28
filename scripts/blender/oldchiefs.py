# The old world's named chiefs, made again to WoW's own proportions (Steve, 2026-12-24: every older mob held against a large picture of
# its own; these had been dressed on KayKit's squat figures by bossbrutes.py and hogger.py). Man (outkit.py), their own peoples' bodies.
#
#   gathilzog    a black-green orc: domed gilt shoulders, two long plaits bound in red, red straps, gilt bracers, a broad sword and shield
#   nekrosk      an olive orc: a black topknot, quilted shoulders hemmed with white fur, indigo bracers, dark green boots, a long blade
#   kromzer      a centaur in red leather plates, his dark flank striped white, a broad blue-steel blade on a pole
#   mugthul      a pale-gold ogre: a horn on his crown, blue paint and blue bands, a stone axe with two faces
#   gordokk      an ogre king: dark domes chained over breasts and belly, red straps, fur, a horned cap, a spiked bracer, a great sword
#   ukorz        a sand troll: a red crest a head high, a face painted white, red shoulders rimmed with steel spikes, a feathered club
#   thaurisson   a Dark Iron emperor: a gold cap with a red stone, a beard to the hem, a high collar, a black robe worked in gold
#   tortheldrim  a violet elf: white hair, leathers of dark teal edged with orange flame, finned shoulders, two white blades
#   charlgah     a quilboar crone: a wall of dark quills, a fringe over her eyes, a brown skirt with a pale sign, a round studded charm
#   hogger       a gnoll: spotted back, a black mask of a face, a band of horns, one great shoulder, iron gauntlets, a cleaver
#   hexx         a green troll witch: a dark hood, a red bodice, a red belt cut in points, a long violet skirt, a hooked knife
#
#   python scripts/blender/oldchiefs.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oldhides as OH, oldbeasts as OB, oldhoof as HF, oldlords as L_, oldkin as KN, oldtrolls as OT
from oldtrolls import *
from oldwilds import LADY
from herokit import Hero
from oldlords import BLACK, WHITE, scimitar, spikepad, stoles, scroll
from oldkin import ORC, DWARF, greatbeard, slab_h, METAL2, orcface, visage, lathe
from oldhides import TANO, NOSE
from oldbeasts import locks, teeth, TOOTH
PL, FHOOF = 50, 51
for _m in (OH, OB, HF, L_, KN, OT): _m.FORMS.clear()
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def over(b, out, *q):      # colours laid over what a people's own painter gave
    for pid, c in q: out = np.where((b.pid == pid)[..., None], c, out)
    return out
def plait(m, P, r, pid, bands, n=13, end=0.16):      # hair wound into a rope, bound where asked, a tuft at its foot
    Q = [curve_(P, i / (n - 1)) for i in range(n)]; [m.ball(c, (r, r * 0.92, r * 1.25), HAIR, 'head' if i < 2 else 'chest', g=0.6, seg=8, rings=6) for i, c in enumerate(Q)]; [ring(m.bits, Q[i], V((0, 0, 1)), r * 1.02, r * 1.5, 0.016, pid, 'chest', sides=9) for i in bands]; [m.tg(Q[-1], (0.25 * j, 0, -1), end, r, HAIR, 'chest', part=m.hair, rings=4) for j in (-1, 0, 1)]
def rim(m, u, s, n, r, pid, z=0.0, h=0.05): ring(m.bits, u + V((0, 0, z)), V((n * s, 0, 1)), r, h, 0.03, pid, 'chest', sides=18)
BIGORC = {**ORC, 'toes': 0, 'fk': 1.15, 'lk': 0.95}


@form
def gathilzog():
    m = Hero(KK, OUT, 'Gathilzog', 'knight', 'orc', dye=dict(skin=(rgb(16, 22, 14), rgb(98, 114, 84))), pad=0.85); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.26, (0, -0.12, 0.14), female='tusk', brow=1.1); hp = m.hp; m.ball(hp(0, 0.05, 0.1), (0.1, 0.12, 0.08), HAIR, 'head', g=0.3); tg(hp(0, 0.08, 0.15), (0, 0.8, 0.5), 0.26, 0.08, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.2); [tg(hp(0.13 * s, 0.03, 0.0), (1 * s, 0.4, 0.55), 0.26, 0.075, HEAD, flat=0.35) for s in (1, -1)]
    for s in (1, -1): plait(m, [hp(0.12 * s, 0.0, -0.02), CH + V((0.2 * s, -0.36, 0.24)), CH + V((0.19 * s, -0.42, -0.1)), SP + V((0.17 * s, -0.4, 0.06))], 0.042, TEAL, (5, 9))
    for z, h in ((CH.z - 0.1, 0.08), (CH.z - 0.24, 0.08), (SP.z + 0.04, 0.08)): N.girdle(m.bits, m.btree, z, 0.0, h, 0.028, CLOTH, 'chest' if z > SP.z + 0.1 else 'spine', far=0.55)
    [cord(m, [HD + V((0.2 * s, 0.14, -0.05)), HD + V((0.24 * s, -0.02, -0.04)), (m.front(0.2 * s, CH.z + 0.08) or CH) + V((0, -0.02, 0)), (m.front(0.17 * s, SP.z) or CH) + V((0, -0.02, 0))], 0.035, LEATHER, 'chest', n=14, sides=6, flat=0.5) for s in (1, -1)]; buckle(m, 0.03, 0.12, 0.09)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.09), (0.27, 0.31, 0.19), PL, 0.3, 0.5, bone='chest', seg=16); m.shell(s, x, (0.2, 0, -0.02), (0.2, 0.28, 0.14), HIDE, 0.7, 0.5, bone='chest'); rim(m, u + V((0.1 * s, 0, 0.05)), s, 0.9, 0.295, HIDE, h=0.09); [m.ball(u + V((0.27 * s, 0.17 * j, 0.1)), 0.026, TRIM, 'chest', g=1, seg=8, rings=6) for j in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.1, 0.75, 0.09, 0.05, PL, th=0.035, sides=14); rings(m, f'lowerarm.{x}', (0.14, 0.72), 0.075, 0.05, 0.025, TRIM, 14); m.cuff(f'lowerarm.{x}', 0.7, 1.0, 0.03, 0.03, LEATHER, th=0.03); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.17, 0.06)), (0.12, 0.05, 0.14), METAL, f'lowerleg.{x}', g=0.7); m.cuff(f'lowerleg.{x}', 0.25, 0.5, 0.07, 0.06, LEATHER, th=0.035, sides=14)
    boots(m, LEATHER, LEATHER, 0.55, 0.03); [m.ball((bh(f'foot.{x}').x, bh(f'foot.{x}').y - 0.18, 0.17), (0.07, 0.05, 0.03), TRIM, f'toes.{x}', g=0.8) for s, x in SIDES]; sword(m, 0.95, 0.12, 0.2, TRIM); shield(m, [(0.4 * math.cos(a), 0.4 * math.sin(a)) for a in np.linspace(0, 6.28, 19)[:-1]], WOOD, TRIM)
    def paint(b):
        sk = tskin(b, m, ((16, 22, 14), (50, 62, 42), (98, 114, 84)), (10, 14, 10)); rd = C3(b, ((66, 14, 8), (150, 44, 26), (212, 100, 68)), 3.0); gd = MT(b, (108, 72, 20), (246, 206, 104)); gn = MT(b, (28, 38, 26), (104, 122, 92)); lg = C3(b, ((48, 32, 18), (112, 82, 50), (172, 134, 92)), 3.0); out = pal(b, m, sk, hair=((10, 10, 12), (32, 32, 36), (78, 78, 84)), vest=rd, hide=gn, teal=C3(b, ((90, 16, 6), (188, 54, 26), (244, 126, 82))), legs=np.where(b.z < 0.26, rgb(60, 38, 26) * b.occ, lg), head=skull(b, m, sk, rgb(10, 14, 8)), body=np.where(b.z < HP.z + 0.06, lg, sk), leather=((26, 16, 10), (72, 46, 30), (126, 88, 62)), trim=gd, eye=(255, 90, 40), metal=((130, 70, 34), (250, 196, 124)))
        return over(b, out, (PL, gd), (HIDE, gn), (WOOD, C3(b, ((60, 34, 16), (134, 86, 48), (196, 146, 96)))))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


@form
def nekrosk():
    m = Hero(KK, OUT, 'Nekrosk', 'knight', 'orc', dye=dict(skin=(rgb(66, 74, 22), rgb(212, 212, 128))), pad=0.85); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.26, (0, -0.12, 0.14), female='tusk'); hp = m.hp; [tg(hp(0.13 * s, 0.03, 0.0), (1 * s, 0.4, 0.55), 0.24, 0.075, HEAD, flat=0.35) for s in (1, -1)]; crest(m, 0.2, 9, 0.07, 0.11); ring(m.bits, hp(0, 0.0, 0.085), V((0, 0.05, 1)), 0.15, 0.06, 0.016, TEAL, 'head', sides=16); [tg(hp(0.022 * j, -0.15, -0.15), (0.1 * j, -0.3, -1), 0.24 - 0.03 * abs(j), 0.05, HAIR, part=m.hair, rings=5) for j in (-2, -1, 0, 1, 2)]
    for s in (1, -1): plait(m, [hp(0.12 * s, 0.0, -0.02), CH + V((0.19 * s, -0.34, 0.26)), CH + V((0.18 * s, -0.4, 0.05)), CH + V((0.17 * s, -0.4, -0.12))], 0.034, CORD, (4, 9), 11, 0.12)
    vest(m, CLOTH, 0.6); N.girdle(m.bits, m.btree, CH.z - 0.24, 0.0, 0.1, 0.03, LEATHER, 'chest', far=0.55); buckle(m, 0.03, 0.12, 0.08)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.08, 0, 0.1), (0.31, 0.33, 0.2), HIDE, 0.35, 0.5, bone='chest', seg=16); [cord(m, [u + V((0.08 * s, 0.0, 0.1)) + V((0.31 * q * s, 0.33 * math.sin(a) * w, 0.2 * w * 0.97)) for q, w in ((-0.5, 0.86), (0.0, 1.0), (0.5, 0.86), (0.8, 0.6))], 0.014, LEATHER, 'chest', n=10, sides=5) for a in (0.0,)]
        [tg(u + V((0.08 * s, 0, 0.06)) + V((0.31 * math.cos(a) * s, 0.33 * math.sin(a), 0.0)), (0.5 * math.cos(a) * s, 0.5 * math.sin(a), -1), 0.17, 0.075, FUR, 'chest', flat=0.5, rings=4) for a in np.linspace(-2.3, 2.3, 17)]
        m.cuff(f'lowerarm.{x}', 0.0, 0.62, 0.1, 0.055, PL, th=0.035, sides=14); rings(m, f'lowerarm.{x}', (0.03, 0.6), 0.09, 0.05, 0.024, METAL, 14); m.cuff(f'lowerarm.{x}', 0.58, 1.0, 0.04, 0.05, LEATHER, th=0.03); m.cuff(f'lowerleg.{x}', 0.1, 0.4, 0.1, 0.06, LEATHER, th=0.035, sides=14)
    boots(m, LEATHER, LEATHER, 0.4, 0.04); [m.ball(c + V((0.02, -r - 0.07, 0)), (0.05, 0.02, 0.045), METAL, f'lowerleg.{x}', g=1) for s, x in SIDES for t in (0.45, 0.7) for c, d, r in (m.on(f'lowerleg.{x}', t),)]
    hl = m.staff(-0.55, 0.4, 0.034, CORD); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.034, 0.06, 0.02, METAL, 'hand.r', sides=9) for y in (-0.52, 0.38)]; m.blade(hl, [(-0.05, 0.06, 0.38), (-0.06, 0.07, 0.8), (-0.05, 0.08, 1.2), (-0.02, 0.08, 1.5), (0.06, 0.07, 1.72)], METAL, th=0.03)
    def paint(b):
        sk = tskin(b, m, ((66, 74, 22), (146, 150, 66), (212, 212, 128)), (40, 50, 20)); ol = C3(b, ((40, 44, 6), (98, 104, 26), (158, 162, 72)), 3.0); br = C3(b, ((42, 30, 18), (100, 78, 50), (158, 130, 92)), 3.0); dg = C3(b, ((6, 24, 20), (22, 62, 54), (76, 128, 114)), 3.0); out = pal(b, m, sk, hair=((10, 10, 14), (32, 32, 40), (80, 80, 94)), vest=br, hide=mix(ol, ol * 0.5, ss(0.06, 0.02, np.abs(np.mod(b.x * 4.5, 1) - 0.5))), teal=C3(b, ((26, 70, 30), (70, 134, 72), (140, 200, 136))), legs=np.where(b.z < 0.26, dg, ol), head=skull(b, m, sk, rgb(50, 56, 20)), body=np.where(b.z < HP.z + 0.06, ol, np.where((b.ax < 0.34) & (b.z < CH.z + 0.12), br, sk)), fur=((140, 136, 110), (222, 220, 196), (255, 255, 244)), eye=(255, 120, 50), metal=((92, 104, 130), (226, 234, 250)))
        return over(b, out, (PL, C3(b, ((22, 18, 44), (62, 54, 104), (124, 116, 170)), 3.0)), (LEATHER, dg))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


@form
def kromzer():
    H = HF; q = H.HORSE; m = make('Kromzer', H.TRUNK, **H.BRUTE); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.18, at=(0, -0.07, 0.17), brow=1.3, jaw=1.35, eye=(0.018, 0.007, 0.009), nose=1.4); hp = m.hp; H.ears_(m, 0.3); ring(m.bits, hp(0, 0.0, 0.085), V((0, -0.05, 1)), 0.147, 0.05, 0.018, FUR, 'head', sides=16); [tg(hp(0.05 * j, -0.13, 0.1), (0.3 * j, -0.4, 1), 0.13, 0.04, METAL, rings=4) for j in (-1, 0, 1)]; [tg(hp(0.022 * j, -0.14, -0.17), (0.1 * j, -0.3, -1), 0.1, 0.045, HAIR, part=m.hair, rings=4) for j in (-1, 0, 1)]
    N.girdle(m.bits, m.btree, SP.z - 0.1, 0.0, CH.z - SP.z + 0.14, 0.03, LEATHER, 'chest', far=0.55); [m.band(SP.z - 0.04 + 0.13 * i, 0.06, LEATHER, 'spine', off=0.035, th=0.03) for i in range(2)]; m.belt(0.03, 0.12, FUR, th=0.045); [m.ball(p + d * 0.06, (0.05, 0.05, 0.055), METAL, 'hips', g=0.9) for a in (-0.7, 0, 0.7) for p, d in (m.at(a, HP.z + 0.3),) if p is not None]
    for s, x in SIDES:
        pauldron(m, s, x, LEATHER, FUR, 0.98); u = bh(f'upperarm.{x}'); [tg(u + V((0.0 * s, 0.13 * i, 0.24)), (0.45 * s, 0.25 * i, 1), 0.3, 0.13, LEATHER, 'chest', flat=0.4, rings=5) for i in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.055, 0.045, LEATHER, sides=13); m.cuff(f'lowerarm.{x}', 0.0, 0.3, 0.09, 0.05, LEATHER, sides=13); [m.ball(c + V((0, -r - 0.06, 0)), 0.026, METAL, f'lowerarm.{x}', g=0.9) for t in (0.45, 0.75) for c, d, r in (m.on(f'lowerarm.{x}', t),)]; m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5) + V((0, 0, 0.045)), (0.1, 0.11, 0.05), LEATHER, f'hand.{x}')
    H.horse(m, q); H.ruff(m, q, FUR, L=0.26); H.greaves(m, q, H.SHIN, METAL)
    hl = m.staff(-0.6, 0.45, 0.034, WOOD); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.034, 0.06, 0.03, METAL, 'hand.r', sides=9) for y in (-0.57, 0.42)]; m.blade(hl, [(-0.18, 0.18, 0.46), (-0.07, 0.07, 0.52), (-0.13, 0.13, 0.68), (-0.09, 0.09, 0.86), (-0.14, 0.14, 1.06), (-0.12, 0.12, 1.26), (0.0, 0.0, 1.62)], METAL, th=0.05)
    H.gallop(m, q, [('1H_Melee_Attack_Chop', 1), ('Cheer', 1)])
    def paint(b):
        sk = C3(b, ((78, 38, 26), (160, 96, 68), (214, 152, 116))); re = C3(b, ((66, 12, 10), (150, 46, 34), (214, 104, 80))); re = mix(re, rgb(70, 24, 40) * b.occ, ss(0.55, 0.95, b.noise(5.0, 2, 3)) * 0.35); hd = HR3(b, ((22, 12, 18), (58, 36, 46), (108, 78, 88))); st = MT(b, (40, 84, 116), (164, 216, 236))
        return b.layer(np.where((b.z < CH.z + 0.05) & (b.ax < 0.33), re, sk), ((LEGS, hd), (H.HIDE, H.stripes(b, q, hd)), (HEAD, facepaint(b, m, sk, rgb(60, 24, 16), rgb(120, 50, 40))), (HAIR, HR3(b, ((14, 8, 8), (42, 24, 20), (90, 58, 48)))), (FUR, HR3(b, ((20, 10, 12), (56, 32, 34), (106, 70, 68)))), (LEATHER, re), (H.SHIN, re), (METAL, st), (WOOD, C3(b, ((20, 30, 34), (54, 76, 84), (110, 140, 148)))), (H.LOCK, HR3(b, ((40, 26, 32), (92, 66, 74), (150, 122, 130)))), (H.HOOF, C3(b, ((60, 36, 26), (124, 80, 56), (180, 130, 100)))), (EYE, rgb(255, 240, 190) * one(b))))
    m.paint(FORM, paint, strength=0.4)


BLUES = ((12, 20, 66), (34, 56, 140), (92, 122, 208))
@form
def mugthul():
    def boss(m):
        hl = m.staff(-0.35, 0.8, 0.044, METAL); tg = m.tg
        for q in (1, -1): B = [(0.04, 0.2, 0.42), (0.05, 0.4, 0.3), (0.05, 0.5, 0.46), (0.05, 0.5, 0.62), (0.05, 0.36, 0.68), (0.05, 0.5, 0.76), (0.05, 0.46, 0.96), (0.04, 0.3, 1.08), (0.04, 0.16, 0.96)]; m.blade(hl, B if q > 0 else [(-b_, -a, y) for a, b_, y in B], METAL, th=0.07)
        m.ball(hl(0, 0.7, 0), (0.11, 0.11, 0.13), METAL, 'hand.r', g=0.9, seg=8, rings=6)
        for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.44, 0.68, 0.075, 0.075, CLOTH, th=0.035, sides=16)
    ogre_('Mugthul', TANO, BLUES, (24, 116, 140), False, None, boss, lambda b, o: over(b, o, (METAL, C3(b, ((104, 102, 110), (186, 184, 192), (240, 238, 244)), 2.0))))
from oldhides import ogre_, quilboar_
@form
def gordokk():
    def boss(m):
        tg = m.tg; hl = m.staff(-0.5, 0.2, 0.046, CORD); m.ball(hl(0, -0.54, 0), 0.08, METAL, 'hand.r', g=0.9); m.blade(hl, [(-0.3, 0.3, 0.16), (-0.34, 0.34, 0.22), (-0.3, 0.3, 0.28)], WOOD, th=0.09); m.blade(hl, [(-0.11, 0.11, 0.27), (-0.1, 0.1, 0.9), (-0.12, 0.12, 1.5), (-0.12, 0.12, 1.56), (0.0, 0.0, 1.86)], METAL, th=0.05)
        c, d, r = m.on('lowerarm.r', 0.5); u_, v_ = K.frame(d); m.cuff('lowerarm.r', 0.15, 0.95, 0.12, 0.09, LEATHER, th=0.05, sides=15); [tg(c + d * (0.12 * (i % 3 - 1)) + (u_ * math.cos(a) + v_ * math.sin(a)) * (r + 0.1), u_ * math.cos(a) + v_ * math.sin(a) + d * 0.3, 0.34, 0.12, CLAW, 'lowerarm.r', rings=6) for i, a in enumerate(np.linspace(0, 6.28, 8)[:-1])]
        N.tufts(m.hair, m.HD + V((0, 0, -0.16)), V((0, -0.2, 1)), 0.33, 18, 0.2, 0.1, FUR, 'chest', out=0.8)
    def coat(b, o):
        dk = MT(b, (38, 26, 22), (142, 122, 108)); wh = MT(b, (196, 204, 212), (255, 255, 255)); return over(b, o, (CLOTH, dk), (METAL, np.where((b.z > 1.9) & (b.ax < 0.5), MT(b, (40, 38, 42), (150, 146, 152)), wh)), (WOOD, C3(b, ((60, 84, 92), (130, 160, 168), (206, 228, 232)))), (LEATHER, np.where(b.z < 0.32, C3(b, ((36, 24, 20), (84, 60, 50), (136, 106, 92))), C3(b, ((62, 14, 10), (140, 44, 32), (202, 100, 80))))), (FUR, HR3(b, ((64, 52, 44), (140, 120, 106), (208, 190, 172)))), (TRIM, C3(b, ((56, 40, 32), (120, 92, 76), (182, 150, 130)))))
    m_hd = [2.4]; ogre_('Gordok', ((106, 70, 46), (196, 150, 112), (240, 204, 166)), BLUES, (156, 44, 30), False, 'warlord', boss, coat)


CHZ = [2.0]
def warbringer(name, skin, tattoo, robe, plate, maul):      # two heads, one of them hooded; a sash over that shoulder, a spiked plate on the other
    def boss(m):
        m.bits.faces = [f for f in m.bits.faces if not ((lambda q: q.x > 0.05 and abs(q.x - m.hp(0.19, 0, 0).x) < 0.12 and q.z > m.hp(0, 0, 0.15).z)(sum((V(m.bits.verts[i]) for i in f), V((0, 0, 0))) / len(f)))]      # (no horn through the hood)
        tg = m.tg; HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; CHZ[0] = CH.z - 0.02; c = m.hp(0.19, 0.04, 0.04); k = m.hs * 0.125
        lathe(m, c + V((0, 0.02, -0.13 * m.hs)), V((0, 0.12, 1)), [(0, 1.62 * k), (0.1 * m.hs, 1.55 * k), (0.2 * m.hs, 1.4 * k), (0.29 * m.hs, 0.9 * k), (0.33 * m.hs, 0.0)], PL, 'head', 16)
        m.bits.faces = [f for f in m.bits.faces if not (m.bits.pid[f[0]] == PL and m.bits.bone[f[0]] == 'head' and (lambda q: q.y < c.y - 0.55 * k and abs(q.x - c.x) < 1.2 * k and q.z < c.z + 0.13 * m.hs)(sum((V(m.bits.verts[i]) for i in f), V((0, 0, 0))) / len(f)))]      # (cut open for the face)
        for w_, dz in ((0.17, 0.02), (0.18, -0.13), (0.17, -0.28)): cord(m, [HD + V((0.34, 0.24, 0.0 + dz * 0.4)), HD + V((0.44, -0.06, 0.02 + dz * 0.4)), (m.front(0.3, CH.z + 0.06 + dz) or CH) + V((0, -0.05, 0)), (m.front(0.0, SP.z + 0.24 + dz) or CH) + V((0, -0.05, 0)), (m.front(-0.32, HP.z + 0.32 + dz) or SP) + V((0, -0.04, 0)), HP + V((-0.52, 0.0, 0.2 + dz))], w_, PL, 'chest', n=20, sides=7, flat=0.4)
        u = bh('upperarm.r'); m.shell(-1, 'r', (0.06, 0, 0.12), (0.3, 0.33, 0.17), METAL, 0.35, 0.6, bone='chest'); [tg(u + V((-0.1 * i - 0.05, 0, 0.26 - 0.05 * i)), (-0.3 - 0.4 * i, 0, 1), 0.3, 0.09, CLAW, 'chest', rings=5) for i in range(3)]
        for s, x in SIDES: rings(m, f'lowerarm.{x}', (0.5,), 0.1, 0.12, 0.05, METAL, 16); c2, d, r = m.on(f'lowerarm.{x}', 0.5); [tg(c2 + V((0, -r - 0.1, 0.12 * j)), (0, -1, 0.5 * j), 0.2, 0.08, CLAW, f'lowerarm.{x}', rings=4) for j in (-1, 0, 1)]
        if maul: hl = m.staff(-0.4, 0.75, 0.046, CORD); d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.32, 0.76, 0), d, [(0, 0), (0.0, 0.18), (0.08, 0.22), (0.56, 0.22), (0.64, 0.18), (0.64, 0)], METAL, 'hand.r', 8); [ring(m.bits, hl(q, 0.76, 0), d, 0.21, 0.08, 0.03, CORD, 'hand.r', sides=10) for q in (-0.18, 0.18)]
    def coat(b, o):
        b_zc = CHZ[0]
        r_ = np.hypot(b.x, (b.z - b_zc) * 1.0); up = b.z > b_zc - 0.02; dn = (b.z <= b_zc - 0.02) & (b.z > b_zc - 0.2)
        rune = ((up & (np.abs(r_ - 0.07) < 0.024) | dn & (np.abs(b.ax - 0.07) < 0.024) | up & (np.abs(r_ - 0.17) < 0.026) | dn & (np.abs(b.ax - 0.17) < 0.026) | (np.abs(np.abs(b.z - b_zc - 0.27) - b.ax * 0.45) < 0.022) & (b.ax < 0.2)) & (b.front > 0.2)) * (b.pid < 2)[..., None]
        o = mix(o, rgb(*tattoo) * b.occ, rune * 0.8); return over(b, o, (PL, C3(b, robe, 3.0)), (METAL, C3(b, plate, 2.0)), (TRIM, C3(b, ((120, 110, 100), (196, 188, 176), (240, 236, 226)), 2.0)))
    return boss, coat
@form
def omrogg():
    boss, coat = warbringer('Omrogg', None, (206, 190, 150), ((90, 6, 10), (188, 20, 26), (240, 80, 72)), ((92, 84, 80), (176, 164, 156), (236, 228, 218)), True)
    ogre_('Omrogg', ((34, 30, 38), (82, 76, 90), (132, 126, 142)), ((96, 8, 12), (190, 24, 28), (240, 84, 74)), (206, 190, 150), True, None, boss, coat)
@form
def blackheart():
    boss, coat = warbringer('Blackheart', None, (56, 70, 80), ((30, 10, 20), (76, 34, 50), (124, 78, 96)), ((24, 26, 36), (66, 70, 88), (126, 130, 150)), False)
    ogre_('Blackheart', ((104, 124, 118), (176, 196, 186), (228, 240, 230)), ((34, 12, 22), (82, 38, 54), (130, 82, 100)), (56, 70, 80), True, None, boss, coat)


@form
def ukorz():
    m = Hero(KK, OUT, 'Ukorz', 'knight', 'troll', dye=dict(skin=(rgb(92, 56, 62), rgb(228, 190, 184)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.16, tusk=0.12, ear=0.5, up=0.5); crest(m, 0.66, 15, 0.075); vest(m, CLOTH, 0.4); buckle(m, 0.04, 0.09); N.girdle(m.bits, m.btree, CH.z + 0.06, 0.0, 0.1, 0.022, BONE2, 'chest', far=0.4)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); pauldron(m, s, x, HIDE, METAL, 1.02); slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.2, 0.26), (0.06, 0.36), (0.12, 0.3), (-0.16, 0.16))][::s], u.y - 0.28, u.y + 0.28, METAL, 'chest', 0.9); [tg(u + V((0.0 + 0.16 * i, 0, 0.32 - 0.1 * i)) * 1.0 + V((s * (0.0 + 0.16 * i) - 0.16 * i, 0.15 * j, 0)), (0.4 * s + 0.5 * i * s, 0.2 * j, 1), 0.2, 0.055, METAL, 'chest', rings=4) for i in (0, 1) for j in (-1, 1)]
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.06, 0.03, CLOTH, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.1, 0.95), 0.045, 0.03, 0.014, BONE2, 13); [tg(c + V((0, r + 0.03, 0)), (0.3 * s, 1, 0.3), 0.16, 0.07, CLOTH, f'lowerarm.{x}', rings=4) for c, d, r in (m.on(f'lowerarm.{x}', 0.1),)]; m.cuff(f'lowerleg.{x}', 0.55, 0.92, 0.012, 0.012, BONE2, th=0.015); rings(m, f'lowerleg.{x}', (0.55, 0.92), 0.015, 0.035, 0.014, CLOTH, 12); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.11, 0.02)), (0.08, 0.05, 0.12), CLOTH, f'lowerleg.{x}', g=0.6)
    m.toeclaws(0.05, 0.05, 2); hl = m.staff(-0.7, 0.62, 0.032, LEATHER); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.032, 0.09, 0.02, CLOTH, 'hand.r', sides=9) for y in (-0.4, 0.2, 0.45)]; d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.2, 0.76, 0), d, [(0, 0), (0.0, 0.1), (0.06, 0.17), (0.3, 0.14), (0.42, 0.1), (0.42, 0)], CORD, 'hand.r', 12); [m.tg(hl(-0.02, 0.62 + 0.03 * i, 0), hl(q, 0.45 * (i - 1), 0.4 * (-1) ** i) - hl(0, 0, 0), 0.42, 0.11, TEAL, 'hand.r', flat=0.25, rings=6, profile=lambda t: 0.7 + 1.0 * t - 1.6 * t ** 2.4) for i in range(3) for q in (1, -1)]
    def paint(b):
        sk = tskin(b, m, ((92, 56, 62), (176, 128, 126), (228, 190, 184)), (70, 34, 50)); wh = C3(b, ((130, 126, 128), (218, 214, 214), (255, 255, 255))); rd = C3(b, ((78, 6, 6), (184, 26, 22), (242, 94, 76)), 3.0); bk = C3(b, ((12, 14, 24), (34, 40, 60), (80, 90, 118)), 3.0); a = b.ax - 0.17 - 0.03 * np.sin(b.z * 16); lg = mix(bk, rd, ss(0.02, 0.01, np.abs(a)) + ss(0.93, 0.97, np.sin(b.z * 11 + b.ax * 10))); lg = np.where(b.z < bt('lowerleg.l').z + 0.33, sk, lg); body = zones(b, m, sk, sk, lg); body = mix(body, wh, ((b.ax < 0.13) & (b.front > 0.2) & (b.z < CH.z + 0.1) & (b.z > SP.z)) * ss(0.4, 0.7, np.sin(b.z * 45)) * 0.8)
        return pal(b, m, sk, hair=((130, 6, 6), (232, 30, 18), (255, 110, 74)), vest=rd, hide=C3(b, ((84, 26, 24), (168, 70, 62), (220, 130, 116)), 3.0), teal=C3(b, ((30, 90, 130), (90, 164, 206), (180, 226, 244))), legs=lg, head=mix(skull(b, m, sk, rgb(40, 20, 30)), wh, ss(0.1, 0.4, b.front) * (b.z < m.HC.z + 0.09 * m.hs) * 0.7), body=body, metal=((96, 104, 122), (226, 232, 242)), claw=((70, 50, 66), (140, 106, 130), (196, 164, 186)), eye=(255, 210, 90))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


@form
def thaurisson():
    m = Hero(KK, OUT, 'Thaurissan', 'knight', 'dwarf', dye=dict(skin=(rgb(52, 46, 40), rgb(180, 166, 150)), hair=BLACK, eyes=(rgb(200, 60, 10), rgb(255, 170, 40)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.34, at=(0, -0.09, 0.16), brow=1.1, jaw=1.1, eye=(0.028, 0.014, 0.014)); hp = m.hp; brows(m, HAIR, 0.1); greatbeard(m, 0.92, 0.32, 9)
    ax = V((0, 0.03, 1)).normalized(); lathe(m, hp(0, 0.015, 0.06), ax, [(0, 0.2), (0.07, 0.212), (0.13, 0.2), (0.19, 0.12), (0.21, 0)], TRIM, 'head', 18); ring(m.bits, hp(0, 0.015, 0.07), ax, 0.2, 0.05, 0.026, METAL, 'head', sides=20); m.ball(hp(0, -0.155, 0.13), (0.055, 0.04, 0.05), GEM, 'head', g=1); [m.tg(hp(0.14 * s, 0.04, 0.1), (0.8 * s, 0.3, 0.7), 0.16, 0.06, TRIM, rings=4) for s in (1, -1)]
    for s in (1, -1): plait(m, [hp(0.15 * s, -0.05, -0.08), CH + V((0.25 * s, -0.37, 0.22)), CH + V((0.27 * s, -0.42, 0.0)), SP + V((0.25 * s, -0.42, 0.04))], 0.05, METAL, (3, 9))
    B = [CH + V((0, -0.5, -0.12)), SP + V((0, -0.52, 0.05)), HP + V((0, -0.5, 0.1)), HP + V((0, -0.52, -0.12))]; [m.ball(curve_(B, i / 9), (0.085, 0.075, 0.075), HAIR, 'spine', g=0.6, seg=10, rings=6) for i in range(10)]; [ring(m.bits, curve_(B, i / 9), V((0, 0, 1)), 0.088, 0.05, 0.02, METAL, 'spine', sides=12) for i in (6, 7, 8)]; [tg(B[-1] + V((0.03 * j, 0, 0)), (0.2 * j, -0.1, -1), 0.16, 0.07, HAIR, 'spine', part=m.hair, rings=4) for j in (-1, 0, 1)]
    for s in (1, -1): P = [HD + V((0.17 * s, -0.24, -0.14)), HD + V((0.27 * s, 0.1, -0.12)), HD + V((0.33 * s, 0.13, 0.32)), HD + V((0.29 * s, -0.14, 0.34))]; Q = [p + V((0.04 * s, 0.0, 0)) for p in P]; F = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 3, 7, 4), (3, 2, 6, 7), (2, 1, 5, 6), (1, 0, 4, 5)]; m.bits.add(P + Q, F if s > 0 else [f[::-1] for f in F], FIN, 0.6, 'chest'); cord(m, [P[0], P[0].lerp(P[3], 0.5), P[3], P[3].lerp(P[2], 0.5), P[2]], 0.026, METAL, 'chest', n=14, sides=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.0, 0, 0.0), (0.22, 0.25, 0.13), CLOTH, 0.3, 0.6, bone='chest'); vs = [u + V((q * s, y, z)) for q, z in ((-0.12, 0.27), (0.24, 0.2), (0.36, -0.06)) for y in (-0.27, 0.27)]; F = [(0, 2, 3, 1), (2, 4, 5, 3)]; vs2 = [v + V((0, 0, -0.05)) for v in vs]; al = F + [tuple(i + 6 for i in f[::-1]) for f in F] + [(0, 6, 8, 2), (2, 8, 10, 4), (4, 10, 11, 5), (5, 11, 9, 3), (3, 9, 7, 1), (1, 7, 6, 0)]; m.bits.add(vs + vs2, al if s > 0 else [f[::-1] for f in al], CLOTH2, 0.6, 'chest'); [cord(m, [vs[i] for i in I], 0.026, METAL, 'chest', n=9, sides=6) for I in ((0, 2, 4), (4, 5), (1, 3, 5), (0, 1), (2, 3))]
        m.cuff(f'upperarm.{x}', 0.2, 1.0, 0.03, 0.05, CLOTH, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', -0.05, 0.85, 0.05, 0.2, CLOTH, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.68, 0.84), 0.16, 0.035, 0.026, METAL, 14)
    gown_(m, 0.07, 0.5, w=0.02, folds=7, r0=0.34); f = K.hit(K.surface([m.extra[-1]]), V((0, -4, HP.z - 0.2)), V((0, 1, 0)))[0] or HP; [m.belt(dz, 0.06, METAL, th=0.05, off=0.03) for dz in (0.06, 0.15)]; shoes(m, LEATHER, 1.1)
    hl = m.staff(-0.2, 0.55, 0.036, METAL); slab_h(m, hl, 0.62, (0.27, 0.16, 0.17)); [m.ball(hl(0, 0.62, 0.17 * q), (0.07, 0.07, 0.03), TRIM, 'hand.r', g=1, seg=4, rings=4) for q in (1, -1)]
    def paint(b):
        sk = C3(b, ((52, 46, 40), (118, 106, 94), (180, 166, 150)), 5.0); bk = C3(b, ((12, 10, 14), (34, 30, 38), (78, 72, 84)), 3.0); rd = C3(b, ((90, 8, 8), (182, 28, 24), (236, 88, 70)), 3.0); gd = MT(b, (140, 92, 18), (255, 220, 110)); ye = C3(b, ((150, 118, 40), (226, 200, 104), (255, 244, 180)), 2.0); d = HP.z + 0.1 - b.z; w = 0.1 + 0.3 * np.maximum(0, d); fr = (b.y < 0); p = b.ax; cl = np.where(fr & (p < w), ye, np.where(fr & (p < w + 0.07), bk, rd)); cl = np.where(fr & (p > w + 0.02) & (p < w + 0.2), mix(bk, gd, scroll(b, 9.0)), cl); cl = np.where(fr & (np.abs(p - w) < 0.014) | fr & (np.abs(p - w - 0.2) < 0.012) | (np.abs(b.z - 0.12) < 0.02), gd, cl); cl = np.where(b.z > HP.z + 0.12, bk, cl); cl = np.where((~fr) & (b.z < HP.z + 0.1), mix(bk, gd, ss(0.03, 0.02, np.abs(b.z - 0.12))), cl)
        return b.layer(np.where(b.ax > abs(bh('hand.l').x) - 0.03, sk, np.where((b.ax > 0.14) & (b.ax < 0.32), rd, bk)), ((HEAD, facepaint(b, m, sk, rgb(30, 16, 14), rgb(110, 60, 50))), (HAIR, HR3(b, ((12, 12, 12), (36, 36, 38), (86, 86, 90)))), (CLOTH, cl), (CLOTH2, mix(rd, gd, scroll(b, 7.0) * 0.8)), (FIN, bk), (TRIM, MT(b, (160, 130, 60), (255, 246, 190))), (METAL, gd), (LEATHER, bk), (GEM, mix(rgb(170, 10, 10), rgb(255, 90, 70), b.g)), (EYE, rgb(255, 190, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)


@form
def tortheldrim():
    m = Hero(KK, OUT, 'Tortheldrin', 'knight', 'nightelf', dye=dict(hair=WHITE), keep=(HAIR,)); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.1, brow=0.8, jaw=1.05, eye=(0.026, 0.011, 0.012)); hp = m.hp; longhair(m, 0.42, 12); [tg(hp(0.13 * s, 0.0, 0.01), (0.9 * s, 0.4, 0.75), 0.4, 0.07, HEAD, flat=0.35, rings=8, profile=lambda t: 0.8 + 0.6 * t - 1.3 * t ** 2.2) for s in (1, -1)]; [tg(hp(0.13 * s, -0.09, 0.02), (0.05 * s, -0.25, -1), 0.5, 0.07, HAIR, part=m.hair, flat=0.5, rings=7) for s in (1, -1)]; ring(m.bits, hp(0, 0.0, 0.085), V((0, -0.05, 1)), 0.148, 0.025, 0.014, TRIM, 'head', sides=16)
    collar(m, TRIM, 0.13, 0.06, 0.0); f = m.front(0, CH.z + 0.12) or CH; m.ball(f + V((0, -0.02, 0)), (0.06, 0.03, 0.08), TRIM, 'chest', g=0.9); [N.girdle(m.bits, m.btree, z, 0.0, 0.045, 0.02, CLOTH2, 'chest' if z > SP.z + 0.14 else 'spine', far=0.42) for z in (CH.z - 0.08, CH.z - 0.19, CH.z - 0.3)]; m.belt(0.03, 0.11, LEATHER, th=0.04); m.ball((m.front(0, HP.z + 0.08) or HP) + V((0, -0.05, 0)), (0.06, 0.02, 0.05), METAL, 'hips', g=1)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.06), (0.21, 0.25, 0.12), FIN, 0.4, 0.6, bone='chest'); rim(m, u + V((0.07 * s, 0, 0.07)), s, 0.6, 0.235, CLOTH2, h=0.05); tg(u + V((-0.1 * s, -0.12, 0.12)), (0.15 * s, 0.15, 1), 0.42, 0.14, CLOTH2, 'chest', flat=0.4, rings=6); [tg(u + V((0.2 * s, 0.13 * j, 0.03 - 0.05 * i)), (1 * s, 0.25 * j, -0.15 - 0.4 * i), 0.24, 0.09, CLOTH2, 'chest', flat=0.4, rings=6) for i in (0, 1) for j in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.035, 0.03, CLOTH, th=0.025); m.cuff(f'lowerarm.{x}', 0.05, 0.3, 0.1, 0.05, CLOTH2, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.85, 0.95), 0.05, 0.05, 0.03, CLOTH2, 13); m.cuff(f'hand.{x}', -0.15, 0.6, 0.012, 0.012, CLOTH, th=0.02)
        m.cuff(f'lowerleg.{x}', 0.0, 0.25, 0.085, 0.05, CLOTH2, th=0.03, sides=14); m.cuff(f'lowerleg.{x}', 0.2, 1.0, 0.035, 0.035, CLOTH, th=0.03, sides=14)
    shoes(m, CLOTH2, 1.0)
    for side in 'rl': hl = m.staff(-0.13, 0.1, 0.024, LEATHER, side); [m.tg(hl(0, 0.12, 0), hl(q, 0.5, 0) - hl(0, 0, 0), 0.17, 0.05, LEATHER, f'hand.{side}', rings=4) for q in (1, -1)]; m.blade(hl, [(-0.06, 0.06, 0.13), (-0.1, 0.07, 0.35), (-0.1, 0.05, 0.6), (-0.07, 0.03, 0.82), (0.0, 0.0, 1.04)], METAL, side, th=0.028)
    def paint(b):
        te = C3(b, ((8, 26, 26), (26, 66, 64), (76, 128, 122)), 3.0); og = C3(b, ((110, 44, 6), (214, 112, 24), (255, 178, 84)), 3.0); sk = flesh(b, ((62, 46, 104), (132, 110, 176), (196, 178, 226))); fl = ss(0.62, 0.7, 0.5 + 0.5 * np.sin(b.z * 24 + 5 * np.abs(np.sin(b.ax * 13)))) * ss(0.02, 0.08, np.abs(b.ax - 0.17)); w = mix(te, og, fl * 0.95); lg = mix(te, og, ss(0.6, 0.72, 0.5 + 0.5 * np.sin(b.z * 13 + 8 * b.ax)) * 0.9); arm = (b.ax > abs(bh('upperarm.l').x) + 0.16) & (b.ax < abs(bh('lowerarm.l').x)); body = np.where(b.z > HD.z + 0.0, sk, np.where(arm, sk, w)); body = np.where((b.ax < 0.2) & (b.z > CH.z + 0.16) & (b.z < HD.z), mix(rgb(230, 224, 214) * b.occ, og, 0.15), body)
        return b.layer(np.where(b.z < HP.z + 0.05, lg, body), ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(50, 34, 90), rgb(90, 60, 130))), (HAIR, HR3(b, ((150, 150, 184), (218, 216, 240), (255, 255, 255)))), (CLOTH, mix(te, og, ss(0.6, 0.7, 0.5 + 0.5 * np.sin(b.z * 26 + b.ax * 22)))), (CLOTH2, og), (FIN, mix(te, og, scroll(b, 8.0) * 0.8)), (TRIM, MT(b, (130, 80, 16), (250, 206, 100))), (METAL, MT(b, (150, 146, 156), (255, 252, 250))), (LEATHER, C3(b, ((30, 38, 26), (82, 94, 66), (142, 156, 118)))), (EYE, rgb(255, 224, 110) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


@form
def charlgah():
    def boss(m):
        hl = m.staff(-0.12, 0.2, 0.034, LEATHER); c = hl(0, 0.38, 0); d = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); u, v = K.frame(d); lathe(m, c - d * 0.07, d, [(0, 0), (0, 0.24), (0.05, 0.27), (0.1, 0.24), (0.14, 0.13), (0.15, 0)], TEAL, 'hand.r', 16); m.ball(c + d * 0.07, 0.13, GLOW, 'hand.r', g=0.7); m.ball(c - d * 0.07, 0.13, GLOW, 'hand.r', g=0.7); [m.tg(c + (u * math.cos(a) + v * math.sin(a)) * 0.24, u * math.cos(a) + v * math.sin(a), 0.14, 0.06, TRIM, 'hand.r', rings=3) for a in np.linspace(0, 6.28, 9)[:-1]]
        [m.tg(m.hp(0.03 * j, -0.06, 0.14), (0.25 * j, -0.9, -0.5), 0.27, 0.06, HAIR, part=m.hair, rings=6, bend=V((0, -0.1, -1)), bendk=0.9) for j in (-3, -2, -1, 1, 2)]; [m.tg(m.hp(0.14 * math.sin(a), 0.12, 0.1 + 0.06 * math.cos(a)), (1.15 * math.sin(a), 0.3, math.cos(a) + 0.15), 0.78 - 0.1 * abs(a), 0.07, HAIR, part=m.hair, rings=5, sides=5, profile=lambda t: 1 - 0.9 * t ** 1.6) for a in np.linspace(-1.45, 1.45, 17)]
    def coat(b, o):
        sk = C3(b, ((82, 56, 58), (164, 124, 120), (218, 182, 172)), 3.5); a = np.arctan2(b.x, -b.y); HPz = 1.32; br = C3(b, ((40, 20, 16), (98, 56, 44), (152, 104, 86)), 3.0); z = b.z; sg = (np.abs(a) < 0.5) & (z > 0.35) & (z < 0.85); r_ = np.hypot(a / 0.5, (z - 0.6) / 0.22); mk = ss(0.12, 0.06, np.abs(r_ - 0.8)) + ss(0.1, 0.05, np.abs(np.abs(a) / 0.5 - 0.3)) * (r_ < 0.8); lum = o.mean(-1, keepdims=True); keep = (b.pid == CLOTH); o = np.where(keep[..., None], mix(br, rgb(206, 190, 160) * b.occ, np.clip(mk, 0, 1) * sg), o); body = (b.pid != CLOTH) & (b.pid != HAIR) & (b.pid != TEAL) & (b.pid != CLAW) & (b.pid != TOOTH) & (b.pid != LEATHER) & (b.pid != CORD) & (b.pid != TRIM) & (b.pid != GLOW) & (b.pid != EYE) & (b.pid != MOUTH) & (b.pid != NOSE); o = np.where(body[..., None], np.clip(o * np.array([1.26, 1.14, 0.82]), 0, 1), o)
        return over(b, o, (HAIR, HR3(b, ((12, 8, 12), (42, 30, 38), (98, 82, 90)))), (TEAL, np.where(b.ax > 0.55, C3(b, ((20, 44, 40), (56, 98, 88), (120, 168, 152))), C3(b, ((34, 20, 14), (86, 56, 40), (140, 102, 78))))), (GLOW, mix(rgb(120, 110, 104), rgb(240, 232, 224), b.g)), (NOSE, C3(b, ((120, 62, 62), (196, 124, 118), (240, 178, 168)))))
    quilboar_('Charlga', True, boss, coat)


@form
def hogger():
    def boss(m):
        tg, HP, SP, CH, HD = unpack(m); hp = m.hp; k = m.hs; u = bh('upperarm.l')
        ring(m.bits, hp(0, -0.01, 0.1), V((0, -0.25, 1)), 0.135 * k, 0.05, 0.028, LEATHER, 'head', sides=16); [tg(hp(0.07 * j, -0.13 + 0.03 * abs(j), 0.12), (0.6 * j, -0.5, 1), 0.22, 0.048, TOOTH, bend=V((0, 0, 1)), bendk=0.8, rings=6) for j in (-1.7, -0.6, 0.6, 1.7)]
        m.shell(1, 'l', (0.04, 0, 0.07), (0.28, 0.32, 0.2), BONE, 0.35, 0.6, seg=16); m.shell(1, 'l', (-0.05, 0.02, 0.13), (0.2, 0.25, 0.16), HAIR, 0.3, 0.6, bone='chest'); m.shell(1, 'l', (0.2, 0, -0.07), (0.22, 0.27, 0.13), METAL, 0.7, 0.55); [m.ball(u + V((0.2, 0.16 * j, 0.18)), 0.03, METAL, 'upperarm.l', g=1, seg=8, rings=6) for j in (-1, 0, 1)]
        [cord(m, [HD + V((0.24 * s, 0.14, 0.03)), HD + V((0.27 * s, -0.1, -0.02)), (m.front(0.12 * s, CH.z - 0.02) or CH) + V((0, -0.025, 0)), (m.front(-0.08 * s, CH.z - 0.2) or CH) + V((0, -0.025, 0)), (m.front(-0.2 * s, SP.z + 0.08) or SP) + V((0, -0.02, 0))], 0.04, LEATHER, 'chest') for s in (1, -1)]; m.ball((m.front(0.02, CH.z - 0.1) or CH) + V((0, -0.05, 0)), (0.06, 0.02, 0.06), METAL, 'chest', g=1)
        for s, x in SIDES:
            m.cuff(f'lowerarm.{x}', 0.2, 1.0, 0.075, 0.09, METAL, th=0.04, sides=13); rings(m, f'lowerarm.{x}', (0.24, 0.96), 0.09, 0.06, 0.026, LEATHER, 13); locks(m, f'lowerarm.{x}', (0.2,), 0.24, 0.09, n=9, out=0.9); [ring(m.bits, c + V((0, -r - 0.1, 0.02 * j)), V((0, -1, 0)), 0.045, 0.02, 0.014, TRIM, f'lowerarm.{x}', sides=12) for j in (0,) for t in (0.45, 0.72) for c, d, r in (m.on(f'lowerarm.{x}', t),)]
        c, d, r = m.on('upperleg.l', 0.6); m.ball(c + V((0.02, -r - 0.05, 0)), (0.09, 0.03, 0.1), BONE, 'upperleg.l', g=0.8); ring(m.bits, c + V((0.02, -r - 0.075, 0)), V((0, -1, 0)), 0.045, 0.02, 0.016, LEATHER, 'upperleg.l', sides=12)
        hl = m.staff(-0.2, 0.16, 0.034, LEATHER); m.blade(hl, [(-0.04, 0.12, 0.14), (-0.05, 0.22, 0.24), (-0.05, 0.24, 0.6), (-0.05, 0.25, 0.86), (-0.04, 0.18, 0.96)], METAL, th=0.045); m.ball(hl(0.02, 0.8, 0), (0.035, 0.05, 0.035), MOUTH, 'hand.r', g=0)
    gnoll_('Hogger', 'gnoll', dict(fur=((74, 46, 26), (156, 112, 72), (212, 170, 126)), pale=((96, 86, 78), (178, 166, 154), (228, 218, 206)), spot=(34, 24, 22), crest=((12, 14, 26), (36, 40, 60), (88, 94, 122)), mask=((14, 12, 14), (46, 40, 42), (100, 90, 92)), cloth=((40, 38, 40), (98, 92, 92), (160, 152, 150)), breech=((48, 42, 38), (110, 100, 92), (168, 156, 146)), leather=((28, 20, 18), (76, 56, 48), (132, 104, 92)), metal=((60, 60, 70), (206, 206, 214))), 1.12, boss, lambda b, o: over(b, o, (HAIR, HR3(b, ((12, 14, 26), (36, 40, 60), (88, 94, 122))))))
from oldbeasts import gnoll_


@form
def hexx():
    m = Hero(KK, OUT, 'Hexx', 'mage', 'troll', dye=dict(skin=(rgb(22, 82, 26), rgb(150, 222, 136)), hair=BLACK)); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.06, (0, -0.06, 0.18), female=True, tusk=0.09, ear=0.3, up=0.3); hp = m.hp; hoodcap(m, HIDE); lathe(m, HD + V((0, 0.0, -0.12)), V((0, -0.1, 1)), [(0, 0.2), (0.06, 0.15), (0.14, 0.12), (0.14, 0.1)], HIDE, 'chest', 16)
    vest(m, CLOTH); N.girdle(m.bits, m.btree, CH.z - 0.24, 0.0, 0.22, 0.02, CLOTH, 'chest', far=0.4); cord(m, [HD + V((0.06, -0.15, -0.12)), (m.front(0, CH.z + 0.1) or CH) + V((0, -0.03, 0)), HD + V((-0.06, -0.15, -0.12))], 0.02, TEAL, 'chest', n=9, sides=5); m.ball((m.front(0, CH.z + 0.08) or CH) + V((0, -0.035, 0)), (0.035, 0.02, 0.045), TEAL, 'chest', g=1)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.03, 0.04, CLOTH, th=0.025); rings(m, f'lowerarm.{x}', (0.38, 0.68, 0.95), 0.035, 0.04, 0.018, LEATHER, 12); wraps(m, f'upperarm.{x}', 0.3, 0.42, 2, LEATHER); h = bh(f'hand.{x}'); m.cuff(f'hand.{x}', -0.2, 0.6, 0.012, 0.012, HIDE, th=0.015)
    gown_(m, 0.2, 0.4, w=0.04, folds=9, r0=0.24); [m.belt(dz, 0.05, LEATHER, off=0.01, th=0.035) for dz in (0.12, 0.2)]; [[tg(p + q * 0.05 + V((0, 0, -0.1 * row)), q * 0.18 + V((0, 0, -1)), 0.26 - 0.03 * row, 0.13, TEAL if row else CLOTH, 'hips', flat=0.3, rings=5, sides=6, profile=lambda t: 1 - 0.95 * abs(t * 1.7 - 0.6) if t > 0.35 else 0.9) for a in np.linspace(0, 6.28, 11)[:-1] for p, q in (m.at(a + 0.3 * row, HP.z + 0.13),) if p is not None] for row in (0, 1)]; shoes2(m)
    hl = m.staff(-0.12, 0.1, 0.022, LEATHER); m.blade(hl, [(-0.04, 0.05, 0.1), (-0.05, 0.1, 0.22), (0.0, 0.13, 0.36), (0.07, 0.15, 0.5), (0.16, 0.17, 0.62)], METAL, th=0.025); m.tg(hl(0.06, 0.24, 0), hl(1, 0.3, 0) - hl(0, 0, 0), 0.16, 0.05, METAL, 'hand.r', rings=4)
    def paint(b):
        sk = tskin(b, m, ((22, 82, 26), (72, 164, 70), (150, 222, 136)), (16, 60, 40)); rd = C3(b, ((70, 8, 16), (152, 24, 40), (214, 84, 92)), 3.0); vi = C3(b, ((34, 12, 40), (84, 36, 92), (138, 84, 148)), 3.0); nv = C3(b, ((12, 14, 30), (36, 42, 72), (84, 92, 128)), 3.0); a = np.arctan2(b.x, -b.y); cl = np.where(b.z < 0.5, mix(nv, nv * 0.4, ss(0.2, 0.7, np.sin(a * 46))), mix(vi, vi * 0.6, ss(0.5, 1, np.sin(a * 16)) * 0.5)); cl = np.where(b.z > HP.z + 0.2, mix(rd, nv * 0.6, ss(0.09, 0.11, np.abs(b.ax - 0.02))), cl)
        return pal(b, m, sk, hair=((12, 12, 20), (38, 38, 54), (86, 88, 108)), vest=np.where(b.ax > 0.4, rd, np.where((b.z < HP.z + 0.2) & (b.g < 2), cl, cl)), hide=nv, teal=rd, legs=sk, head=skull(b, m, sk, rgb(16, 50, 26)), body=zones(b, m, sk, nv * 0.7, vi, 0.5, 0.2), leather=((26, 10, 20), (70, 32, 56), (124, 80, 106)), claw=((40, 60, 30), (110, 140, 80), (180, 206, 140)), eye=(255, 236, 90))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
