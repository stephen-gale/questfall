# Ulduar's keepers and what they fell to (Man, outkit.py; karafolk.py's, watchers.py's kit):
#
#   auriaya     a woman of gold with waved hair to the jaw: teal bodice and long teal skirt slit up her right thigh, a broad gold girdle,
#               gold collar and boots, teal at forearm and stocking; a heavy eight-sided hoop of gold in her right hand
#   freya       a slim keeper of pale stone, light green in her eyes: silver hair, a high bronze breastplate and spaulders set with green
#               stones, a long wrap of leaves to the shin
#   hodir       a frost giant: bare blue-grey crown over a long braided beard, a beast's maw of iron alight at his belly, one tall square
#               shoulder, round knees, a black iron maul burning blue
#   thorim      all ice blue: a horned full helm with dark eye holes, three wrapped plaits, a shaggy hide on his shoulders, wrapped shins,
#               a stone hammer
#   vezax       a general of the faceless: a blue beak of a head with two long feelers, orange fans round his neck, spiked shells
#               at shoulder, arm and leg, violet limbs hanging behind, one with a row of thorns
#   kologarn    a giant of tan stone from the belt up: long hair and white beard, bronze scale on his right shoulder, a red sash, hands
#               as big as his chest
#   algalon     a hooded man of night sky, stars at every joint and lines of light between them, a globe of stars at his left hand
#   titankeeper a titan's statue: hood and long scapular of dark mail over pale carved arms, bound greaves, bare fists
#
#   python scripts/blender/ulduarfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from watchers import *
from watchers import FORMS as _W, giant, rock, leaves, boots, rune, cracks, one
from templefolk import lathe, rings, trunk, muscle, mane, beard, pipe
_W.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
LADY = dict(female=True, more=trunk, leg=3.05, sh=0.22, arm=1.38, w=0.8, ak=0.66, hk=0.86, lk=0.74, fk=0.85, toes=0, fingers=3, waist=0.84, body_ratio=0.1, bend={'chest': 2, 'head': -2})
def plait(m, P, r, bones=('head', 'chest', 'spine'), wrap=None, pid=HAIR):      # a braid down the points P, wound with a band at each third if `wrap`
    P = [V(p) for p in P]; n = max(5, int(sum((b - a).length for a, b in zip(P, P[1:])) / r)); Q = [curve_(P, i / (n - 1)) for i in range(n)]
    for i, c in enumerate(Q): bn = bones[min(len(bones) - 1, int(i / n * len(bones)))]; m.ball(c, (r * (1.0 if i % 2 else 0.86), r * 0.85, r * 0.8), pid, bn, g=0.6, seg=8, rings=6)
    for t in ((0.35, 0.68, 0.95) if wrap else ()): i = min(n - 2, int(t * (n - 1))); ring(m.bits, Q[i], (Q[i + 1] - Q[i]).normalized(), r * 0.8, r * 1.5, r * 0.28, wrap, bones[min(len(bones) - 1, int(i / n * len(bones)))], sides=9)
    m.tg(Q[-1], (Q[-1] - Q[-2]), r * 2.6, r * 0.9, pid, bones[-1], rings=4)


