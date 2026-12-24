# Icecrown Citadel's ordinary folk (Man, outkit.py; citadelfolk.py's kit), each off its own WoW picture:
#
#   thedamned     a stooped tawny skeleton too big for its legs: a gaping fanged skull with a horn at the cheek and long fair hair, three
#                 tall bone spikes from the shoulders, skulls hung at the belly, a sword's blade for each forearm
#   throneservant a vrykul long dead in his armour: bare skull and ribs, dark winged plates at the shoulder, a broad belt of knotwork,
#                 a teal kilt to the shins, wide boots
#   cultzealot    dark violet-black plate all over, spikes at the shoulder, a crown of a helm with a violet jewel stood up in it, a jagged
#                 pale sword (the Cult's melee: zealots, fanatics, disciples)
#   cultadherent  a grey-green elf in a close violet hood and a long dark gown, a staff with a crown of prongs, violet fire in his hand
#   plaguegnome   an undead gnome: great green goggles over a leather mask, a white shock of hair, tan apron, blue breeches, pistons on his back
#   pusthorror    a hulk of green flesh gone soft: yellow boils over its shoulders, a small dark head low between them, a violet belly wound
#                 and loincloth, bound wrists and shins
#   bloodknight   a darkfallen elf in long red-brown mail skirts, bronze pauldrons alight, dark hair to the waist, a broad blade lit red
#   darkmage      his sister: lilac hair, black gown with a stomacher of red jewels in orange, green fire at the shoulder
#   tactician     brown leathers, a burst of spines at each shoulder, white hair, a curved knife in either hand
#
#   python scripts/blender/citadelmen.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from citadelfolk import *
from citadelfolk import FORMS as _C, tube, unpack, coated
from outhalls import visage, facepaint
from herokit import Hero
from kinds import stand
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def wrap(m, bone, t0, t1, n, out=0.02, pid=FUR):      # a binding of cloth in turns
    for i in range(n): c, d, r = m.on(bone, t0 + (t1 - t0) * i / max(1, n - 1)); ring(m.bits, c, (d + V((0.12 * (-1) ** i, 0.1, 0))).normalized(), r + out, 0.13, 0.03, pid, bone, sides=11, bulge=0.012)


@form
def thedamned():
    m = Man(KK, OUT, 'Thedamned', leg=2.5, sh=0.4, arm=1.95, w=0.38, ak=0.32, lk=0.3, hk=0.4, fk=0.9, toes=4, waist=0.8, wide=1.45, digi=0.7, spine=1.2, bend={'spine': 14, 'chest': 24, 'head': -30}, body_ratio=0.1); tg, HP, SP, CH, HD = unpack(m)
    bones(m, ribs=5, k=1.25); skullhead(m, (0, -0.36, -0.02), 2.3, 0.11); hp = m.hp; m.eyes(0.052, 0.025, (0.026, 0.018, 0.024), 0)
    for s, x in SIDES:
        for k in range(3): tg(hp(0.018 * s + 0.024 * s * k, -0.14, -0.075), (0, -0.08, -1), 0.13 - 0.025 * k, 0.026, BONE, rings=4); tg(hp(0.02 * s + 0.022 * s * k, -0.13, -0.235), (0, -0.12, 1), 0.11, 0.022, BONE, rings=4)
        hornat(m, [hp(0.12 * s, -0.02, -0.03), hp(0.24 * s, -0.04, 0.0), hp(0.36 * s, -0.09, 0.1)], 0.045); u = bh(f'upperarm.{x}'); m.ball(u + V((0, 0, 0.05)), (0.19, 0.2, 0.16), BONE, 'chest', g=0.5)
        tg(u + V((0.0, 0.05, 0.12)), (0.28 * s, 0.15, 1), 0.85, 0.11, BONE, 'chest', flat=0.7, rings=6); tg(u + V((-0.18 * s, 0.1, 0.12)), (0.05 * s, 0.35, 1), 0.55, 0.09, BONE, 'chest', rings=5); c = bh(f'lowerarm.{x}'); h = bh(f'hand.{x}'); d = (h - c).normalized()
        lathe(m, c.lerp(h, 0.35), d, [(0, 0.08), (0.04, 0.15), (0.2, 0.17), (0.42, 0.14), (0.46, 0.06)], LEATHER, f'lowerarm.{x}', 11); [tg(c.lerp(h, 0.55) + V((0, y, 0.12)), (-0.3 * s, y, 0.9), 0.2, 0.06, LEATHER, f'lowerarm.{x}', rings=4) for y in (-0.08, 0.08)]
        P = [c.lerp(h, 0.85), h + d * 0.35 + V((0, -0.04, -0.02)), h + d * 0.8 + V((0, -0.16, -0.05)), h + d * 1.18 + V((0, -0.4, -0.02))]; cord(m, P, lambda t: 0.13 * (1 - 0.35 * t) * (1 if t < 0.7 else (1 - t) / 0.3 + 0.03), METAL, f'hand.{x}', n=16, sides=7, flat=0.24)
    mane(m, 0.7, 0.085, n=13, a0=0.75, cap=(0.14, 0.15, 0.11)); [skullat(m, SP + V((dx, -0.3, dz)), r, 'spine') for dx, dz, r in ((-0.09, 0.0, 0.14), (0.12, 0.09, 0.11), (0.04, -0.17, 0.1))]
    m.ball(HP + V((0, 0.03, 0.02)), (0.26, 0.2, 0.13), CLOTH, 'hips'); [tg(HP + V((0.2 * math.sin(a), 0.03 - 0.2 * math.cos(a), 0.05)), (0.25 * math.sin(a), -0.25 * math.cos(a), -1), L, 0.17, CLOTH, 'hips', flat=0.2, rings=5, profile=lambda t: 1 - 0.6 * t ** 3) for a, L in ((0, 0.5), (0.8, 0.4), (-0.8, 0.44), (3.14, 0.55), (2.4, 0.42), (-2.4, 0.42), (1.5, 0.3), (-1.5, 0.3))]; m.toeclaws(0.1, 0.045, 4, pid=CLAW)
    def paint(b):
        bn = b.horn(rgb(92, 66, 34), rgb(202, 166, 112), rgb(252, 234, 192)); bn = mix(bn, rgb(112, 74, 44), ss(0.55, 0.75, b.noise(4.0, 3, 5)) * 0.45)
        return b.layer(bn, ((LEGS, bn), (HEAD, sockets(b, m, bn, (24, 12, 16))), (BONE, bn), (CLAW, bn), (HAIR, HR3(b, ((112, 84, 44), (190, 156, 98), (236, 212, 160)))), (LEATHER, C3(b, ((38, 26, 40), (84, 62, 82), (134, 108, 126)))), (METAL, MT(b, (84, 64, 60), (236, 214, 204))), (CLOTH, C3(b, ((92, 48, 12), (182, 112, 38), (228, 168, 84)))), (MOUTH, rgb(36, 8, 8) * one(b)), (EYE, rgb(130, 110, 255) * one(b))))
    m.paint(FORM, paint, strength=0.7)


