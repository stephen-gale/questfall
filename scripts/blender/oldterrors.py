# The rest of the old world's named bosses, made again to WoW's own proportions (Steve, 2026-12-24: every older mob held against a large
# picture of its own; these had been built from bossbrutes.py's and bossbeasts.py's older bodies).
#
#   taragamon    a felguard of slate-blue skin in red plate edged with cream, a crown of red blades, a slab of a sword with a red heart
#   kazzek       a doomguard, tawny, bone-white and black at the shoulder, great red wings with golden bones, no weapon but his hands
#   azrethok     a doomguard, tawny, black plate edged with gilt, a green stone in his breast, ragged brown wings, a crescent axe
#   thalnus      a blackened skeleton in chased pewter: winged shoulders, a broad belt, rags of a red hood and skirt, a green crystal
#   archaedus    a giant of green stone: a hood, a beard, a long open coat with worked edges, strapped shins, sandals, a square hammer
#   thermaplugg  an orange machine: a mouth of a hatch with the gnome in it, two lamps, a ringed hull on a steel cone, a ball and a claw
#   omen         a blue-white hound of two heads, red-eyed, a spiked collar over both necks, carved bands on his forelegs
#   (rivendere: RIDERS in naxxbeasts.py)
#
#   python scripts/blender/oldterrors.py <KayKit Adventurers dir> <out dir> <form> (omen: the Quaternius animals' dir first)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FORM_ = sys.argv[-1]
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def over(b, out, *q):
    for pid, c in q: out = np.where((b.pid == pid)[..., None], c, out)
    return out
if FORM_ == 'omen':
    import bpy
    from oldhounds import *
    OB.SRC, OB.OUT = sys.argv[1], os.path.abspath(sys.argv[2])
    @form
    def omen():
        b = rig('omen', 0.74, neck=[(0, -1.0, 1.42), (0, -1.34, 1.46), (0, -1.6, 1.44), (0, -1.82, 1.38)], trunk=[(-1.0, 1.24, 0.5, 1.2, 1, 1.1), (-0.45, 1.18, 0.42, 1.0, 1.4, 1), (0.1, 1.14, 0.34, 0.95, 1.4, 0.95), (0.6, 1.18, 0.36, 1.0, 1.1, 1.0), (-1.3, 1.24, 0.44, 1.35, 1, 0.95), (-1.6, 1.34, 0.32, 1.7, 1, 0.9)], legs=(0.42, (0.22, 0.17, 0.17), (0.24, 0.14, 0.14)), rump=(0, 0.86, 1.3), throat=(0.42, 0.34), hf=(0, -0.95, -0.3))
        H0, u0 = b.H.copy(), b.u; HM = []; OFF = 0.47; HK = 1.3
        for s in (1, -1):
            b.H = H0 + V((OFF * s, -0.22 + 0.06 * (s < 0), 0.0 + 0.08 * (s < 0))); b.u = u0; canine(b, HK, 1.02, gape=0.34); fangs(b, 0.32); ears(b, -0.05, 0.36, 0.38, 0.66, 0.2, out=0.4, back=0.8); b.eye(0.52, 0.3, 0.15, 0.085); HM.append(b.hm)
            for q in (1, -1):
                for k in range(5): b.tg(b.hp(0.1 - 0.07 * k, 0.46 * q, 0.2 - 0.17 * k), X * q * 0.7 - b.hf * 0.85 - b.up * (0.1 + 0.15 * k), 0.55, 0.17, FUR, part=b.hair, flat=0.5)
        bpy.ops.object.select_all(action='DESELECT'); [h.select_set(True) for h in HM]; bpy.context.view_layer.objects.active = HM[0]; bpy.ops.object.join(); b.hm = HM[0]; b.H = H0; b.u = u0
        # the collar: a broad dark band over both necks' root, spikes standing out of it all round
        c, d = V((0, -1.14, 1.36)), V((0, -1, 0.12)).normalized(); K.lathe(b.bits, c - d * 0.1, d, [(-0.02, 0.5), (0.0, 0.62), (0.24, 0.64), (0.26, 0.5)], SPIKE, 'Neck2', sides=22)
        for a in np.linspace(-2.2, 2.2, 11): e = V((math.sin(a), 0.12 * math.cos(a), math.cos(a))); b.tg(c + V((math.sin(a) * 0.61, 0.02, math.cos(a) * 0.61)), e, 0.5, 0.15, HORN, 'Neck2', sides=5, rings=4)
        yoke(b, ((-1.3, 1.25, 20, 150, 6, 0.6), (-1.05, 1.2, 0, 150, 8, 0.85), (-0.8, 1.15, 8, 125, 7, 0.8), (-0.5, 1.12, 0, 100, 5, 0.7), (-0.2, 1.1, 0, 80, 4, 0.6)), w=0.21); b.back([-1.1 + 0.2 * k for k in range(8)], lambda t: 1.0 - 0.5 * t, 0.2, FUR, d=(0, 0.8, 1), flat=0.5, bend=V((0, 1, 0)), bendk=0.4); b.toes(3, 0.11, claw=0.5); brush(b, 0.28, 0.7, 0.19)
        for k_, f in b.foot.items():
            if 'Front' in k_: bone = 'FrontLowerLeg.' + k_[-1]; K.lathe(b.bits, V((f.x, f.y, 0.36)), V((0, 0.06, 1)), [(0, 0.17), (0.0, 0.24), (0.04, 0.26), (0.08, 0.235), (0.26, 0.245), (0.3, 0.27), (0.34, 0.25), (0.34, 0.17)], SPIKE, bone, sides=14)
        BL = ((24, 78, 148), (76, 150, 214), (196, 232, 255)); LO = ((40, 108, 172), (112, 186, 232), (232, 249, 255)); wf = wolfish(b, HK, BL, LO, BL, (240, 252, 255), eye=(255, 50, 30), sock=(20, 40, 76), nail=((30, 34, 50), (16, 18, 28), (8, 8, 14)), leg=LO)
        def paint(p):
            ax = p.ax; p.ax = np.abs(ax - OFF); o = wf(p); p.ax = ax; gr = hides(p, ((18, 34, 40), (46, 80, 86), (96, 140, 142))); return np.where((p.pid == HORN)[..., None], horns(p, ((24, 40, 50), (56, 92, 104), (130, 176, 184))), np.where((p.pid == SPIKE)[..., None], mix(gr, gr * 1.6, ss(0.8, 0.95, 0.5 + 0.5 * np.sin(p.noise(2.2, 2, 4) * 40)) * 0.7), o))
        b.paint(paint, glow=(EYE,), strength=0.6)