@form
def auriaya():
    m = Man(KK, OUT, 'Auriaya', **LADY); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.08, female=True, brow=0.6, jaw=0.85, eye=(0.02, 0.008, 0.011)); hp = m.hp; mane(m, 0.2, 0.07, n=12, a0=0.95, cap=(0.152, 0.16, 0.148))
    for s in (1, -1): [tg(hp(q * s, -0.1 + 0.05 * i, 0.17 - 0.03 * i), (0.9 * s, -0.25, -0.3), 0.17, 0.055, HAIR, part=m.hair, bend=V((0.1 * s, 0, -1)), bendk=1.4, rings=7) for i, q in enumerate((0.02, 0.06))]
    ring(m.bits, HD + V((0, 0.0, -0.01)), V((0, -0.15, 1)), 0.1, 0.09, 0.03, TRIM, 'head', sides=16); [tg((m.front(0.05 * k, CH.z + 0.2) or HD) + V((0, -0.01, 0)), (0.02 * k, -0.1, -1), 0.13, 0.045, TRIM, 'chest', flat=0.4, rings=4) for k in (-1, 0, 1)]
    # girdle: a broad gold band, pointed up and down before, a carved plate on it
    m.belt(0.16, 0.2, TRIM, off=0.0, th=0.035); f = m.front(0, HP.z + 0.16) or HP; slab(m, sym([(0, f.z - 0.26), (0.11, f.z - 0.08), (0.17, f.z + 0.05), (0.06, f.z + 0.1), (0, f.z + 0.2)]), f.y - 0.07, f.y + 0.03, TRIM, 'hips', 0.86)
    sk = m.skirt(HP.z + 0.12, 0.26, 0.25, 0.58, CLOTH, gap=0.0, folds=9, wave=0.05, legs=0.85, y0=HP.y)
    # the slit up her right thigh: the skirt's front there drawn aside, a gold hem down it
    me = sk.data; kill = [p.index for p in me.polygons if (lambda c: c.y < HP.y and -0.36 < c.x < -0.02 and c.z < HP.z - 0.1 - 0.9 * abs(c.x + 0.16))(sum((me.vertices[i].co for i in p.vertices), V((0, 0, 0))) / len(p.vertices))]
    import bmesh as _bm; bm = _bm.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); _bm.ops.delete(bm, geom=[bm.faces[i] for i in kill], context='FACES'); bm.to_mesh(me); bm.free()
    for s, x in SIDES:
        m.shell(s, x, (0.03, 0.0, 0.02), (0.1, 0.11, 0.07), TRIM, 0.5); m.cuff(f'lowerarm.{x}', 0.1, 0.9, 0.012, 0.018, CLOTH); rings(m, f'lowerarm.{x}', (0.06, 0.94), 0.015, 0.05, 0.022, TRIM); rings(m, f'upperarm.{x}', (0.5,), 0.006, 0.05, 0.015, TRIM)
        k = bh(f'lowerleg.{x}'); m.cuff(f'lowerleg.{x}', -0.08, 0.96, 0.05, 0.04, TRIM, th=0.03, sides=12); r = m.on(f'lowerleg.{x}', 0.1)[2]; slab(m, [(k.x + a, k.z + b_) for a, b_ in ((-0.1, -0.08), (0.1, -0.08), (0.12, 0.08), (0, 0.2), (-0.12, 0.08))], k.y - r - 0.1, k.y - r + 0.02, TRIM, f'lowerleg.{x}', 0.8); m.cuff(f'upperleg.{x}', 0.42, 0.9, 0.01, 0.01, CLOTH); f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.12, 0.08), (0.1, 0.2, 0.085), TRIM, f'foot.{x}')
    # the hoop: eight sides of gold, a dark leather grip across it, points of light at the corners
    hl = N.slot('r'); R_ = 0.36; c = lambda a, r=R_: hl(math.sin(a) * r * 0.8, 0.06 + math.cos(a) * r, 0)
    for i in range(8):
        a, b_ = math.tau * i / 8 + 0.39, math.tau * (i + 1) / 8 + 0.39; p, q = c(a), c(b_); d = (q - p).normalized(); n = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); block(m, p.lerp(q, 0.5), ((q - p).length * 1.12, 0.1, 0.17), d, d.cross(n).normalized(), TRIM, 'hand.r', 0.8); i % 2 == 0 and m.ball(c(a, R_ * 1.12), 0.045, GLOW, 'hand.r', g=1, seg=8, rings=6)
    pipe(m, [hl(0, 0.06 - 0.33 + 0.66 * t, 0) for t in np.linspace(0, 1, 6)], lambda t: 0.05 + 0.03 * math.sin(math.pi * t), LEATHER, 'hand.r')
    def paint(b):
        sk_ = C3(b, ((116, 58, 14), (214, 136, 42), (250, 200, 104)), 4.0); teal = C3(b, ((8, 48, 54), (20, 110, 114), (62, 168, 164)), 5.0); neck = CH.z + 0.13 - 0.05 * np.cos(b.x * 22) * (b.ax < 0.16)
        body = mix(sk_, teal, ss(neck + 0.012, neck - 0.012, b.z) * (b.ax < 0.24)); gold = MT(b, (132, 78, 14), (255, 214, 112))
        return b.layer(body, ((LEGS, mix(sk_, teal, np.clip((b.z < HP.z * 0.72) * 1.0 + (b.x > 0) * 1.0, 0, 1))), (HEAD, facepaint(b, m, sk_, rgb(110, 54, 14), rgb(170, 84, 30))), (HAIR, HR3(b, ((108, 56, 12), (206, 132, 36), (252, 206, 104)))), (CLOTH, teal), (TRIM, gold), (LEATHER, C3(b, ((36, 16, 10), (96, 48, 26), (150, 90, 50)))), (GLOW, rgb(110, 240, 230) * one(b)), (EYE, rgb(255, 244, 190) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.8, glow=[EYE, GLOW], strength=0.6)


@form
def freya():
    m = Man(KK, OUT, 'Freya', **{**LADY, 'leg': 3.15, 'w': 0.76, 'sh': 0.21}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, female=True, brow=0.6, jaw=0.8, eye=(0.022, 0.009, 0.013)); hp = m.hp; mane(m, 0.2, 0.05, n=13, a0=1.05, cap=(0.15, 0.158, 0.148))
    for s in (1, -1): [tg(hp(0.03 * s, -0.1, 0.18), (0.9 * s, -0.5, -0.4 - 0.2 * i), 0.18, 0.05, HAIR, part=m.hair, bend=V((0, 0.2, -1)), bendk=1.0) for i in (0, 1)]
    # a high breastplate, a green stone in its heart; spaulders like folded leaves
    f = m.front(0, CH.z + 0.02) or CH; z = CH.z
    lathe(m, V((0, CH.y + 0.0, z - 0.2)), (0, -0.02, 1), [(0, 0.15), (0, 0.19), (0.1, 0.205), (0.22, 0.215), (0.32, 0.19), (0.4, 0.12), (0.4, 0.09)], PLATE, 'chest', 16); ring(m.bits, V((0, CH.y, z + 0.18)), V((0, -0.1, 1)), 0.13, 0.05, 0.035, TRIM, 'chest', sides=16); m.ball(V((0, CH.y - 0.215, z + 0.03)), (0.045, 0.025, 0.06), GLOW, 'chest', g=1)
    for s in (1, -1): [tg(V((0.03 * s, CH.y - 0.2, z - 0.04 + 0.08 * i)), (0.9 * s, 0.15, 0.4), 0.2, 0.045, TRIM, 'chest', flat=0.3, bend=V((0, 0.8, 0.5)), bendk=0.7) for i in range(3)]
    for s, x in SIDES:
        for i in range(3): m.shell(s, x, (0.05 + 0.05 * i, 0, 0.06 - 0.035 * i), (0.13 - 0.01 * i, 0.14 - 0.012 * i, 0.055), PLATE if i % 2 else TRIM, 0.35 + 0.25 * i, 0.6)
        m.cuff(f'lowerarm.{x}', 0.2, 0.95, 0.015, 0.035, PLATE, th=0.025); rings(m, f'lowerarm.{x}', (0.18, 0.95), 0.02, 0.04, 0.02, TRIM); c, d, r = m.on(f'lowerarm.{x}', 0.6); m.ball(c + V((0, -r - 0.03, 0.02)), (0.04, 0.025, 0.04), GLOW, f'lowerarm.{x}', g=1, seg=8, rings=6)
        m.cuff(f'lowerleg.{x}', 0.45, 0.98, 0.02, 0.035, TRIM, sides=11); f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.12, 0.065), (0.085, 0.18, 0.07), LEATHER, f'foot.{x}')
    m.belt(0.14, 0.12, PLATE, off=0.0, th=0.03); f = m.front(0, HP.z + 0.14) or HP; m.ball(f + V((0, -0.05, 0)), (0.05, 0.03, 0.05), GLOW, 'hips', g=1)
    m.skirt(HP.z + 0.1, 0.34, 0.215, 0.34, CLOTH, folds=7, wave=0.05, legs=0.7, y0=HP.y)
    for j in range(5):      # leaves lapping down the wrap, the hem running down to her left
        zz = HP.z + 0.06 - j * (HP.z - 0.42) / 5; r = 0.225 + 0.027 * j; n = 11
        for i in range(n): a = math.tau * (i + 0.5 * (j % 2)) / n; tg(V((r * math.sin(a), HP.y - r * math.cos(a), zz)), (0.3 * math.sin(a) + 0.2, -0.3 * math.cos(a), -1), 0.3, 0.085, FUR, 'hips' if j < 2 else f'upperleg.{"l" if math.sin(a) > 0 else "r"}', flat=0.3, rings=5, sides=5, profile=lambda t: 0.5 + 2.2 * t if t < 0.25 else 1.05 - 1.35 * (t - 0.25))
    def paint(b):
        sk = C3(b, ((104, 96, 84), (194, 186, 168), (240, 236, 220)), 4.0); leaf = mix(C3(b, ((22, 34, 10), (76, 88, 26), (150, 150, 60))), C3(b, ((44, 26, 8), (122, 78, 26), (184, 134, 56))), ss(0.35, 0.65, b.noise(3.0, 2, 5))); br = MT(b, (84, 44, 12), (222, 154, 66))
        body = mix(sk, br, ss(CH.z + 0.13, CH.z + 0.1, b.z) * (b.ax < 0.25))
        return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(96, 88, 76), rgb(150, 110, 96))), (HAIR, HR3(b, ((92, 88, 78), (190, 186, 168), (246, 244, 228)))), (PLATE, br), (TRIM, MT(b, (120, 82, 24), (250, 208, 110))), (CLOTH, C3(b, ((34, 26, 10), (92, 72, 28), (150, 128, 58)))), (FUR, leaf), (LEATHER, br), (GLOW, rgb(60, 236, 150) * one(b)), (EYE, rgb(120, 255, 190) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.82, glow=[EYE, GLOW], strength=0.8)