@form
def throneservant():
    m = Man(KK, OUT, 'Throneservant', leg=3.2, sh=0.4, arm=1.5, w=0.5, ak=0.34, lk=0.3, hk=0.8, fk=1.3, toes=0, waist=0.8, wide=1.4, spine=1.1, bend={'chest': 4, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = unpack(m)
    bones(m, ribs=6, k=1.45); skullhead(m, (0, -0.08, 0.2), 1.75, 0.03); hp = m.hp; m.eyes(0.052, 0.025, (0.03, 0.02, 0.026), 0); m.claws(0.2, 0.05, n=3, spread=0.1, pid=CLAW)
    for k in range(9): a = -1.0 + 2.0 * k / 8; p = CH + V((0.34 * math.sin(a), -0.32 * math.cos(a), 0.1)); tg(p, (0.05 * math.sin(a), -0.1, -1), 0.3 + 0.16 * (k % 3), 0.045, FUR, 'chest', flat=0.4, rings=4)
    for s, x in SIDES:       # the plates: a cap, two long wings of steel out and up, a third drooping
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.1), (0.3, 0.32, 0.2), PLATE, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.14, 0, -0.04), (0.24, 0.27, 0.13), PLATE, 0.7, 0.6)
        for (a, c), d, L, w in (((0.0, 0.24), (0.9, 0, 0.62), 0.75, 0.19), ((0.16, 0.1), (1, 0, 0.16), 0.66, 0.18), ((0.2, -0.06), (0.9, 0, -0.5), 0.42, 0.15)): tg(u + V((a * s, 0, c)), (d[0] * s, d[1], d[2]), L, w, PLATE, 'chest' if c > 0.2 else f'upperarm.{x}', flat=0.45, rings=6, bend=V((0, 0, 1)), bendk=0.35)
        ring(m.bits, u + V((0.05 * s, 0, 0.18)), V((0.5 * s, 0, 1)), 0.25, 0.05, 0.03, TRIM, 'chest', sides=16); m.cuff(f'lowerarm.{x}', 0.35, 1.05, 0.05, 0.13, PLATE, th=0.04, sides=12); rings(m, f'lowerarm.{x}', (0.38, 0.98), 0.12, 0.06, 0.03, TRIM, 12)
        lathe(m, bh(f'foot.{x}') + V((0, -0.01, 0.42)), (0, 0, -1), [(0, 0.1), (0, 0.18), (0.08, 0.155), (0.1, 0.18), (0.18, 0.155), (0.2, 0.175), (0.28, 0.15)], TRIM, f'lowerleg.{x}', 14); f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.2, 0.13), (0.2, 0.42, 0.15), LEATHER, f'toes.{x}', g=0.6); ring(m.bits, V((f_.x, f_.y - 0.32, 0.1)), V((0, -1, 0.1)), 0.13, 0.08, 0.03, TRIM, f'toes.{x}', sides=12)
    # the belt: broad, pointed in front, knotwork cut in it; the kilt, long before and behind
    lathe(m, HP + V((0, 0.0, -0.03)), (0, 0, 1), [(0, 0.24), (0, 0.33), (0.13, 0.31), (0.27, 0.33), (0.27, 0.2)], PLATE, 'hips', 18); slab(m, sym([(0, HP.z - 0.24), (0.16, HP.z - 0.12), (0.34, HP.z + 0.12), (0.34, HP.z + 0.26), (0, HP.z + 0.2)]), HP.y - 0.42, HP.y - 0.28, PLATE, 'hips', 0.9); [ring(m.bits, HP + V((dx, -0.42, dz)), V((0, -1, 0)), r, 0.03, 0.02, TRIM, 'hips', sides=12) for dx, dz, r in ((0, 0.04, 0.08), (-0.14, 0.12, 0.06), (0.14, 0.12, 0.06))]
    L = HP.z - 0.24
    for y, sg, w in ((-0.33, -1, 0.4), (0.3, 1, 0.5)): [N.panel(m.bits, [HP + V((w * q * 0.5, y + 0.06 * sg * t + 0.02 * q * q, 0.0 - (L + 0.06 * (j % 2)) * t)) for t in np.linspace(0, 1, 8)], w * 0.42, 0.03, CLOTH, 'hips', taper=0.1) for j, q in enumerate((-0.7, 0, 0.7))]
    [tg(CH + V((0.2 * k, 0.3, 0.1)), (0.1 * k, 0.3, -1), 1.5, 0.2, CLOTH, 'spine', flat=0.15, rings=8, profile=lambda t: 1 - 0.5 * t ** 2) for k in (-1, 0, 1)]
    def paint(b):
        bn = b.horn(rgb(82, 84, 72), rgb(172, 176, 152), rgb(240, 242, 218)); pl = MT(b, (14, 26, 32), (92, 118, 122)); tl = C3(b, ((8, 48, 54), (26, 108, 112), (84, 172, 166)), 3.0)
        return b.layer(bn, ((LEGS, bn), (HEAD, sockets(b, m, bn, (12, 24, 30))), (BONE, bn), (CLAW, C3(b, ((44, 30, 22), (96, 72, 54), (150, 122, 94)))), (FUR, C3(b, ((46, 34, 18), (120, 96, 56), (186, 162, 108)))), (PLATE, mix(pl, rgb(170, 176, 150), filigree(b, 4.0) * 0.5)), (TRIM, MT(b, (90, 74, 44), (222, 204, 158))), (LEATHER, C3(b, ((16, 16, 20), (46, 44, 52), (96, 90, 98)))), (CLOTH, mix(tl, rgb(4, 20, 26), ss(0.4, 0.1, b.z) * 0.6)), (METAL, pl), (MOUTH, rgb(10, 12, 14) * one(b)), (EYE, rgb(110, 246, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, strength=0.8)


@form
def cultzealot():
    m = plated('Cultzealot', leg=3.0, sh=0.36, arm=1.5, w=1.05, ak=0.95, lk=0.92, hk=1.15, fk=1.15, wide=1.35, waist=0.98, hump=0.25); tg, HP, SP, CH, HD = unpack(m); casque(m, 1.12, PLATE, (0.1, 0.03), 0.0); hp = m.hp
    [m.ball(hp(0.055 * s, -0.175, 0.01), (0.03, 0.012, 0.013), EYE, 'head', rot((0, 1, 0), -0.3 * s), 1) for s in (1, -1)]; ring(m.bits, hp(0, 0.01, 0.1), V((0, 0, 1)), 0.2, 0.07, 0.03, TRIM, 'head', sides=16)
    # the crown: a jewel set upright in a cradle of two blades, a pair curling out and up beside it, horns forward from the cheek
    m.bits.add([hp(x, y, z) for x, y, z in ((0, -0.2, 0.13), (0.055, -0.17, 0.27), (0, -0.23, 0.27), (-0.055, -0.17, 0.27), (0, -0.12, 0.27), (0, -0.17, 0.5))], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)], GEM, [0.2, 0.6, 1, 0.5, 0.4, 1], 'head')
    for s in (1, -1): cord(m, [hp(0.03 * s, -0.17, 0.1), hp(0.12 * s, -0.16, 0.26), hp(0.05 * s, -0.16, 0.44)], lambda t: 0.042 * (1 - 0.8 * t), PLATE, 'head', n=9, sides=6); cord(m, [hp(0.13 * s, -0.1, 0.1), hp(0.27 * s, -0.08, 0.24), hp(0.24 * s, -0.06, 0.4), hp(0.18 * s, -0.05, 0.56)], lambda t: 0.06 * (1 - 0.85 * t), PLATE, 'head', n=11, sides=6, flat=0.6); hornat(m, [hp(0.16 * s, -0.04, 0.0), hp(0.3 * s, -0.12, -0.04), hp(0.34 * s, -0.3, 0.02)], 0.05, pid=METAL); cord(m, [hp(0.1 * s, -0.15, -0.02), hp(0.09 * s, -0.19, -0.12), hp(0.03 * s, -0.2, -0.2)], 0.035, TRIM, 'head', n=8, sides=6)
    armour(m, PLATE, TRIM, LEATHER); boots(m, PLATE, 0.78); m.belt(0.06, 0.16, PLATE, th=0.06)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.1), (0.28, 0.32, 0.19), PLATE, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.14, 0, -0.04), (0.25, 0.29, 0.13), PLATE, 0.7, 0.6); ring(m.bits, u + V((0.05 * s, 0, 0.12)), V((0.6 * s, 0, 1)), 0.27, 0.05, 0.03, TRIM, 'chest', sides=16); plaque(m, [(-0.24, 0.02), (-0.06, 0.02), (-0.04, 0.3), (-0.12, 0.42), (-0.25, 0.28)], s, u.y - 0.24, u.y + 0.22, PLATE, 'chest', u)
        for i, (a, c, dd) in enumerate(((0.06, 0.24, (0.5, -0.1, 1)), (0.2, 0.14, (1, -0.1, 0.5)), (0.26, -0.03, (1, -0.1, -0.1)))): tg(u + V((a * s, -0.05, c)), (dd[0] * s, dd[1], dd[2]), 0.36, 0.09, METAL, 'chest' if i < 2 else f'upperarm.{x}', rings=4)
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.06, 0.09, PLATE, th=0.045, sides=12); rings(m, f'lowerarm.{x}', (0.05, 0.92), 0.09, 0.06, 0.03, TRIM, 12); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.13, 0.02)), (0.12, 0.08, 0.12), PLATE, f'lowerleg.{x}', g=0.7); tg(k + V((0, -0.18, 0.02)), (0, -0.5, 1), 0.2, 0.07, METAL, f'lowerleg.{x}', rings=4)
    for z, dx in ((CH.z - 0.02, 0.1), (SP.z + 0.1, -0.05), (SP.z - 0.03, 0.08)): p = m.front(dx, z); p is not None and m.ball(p + V((0, -0.05, 0)), (0.045, 0.02, 0.035), GEM, 'spine', g=0.7)
    [N.panel(m.bits, [p + q * (0.05 + 0.1 * t) + V((0, 0, -0.34 * t)) for t in np.linspace(0, 1, 4)], 0.2, 0.045, PLATE, 'hips' if abs(a) < 0.3 else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.2) for a in (-1.3, -0.65, 0, 0.65, 1.3) for p, q in (m.at(a, HP.z + 0.03),) if p is not None]
    hl = N.slot('r'); N.haft(m.bits, hl, -0.24, 0.16, 0.034, LEATHER, 'hand.r'); [tg(hl(0, 0.16, 0), hl(q, 0.25, 0) - hl(0, 0, 0), 0.26, 0.06, TRIM, 'hand.r', bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.6) for q in (1, -1)]; m.blade(hl, [(-0.07, 0.08, 0.2), (-0.12, 0.13, 0.34), (-0.07, 0.14, 0.46), (-0.13, 0.12, 0.6), (-0.07, 0.17, 0.78), (-0.11, 0.15, 0.94), (-0.05, 0.16, 1.1), (0.02, 0.06, 1.34)], BLADE, th=0.03)
    def paint(b):
        pl = MT(b, (18, 16, 26), (98, 90, 116)); vi = mix(pl, rgb(130, 70, 170), filigree(b, 4.0) * 0.45); return b.layer(vi, ((LEGS, vi), (HEAD, pl * 0.4), (PLATE, mix(vi, rgb(150, 110, 180), ss(0.12, 0.05, b.g) * 0.5)), (TRIM, MT(b, (44, 30, 60), (158, 128, 184))), (LEATHER, C3(b, ((20, 18, 24), (52, 48, 60), (96, 90, 106)))), (METAL, MT(b, (34, 32, 42), (150, 146, 166))), (BLADE, mix(rgb(120, 116, 80), rgb(236, 236, 198), b.g)), (GEM, mix(rgb(140, 20, 190), rgb(250, 130, 255), b.g)), (MOUTH, rgb(8, 4, 12) * one(b)), (EYE, rgb(236, 90, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 1.05, glow=[EYE, GEM], strength=0.7)


@form
def cultadherent():
    m = robed('Cultadherent', leg=2.7, sh=0.25, arm=1.36, w=0.8, ak=0.68, hk=0.85, waist=0.78); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.06, brow=0.6, jaw=0.9, eye=(0.022, 0.009, 0.012)); hp = m.hp
    lathe(m, hp(0, 0.06, -0.2), (0, 0.03, 1), [(0, 0.2), (0.1, 0.19), (0.26, 0.185), (0.38, 0.13), (0.46, 0.0)], CLOTH, 'head', 14); [tube(m, [hp(0.13 * s, -0.08, -0.2), hp(0.145 * s, -0.12, 0.02), hp(0.09 * s, -0.13, 0.18), hp(0.0, -0.12, 0.25)], 0.042, CLOTH, 'head', n=11, sides=7) for s in (1, -1)]
    m.ball(HD + V((0, 0.0, -0.04)), (0.26, 0.24, 0.14), CLOTH, 'chest', g=0.4); N.girdle(m.bits, m.btree, CH.z - 0.04, 0.0, 0.34, 0.03, CLOTH, 'chest', far=0.5); f = m.front(0, CH.z - 0.05) or CH; jewel(m, f + V((0, -0.06, 0.1)), 0.7, 'chest', TRIM)
    for s, x in SIDES: m.shell(s, x, (0.02, 0, 0.03), (0.18, 0.2, 0.11), CLOTH, 0.4); m.cuff(f'upperarm.{x}', 0.1, 1.0, 0.03, 0.05, CLOTH, th=0.03); m.cuff(f'lowerarm.{x}', 0.0, 0.92, 0.04, 0.16, CLOTH, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.88,), 0.15, 0.04, 0.03, TRIM, 13)
    m.belt(0.04, 0.1, TRIM, th=0.035); m.skirt(HP.z + 0.08, 0.07, 0.27, 0.6, CLOTH, wave=0.06, folds=8, legs=0.7, rows=8, n=30, flare=1.2); [slab(m, sym([(0, HP.z - 0.08 - 0.42 * i), (0.09, HP.z - 0.2 - 0.42 * i), (0, HP.z - 0.36 - 0.42 * i)]), HP.y - 0.36 - 0.08 * i, HP.y - 0.3 - 0.08 * i, TRIM, 'hips', 0.8) for i in range(2)]; shoes(m, LEATHER, 1.05)
    hl = m.staff(-0.9, 1.1, 0.028, METAL); d = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0, 1.0, 0), hl(q, 0.3, r) - hl(0, 0, 0), 0.34, 0.05, METAL, 'hand.r', bend=d, bendk=1.6, rings=7) for q, r in ((1, 0), (-1, 0), (0, 1), (0, -1))]; m.ball(hl(0, 1.2, 0), 0.075, GLOW, 'hand.r', g=0.9); [tg(hl(0, 0.8, 0), hl(q, 0, 0) - hl(0, 0, 0), 0.2, 0.05, METAL, 'hand.r', flat=0.5) for q in (1, -1)]
    h = bh('hand.l').lerp(bt('hand.l'), 1.1); m.ball(h + V((0.04, -0.03, -0.02)), 0.1, GLOW, 'hand.l', g=0.8); [tg(h, (math.cos(a) * 0.5 + 0.3, math.sin(a), math.cos(a)), 0.22, 0.05, GLOW, 'hand.l', rings=4) for a in np.linspace(0, 6.28, 7)[:-1]]
    def paint(b):
        vi = C3(b, ((20, 16, 40), (54, 46, 88), (108, 96, 146)), 3.0); a = np.arctan2(b.x, -b.y); vi = mix(vi, rgb(12, 10, 24), ss(0.6, 0.95, np.sin(a * 9)) * 0.5); tr = MT(b, (62, 66, 92), (176, 180, 206)); sk = C3(b, ((74, 96, 92), (140, 168, 158), (200, 220, 206)), 5.0)
        return b.layer(vi, ((LEGS, vi), (HEAD, facepaint(b, m, sk, rgb(40, 50, 60), rgb(80, 80, 100))), (CLOTH, mix(vi, tr, np.exp(-((b.z - 0.2) / 0.03) ** 2) * 0.7)), (TRIM, tr), (LEATHER, C3(b, ((18, 16, 24), (44, 40, 54), (86, 80, 98)))), (METAL, MT(b, (44, 38, 44), (168, 156, 150))), (GLOW, mix(rgb(80, 40, 220), rgb(200, 160, 255), b.g)), (MOUTH, rgb(8, 6, 12) * one(b)), (EYE, rgb(190, 230, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 1.05, glow=[EYE, GLOW], strength=0.6)


@form
def plaguegnome():
    m = Man(KK, OUT, 'Plaguegnome', leg=1.2, sh=0.3, arm=1.12, w=0.88, ak=0.8, lk=1.05, hk=1.15, fk=1.25, toes=0, fingers=3, wide=1.3, spine=0.9, waist=1.05, belly=0.6, bend={'chest': 8, 'head': -8}); tg, HP, SP, CH, HD = unpack(m)
    visage(m, 1.75, at=(0, -0.07, 0.26), brow=0.4, jaw=0.9, eye=(0.001, 0.001, 0.001)); hp = m.hp
    # the mask, down over nose and chin, a filter each side; the goggles, each as big as his fist
    m.ball(hp(0, -0.1, -0.07), (0.17, 0.15, 0.17), LEATHER, 'head', g=0.6); lathe(m, hp(0, -0.2, -0.1), (0, -1, -0.35), [(0, 0.12), (0.06, 0.1), (0.1, 0.1), (0.12, 0.06)], METAL, 'head', 12)
    for s in (1, -1): d = V((0.4 * s, -1, 0.1)).normalized(); lathe(m, hp(0.1 * s, -0.17, 0.055), d, [(0, 0.09), (0.05, 0.12), (0.1, 0.12), (0.12, 0.09)], LEATHER, 'head', 14); m.ball(hp(0.1 * s, -0.17, 0.055) + d * 0.12, (0.095, 0.04, 0.095), EYE, 'head', d.to_track_quat('-Y', 'Z'), 0.9); lathe(m, hp(0.12 * s, -0.16, -0.14), (0.8 * s, -0.6, -0.3), [(0, 0.05), (0.1, 0.06), (0.12, 0.04)], METAL, 'head', 10); m.ball(hp(0.2 * s, 0.02, -0.01), (0.04, 0.07, 0.1), HEAD, 'head')
    tube(m, [hp(0, -0.14, 0.12), hp(0, -0.25, 0.05), hp(0, -0.27, -0.05)], 0.055, LEATHER, 'head', n=8, sides=8); ring(m.bits, hp(0, 0.0, 0.05), V((0, 0.05, 1)), 0.19, 0.07, 0.03, LEATHER, 'head', sides=16)
    for i in range(26): a = 2.4 * i; r = 0.16 * (i / 26) ** 0.5; o = hp(r * math.sin(a), 0.06 - r * math.cos(a), 0.17 - r * 0.45); tg(o, (r * 5 * math.sin(a), 0.3 - r * 5 * math.cos(a), 1), 0.3 + 0.08 * (i % 3), 0.09, HAIR, part=m.hair, flat=0.6, rings=5, bend=V((0, 0.6, -0.2)), bendk=0.5)
    # apron, belt, rolled sleeves, tall soft boots, the engine on his back with its two pistons
    N.girdle(m.bits, m.btree, CH.z - 0.06, 0.0, 0.34, 0.03, CLOTH, 'chest', far=0.6); f = m.front(0, SP.z + 0.05) or SP; slab(m, sym([(0, HP.z - 0.12), (0.17, HP.z - 0.08), (0.17, CH.z + 0.08), (0, CH.z + 0.1)]), f.y - 0.06, f.y + 0.02, CLOTH, 'spine', 0.95); m.belt(0.03, 0.09, LEATHER, th=0.045); m.ball(HP + V((0, -0.32, 0.06)), (0.06, 0.03, 0.05), METAL, 'hips')
    for s, x in SIDES:
        rings(m, f'upperarm.{x}', (0.6,), 0.02, 0.1, 0.04, TUNIC, 12); m.cuff(f'lowerarm.{x}', 0.35, 1.05, 0.03, 0.06, LEATHER, th=0.035, sides=12); rings(m, f'lowerarm.{x}', (0.95,), 0.07, 0.06, 0.03, METAL, 12); f_ = bh(f'foot.{x}'); lathe(m, V((f_.x, f_.y - 0.0, 0.05)), (0, 0, 1), [(0, 0.12), (0.12, 0.13), (0.2, 0.16), (0.24, 0.15), (0.24, 0.1)], FUR, f'lowerleg.{x}', 12); m.ball((f_.x, f_.y - 0.13, 0.09), (0.13, 0.24, 0.1), FUR, f'toes.{x}', g=0.5)
        b0 = CH + V((0.16 * s, 0.24, -0.02)); lathe(m, b0, (0.12 * s, 0.1, 1), [(0, 0.05), (0, 0.09), (0.3, 0.09), (0.32, 0.05), (0.52, 0.045), (0.52, 0.12), (0.57, 0.12), (0.58, 0.04), (0.76, 0.03), (0.76, 0.06), (0.9, 0.0)], METAL, 'chest', 10)
    m.ball(CH + V((0, 0.26, -0.03)), (0.2, 0.13, 0.22), METAL, 'chest', g=0.5); m.ball(CH + V((0.0, 0.36, -0.02)), (0.08, 0.06, 0.1), GLOW, 'chest', g=0.8)
    hl = N.slot('r'); N.haft(m.bits, hl, -0.1, 0.16, 0.03, METAL, 'hand.r'); lathe(m, hl(0, 0.14, 0), hl(0, 1, 0) - hl(0, 0, 0), [(0, 0.04), (0.05, 0.1), (0.22, 0.1), (0.24, 0.05), (0.34, 0.05), (0.34, 0.08), (0.38, 0.08), (0.38, 0.02)], GLOW, 'hand.r', 10)
    def paint(b):
        sk = C3(b, ((96, 116, 96), (178, 200, 170), (226, 240, 214)), 5.0); lt = C3(b, ((34, 26, 18), (92, 74, 56), (150, 126, 98))); tn = C3(b, ((92, 56, 18), (180, 124, 56), (228, 180, 108))); bl = C3(b, ((36, 40, 72), (84, 90, 138), (142, 148, 192))); wh = C3(b, ((120, 128, 122), (202, 212, 200), (244, 250, 238)))
        return b.layer(np.where(b.ax > abs(bh('upperarm.l').x) + 0.02, sk, wh), ((LEGS, bl), (HEAD, facepaint(b, m, sk, rgb(70, 90, 70), rgb(110, 110, 90))), (LEATHER, lt), (CLOTH, tn), (TUNIC, wh), (FUR, bl), (METAL, MT(b, (50, 48, 44), (178, 172, 156))), (HAIR, HR3(b, ((130, 160, 186), (214, 234, 246), (255, 255, 255)))), (GLOW, mix(rgb(30, 160, 20), rgb(170, 255, 90), b.g)), (MOUTH, rgb(8, 12, 6) * one(b)), (EYE, mix(rgb(20, 130, 40), rgb(130, 255, 130), b.g))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


@form
def pusthorror():
    m = Man(KK, OUT, 'Pusthorror', leg=2.7, sh=0.52, arm=1.85, w=1.45, ak=1.35, lk=1.15, hk=1.7, fk=1.5, toes=3, fingers=3, wide=1.7, waist=0.72, hump=0.9, bend={'spine': 6, 'chest': 16, 'head': -22}); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb): hb(0, 0.02, 0.03, 0.12, 1, 1.05, 1.0); hb(0, -0.09, -0.06, 0.1, 1.05, 1.0, 0.9); hb(0, -0.07, 0.03, 0.09, 1.5, 0.7, 0.45)
    m.head((0, -0.24, 0.05), sculpt, 1.35); hp = m.hp; [m.ball(hp(0.05 * s, -0.155, 0.01), (0.032, 0.014, 0.02), MOUTH, 'head', g=0) for s in (1, -1)]; [m.ball(hp(0.05 * s, -0.165, 0.01), (0.016, 0.01, 0.012), EYE, 'head', g=1) for s in (1, -1)]; m.ball(hp(0.0, -0.17, -0.11), (0.07, 0.04, 0.045), MOUTH, 'head', g=0.2)
    for k in range(6): x = (k - 2.5) * 0.024; tg(hp(x, -0.195, -0.08), (0, -0.1, -1), 0.05, 0.016, BONE, rings=3); tg(hp(x, -0.19, -0.145), (0, -0.1, 1), 0.06 if k in (0, 5) else 0.035, 0.016, BONE, rings=3)
    for k in range(9): a = -1.1 + 2.2 * k / 8; tg(hp(0.13 * math.sin(a), -0.02 - 0.12 * math.cos(a), -0.12), (0.4 * math.sin(a), -0.5 * math.cos(a), -1), 0.16, 0.05, HAIR, part=m.hair, rings=4)
    tg(hp(0.13, -0.06, 0.05), (0.2, -0.4, -1), 0.75, 0.055, FIN, rings=8, bend=V((0, 0, -1)), bendk=0.4); m.ball(hp(0.0, 0.0, 0.13), (0.1, 0.12, 0.05), FIN, 'head', g=0.4)
    # the boils: heaps of them on either shoulder and down the back
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(11): a = 2.4 * i; q = 0.07 + 0.19 * (i / 11) ** 0.6; loc = m.btree.ray_cast(CH.lerp(u, 0.62) + V((q * math.sin(a) * 1.3, 0.06 + q * math.cos(a), 1.5)), V((0, 0, -1)))[0]; loc is not None and m.ball(loc, (0.1 - 0.004 * i, 0.1 - 0.004 * i, 0.085), GLOW, 'chest', g=0.5 + 0.05 * (i % 6))
        [tg(m.on(f'upperarm.{x}', 0.75 + 0.15 * i)[0] + V((0.02 * s, 0.1, 0.12)), (0.8 * s, 0.5, 0.5), 0.3, 0.075, FIN if i else BONE, f'upperarm.{x}', rings=4) for i in range(2)]; wrap(m, f'lowerarm.{x}', 0.1, 0.92, 5, 0.03); wrap(m, f'lowerleg.{x}', 0.35, 0.95, 4, 0.03); m.on(f'lowerleg.{x}', 0.3) and [tg(m.on(f'lowerleg.{x}', 0.35)[0] + V((0.15 * math.sin(a), -0.15 * math.cos(a), 0)), (0.6 * math.sin(a), -0.6 * math.cos(a), 0.6), 0.14, 0.09, FUR, f'lowerleg.{x}', flat=0.35, rings=3) for a in np.linspace(0, 6.28, 9)[:-1]]
    for i, (dx, dz, r) in enumerate(((0, 0.05, 0.16), (0.12, 0.0, 0.12), (-0.12, 0.02, 0.12), (0.05, -0.1, 0.12), (-0.07, -0.1, 0.12), (0.0, 0.16, 0.1))): p = m.front(dx, SP.z + dz + 0.02); p is not None and m.ball(p + V((0, 0.03, 0)), (r, r * 0.75, r * 0.85), TUNIC, 'spine', g=0.6)
    [tg((m.front(dx, SP.z + 0.24) or CH) + V((0, -0.02, 0)), (0.05 * dx, -0.3, -1), 0.15, 0.09, CLOTH2, 'spine', flat=0.3, rings=3) for dx in (-0.2, -0.1, 0, 0.1, 0.2)]
    m.belt(0.0, 0.1, CLOTH, th=0.05); [N.panel(m.bits, [p + q * (0.04 + 0.05 * t) + V((0, 0, -0.03 - L * t)) for t in np.linspace(0, 1, 6)], w, 0.03, CLOTH, 'hips', taper=0.45) for a, L, w in ((0, 0.72, 0.32), (3.14, 0.7, 0.34), (0.6, 0.36, 0.2), (-0.6, 0.36, 0.2)) for p, q in (m.at(a, HP.z + 0.05),) if p is not None]; m.claws(0.14, 0.07, n=3, spread=0.12, pid=CLAW); m.toeclaws(0.09, 0.08, 3)
    def paint(b):
        gn = muscle(b, m, C3(b, ((58, 62, 24), (128, 132, 66), (188, 188, 116)), 4.0), rgb(48, 52, 22), 0.7); gn = mix(gn, rgb(104, 62, 78), ss(0.6, 0.75, b.noise(2.5, 3, 9)) * 0.4); vi = C3(b, ((44, 18, 60), (104, 56, 128), (162, 112, 182)))
        return b.layer(gn, ((LEGS, gn), (HEAD, mix(gn, rgb(96, 54, 84), 0.45)), (GLOW, mix(rgb(120, 130, 10), rgb(244, 246, 90), b.up * 0.5 + 0.5)), (FUR, C3(b, ((66, 48, 38), (138, 112, 90), (194, 168, 138)))), (TUNIC, C3(b, ((90, 36, 100), (178, 104, 178), (232, 172, 226)))), (CLOTH2, gn * 0.8), (CLOTH, vi), (FIN, vi), (HAIR, HR3(b, ((30, 18, 26), (66, 44, 54), (110, 82, 90)))), (BONE, C3(b, ((150, 136, 90), (222, 210, 160), (252, 246, 216)))), (CLAW, C3(b, ((70, 60, 40), (150, 136, 100), (206, 194, 156)))), (MOUTH, rgb(34, 10, 16) * one(b)), (EYE, rgb(255, 190, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


ELF = dict(leg=3.15, sh=0.27, arm=1.4, w=0.84, ak=0.7, lk=0.7, hk=0.86, fk=0.92)
def pale(b, lo=(84, 96, 106)): return C3(b, (lo, (160, 178, 184), (220, 232, 232)), 5.0)
def longhair(m, L, n=11): mane(m, L, 0.07, n=n, a0=1.05, cap=(0.125, 0.135, 0.12)); hp = m.hp; [m.tg(hp(0.13 * s, -0.09, 0.0), (0.05 * s, -0.12, -1), L * 1.1, 0.05, HAIR, part=m.hair, flat=0.55, rings=8, bend=V((0, 0, -1)), bendk=0.4) for s in (1, -1)]


@form
def bloodknight():
    m = Hero(KK, OUT, 'Bloodknight', 'knight', 'bloodelf', dye=dict(skin=(rgb(84, 96, 106), rgb(220, 232, 232)), hair=(rgb(22, 14, 44), rgb(110, 92, 148))), light=(0.47, 0.92, 1.0)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.06, brow=0.9, jaw=1.0, eye=(0.024, 0.01, 0.013)); hp = m.hp; longears(m, 0.95); longhair(m, 0.75); armour(m, FIN, TRIM, LEATHER); boots(m, LEATHER, 0.6)
    f = m.front(0, CH.z + 0.02) or CH; slab(m, sym([(0, CH.z - 0.2), (0.12, CH.z - 0.06), (0.22, CH.z + 0.12), (0, CH.z + 0.1)]), f.y - 0.07, f.y - 0.01, TRIM, 'chest', 0.86)
    for s, x in SIDES:       # bronze, tall by the neck, a lion's mouth on the point with fire in it
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.1), (0.23, 0.26, 0.16), TRIM, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.13, 0, -0.03), (0.2, 0.22, 0.11), FIN, 0.7, 0.6); plaque(m, [(-0.2, 0.03), (-0.03, 0.03), (0.02, 0.3), (-0.08, 0.4), (-0.2, 0.3)], s, u.y - 0.18, u.y + 0.2, TRIM, 'chest', u); skullface(m, u + V((0.25 * s, -0.06, 0.12)), 0.1, (0.8 * s, -0.7, 0), 'chest', TRIM, GLOW, 2, 1); [tg(u + V((0.24 * s, 0.06 * j, 0.2)), (0.25 * s, 0, 1), 0.24, 0.07, GLOW, 'chest', rings=5) for j in (-1, 0, 1)]; ring(m.bits, u + V((-0.04 * s, -0.19, 0.12)), V((0.2 * s, -1, 0.1)), 0.07, 0.04, 0.03, METAL, 'chest', sides=12)
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.02, 0.06, LEATHER, sides=12); rings(m, f'lowerarm.{x}', (0.1, 0.5, 0.9), 0.05, 0.04, 0.025, TRIM, 12)
    m.belt(0.04, 0.13, TRIM, th=0.05); m.skirt(HP.z + 0.05, 0.12, 0.27, 0.52, CLOTH, wave=0.05, folds=8, legs=0.7, rows=8, n=30, flare=1.15); [N.panel(m.bits, [p + q * (0.07 + 0.16 * t) + V((0, 0, -L * t)) for t in np.linspace(0, 1, 6)], 0.24, 0.03, FIN, 'hips', taper=0.35) for a, L in ((-0.9, 0.8), (0.9, 0.8), (0, 0.5)) for p, q in (m.at(a, HP.z + 0.08),) if p is not None]
    hl = N.slot('r'); N.haft(m.bits, hl, -0.32, 0.14, 0.03, LEATHER, 'hand.r'); m.ball(hl(0, -0.35, 0), 0.05, METAL, 'hand.r'); m.blade(hl, [(-0.05, 0.07, 0.16), (-0.13, 0.12, 0.3), (-0.1, 0.12, 0.8), (-0.12, 0.13, 1.2), (-0.22, 0.12, 1.32), (-0.02, 0.02, 1.62)], METAL, th=0.045); m.blade(hl, [(-0.09, 0.08, 0.28), (-0.075, 0.09, 0.8), (-0.09, 0.1, 1.2), (-0.03, 0.03, 1.46)], GEM, th=0.058); [tg(hl(0.1, 0.3 + 0.2 * i, 0), hl(1, 0.6, 0) - hl(0, 0, 0), 0.13, 0.07, METAL, 'hand.r', flat=0.4, rings=3) for i in range(5)]
    def paint(b):
        br = C3(b, ((30, 12, 10), (76, 34, 24), (130, 72, 50)), 3.0); gd = MT(b, (96, 48, 14), (244, 172, 88)); sk = pale(b); cl = mix(br, gd, filigree(b, 3.0) * 0.45 * ss(HP.z * 0.7, 0.2, b.z)); return b.layer(br, ((LEGS, br), (HEAD, facepaint(b, m, sk, rgb(50, 58, 74), rgb(90, 80, 96))), (HAIR, HR3(b, ((22, 14, 44), (56, 42, 90), (110, 92, 148)))), (CLOTH, cl), (FIN, mix(br, gd, ss(0.14, 0.05, b.g) * 0.8)), (TRIM, gd), (LEATHER, C3(b, ((28, 14, 14), (66, 38, 36), (112, 76, 70)))), (METAL, MT(b, (40, 34, 34), (168, 152, 142))), (GEM, mix(rgb(210, 30, 6), rgb(255, 150, 60), np.clip(b.noise(6.0, 3, 2), 0, 1))), (GLOW, mix(rgb(255, 110, 10), rgb(255, 230, 120), b.g)), (MOUTH, rgb(12, 6, 10) * one(b)), (EYE, rgb(120, 236, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM, GLOW], strength=0.6)


@form
def darkmage():
    m = Hero(KK, OUT, 'Darkmage', 'mage', 'bloodelf', dye=dict(skin=(rgb(84, 96, 106), rgb(220, 232, 232)), hair=(rgb(56, 48, 84), rgb(184, 172, 208))), light=(0.43, 0.92, 1.0)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.04, female=True, brow=0.4, jaw=0.85, eye=(0.024, 0.01, 0.013)); hp = m.hp; longears(m, 0.95); longhair(m, 0.42, 10)
    N.girdle(m.bits, m.btree, CH.z - 0.03, 0.0, 0.34, 0.022, CLOTH, 'chest', far=0.45); f = m.front(0, CH.z + 0.1) or CH; slab(m, sym([(0, f.z - 0.12), (0.13, f.z - 0.02), (0.17, f.z + 0.08), (0, f.z + 0.02)]), f.y - 0.05, f.y + 0.0, TRIM, 'chest', 0.86); jewel(m, f + V((0, -0.07, -0.02)), 0.55, 'chest')
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.07), (0.17, 0.2, 0.1), TRIM, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.09, 0, -0.01), (0.15, 0.17, 0.08), FIN, 0.7, 0.6); [cord(m, [u + V((0.04 * s, 0.1 * j, 0.14)), u + V((0.2 * s, 0.12 * j, 0.22)), u + V((0.32 * s, 0.13 * j, 0.14))], lambda t: 0.04 * (1 - 0.8 * t), TRIM, 'chest', n=8, sides=6) for j in (-1, 0, 1)]; [tg(u + V((0.12 * s + 0.05 * s * j, 0.05 * j, 0.15)), (0.2 * s * j, 0.1 * j, 1), 0.22, 0.07, GLOW, 'chest', rings=5) for j in (-1, 0, 1)]
        m.cuff(f'upperarm.{x}', 0.15, 0.8, 0.012, 0.03, CLOTH); m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.02, 0.05, TRIM, th=0.03, sides=12); c, d, r = m.on(f'lowerarm.{x}', 0.7); jewel(m, c + V((0, -r - 0.03, 0)), 0.45, f'lowerarm.{x}')
    # a wide sash of plates, then four jewelled lappets one under another down the front of the gown
    m.belt(0.06, 0.2, TRIM, th=0.045); m.skirt(HP.z + 0.05, 0.07, 0.25, 0.5, CLOTH, wave=0.05, folds=8, legs=0.7, rows=8, n=30, flare=1.15); Y = lambda z: HP.y - 0.3 - 0.2 * (HP.z - z) / HP.z
    for i in range(4): z = HP.z + 0.12 - 0.24 * i; w = 0.24 - 0.025 * i; slab(m, sym([(0, z - 0.42), (w * 0.62, z - 0.26), (w, z - 0.02), (w * 0.6, z + 0.04), (0, z)]), Y(z - 0.3) - 0.06 + 0.012 * i, Y(z) + 0.04, FIN, 'hips', 0.92); [cord(m, [V((s * w, Y(z) - 0.02, z - 0.02)), V((s * w * 0.62, Y(z - 0.26) - 0.05, z - 0.26)), V((0, Y(z - 0.4) - 0.06, z - 0.42))], 0.024, TRIM, 'hips', n=8, sides=5) for s in (1, -1)]; jewel(m, V((0, Y(z - 0.15) - 0.07, z - 0.16)), 0.85 - 0.1 * i, 'hips')
    shoes(m, LEATHER, 0.95); h = bh('hand.r').lerp(bt('hand.r'), 1.1); m.ball(h + V((-0.03, -0.03, -0.04)), 0.08, GEM, 'hand.r', g=0.9); [tg(h, (math.cos(a) * 0.5 - 0.3, math.sin(a), math.cos(a)), 0.18, 0.045, GEM, 'hand.r', rings=4) for a in np.linspace(0, 6.28, 6)[:-1]]
    def paint(b):
        bk = C3(b, ((14, 12, 16), (44, 38, 44), (92, 84, 88)), 3.0); og = MT(b, (120, 44, 10), (250, 150, 70)); sk = pale(b); return b.layer(sk, ((LEGS, bk), (HEAD, facepaint(b, m, sk, rgb(50, 58, 74), rgb(100, 84, 110))), (HAIR, HR3(b, ((56, 48, 84), (118, 106, 150), (184, 172, 208)))), (CLOTH, mix(bk, og, np.exp(-((b.z - 0.16) / 0.05) ** 2) * 0.8)), (FIN, mix(C3(b, ((90, 18, 8), (182, 56, 26), (232, 120, 70))), bk, 0.15)), (TRIM, og), (LEATHER, og * 0.8), (GEM, mix(rgb(210, 24, 6), rgb(255, 140, 60), b.g)), (GLOW, mix(rgb(50, 200, 10), rgb(190, 255, 70), b.g)), (MOUTH, rgb(12, 6, 10) * one(b)), (EYE, rgb(110, 236, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM, GLOW], strength=0.6)


@form
def tactician():
    m = Hero(KK, OUT, 'Tactician', 'knight', 'bloodelf', dye=dict(skin=(rgb(84, 96, 106), rgb(220, 232, 232)), hair=(rgb(130, 126, 144), rgb(255, 255, 255))), light=(0.47, 0.92, 1.0)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.06, brow=0.9, jaw=1.0, eye=(0.024, 0.01, 0.013)); hp = m.hp; longears(m, 0.95); longhair(m, 0.32, 9)
    N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.4, 0.03, CLOTH, 'chest', far=0.5); m.band(SP.z + 0.02, 0.24, FIN, 'spine', th=0.02); f = m.front(0, CH.z) or CH; [m.ball(V((0, f.y - 0.03, CH.z + 0.14 - 0.07 * i)), (0.05, 0.025, 0.03), BONE, 'chest', g=0.8) for i in range(5)]; [cord(m, [HD + V((0.06 * s, -0.12, -0.02)), CH + V((0.18 * s, -0.24, 0.08)), CH + V((0.09 * s, -0.26, -0.16))], 0.035, FIN, 'chest', n=9, sides=6) for s in (1, -1)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.08), (0.21, 0.24, 0.13), FIN, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.13, 0, -0.03), (0.19, 0.21, 0.1), CLOTH, 0.7, 0.6)
        for i in range(8): a = -0.25 + 0.33 * i; tg(u + V((0.12 * s + 0.12 * s * math.sin(a), 0.1 - 0.05 * (i % 3), 0.14 + 0.05 * math.cos(a) - 0.02 * i)), (math.sin(a) * s, 0.25 - 0.25 * (i % 3), math.cos(a) + 0.2), 0.34 - 0.02 * (i % 3), 0.06, BONE, 'chest' if i < 5 else f'upperarm.{x}', rings=5, bend=V((0, 0, 1)), bendk=0.3)
        rings(m, f'upperarm.{x}', (0.75,), 0.02, 0.1, 0.03, TUNIC, 11); m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.03, 0.05, FIN, th=0.03, sides=12); rings(m, f'lowerarm.{x}', (0.12, 0.88), 0.05, 0.05, 0.03, CLOTH, 12); m.cuff(f'lowerleg.{x}', -0.05, 0.95, 0.035, 0.03, FIN, th=0.03, sides=12); [m.ball(m.on(f'upperleg.{x}', t)[0] + V((0, -m.on(f'upperleg.{x}', t)[2], 0)), (0.05, 0.03, 0.08), TRIM, f'upperleg.{x}', g=0.8) for t in (0.5,)]
        hl = N.slot(x); N.haft(m.bits, hl, -0.12, 0.1, 0.024, LEATHER, f'hand.{x}'); m.ball(hl(0, 0.12, 0), 0.055, GLOW, f'hand.{x}', g=0.9); m.ball(hl(0, -0.14, 0), 0.05, GLOW, f'hand.{x}', g=0.9); m.blade(hl, [(-0.05, 0.05, 0.13), (-0.05, 0.1, 0.28), (-0.02, 0.14, 0.44), (0.04, 0.15, 0.58), (0.13, 0.14, 0.72)], METAL, side=x, th=0.032)
    boots(m, CLOTH, 0.62); m.belt(0.05, 0.12, LEATHER, th=0.045); [N.panel(m.bits, [p + q * (0.04 + 0.08 * t) + V((0, 0, -0.03 - 0.26 * t)) for t in np.linspace(0, 1, 4)], 0.18, 0.025, CLOTH, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.35) for a in (-1.4, -0.7, 0.7, 1.4) for p, q in (m.at(a, HP.z + 0.05),) if p is not None]
    def paint(b):
        br = C3(b, ((30, 24, 14), (76, 60, 38), (128, 106, 74)), 3.0); rd = C3(b, ((46, 26, 16), (104, 62, 42), (158, 106, 76)), 3.0); sk = pale(b); og = rgb(226, 120, 40); br = mix(br, og, ss(0.72, 0.8, b.noise(5.0, 2, 4)) * 0.4); return b.layer(br, ((LEGS, br), (HEAD, facepaint(b, m, sk, rgb(50, 58, 74), rgb(90, 80, 96))), (HAIR, HR3(b, ((130, 126, 144), (212, 210, 222), (255, 255, 255)))), (CLOTH, br), (FIN, rd), (TUNIC, C3(b, ((120, 112, 90), (196, 188, 160), (240, 234, 212)))), (BONE, mix(rgb(250, 90, 30), C3(b, ((150, 120, 70), (222, 192, 130), (250, 234, 190))), ss(0.95, 0.5, b.g))), (TRIM, mix(rgb(220, 60, 20), rgb(255, 180, 80), b.g)), (LEATHER, C3(b, ((26, 16, 12), (64, 44, 34), (112, 84, 66)))), (METAL, MT(b, (62, 60, 78), (214, 208, 226))), (GLOW, mix(rgb(10, 170, 120), rgb(140, 255, 210), b.g)), (MOUTH, rgb(12, 6, 10) * one(b)), (EYE, rgb(120, 236, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