elif FORM_ == 'taragamon':
    from oldfiends import *
    from oldfiends import FORMS as _F, felguard_
    _F.clear()
    @form
    def taragamon():
        def boss(m):
            hl = m.staff(-0.35, 0.2, 0.045, LEATHER); m.ball(hl(0, -0.38, 0), 0.08, METAL, 'hand.r', g=0.9); q = 1.3; m.blade(hl, [(-0.3 * q, 0.3 * q, 0.18), (-0.22 * q, 0.22 * q, 0.26), (-0.26 * q, 0.26 * q, 0.38), (-0.25 * q, 0.25 * q, 1.2), (-0.3 * q, 0.3 * q, 1.45), (-0.62, 0.62, 1.72), (-0.5, 0.66, 1.84), (-0.06, 0.5, 2.0), (0.4, 0.46, 2.2)], NOSE, th=0.05); m.blade(hl, [(-0.17, 0.17, 0.42), (-0.17, 0.17, 1.2), (-0.21, 0.21, 1.45), (-0.4, 0.4, 1.7), (-0.05, 0.3, 1.82)], GLOW, th=0.08); [m.tg(hl(q * (0.3 - 0.02 * k), 0.26 + 0.12 * k, 0), hl(q, 0.35, 0) - hl(0, 0, 0), 0.2, 0.06, NOSE, 'hand.r', rings=4) for q in (1, -1) for k in range(3)]
            [m.tg(m.hp(x, 0.03, 0.12), (dx, 0.15, 1), L, 0.085, BONE, flat=0.6, rings=8, bend=V((-dx, 0, 1)), bendk=0.4) for x, dx, L in ((-0.07, 0.42, 1.15), (0.0, 0.0, 1.5))]
        def coat(b, o, m):
            T = ((22, 27, 38), (62, 72, 92), (126, 138, 158)); sk = muscle(b, m, C3(b, T, 4.0), rgb(*T[0]), 0.6); rd = MT(b, (76, 8, 8), (206, 44, 34)); rd = rd * (0.6 + 0.4 * b.occ); cr = MT(b, (140, 96, 66), (250, 226, 196)); hd = facepaint(b, m, sk, rgb(16, 18, 26), rgb(30, 24, 34)); base = np.where((b.pid == 1)[..., None], sk, o); base = np.where((b.pid == 1)[..., None] & (b.ax > abs(bh('hand.l').x) - 0.06), rd * 0.9, base); rp = (b.x < -0.2) & (b.z > m.CH.z - 0.02); rd = np.where(rp, MT(b, (30, 18, 14), (104, 70, 54)), rd); cr = np.where(rp, MT(b, (84, 50, 24), (206, 156, 96)), cr); return over(b, base, (0, sk), (HEAD, hd), (PLATE, rd), (LEGS, rd), (METAL, cr), (BONE, mix(C3(b, ((70, 6, 10), (170, 26, 28), (236, 90, 74))), rgb(250, 210, 180), ss(0.8, 1, b.g) * 0.5)), (NOSE, MT(b, (70, 58, 62), (184, 168, 170))), (GLOW, mix(rgb(120, 6, 8), rgb(255, 70, 50), ss(0.2, 0.8, 0.5 + 0.5 * np.sin(b.noise(9.0, 2, 3) * 30)))))
        felguard_('Taragamon', boss, coat)