@form
def ironaya():      # Ironaya (Uldaman): a lady of the makers in worked gold, pale stone skin and white hair, a gold wrap caught up on her left
    m = Man(KK, OUT, 'Ironaya', **{**LADY, 'leg': 3.15, 'w': 0.76, 'sh': 0.21}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, female=True, brow=0.6, jaw=0.8, eye=(0.022, 0.009, 0.013)); hp = m.hp; mane(m, 0.13, 0.05, n=13, a0=1.0, cap=(0.15, 0.158, 0.148)); z = CH.z
    lathe(m, V((0, CH.y, z - 0.24)), (0, -0.02, 1), [(0, 0.15), (0, 0.185), (0.12, 0.2), (0.24, 0.215), (0.33, 0.19), (0.36, 0.15)], PLATE, 'chest', 16); ring(m.bits, V((0, CH.y, z - 0.18)), V((0, 0, 1)), 0.195, 0.05, 0.02, TRIM, 'chest', sides=16); [tg(V((0.02 * s, CH.y - 0.2, z - 0.02)), (0.9 * s, 0.1, 0.55), 0.22, 0.05, TRIM, 'chest', flat=0.3, bend=V((0, 0.8, 0.5)), bendk=0.7) for s in (1, -1)]
    for s, x in SIDES:
        m.shell(s, x, (0.05, 0, 0.05), (0.15, 0.17, 0.1), PLATE, 0.35, 0.6); u = bh(f'upperarm.{x}'); m.ball(u + V((0.1 * s, -0.02, 0.12)), (0.06, 0.075, 0.05), TRIM, f'upperarm.{x}', g=1); ring(m.bits, u + V((0.09 * s, 0, 0.03)), V((0.8 * s, 0, 0.6)), 0.15, 0.04, 0.02, TRIM, f'upperarm.{x}', sides=14)
        m.cuff(f'lowerarm.{x}', 0.15, 0.95, 0.015, 0.03, PLATE, th=0.025); rings(m, f'lowerarm.{x}', (0.15, 0.55, 0.95), 0.02, 0.04, 0.02, TRIM); m.cuff(f'lowerleg.{x}', -0.05, 0.98, 0.02, 0.035, PLATE, sides=11); rings(m, f'lowerleg.{x}', (0.0, 0.9), 0.03, 0.04, 0.02, TRIM); f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.12, 0.065), (0.085, 0.18, 0.07), PLATE, f'foot.{x}')
    m.belt(0.14, 0.13, PLATE, off=0.0, th=0.035); f = m.front(0, HP.z + 0.16) or HP; m.ball(f + V((0, -0.04, 0)), (0.07, 0.03, 0.05), TRIM, 'hips', g=1); m.belt(0.07, 0.06, FUR, off=0.01, th=0.03)
    m.skirt(HP.z + 0.1, 0.3, 0.215, 0.33, CLOTH, folds=9, wave=0.06, legs=0.7, y0=HP.y)
    def paint(b):
        sk = C3(b, ((96, 122, 130), (174, 200, 206), (228, 242, 244)), 4.0); br = MT(b, (104, 56, 10), (232, 160, 62)); q = HP.z - b.z; hem = 0.36 + 0.55 * np.clip((b.x + 0.3) / 0.6, 0, 1); cl = C3(b, ((92, 48, 8), (176, 108, 34), (232, 172, 86)), 3.0)
        cl = mix(cl, MT(b, (150, 100, 30), (252, 220, 130)), ss(0.05, 0.035, np.abs(q - (0.75 - 0.5 * np.clip((b.x + 0.3) / 0.6, 0, 1)))) * 0.9)
        return b.layer(mix(sk, br, ss(CH.z + 0.24, CH.z + 0.21, b.z) * (b.ax < 0.25)), ((LEGS, br), (HEAD, facepaint(b, m, sk, rgb(110, 134, 146), rgb(130, 120, 130))), (HAIR, HR3(b, ((120, 136, 146), (206, 218, 224), (250, 253, 255)))), (PLATE, br), (TRIM, MT(b, (140, 90, 24), (255, 218, 118))), (CLOTH, cl), (FUR, C3(b, ((22, 40, 84), (62, 92, 150), (120, 150, 200)))), (EYE, rgb(150, 230, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.9, glow=[EYE], strength=0.8)


@form
def hodir():
    m = giant('Hodir', arm=1.7, sh=0.5, w=1.36, belly=0.45, leg=3.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.7, at=(0, -0.14, 0.3), brow=1.3, jaw=1.15, eye=(0.026, 0.012, 0.014), nose=1.2); hp = m.hp; leaves(m, 0.3, 0.1, rows=4); fr = lambda x, z, o: (m.front(x, z) or V((x, -0.4, z))) + V((0, -o, 0))
    ring(m.bits, hp(0, -0.02, 0.1), V((0, -0.15, 1)), 0.25, 0.07, 0.035, METAL, 'head', sides=16)
    for s in (1, -1): plait(m, [hp(0.16 * s, -0.08, 0.02), hp(0.2 * s, -0.16, -0.2), fr(0.2 * s, CH.z - 0.02, 0.12), fr(0.22 * s, SP.z, 0.14)], 0.075, wrap=LEATHER)
    plait(m, [hp(0, -0.18, -0.28), fr(0, CH.z + 0.02, 0.16), fr(0, SP.z + 0.1, 0.16)], 0.09, wrap=LEATHER)
    # the maw at his belly: a beast's iron face, its mouth alight, teeth above and below
    f = m.front(0, SP.z - 0.08) or SP; z, y = f.z - 0.05, f.y
    slab(m, sym([(0, z - 0.34), (0.2, z - 0.28), (0.36, z - 0.02), (0.34, z + 0.2), (0.14, z + 0.3), (0, z + 0.26)]), y - 0.14, y + 0.12, PLATE, 'spine', 0.86); m.ball((0, y - 0.13, z - 0.05), (0.21, 0.06, 0.12), GLOW, 'spine', g=1, seg=14)
    for k in range(5): q = (k - 2) / 2; tg((0.17 * q, y - 0.17, z + 0.06 - 0.03 * abs(q)), (0, -0.1, -1), 0.14, 0.045, METAL, 'spine', sides=5, rings=3); tg((0.15 * q, y - 0.16, z - 0.17 + 0.04 * abs(q)), (0, -0.1, 1), 0.11, 0.04, METAL, 'spine', sides=5, rings=3)
    for s in (1, -1): tg((0.12 * s, y - 0.12, z + 0.2), (0.9 * s, -0.4, 0.5), 0.26, 0.07, METAL, 'spine', bend=V((0, 0, 1)), bendk=0.8); m.ball((0.13 * s, y - 0.15, z + 0.13), (0.045, 0.02, 0.022), GLOW, 'spine', g=1, seg=8, rings=6); tg((0.3 * s, y - 0.06, z), (1 * s, -0.3, 0.2), 0.2, 0.08, METAL, 'spine')
    m.belt(0.08, 0.16, LEATHER, th=0.06); [slab(m, [(x0 + a, HP.z + b_) for a, b_ in ((-0.17, 0.08), (0.17, 0.08), (0.15, -0.4), (-0.15, -0.4))], HP.y - 0.42 + 0.3 * abs(x0), HP.y - 0.3 + 0.3 * abs(x0), CLOTH, 'hips', 0.86) for x0 in (0, 0.36, -0.36)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); Y = V((0, 1, 0))
        if s > 0:      # his left: one tall square plate standing off the shoulder, studded, and a lame under it
            X = V((0.85, 0, -0.52)).normalized(); block(m, u + V((0.24, 0, 0.2)), (0.7, 0.72, 0.14), X, Y, PLATE, 'chest', 0.86); block(m, u + V((0.42, 0, 0.12)), (0.2, 0.8, 0.5), X, Y, PLATE, 'upperarm.l', 0.8); [m.ball(u + V((0.3 + 0.1 * i, -0.4, 0.3 - 0.16 * i)), 0.05, METAL, 'upperarm.l', g=1, seg=8, rings=6) for i in (0, 1)]; block(m, u + V((0.3, 0, -0.14)), (0.4, 0.6, 0.14), X, Y, CLOTH, 'upperarm.l', 0.86)
        else: m.shell(s, x, (0.04, 0, 0.06), (0.3, 0.32, 0.16), CLOTH, 0.3); [tg(u + V((0.1 * s * i, -0.2 + 0.2 * i, 0.24)), (0.5 * s, -0.2, 1), 0.3, 0.07, METAL, 'chest', sides=5, rings=4) for i in range(3)]
        m.cuff(f'lowerarm.{x}', 0.1, 0.98, 0.05, 0.1, PLATE, th=0.05, sides=10); rings(m, f'lowerarm.{x}', (0.14, 0.9), 0.08, 0.08, 0.04, METAL, n=10)
        k = bh(f'lowerleg.{x}'); r = m.on(f'lowerleg.{x}', 0.3)[2]; m.cuff(f'lowerleg.{x}', 0.12, 0.96, 0.04, 0.09, PLATE, th=0.05, sides=10); m.ball((k.x, k.y - r * 0.6, k.z), (0.2, 0.17, 0.2), CLOTH, f'lowerleg.{x}', g=0.6, seg=14); rings(m, f'lowerleg.{x}', (0.4, 0.7), 0.08, 0.07, 0.03, METAL, n=10)
    boots(m, PLATE, 1.0)
    # the maul: a black iron block with ragged ends, cold fire in its seams
    hl = m.staff(-0.6, 1.1, 0.055, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); X = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); c = hl(0, 1.15, 0); block(m, c, (0.8, 0.44, 0.46), X, d, METAL, 'hand.r', 0.78); [ring(m.bits, c + X * q, X, 0.26, 0.05, 0.05, GLOW, 'hand.r', sides=8) for q in (-0.17, 0.17)]
    for q in (-1, 1):
        for i in range(6): a = math.tau * i / 6; e = d * math.cos(a) + d.cross(X) * math.sin(a); tg(c + X * 0.34 * q + e * 0.15, X * q + e * 0.35, 0.28, 0.08, METAL, 'hand.r', sides=5, rings=3)
        m.ball(c + X * 0.4 * q, 0.13, GLOW, 'hand.r', g=1)
    def paint(b):
        sk = muscle(b, m, C3(b, ((40, 52, 86), (104, 124, 170), (174, 194, 226)), 3.0), rgb(48, 60, 100), 0.4); ir = MT(b, (26, 32, 56), (112, 128, 172)); ir = mix(ir, rgb(170, 196, 236), np.clip(cracks(b, 4.0), 0, 1) * 0.25)
        return b.layer(sk, ((LEGS, ir), (HEAD, facepaint(b, m, sk, rgb(44, 54, 92), rgb(80, 84, 120))), (HAIR, HR3(b, ((92, 88, 92), (180, 178, 178), (240, 242, 244)))), (PLATE, ir), (CLOTH, MT(b, (34, 36, 54), (92, 100, 134))), (METAL, MT(b, (16, 18, 28), (92, 98, 122))), (LEATHER, C3(b, ((28, 18, 20), (78, 52, 48), (128, 92, 80)))), (GLOW, rgb(110, 214, 255) * one(b)), (EYE, rgb(160, 230, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.78, glow=[EYE, GLOW], strength=0.9)


@form
def thorim():
    m = giant('Thorim', arm=1.64, sh=0.46, w=1.22, ak=1.35, lk=1.15, belly=0.0, leg=3.1, hk=1.9, wide=1.8, waist=1.0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.55, at=(0, -0.12, 0.28), brow=1.0, jaw=1.1, eye=(0.03, 0.012, 0.016)); hp = m.hp; fr = lambda x, z, o: (m.front(x, z) or V((x, -0.4, z))) + V((0, -o, 0))
    # the helm: a ridged dome, a mask over brow and nose with two dark holes, horns thick and short out of its sides
    lathe(m, hp(0, 0.02, 0.0), (0, -0.06, 1), [(0, 0.17), (0, 0.235), (0.14, 0.25), (0.27, 0.215), (0.37, 0.13), (0.42, 0.0)], METAL, 'head', 16); ring(m.bits, hp(0, 0.01, 0.045), V((0, -0.06, 1)), 0.25, 0.07, 0.03, TRIM, 'head', sides=18)
    slab(m, [(hp(a, 0, 0).x, hp(0, 0, b_).z) for a, b_ in ((-0.12, 0.09), (0.12, 0.09), (0.13, 0.0), (0.05, -0.02), (0.035, -0.1), (0, -0.13), (-0.035, -0.1), (-0.05, -0.02), (-0.13, 0.0))], hp(0, -0.21, 0).y, hp(0, -0.12, 0).y, TRIM, 'head', 0.9)
    for s in (1, -1):
        m.ball(hp(0.062 * s, -0.205, 0.035), (0.055, 0.02, 0.035), MOUTH, 'head', rot((0, 1, 0), -0.35 * s), 0, 10); m.ball(hp(0.062 * s, -0.215, 0.035), (0.022, 0.012, 0.016), EYE, 'head', g=1, seg=8, rings=6)
        hornat(m, [hp(0.15 * s, 0, 0.1), hp(0.27 * s, -0.03, 0.08), hp(0.33 * s, -0.07, 0.17), hp(0.3 * s, -0.1, 0.3)], 0.085, pid=BONE); tg(hp(0.13 * s, -0.13, 0.0), (0.05 * s, -0.1, -1), 0.24, 0.07, TRIM, flat=0.35)
    leaves(m, 0.2, 0.085, rows=3); plait(m, [hp(0, -0.17, -0.17), fr(0, CH.z + 0.05, 0.12), fr(0, SP.z, 0.13), fr(0, HP.z + 0.14, 0.14)], 0.075, wrap=LEATHER)
    for s in (1, -1): plait(m, [hp(0.1 * s, -0.14, -0.15), fr(0.13 * s, CH.z + 0.04, 0.12), fr(0.16 * s, SP.z + 0.05, 0.13)], 0.06, wrap=LEATHER)
    for j in range(3):      # the hide on his shoulders
        n = 20
        for i in range(n):
            a = math.tau * (i + 0.5 * (j % 2)) / n; r = 0.3 + 0.14 * j; p = V((r * 1.45 * math.sin(a), CH.y - r * 0.8 * math.cos(a), CH.z + 0.36 - 0.12 * j - 0.03 * j * j)); d = V((1.0 * math.sin(a), -0.7 * math.cos(a), -0.75)); tg(p, d, 0.36, 0.12, FUR, 'chest', part=m.hair, flat=0.55, bend=V((0, 0, -1)), bendk=0.8, rings=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [tg(u + V((0.05 * s, -0.24 + 0.16 * i, 0.12)), (0.95 * s, 0.4 * (i - 1.5), 0.3 - 0.1 * i), 0.42, 0.13, FUR, 'chest', part=m.hair, flat=0.5, bend=V((0, 0, -1)), bendk=1.0) for i in range(4)]
        for i in range(3): t = 0.1 + 0.3 * i; m.cuff(f'lowerarm.{x}', t, t + 0.3, 0.06, 0.1, PLATE, th=0.05, sides=9)
        c, d, r = m.on(f'lowerarm.{x}', 0.5); tg(c + V((0, 0, r + 0.05)), (-0.7 * s, 0.1, 0.8), 0.3, 0.09, PLATE, f'lowerarm.{x}', sides=5, rings=4)
        for i in range(6): t = 0.02 + 0.16 * i; c, d, r = m.on(f'lowerleg.{x}', min(0.95, t)); ring(m.bits, c, (d + V((0.25 * (-1) ** i, 0, 0))).normalized(), r + 0.015, 0.13, 0.045, CLOTH, f'lowerleg.{x}', sides=12)
        for i in range(9): c, d, r = m.on(f'lowerleg.{x}', 0.02); a = math.tau * i / 9; tg(c + V((math.cos(a) * r, math.sin(a) * r, 0.04)), (math.cos(a) * 0.5, math.sin(a) * 0.5, -1), 0.2, 0.08, FUR, f'lowerleg.{x}', part=m.hair, rings=4)
    boots(m, PLATE, 0.92); m.belt(0.1, 0.18, PLATE, th=0.05); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.08, 0)), (0.13, 0.05, 0.12), TRIM, 'hips', g=0.8)
    [slab(m, [(x0 + a, HP.z + b_) for a, b_ in ((-0.13, 0.04), (0.13, 0.04), (0.16, -0.34), (0, -0.46), (-0.16, -0.34))], HP.y - 0.36 + 0.25 * abs(x0), HP.y - 0.28 + 0.25 * abs(x0), CLOTH, 'hips', 0.88) for x0 in (0, 0.3, -0.3)]
    hl = m.staff(-0.5, 0.95, 0.05, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); X = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); c = hl(0, 1.0, 0); block(m, c, (0.78, 0.36, 0.38), X, d, METAL, 'hand.r', 0.8); [block(m, c + X * q, (0.12, 0.42, 0.44), X, d, TRIM, 'hand.r', 0.86) for q in (-0.24, 0.24)]; m.ball(c + d * 0.2, 0.07, EYE, 'hand.r', g=1)
    def paint(b):
        sk = muscle(b, m, C3(b, ((28, 56, 82), (84, 132, 166), (158, 204, 226)), 3.0), rgb(34, 66, 96), 0.45); st = MT(b, (42, 64, 86), (150, 186, 206)); fur = HR3(b, ((40, 72, 100), (118, 166, 194), (206, 236, 246)))
        return b.layer(sk, ((LEGS, C3(b, ((22, 26, 44), (54, 62, 90), (100, 116, 146)))), (HEAD, sk), (HAIR, HR3(b, ((78, 108, 128), (164, 200, 216), (234, 248, 252)))), (FUR, fur), (METAL, MT(b, (44, 56, 72), (146, 166, 184))), (TRIM, MT(b, (66, 92, 112), (186, 216, 230))), (PLATE, st), (CLOTH, C3(b, ((38, 58, 82), (92, 130, 158), (150, 190, 210)))), (LEATHER, C3(b, ((26, 24, 30), (66, 62, 72), (112, 110, 120)))), (BONE, b.horn(rgb(28, 34, 48), rgb(84, 104, 124), rgb(176, 204, 220))), (MOUTH, rgb(8, 14, 20) * one(b)), (EYE, rgb(130, 255, 240) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.78, glow=[EYE], strength=0.8)


@form
def vezax():
    TB = ((0.18, 0.14, 0.5, 0.65), (0.1, 0.2, 0.28, 1.0))
    def bones(eb):
        for s, x in SIDES:
            c = eb['chest'].head.copy(); par = eb['chest']; p = c + V((0.24 * s, 0.24, 0.42))
            for i, d in enumerate(((0.12 * s, 0.24, 0.42), (0.34 * s, 0.14, 0.2), (0.34 * s, -0.02, -0.4), (0.06 * s, -0.04, -0.6))): a = eb.new(f'limb{i}.{x}'); a.head = p; p = p + V(d); a.tail = p; a.parent = par; par = a
    m = Man(KK, OUT, 'Vezax', leg=2.7, sh=0.52, arm=1.75, w=1.3, ak=1.2, lk=1.05, hk=1.7, fk=1.3, wide=1.7, belly=0.3, hump=0.9, waist=1.0, fingers=0, toes=0, bend={'spine': 5, 'chest': 14, 'head': -18}, bones=bones); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.02, 0.1, 0.15, 0.85, 1.0, 1.35); hb(0, -0.12, -0.02, 0.1, 0.75, 1.0, 1.3); hb(0, -0.2, -0.16, 0.055, 0.7, 0.9, 1.8)
    m.head((0, -0.2, 0.16), sculpt, 1.5); hp = m.hp; m.eyes(0.06, 0.0, (0.02, 0.012, 0.03), 0.5)
    tg(hp(0, -0.2, -0.05), (0, -0.35, -1), 0.72, 0.1, HEAD, bend=V((0, 0.3, -1)), bendk=0.4, rings=9, flat=0.8); m.ball(hp(0, 0.0, 0.2), (0.12, 0.2, 0.2), HEAD, 'head', g=0.7)
    for s in (1, -1):
        hornat(m, [hp(0.08 * s, -0.1, 0.2), hp(0.2 * s, -0.24, 0.42), hp(0.24 * s, -0.2, 0.62), hp(0.12 * s, -0.12, 0.74)], 0.05, pid=PLATE)
        for i in range(4): a = 0.5 + 0.42 * i; tg(hp(0.1 * s, 0.02, 0.02 + 0.05 * i - 0.12), (math.sin(a) * s, -0.35, 0.95 - 0.55 * i), 0.66 - 0.05 * i, 0.3, FIN, flat=0.2, rings=6, profile=lambda t: 0.6 + 1.3 * t if t < 0.45 else 1.18 - 1.7 * (t - 0.45)); tg(hp(0.1 * s, -0.02, 0.02 + 0.05 * i - 0.12), (math.sin(a) * s, -0.37, 0.95 - 0.55 * i), 0.66 - 0.05 * i, 0.04, PLATE, rings=5)
        tg(hp(0.07 * s, -0.16, -0.14), (0.25 * s, -0.25, -1), 0.4, 0.05, FIN, rings=7, bend=V((0, 0, -1)), bendk=0.5)
    # pale segmented breast; the back's humped shell with its spine of thorns
    f = m.front(0, CH.z - 0.12) or CH
    for i in range(4): z = CH.z - 0.02 - 0.17 * i; q = m.front(0, z) or f; m.ball(q + V((0, 0.08, 0)), (0.32 - 0.035 * i, 0.15, 0.12), BONE, 'chest' if i < 2 else 'spine', g=0.6, seg=16)
    m.ball(CH + V((0, 0.24, 0.28)), (0.5, 0.36, 0.36), PLATE, 'chest', g=0.6, seg=18, rings=12); [tg(CH + V((0, 0.18 + 0.13 * i, 0.6 - 0.13 * i)), (0, 0.35 + 0.3 * i, 1), 0.42 - 0.05 * i, 0.12, CLAW, 'chest', rings=5) for i in range(4)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(3): m.shell(s, x, (0.02 + 0.13 * i, 0, 0.16 - 0.1 * i), (0.36 - 0.04 * i, 0.38 - 0.04 * i, 0.15), PLATE, 0.2 + 0.3 * i, 0.6, bone='chest' if i == 0 else None, seg=16)
        for i, (dx, dy, dz) in enumerate(((-0.02, -0.22, 0.34), (0.1, -0.02, 0.42), (0.2, 0.2, 0.32), (0.3, -0.16, 0.2), (0.36, 0.08, 0.14))): tg(u + V((dx * s, dy, dz)), (0.35 * s + 0.6 * dx * s, 0.7 * dy, 1), 0.4, 0.13, CLAW, 'chest' if i < 3 else f'upperarm.{x}', rings=5)
        m.cuff(f'lowerarm.{x}', -0.02, 0.98, 0.07, 0.15, PLATE, th=0.06, sides=11); rings(m, f'lowerarm.{x}', (0.02, 0.5, 0.95), 0.13, 0.05, 0.04, TRIM, n=11)
        for i in range(4): c, d, r = m.on(f'lowerarm.{x}', 0.1 + 0.26 * i); tg(c + V((0.03 * s, 0.05, r + 0.08)), (0.3 * s, 0.5, 1), 0.28, 0.08, BONE, f'lowerarm.{x}', rings=4)
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); m.claws(0.42, 0.095, n=3, spread=0.17, droop=0.8, pid=PLATE)
        m.cuff(f'upperleg.{x}', 0.2, 0.92, 0.04, 0.07, PLATE, th=0.05, sides=11); k = bh(f'lowerleg.{x}'); r = m.on(f'lowerleg.{x}', 0.2)[2]; m.cuff(f'lowerleg.{x}', 0.0, 0.95, 0.09, 0.08, PLATE, th=0.05, sides=11); m.ball((k.x, k.y - r - 0.05, k.z), (0.14, 0.1, 0.19), TRIM, f'lowerleg.{x}', g=0.7); m.ball((k.x, k.y - r - 0.11, k.z), (0.08, 0.06, 0.12), PLATE, f'lowerleg.{x}', g=0.9); tg((k.x, k.y - r - 0.08, k.z + 0.1), (0, -0.5, 1), 0.24, 0.07, BONE, f'lowerleg.{x}', rings=4)
        f_ = bh(f'foot.{x}'); [tg((f_.x + 0.12 * q, f_.y - 0.2, 0.1), (0.35 * q, -1, -0.05), 0.34, 0.12, PLATE, f'foot.{x}', rings=5) for q in (-1, 0, 1)]
        # a limb out of the back over the shoulder, hanging; his left one thorned
        P = [bh(f'limb{i}.{x}') for i in range(4)] + [bt(f'limb3.{x}')]; pipe(m, [curve_(P, i / 17) for i in range(18)], lambda t: 0.11 * (1 - 0.75 * t ** 1.5), FIN if s < 0 else FUR, [f'limb{i}.{x}' for i in range(4)], sides=8)
        for i in range(3, 16, 2 if s > 0 else 4): p, q = curve_(P, i / 17), curve_(P, (i + 1) / 17); d = (q - p).normalized(); o = d.cross(V((0, 1, 0))).normalized() * s; tg(p + o * 0.04, o * -1 if s < 0 else (o * -1 if o.z < 0 and o.x * s < 0 else o), 0.24, 0.05, BONE, f'limb{min(3, i * 4 // 17)}.{x}', rings=4)
        tg(CH + V((0.2 * s, -0.24, 0.02)), (0.5 * s, -0.5, -0.8), 0.6, 0.075, FUR, 'chest', rings=8, bend=V((-0.2 * s, 0.1, -1)), bendk=0.9)
    for c, a, k in (('Idle', 6, 1), ('Running_A', 11, 1), ('1H_Melee_Attack_Chop', 12, 1), ('Hit_A', 8, 0.5), ('Death_A', 6, 0.5)): O.key(c, lambda t, a=a, k=k: {f'limb{i}.{x}': ((1, 0, 0), a * (0.5 + 0.3 * i) * O.S(t, k, -0.13 * i + (0.2 if x == 'l' else 0))) for i in range(4) for x in 'lr'})
    def paint(b):
        bl = mix(rgb(14, 40, 62), rgb(48, 112, 152), 0.2 + 0.5 * b.g + 0.3 * b.noise(4.0, 3, 5)); bl = mix(bl, rgb(120, 180, 200), ss(0.75, 1.0, b.g) * 0.5) * b.occ; sk = C3(b, ((46, 28, 58), (106, 74, 124), (166, 130, 180)), 4.0); orr = mix(rgb(120, 48, 10), rgb(236, 150, 40), b.g) * b.occ; orr = mix(orr, rgb(40, 70, 90), ss(0.6, 0.75, b.noise(7.0, 2, 8)) * 0.7)
        body = mix(sk, bl, ss(0.42, 0.5, b.ax)); pale = C3(b, ((92, 66, 40), (184, 148, 100), (232, 206, 156))); body = mix(body, pale, ss(0.2, 0.6, b.front) * (b.ax < 0.34) * (b.z < CH.z + 0.1))
        return b.layer(body, ((LEGS, bl), (HEAD, mix(bl, rgb(90, 130, 190), ss(0.2, 0.8, b.front) * 0.4)), (PLATE, bl), (TRIM, MT(b, (110, 66, 16), (222, 164, 66))), (CLAW, mix(rgb(120, 66, 10), rgb(238, 180, 66), b.g) * b.occ), (BONE, C3(b, ((92, 66, 40), (184, 148, 100), (232, 206, 156)))), (FIN, orr), (FUR, sk), (EYE, rgb(255, 210, 90) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.85, glow=[EYE], strength=0.8)


@form
def kologarn():
    m = Man(KK, OUT, 'Kologarn', leg=0.75, sh=0.62, arm=2.1, w=1.55, ak=1.6, lk=0.6, hk=3.4, fk=0.4, waist=1.05, belly=0.0, hump=0.3, toes=0, fingers=0, wide=1.0, bend={'chest': 6, 'head': -6}, body_ratio=0.09); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    m.legs.clear(); visage(m, 1.65, at=(0, -0.1, 0.32), brow=1.1, jaw=1.1, eye=(0.026, 0.011, 0.014), nose=1.1); hp = m.hp; leaves(m, 0.32, 0.1, rows=5, wide=1.1, pid=BONE); mane(m, 0.62, 0.11, n=13, a0=0.8, cap=(0.15, 0.165, 0.15))
    # the great girdle he rises from, gold, a disc before; a red sash over it
    for r, z, h, p in ((0.74, 0.0, 0.18, PLATE), (0.68, 0.16, 0.2, TRIM), (0.6, 0.34, 0.12, PLATE)): lathe(m, (0, HP.y, z), (0, 0, 1), [(0, 0.2), (0, r), (h * 0.2, r + 0.05), (h * 0.8, r + 0.05), (h, r), (h, 0.2)], p, 'hips', 20)
    lathe(m, (0, HP.y - 0.66, 0.26), (0, -1, 0.05), [(0, 0.24), (0.08, 0.24), (0.1, 0.17), (0.07, 0.15), (0.14, 0.07), (0.15, 0)], TRIM, 'hips', 16); [m.ball((0.6 * math.sin(a), HP.y - 0.6 * math.cos(a) - 0.1 * math.cos(a), 0.26), 0.08, TRIM, 'hips', g=1) for a in (0.7, -0.7, 1.2, -1.2)]
    z0 = 0.46; pipe(m, [V((0.6 * math.sin(a), HP.y - 0.52 * math.cos(a), z0 + 0.12 + 0.05 * math.sin(3 * a))) for a in np.linspace(0, math.tau, 22)], lambda t: 0.17, CLOTH, 'hips', sides=8, flat=0.7)
    P = [V((-0.42, HP.y - 0.5, z0 + 0.1)), V((-0.5, CH.y - 0.36, CH.z - 0.1)), V((-0.42, CH.y - 0.36, CH.z + 0.2)), V((-0.4, CH.y - 0.05, CH.z + 0.5))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.17 - 0.03 * t, CLOTH, 'chest', sides=8, flat=0.4); lathe(m, P[1] + V((0.04, -0.06, 0.05)), (0, -1, 0.1), [(0, 0.17), (0.06, 0.17), (0.09, 0.1), (0.13, 0.0)], TRIM, 'chest', 12)
    u = bh('upperarm.r')
    for i in range(4): m.shell(-1, 'r', (-0.06 + 0.13 * i, 0, 0.1 - 0.05 * i), (0.4 - 0.03 * i, 0.44 - 0.03 * i, 0.16), LEATHER if i % 2 == 0 else PLATE, 0.15 + 0.25 * i, 0.6, bone='chest' if i < 1 else None, seg=18)
    m.cuff('upperarm.r', 0.3, 0.98, 0.05, 0.07, LEATHER, th=0.05, sides=13)
    for s, x in SIDES:
        rings(m, f'lowerarm.{x}', (0.02, 0.72), 0.05, 0.16, 0.05, TRIM, n=14); m.cuff(f'lowerarm.{x}', 0.12, 0.62, 0.04, 0.05, LEATHER, th=0.04, sides=13)
        # the hand: a slab of a palm and blunt block fingers, a thumb inside
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized(); Y = V((0, 1, 0)); block(m, h + d * 0.26, (0.56, 0.66, 0.34), d, Y, METAL, f'hand.{x}', 0.8)
        for k in range(4): y = (k - 1.5) * 0.17; dd = (d + V((0, 0.12 * (k - 1.5), -0.25))).normalized(); q = h + d * 0.52 + V((0, y, 0)); block(m, q + dd * 0.13, (0.32, 0.17, 0.22), dd, Y, METAL, f'hand.{x}', 0.82); d2 = (d * 0.6 + V((0, 0, -1))).normalized(); block(m, q + dd * 0.28 + d2 * 0.11, (0.28, 0.16, 0.19), d2, Y, METAL, f'hand.{x}', 0.8)
        dd = (d * 0.6 + V((0, -1, -0.3))).normalized(); block(m, h + d * 0.1 + V((0, -0.3, 0)) + dd * 0.14, (0.36, 0.2, 0.22), dd, (Y - dd * Y.dot(dd)).normalized(), METAL, f'hand.{x}', 0.8)
    def paint(b):
        cr = np.clip(cracks(b, 2.4, 0.022), 0, 1); st = C3(b, ((104, 66, 40), (198, 146, 98), (240, 202, 152)), 2.6); st = muscle(b, m, st, rgb(116, 74, 46), 0.5); st = mix(st, rgb(112, 62, 38), cr * 0.45); tat = ss(0.02, 0.008, np.abs(np.mod((b.x * 1.2 + b.z * 0.8 + 0.12 * b.noise(2, 2, 7)) * 2.6, 1) - 0.5)) * (b.x > 0.2) * (b.z > CH.z); st = mix(st, rgb(134, 70, 40), tat * 0.7); hd = mix(C3(b, ((84, 48, 26), (164, 104, 62), (216, 162, 108)), 3.0), rgb(90, 50, 30), cr * 0.4)
        return b.layer(st, ((HEAD, facepaint(b, m, st, rgb(110, 66, 40), rgb(150, 90, 66))), (HAIR, HR3(b, ((94, 54, 22), (186, 126, 66), (238, 190, 122)))), (BONE, HR3(b, ((130, 116, 92), (218, 206, 178), (252, 248, 232)))), (METAL, hd), (LEATHER, C3(b, ((44, 28, 18), (104, 72, 48), (158, 118, 82)), 8.0)), (PLATE, MT(b, (88, 60, 26), (196, 150, 78))), (TRIM, MT(b, (138, 88, 18), (255, 212, 104))), (CLOTH, C3(b, ((62, 6, 14), (150, 22, 38), (208, 66, 70)))), (EYE, rgb(70, 200, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.8, glow=[EYE], strength=0.9)


@form
def algalon():
    m = Man(KK, OUT, 'Algalon', leg=3.1, sh=0.36, arm=1.55, w=1.02, ak=0.95, lk=0.7, hk=1.2, fk=1.0, wide=1.2, waist=0.85, fingers=3, toes=0, bend={'chest': 4, 'head': -4}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, brow=0.8, jaw=1.0, eye=(0.026, 0.011, 0.015)); hp = m.hp; beard(m, 0.16, 0.05, rows=2)
    lathe(m, hp(0, 0.04, -0.12), (0, -0.05, 1), [(0, 0.13), (0, 0.2), (0.16, 0.21), (0.3, 0.16), (0.38, 0.05), (0.4, 0)], CLOTH, 'head', 14); ring(m.bits, hp(0, -0.08, 0.05), V((0, -1, 0.1)), 0.145, 0.05, 0.03, CLOTH, 'head', sides=18)
    for i in range(3): ring(m.bits, HD + V((0, -0.01, 0.02 - 0.05 * i)), V((0.15 * (i - 1), -0.1, 1)), 0.13 + 0.03 * i, 0.08, 0.04, CLOTH, 'chest', sides=16)
    m.belt(0.14, 0.12, CLOTH, th=0.035); m.skirt(HP.z + 0.14, 0.05, 0.23, 0.6, CLOTH, folds=9, wave=0.09, legs=0.5, y0=HP.y)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.0, 0.95, 0.03, 0.09, CLOTH, th=0.02); m.shell(s, x, (0.02, 0, 0.02), (0.17, 0.18, 0.09), CLOTH, 0.4)
    [pipe(m, [curve_([HD + V((0.05 * q, 0.13, 0.02)), HD + V((0.22 * q, 0.42, -0.02)), HD + V((0.3 * q, 0.7, -0.2 - 0.1 * abs(q))), HD + V((0.36 * q, 0.92, -0.12))], i / 9) for i in range(10)], lambda t: 0.055 * (1 - 0.6 * t), CLOTH, 'chest', sides=6, flat=0.4) for q in (-1.2, 0.2, 1.4)]
    # the stars he's drawn by, and the lines between
    star = lambda p, bn, r=0.06: (m.ball(p, r * 0.6, GLOW, bn, g=1, seg=8, rings=6), [tg(p, d, r * 2.1, r * 0.3, GLOW, bn, sides=4, rings=3) for d in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))])
    J = {}
    for s, x in SIDES:
        for bn, t in (('upperarm', 0.0), ('lowerarm', 0.0), ('hand', 0.3)): c = bh(f'{bn}.{x}').lerp(bt(f'{bn}.{x}'), t) + V((0, -0.17, 0.02)); J[bn + x] = (c, f'{bn}.{x}'); star(c, f'{bn}.{x}')
        for bn, z, dx in (('thigh', HP.z * 0.62, 0.17), ('shin', HP.z * 0.3, 0.26)): c = V((dx * s, HP.y - (0.4 if bn == 'thigh' else 0.52), z)); J[bn + x] = (c, f'upperleg.{x}'); star(c, f'upperleg.{x}')
    J['c'] = ((m.front(0, CH.z) or CH) + V((0, -0.06, 0)), 'chest'); J['h'] = ((m.front(0, HP.z + 0.14) or HP) + V((0, -0.08, 0)), 'hips'); star(J['c'][0], 'chest', 0.09); star(J['h'][0], 'hips', 0.075); star(hp(0, -0.16, 0.12), 'head', 0.045)
    line = lambda a, b_: pipe(m, [J[a][0].lerp(J[b_][0], t) for t in np.linspace(0, 1, 5)], lambda t: 0.011, GLOW, [J[a][1], J[b_][1]], sides=4)
    [line(a, b_) for a, b_ in (('c', 'upperarml'), ('c', 'upperarmr'), ('upperarml', 'lowerarml'), ('upperarmr', 'lowerarmr'), ('lowerarml', 'handl'), ('lowerarmr', 'handr'), ('c', 'h'), ('h', 'thighl'), ('h', 'thighr'), ('thighl', 'shinl'), ('thighr', 'shinr'))]
    # the globe at his left hand: a night-blue world, its lands gold, meridians of light
    e = bt('hand.l'); C = e + V((0.36, -0.24, 0.02)); R_ = 0.36; m.ball(C, R_, GEM, 'hand.l', g=0.5, seg=22, rings=16); [ring(m.bits, C, V((math.cos(a), math.sin(a), 0.2 * k)).normalized(), R_ + 0.004, 0.012, 0.01, GLOW, 'hand.l', sides=26) for k, a in enumerate((0.3, 1.4, 2.4))]; ring(m.bits, C, V((0.25, 0.1, 1)).normalized(), R_ + 0.09, 0.02, 0.016, GLOW, 'hand.l', sides=28)
    def paint(b):
        n = b.noise(2.2, 4, 3); sky = mix(rgb(8, 40, 92), rgb(26, 128, 196), ss(0.25, 0.8, n)); sky = mix(sky, rgb(56, 178, 220), ss(0.62, 0.85, b.noise(3.4, 3, 9)) * 0.6 + 0.25 * np.clip(b.up, 0, 1)); st = ss(0.8, 0.86, b.noise(60.0, 1, 12)); sky = mix(sky, rgb(220, 246, 255), st); land = ss(0.52, 0.56, b.noise(5.0, 3, 21)); gl = mix(mix(rgb(6, 20, 64), rgb(30, 74, 150), b.noise(4, 2, 2)), rgb(196, 140, 50), land)
        return b.layer(sky, ((HEAD, mix(sky, rgb(120, 220, 250), 0.5)), (HAIR, mix(sky, rgb(120, 220, 250), 0.35)), (GEM, gl), (GLOW, rgb(210, 246, 255) * one(b)), (EYE, rgb(255, 255, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GEM], strength=0.9)


@form
def titankeeper():
    m = Man(KK, OUT, 'Titankeeper', leg=2.7, sh=0.44, arm=1.5, w=1.2, ak=1.2, lk=1.1, hk=1.5, fk=1.2, wide=1.5, waist=1.0, fingers=3, toes=0, bend={'chest': 4, 'head': -4}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.35, brow=1.1, jaw=1.1, eye=(0.026, 0.011, 0.014)); hp = m.hp
    lathe(m, hp(0, 0.085, -0.14), (0, -0.1, 1), [(0, 0.2), (0, 0.26), (0.22, 0.26), (0.4, 0.21), (0.5, 0.08), (0.52, 0)], CLOTH, 'head', 14); ring(m.bits, hp(0, -0.09, 0.045), V((0, -1, 0.12)), 0.185, 0.16, 0.035, CLOTH, 'head', sides=18); leaves(m, 0.12, 0.06, rows=2, pid=CLOTH)
    lathe(m, V((0, CH.y, CH.z + 0.1)), (0, 0, 1), [(0, 0.4), (0, 0.46), (0.16, 0.36), (0.3, 0.2), (0.3, 0.14)], CLOTH, 'chest', 16)
    f = m.front(0, CH.z) or CH; g = m.front(0, HP.z) or HP; kz = bh('lowerleg.l').z
    for i in range(7):      # the scapular, in long folded strips from breast to knee
        x0 = 0.075 * (i - 3); P = [V((x0, f.y - 0.05, CH.z + 0.2)), V((x0 * 1.02, min(f.y, g.y) - 0.09, SP.z)), V((x0 * 1.1, g.y - 0.12, HP.z - 0.05)), V((x0 * 1.2, g.y - 0.14, kz - 0.06))]; pipe(m, [curve_(P, j / 9) for j in range(10)], lambda t, i=i: 0.05 - 0.006 * (i % 2), LEATHER if i % 2 else CLOTH, ['chest', 'spine', 'hips', 'hips'], sides=6, flat=0.7)
    slab(m, sym([(0, HP.z - 0.1), (0.24, HP.z - 0.1), (0.27, CH.z), (0.2, CH.z + 0.3), (0, CH.z + 0.3)]), CH.y + 0.24, CH.y + 0.32, CLOTH, 'chest', 0.9); m.belt(0.08, 0.1, LEATHER, th=0.04)
    for s, x in SIDES:
        for i in range(2): m.shell(s, x, (0.03 + 0.12 * i, 0, 0.09 - 0.06 * i), (0.24 - 0.03 * i, 0.26 - 0.03 * i, 0.12), PLATE, 0.25 + 0.3 * i, 0.6)
        m.cuff(f'lowerarm.{x}', 0.45, 0.95, 0.03, 0.05, CLOTH, th=0.03, sides=10); rings(m, f'lowerarm.{x}', (0.45, 0.72, 0.95), 0.05, 0.05, 0.02, LEATHER, n=10)
        m.cuff(f'lowerleg.{x}', -0.05, 0.4, 0.08, 0.05, PLATE, th=0.05, sides=10); k = bh(f'lowerleg.{x}'); m.ball((k.x, k.y - 0.16, k.z), (0.13, 0.08, 0.16), PLATE, f'lowerleg.{x}', g=0.8); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.02, 0.05, 0.03, LEATHER, f'lowerleg.{x}', sides=11) for t in (0.5, 0.66, 0.82)]
    boots(m, PLATE, 0.8)
    def paint(b):
        st = C3(b, ((66, 64, 52), (142, 138, 118), (198, 194, 172)), 4.0); st = mix(st, rgb(84, 80, 64), np.clip(cracks(b, 4.0), 0, 1) * 0.35); dk = C3(b, ((22, 20, 16), (58, 54, 44), (102, 96, 80)), 6.0); dk = dk * (0.86 + 0.22 * ss(0.35, 0.65, np.mod(b.z * 26, 1)) * ss(0.2, 0.6, np.mod(b.x * 26, 1)))
        return b.layer(st, ((LEGS, st), (HEAD, facepaint(b, m, st * 0.75, rgb(50, 46, 36), rgb(80, 74, 60))), (PLATE, st), (CLOTH, dk), (LEATHER, dk * 0.72), (EYE, rgb(130, 230, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.7, glow=[EYE], strength=0.7)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