elif FORM_ in ('kazzek', 'azrethok'):
    from outhalls import *
    from outhalls import FORMS as _F, doomguard_, PLATE, WING
    from oldtrolls import C3, MT, muscle
    _F.clear()
    TAWNY = ((92, 42, 14), (172, 100, 46), (230, 166, 100))
    def tawny(b, o, m, pl, gd, web, horn, glow, T=TAWNY):
        sk = muscle(b, m, C3(b, T, 4.5), rgb(*T[0]), 0.6); hd = mix(sk, rgb(60, 22, 10), np.exp(-(((b.ax - 0.078) / 0.05) ** 2 + ((b.z - m.HC.z - 0.03) / 0.03) ** 2)) * ss(0.1, 0.5, b.front) * 0.85); known = np.isin(b.pid, [PLATE, METAL, WING, CLOTH, CLAW, LEATHER, BONE, MOUTH, FIN, GLOW, EYE]); o = np.where(known[..., None], o, sk)
        return over(b, o, (HEAD, hd), (PLATE, pl), (METAL, gd), (WING, web), (CLOTH, pl), (CLAW, b.horn(rgb(50, 34, 26), rgb(120, 90, 68), rgb(190, 160, 130))), (BONE, horn), (GLOW, glow), (EYE, rgb(255, 210, 90) * one(b)))
    @form
    def kazzek():
        def straps(m): [N.panel(m.bits, [V((x, (m.front(x, z) or m.CH).y - 0.03, z)) for x, z in ((0.24 * s, m.CH.z + 0.16), (0.1 * s, m.CH.z), (-0.06 * s, m.CH.z - 0.2), (-0.2 * s, m.CH.z - 0.4))], 0.035, 0.03, FIN, 'chest') for s in (1, -1)]; m.ball(m.front(0.02, m.CH.z - 0.12) + V((0, -0.05, 0)), (0.07, 0.03, 0.07), METAL, 'chest')
        def coat(b, o, m):
            u = bh('upperarm.l'); bn = C3(b, ((120, 100, 80), (214, 196, 170), (252, 244, 228)), 3.0); dk = C3(b, ((18, 14, 18), (52, 42, 48), (104, 92, 96)), 3.0); pl = np.where((b.ax > 0.24) & (b.z > m.CH.z - 0.1), mix(bn, dk, ss(0.55, 0.66, 0.5 + 0.5 * np.sin(b.noise(3.0, 2, 4) * 34))), dk); web = mix(rgb(48, 12, 16), rgb(124, 34, 32), ss(0.0, 0.9, b.g)) * (0.75 + 0.35 * b.noise(5.0)) * b.occ
            return tawny(b, o, m, pl, MT(b, (112, 74, 32), (246, 206, 130)), web, b.horn(rgb(120, 70, 24), rgb(214, 156, 76), rgb(255, 224, 150)), mix(rgb(200, 60, 10), rgb(255, 200, 80), b.g))
        doomguard_('Kazzek', straps, lambda b, o, m: over(b, coat(b, o, m), (40, b.horn(rgb(120, 66, 20), rgb(216, 150, 72), rgb(255, 220, 146)))), leg=2.75, head=1.05, wrist=(0.5, 0.45, 1.15), web=[(2.1, 0.25, 0.42), (2.3, 0.3, -0.2), (1.75, 0.3, -0.7), (0.95, 0.28, -1.0)], root=(0.02, 0.06, 0.05), gem=False, tall=False)
    @form
    def azrethok():
        def boss(m):
            hl = m.staff(-0.35, 0.72, 0.034, LEATHER); [ring(m.bits, hl(0, q, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.034, 0.06, 0.022, METAL, 'hand.r', sides=9) for q in (-0.32, 0.3, 0.68)]; m.blade(hl, [(0.02, 0.12, 0.42), (0.02, 0.34, 0.26), (0.02, 0.46, 0.38), (0.02, 0.5, 0.56), (0.02, 0.46, 0.74), (0.02, 0.34, 0.86), (0.02, 0.12, 0.68)], FIN, th=0.035); m.tg(hl(-0.02, 0.55, 0), hl(-1, 0.2, 0) - hl(0, 0, 0), 0.26, 0.07, FIN, 'hand.r', rings=4)
        def coat(b, o, m):
            web = mix(rgb(44, 26, 26), rgb(120, 84, 80), ss(0.0, 0.9, b.g)) * (0.75 + 0.35 * b.noise(5.0)) * b.occ; gd = MT(b, (92, 78, 30), (234, 214, 128)); pl = C3(b, ((18, 16, 20), (52, 48, 56), (108, 102, 112)), 3.0); pl = mix(pl, gd, ss(0.6, 0.8, np.sin(b.noise(3.0, 2, 4) * 40)) * 0.3); return tawny(b, o, m, pl, gd, web, b.horn(rgb(16, 14, 18), rgb(54, 50, 56), rgb(128, 120, 126)), mix(rgb(20, 140, 40), rgb(160, 255, 140), ss(0.2, 0.9, b.up)) * one(b), ((66, 24, 10), (132, 60, 28), (190, 114, 64)))
        doomguard_('Azrethok', boss, lambda b, o, m: over(b, coat(b, o, m), (40, b.horn(rgb(66, 26, 12), rgb(136, 66, 34), rgb(200, 120, 74)))), leg=2.75, head=1.12, wrist=(0.34, 0.45, 1.3), web=[(1.75, 0.25, 0.0), (1.7, 0.3, -0.55), (1.2, 0.3, -1.05), (0.55, 0.28, -1.3)], root=(0.02, 0.06, 0.0), tall=False)
elif FORM_ == 'thermaplugg':
    from ulduarbots import *
    from ulduarbots import FORMS as _F
    _F.clear()
    @form
    def thermaplugg():
        m = bare('Thermaplugg', leg=2.15, sh=0.74, arm=1.5, w=1.2, wide=2.1, spine=1.15); HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; c = V((0, CH.y, 0)); z = CH.z; h0 = HP.z - 0.05
        # the hull: a steel cone narrowing to the waist, an eight-sided ring of orange over it, a round port in the middle
        K.lathe(m.bits, c + V((0, 0, h0)), V((0, 0, 1)), [(0, 0), (0, 0.26), (0.1, 0.34), (z - h0 - 0.02, 0.62), (z - h0, 0)], STEEL, 'chest', sides=10); K.lathe(m.bits, c + V((0, 0, z - 0.06)), V((0, 0, 1)), [(0, 0.5), (0, 0.68), (0.06, 0.76), (0.22, 0.74), (0.34, 0.6), (0.36, 0.4), (0.34, 0)], HULL, 'chest', sides=10); drum(c + V((0, 0, h0 - 0.12)), c + V((0, 0, h0 + 0.02)), 0.24, 0.26, DARK, 'hips', 10); pc = c + V((0, -0.5, z - 0.3)); drum(pc + V((0, 0.2, 0)), pc + V((0, -0.05, 0)), 0.24, 0.22, HULL, 'chest', 8, 0.1); drum(pc + V((0, -0.04, 0)), pc + V((0, -0.08, 0)), 0.14, 0.13, STEEL, 'chest', 10); ball(pc + V((0, -0.07, 0)), (0.08, 0.03, 0.08), DARK, 'chest'); [box(c + V((0, -0.74, z + 0.06 + 0.07 * i)), (0.36, 0.05, 0.035), DARK, 'chest', 0.01) for i in range(2)]
        # the hood: open before, a shell behind and over, the gnome in it
        q = c + V((0, -0.02, z + 0.3)); K.lathe(m.bits, q, V((0, 0, 1)), [(0, 0.3), (0, 0.42), (0.1, 0.44), (0.12, 0.38), (0.06, 0.3)], HULL, 'head', sides=10); slab(m, sym([(0.0, q.z + 0.05), (0.36, q.z + 0.05), (0.4, q.z + 0.36), (0.26, q.z + 0.6), (0, q.z + 0.68)]), q.y + 0.06, q.y + 0.36, HULL, 'head', 0.84); slab(m, sym([(0.0, q.z + 0.5), (0.3, q.z + 0.44), (0.24, q.z + 0.62), (0, q.z + 0.7)]), q.y - 0.36, q.y + 0.16, HULL, 'head', 0.84); [box(q + V((0, -0.35, 0.52 + 0.06 * i)), (0.26, 0.05, 0.03), DARK, 'head', 0.01) for i in range(2)]
        g = q + V((0, -0.12, 0.26)); ball(g, (0.15, 0.14, 0.16), SKIN, 'head', 12, 9); ball(g + V((0, -0.14, -0.04)), (0.035, 0.05, 0.035), SKIN, 'head'); box(g + V((0, 0.02, -0.2)), (0.26, 0.2, 0.16), PIPE, 'head', 0.03)
        for s in (1, -1): drum(g + V((0.065 * s, -0.09, 0.03)), g + V((0.068 * s, -0.17, 0.03)), 0.06, 0.055, BRASS, 'head', 10); ball(g + V((0.068 * s, -0.17, 0.03)), (0.044, 0.02, 0.044), FIRE, 'head', g=1); ball(g + V((0.16 * s, 0, 0.01)), (0.04, 0.06, 0.07), SKIN, 'head')
        for s, x in SIDES:
            lamp(q + V((0.5 * s, -0.16, 0.42)), (0.05 * s, -1, 0.05), 0.14, 'head'); drum(q + V((0.5 * s, 0.14, 0.42)), q + V((0.5 * s, -0.12, 0.42)), 0.1, 0.17, STEEL, 'head', 10); drum(q + V((0.36 * s, 0.1, 0.36)), q + V((0.5 * s, 0.1, 0.42)), 0.07, 0.07, DARK, 'head', 7); spike(q + V((0.46 * s, 0.14, 0.5)), q + V((0.74 * s, 0.2, 1.0)), 0.16, HULL, 'head', 4)
            ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
            m.ball(ua + V((0.06 * s, 0, 0.12)), (0.36, 0.4, 0.32), TRIM, 'chest', rot((0, 1, 0), 0.35 * s), 0.7, 10, 7); m.ball(ua + V((0.2 * s, 0, 0.0)), (0.32, 0.36, 0.28), HULL, uo, rot((0, 1, 0), 0.6 * s), 0.7, 10, 7); drum(ua + D * 0.12 + V((0, -0.34, 0.08)), ua + D * 0.12 + V((0, -0.42, 0.08)), 0.1, 0.09, BRASS, uo, 8); drum(ua, la, 0.11, 0.11, DARK, uo, 8); ball(la, 0.16, STEEL, lo); drum(la, le, 0.14, 0.19, STEEL, lo, 8); drum(la.lerp(le, 0.35), la.lerp(le, 0.85), 0.21, 0.27, HULL, lo, 8, 0.12); [spike(la.lerp(le, 0.6) + V((0, 0.22 * j, 0.12)), la.lerp(le, 0.2) + V((0, 0.34 * j, 0.34)), 0.12, HULL, lo, 4) for j in (-1, 1)]
            if s < 0: ball(he + D * 0.2, 0.36, STEEL, n, 14, 10); drum(he - D * 0.06, he + D * 0.0, 0.2, 0.22, HULL, n, 10)
            else:
                drum(he + V((0, -0.42, 0)) - D * 0.02, he + V((0, 0.42, 0)) - D * 0.02, 0.2, 0.2, STEEL, n, 12); [drum(he + V((0, 0.3 * j, 0)) - D * 0.02, he + V((0, 0.36 * j, 0)) - D * 0.02, 0.225, 0.225, DARK, n, 12) for j in (-1, 1)]; [drum(he + V((0, 0.42 * j, 0)) - D * 0.02, he + V((0, 0.54 * j, 0)) - D * 0.02, 0.1, 0.09, TRIM, n, 8) for j in (-1, 1)]
                [(drum(he + D * 0.12 + V((0, 0.24 * j, 0)), he + D * 0.36 + V((0, 0.26 * j, 0)), 0.09, 0.1, DARK, n, 8), spike(he + D * 0.34 + V((0, 0.26 * j, 0)), he + D * 0.66 + V((0, 0.16 * j, 0)), 0.15, HULL, n, 4)) for j in (-1, 1)]
            u0, u1 = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); k = f'lowerleg.{x}'; ball(u0, 0.16, TRIM, f'upperleg.{x}'); drum(u0, l0, 0.12, 0.12, STEEL, f'upperleg.{x}', 8); drum(l0 - D * 0.18, l0 + D * 0.18, 0.13, 0.13, DARK, k, 9); drum(l0, V((f.x, f.y, 0.4)), 0.12, 0.14, STEEL, k, 8); [spike(l0 + V((0.12 * j, -0.05, 0.0)), l0 + V((0.24 * j, -0.05, 0.3)), 0.1, HULL, k, 4) for j in (-1, 1)]
            K.lathe(m.bits, V((f.x, f.y - 0.06, 0.62)), V((0, 0, -1)), [(0, 0), (0, 0.13), (0.1, 0.17), (0.2, 0.33), (0.25, 0.33), (0.25, 0)], HULL, k, sides=8); K.lathe(m.bits, V((f.x, f.y - 0.06, 0.0)), V((0, 0, 1)), [(0, 0), (0, 0.33), (0.05, 0.37), (0.3, 0.35), (0.36, 0.26), (0.36, 0)], STEEL, f'foot.{x}', sides=8); [ball((f.x + 0.35 * math.sin(a), f.y - 0.06 - 0.35 * math.cos(a), 0.12), 0.035, DARK, f'foot.{x}', 6, 4) for a in np.linspace(-1.5, 1.5, 6)]
        done(m, dict(hull=((110, 40, 6), (222, 118, 24), (255, 196, 90)), steel=((54, 54, 66), (130, 130, 146), (208, 208, 218)), trim=((92, 46, 14), (190, 118, 40), (250, 206, 112)), trim2=((92, 16, 12), (190, 50, 36), (244, 126, 100)), lamp=(255, 246, 150), fire=(110, 255, 90), skin=((58, 70, 30), (138, 156, 84), (204, 216, 146))), k=0.86)
elif FORM_ == 'thalnus':
    from naxxfolk import *
    from naxxfolk import FORMS as _F
    from oldtrolls import C3, MT, make, unpack
    from oldlords import scroll, wand, rings, spikepad
    _F.clear()
    @form
    def thalnus():
        m = Man(KK, OUT, 'Thalnus', leg=3.1, sh=0.4, arm=1.4, w=0.3, ak=0.25, lk=0.25, hk=0.3, fk=0.4, toes=0, waist=0.8, wide=1.35, bend={'chest': 5, 'head': -5}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
        bones(m, ribs=6, k=1.1); fingers(m, 0.18, 0.95); skullhead(m, (0, -0.06, 0.14), 1.05, 0.01); hp = m.hp; m.eyes(0.052, 0.025, (0.02, 0.016, 0.018), 0)
        # what's left of a red hood standing behind the skull, a breast of torn pale cloth, a broad worked belt
        [tg(hp(0.13 * math.sin(a), 0.07 + 0.04 * j, 0.03 + 0.1 * math.cos(a)), (0.8 * math.sin(a), 0.45 + 0.3 * j, 0.15 + 0.9 * math.cos(a)), 0.2 + 0.07 * (i % 2), 0.1, CLOTH, flat=0.3, rings=5, sides=6) for j in (0, 1) for i, a in enumerate(np.linspace(-2.0, 2.0, 9))]; m.ball(hp(0, 0.1, 0.03), (0.17, 0.1, 0.2), CLOTH, 'head', g=0.3); K.lathe(m.bits, HD + V((0, 0.02, -0.2)), V((0, -0.05, 1)), [(0, 0.27), (0.08, 0.22), (0.17, 0.13), (0.17, 0.1)], CLOTH, 'chest', sides=16)
        K.lathe(m.bits, SP + V((0, 0.02, 0.0)), V((0, -0.02, 1)), [(0, 0.17), (0, 0.23), (0.16, 0.3), (0.34, 0.35), (0.5, 0.31), (0.58, 0.2)], FUR, 'chest', sides=20); [tg(SP + V((0.2 * math.sin(a), 0.02 - 0.2 * math.cos(a), 0.06)), (0.1 * math.sin(a), -0.1 * math.cos(a), -1), 0.22 + 0.1 * (i % 2), 0.075, FUR, 'spine', flat=0.25, rings=4) for i, a in enumerate(np.linspace(-2.6, 2.6, 11))]
        K.lathe(m.bits, HP + V((0, 0.02, -0.1)), V((0, 0, 1)), [(0, 0.22), (0, 0.3), (0.05, 0.31), (0.16, 0.27), (0.3, 0.28), (0.36, 0.31), (0.38, 0.24)], PLATE, 'hips', sides=20); f = HP + V((0, -0.27, 0)); N.panel(m.bits, [f + V((0, -0.03, 0.14)), f + V((0, -0.06, -0.02)), f + V((0, -0.04, -0.22))], 0.24, 0.035, PLATE, 'hips', taper=0.75); K.lathe(m.bits, HP + V((0, 0.02, 0.2)), V((0, 0, 1)), [(0, 0.3), (0, 0.325), (0.04, 0.325), (0.04, 0.3)], METAL, 'hips', sides=20)
        for y, w, z1 in ((-0.27, 0.2, 0.3), (0.24, 0.3, 0.16)):
            N.panel(m.bits, [V((0.02 * math.sin(4 * t), y * (1 + 0.25 * t), HP.z + (z1 + 0.1 - HP.z) * t)) for t in np.linspace(0, 1, 9)], w, 0.025, CLOTH, 'hips', taper=0.12); [tg(V((w * j * 0.85, y * 1.25, z1 + 0.26)), (0.1 * j, 0, -1), 0.24 + 0.09 * (k % 2), 0.075, CLOTH, 'hips', flat=0.25, rings=4) for k, j in enumerate((-0.9, -0.45, 0, 0.45, 0.9))]
        def tube(p, q, rs, pid, bone, sides=14): d = q - p; K.lathe(m.bits, p, d.normalized(), [(0, rs[0] * 0.7)] + [(d.length * i / (len(rs) - 1), r) for i, r in enumerate(rs)] + [(d.length, rs[-1] * 0.7)], pid, bone, sides=sides)
        for s, x in SIDES:
            u = bh(f'upperarm.{x}'); la, ha = bh(f'lowerarm.{x}'), bh(f'hand.{x}')
            for i, (dx, dz, q, a) in enumerate(((-0.02, 0.12, 1.05, 0.2), (0.09, 0.02, 1.0, 0.5), (0.17, -0.1, 0.86, 0.8))): m.shell(s, x, (dx, 0, dz), (0.25 * q, 0.27 * q, 0.13 * q), PLATE, a, 0.6, **(dict(bone='chest') if i == 0 else {}))
            [tg(u + V((0.08 * s, 0.1 * j, 0.2)), (1 * s, 0.2 * j, 0.32), 0.42, 0.13, PLATE, 'chest', flat=0.4, rings=6, bend=V((0, 0, 1)), bendk=0.4) for j in (-1, 1)]
            tube(la.lerp(ha, 0.12), la.lerp(ha, 0.95), (0.17, 0.15, 0.12), PLATE, f'lowerarm.{x}'); tube(la.lerp(ha, 0.88), la.lerp(ha, 0.98), (0.14, 0.14), METAL, f'lowerarm.{x}'); [tg(la.lerp(ha, 0.3) + V((0, 0.08 * j, 0.1)), la - ha + V((0, 0.12 * j, 0.22)), 0.36, 0.11, PLATE, f'lowerarm.{x}', flat=0.45, rings=5) for j in (-1, 1)]
            k, f_ = bh(f'lowerleg.{x}'), bh(f'foot.{x}'); f0 = V((f_.x, f_.y + 0.02, 0.1)); tube(k.lerp(f0, 0.38), f0, (0.17, 0.15, 0.13, 0.14), PLATE, f'lowerleg.{x}'); [tube(k.lerp(f0, t), k.lerp(f0, t + 0.08), (0.185 - 0.05 * t, 0.185 - 0.05 * t), METAL, f'lowerleg.{x}') for t in (0.36, 0.74)]; [tg(k.lerp(f0, 0.45) + V((0.07 * j, -0.13, 0)), (0.2 * j, -0.12, 1), 0.24, 0.1, METAL, f'lowerleg.{x}', flat=0.4, rings=4) for j in (-1, 1)]
            m.ball((f_.x, f_.y - 0.15, 0.09), (0.15, 0.27, 0.12), PLATE, f'toes.{x}', g=0.5); m.ball((f_.x, f_.y - 0.15, 0.03), (0.165, 0.285, 0.04), METAL, f'toes.{x}', g=0.3)
        wand(m)
        def paint(b):
            bn = C3(b, ((22, 26, 36), (62, 70, 84), (126, 136, 148)), 4.0); pw = MT(b, (34, 40, 54), (140, 150, 168)); pw = mix(pw, rgb(196, 206, 220), scroll(b, 8.0) * 0.6); return b.layer(bn, ((LEGS, bn), (HEAD, sockets(b, m, bn * 0.7, (8, 10, 18))), (BONE, bn), (PLATE, pw), (METAL, MT(b, (84, 78, 72), (222, 212, 196))), (CLOTH, C3(b, ((48, 8, 22), (122, 26, 52), (186, 74, 100)), 3.0)), (FUR, mix(C3(b, ((60, 50, 46), (128, 114, 102), (186, 172, 154)), 3.0), rgb(48, 20, 28), ss(0.62, 0.75, b.strands(10.0, 5, (1, 1, 0.12), 20)) * 0.6)), (LEATHER, C3(b, ((22, 18, 28), (62, 54, 72), (114, 104, 124)))), (GEM, mix(rgb(10, 140, 30), rgb(150, 255, 150), b.g)), (GLOW, mix(rgb(10, 140, 30), rgb(150, 255, 150), b.g)), (MOUTH, rgb(12, 10, 16) * one(b)), (EYE, rgb(130, 200, 255) * one(b))))
        m.paint(FORM, paint, glow=[EYE, GEM, GLOW], strength=0.6)
elif FORM_ == 'archaedus':
    from oldchiefs import *
    from oldchiefs import FORMS as _F
    from oldlords import hoodcap, collar
    _F.clear()
    @form
    def archaedus():
        m = Man(KK, OUT, 'Archaedus', **{**MAN, 'sh': 0.4, 'w': 1.16, 'ak': 1.12, 'lk': 1.08, 'leg': 3.2, 'hk': 1.35, 'fk': 1.35, 'toes': 5, 'wide': 1.6}); tg, HP, SP, CH, HD = unpack(m); m.w_ = 1.16; visage(m, 1.14, brow=0.95, jaw=1.15, eye=(0.03, 0.014, 0.014)); hp = m.hp; hoodcap(m, CLOTH); [tg(hp(0.028 * j, -0.13 + 0.01 * abs(j), -0.1), (0.1 * j, -0.35, -1), 0.34 - 0.035 * abs(j), 0.075, HAIR, part=m.hair, rings=7) for j in range(-3, 4)]; [tg(hp(0.012 * s, -0.17, -0.045), (0.7 * s, -0.1, -0.8), 0.14, 0.035, HAIR, rings=4) for s in (1, -1)]; lathe(m, HD + V((0, 0.02, -0.18)), V((0, -0.1, 1)), [(0, 0.32), (0.08, 0.26), (0.18, 0.18), (0.18, 0.14)], CLOTH, 'chest', 18)
        # the coat: open down the front to the thigh, its edges worked; under it a banded shirt and a cloth at the loins
        m.skirt(HP.z + 0.12, 0.82, 0.41, 0.5, CLOTH, n=34, rows=6, wave=0.03, folds=9, legs=0.5, gap=0.42); [[N.panel(m.bits, [V((x * s, (m.front(x * s, z) or CH).y - 0.035, z)) for z in np.linspace(HD.z - 0.14, HP.z + 0.1, 8)], w, 0.03, p, 'chest') for x, w, p in ((0.2, 0.14, CLOTH), (0.13, 0.05, TRIM))] for s in (1, -1)]; [cord(m, [V((0.17 * s, HP.y - 0.36, HP.z + 0.1)), V((0.2 * s, HP.y - 0.44, HP.z - 0.2)), V((0.22 * s, HP.y - 0.49, 0.84))], 0.034, TRIM, 'hips', n=10, sides=6) for s in (1, -1)]
        for z in (CH.z, CH.z - 0.13, CH.z - 0.26): N.girdle(m.bits, m.btree, z, 0.0, 0.05, 0.022, PL, 'chest' if z > SP.z + 0.14 else 'spine', far=0.5)
        m.belt(0.04, 0.12, PL, th=0.05); f = m.front(0, HP.z + 0.06) or HP; N.panel(m.bits, [f + V((0, -0.05, 0.0 - 0.6 * t)) for t in np.linspace(0, 1, 6)], 0.2, 0.03, PL, 'hips', taper=0.1)
        for s, x in SIDES:
            m.shell(s, x, (0.02, 0, 0.06), (0.24, 0.27, 0.14), PL, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.14, 0, -0.02), (0.2, 0.24, 0.11), TRIM, 0.65, 0.55); m.cuff(f'upperarm.{x}', 0.4, 0.75, 0.03, 0.05, CLOTH, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', 0.35, 0.95, 0.04, 0.06, PL, th=0.035, sides=14); rings(m, f'lowerarm.{x}', (0.38, 0.92), 0.06, 0.06, 0.026, TRIM, 14)
            m.cuff(f'upperleg.{x}', 0.75, 1.02, 0.04, 0.06, PL, th=0.03, sides=14); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.15, 0.02)), (0.15, 0.07, 0.18), TRIM, f'lowerleg.{x}', g=0.8); m.cuff(f'lowerleg.{x}', 0.0, 0.35, 0.05, 0.05, TRIM, th=0.035, sides=14)
            for i, t in enumerate((0.45, 0.6, 0.75, 0.9)): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, (d + V((0.55 * (-1) ** i, 0.1, 0))).normalized(), r + 0.02, 0.055, 0.024, PL, f'lowerleg.{x}', sides=13)
            q = bh(f'foot.{x}'); m.ball((q.x, q.y - 0.1, 0.025), (0.19, 0.35, 0.028), WOOD, f'toes.{x}', g=0.1); [m.ball((q.x + 0.055 * j, q.y - 0.36 + 0.018 * j * j, 0.06), (0.036, 0.08, 0.04), LEGS, f'toes.{x}', g=0.7) for j in (-2, -1, 0, 1, 2)]; ring(m.bits, V((q.x, q.y - 0.12, 0.1)), V((0, 1, 0.3)), 0.16, 0.08, 0.026, PL, f'foot.{x}', sides=13)
        hl = m.staff(-0.6, 0.8, 0.042, WOOD); slab_h(m, hl, 0.88, (0.3, 0.19, 0.2)); m.tg(hl(0, 1.02, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.16, 0.12, TRIM, 'hand.r', rings=3); m.ball(hl(0, -0.62, 0), 0.07, TRIM, 'hand.r')
        def paint(b):
            st = lambda k, q=3.0: C3(b, tuple(tuple(int(v * k) for v in c) for c in ((40, 56, 48), (96, 118, 102), (160, 180, 158))), q); n = ss(0.5, 0.9, b.noise(9.0, 3, 5)) * 0.3; run = ss(0.6, 0.7, 0.5 + 0.5 * np.sin(b.z * 95) * np.sin(b.x * 90)); sk = muscle(b, m, st(0.95), rgb(48, 66, 58), 0.6); q = lambda c: mix(c, c * 0.6, n); body = np.where((b.z < CH.z + 0.18) & (b.ax < 0.4), st(0.8), sk); body = np.where((b.ax > 0.12) & (b.ax < 0.42) & (b.z < CH.z + 0.2) & (b.z > HP.z), st(0.55), body)
            return b.layer(q(body), ((LEGS, q(sk)), (HEAD, q(facepaint(b, m, sk, rgb(26, 38, 34), rgb(60, 76, 68)))), (HAIR, q(st(0.7, 8.0))), (CLOTH, q(st(0.42))), (TRIM, mix(st(1.0), st(0.62), run * 0.6)), (PL, q(st(0.78))), (WOOD, q(st(0.45))), (METAL, q(st(1.1))), (MOUTH, rgb(20, 30, 26) * one(b)), (EYE, rgb(150, 255, 235) * one(b))))
        m.paint(FORM, paint, glow=[EYE], strength=1.0)


if __name__ == '__main__': FORMS[FORM_]()
