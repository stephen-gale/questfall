# Outland's brutes on KayKit's Barbarian rig (outkit.py: the body and what dresses it), so they play the Adventurers' clips:
#
#   moarg        the Legion's engineer: a vast pot-bellied pink-grey hulk with one great shearing claw and one arm that ends in a
#                drill, a red harness, goggles, fel canisters smoking on his back.
#   rockflayer   the flayers of Blade's Edge: a lean stone-skinned stalker, a tooth-filled mouth, shards of crystal up from the
#                shoulders, two vast scythe claws and a smaller pair of arms beneath.
#   fungalgiant  the bog lord: a mountain of violet and blue-green fungus, its head a great ridged cap sunk between shoulders
#                crusted with glowing spores, arms swelling into clawed wooden fists.
#   terrorfiend  a squat fanged demon with a second maw in its belly, bat wings held high, bronze bracers and shoulders.
#   gronn        one-eyed lord of the ogres: a mountain of brown muscle on short legs, a black ridge of spikes down the back,
#                a tusked underjaw, a belt of skulls. (durn: brown. grulloc: orange-tan, a sack at his belt.)
#   colossus     the crystal giant: slabs of black rock hung with green crystal, spikes off its shoulders.
#   voidwraith   a legless shape of black void with violet light running through it, long claws, burning white eyes.
#   felreaver    the Legion's war machine: black iron, a ribbed cage of fel fire for a belly, no head between great horned
#                shoulders and smoking stacks, forearms like barrels. (doomwalker: brass.)
#
#   python scripts/blender/outbrutes.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outkit as O, elemkit as K, northkit as N
from outkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
one = lambda b: np.ones_like(b.pos)
up_to = lambda t: 1 - t


def moarg(arm=None):      # (arm: the Blood Furnace's and the Mechanar's own, in violet plate: what the left arm ends in, `cannon`, `saw` or `hammer`)
    m = Man(KK, OUT, 'Moarg', leg=1.4, sh=0.4, arm=1.25, w=1.3, ak=1.3, lk=1.25, hk=1.2, fk=1.4, bend={'spine': 6, 'chest': 12, 'head': -12}, belly=1.55, hump=1.2, wide=1.35)
    def sculpt(hb):
        hb(0, 0.02, 0.03, 0.15, 1.05, 1.05, 1.0); hb(0, -0.06, -0.08, 0.125, 1.15, 1.0, 0.8); hb(0, -0.17, -0.01, 0.035)
        for s in (1, -1): hb(0.15 * s, 0.02, 0.02, 0.05, 0.6, 1, 1.3)
    m.head((0, -0.16, 0.1), sculpt, 1.05); hp, tg, HC = m.hp, m.tg, m.HC
    for s in (1,) if arm else (1, -1):
        m.ball(hp(0.062 * s, -0.14, 0.045), (0.055, 0.045, 0.055), METAL, 'head', g=0.4); m.ball(hp(0.062 * s, -0.175, 0.045), (0.038, 0.02, 0.038), EYE, 'head', g=1); tg(hp(0.06 * s, -0.16, -0.12), (0.1 * s, -0.3, 1), 0.1, 0.024, BONE, rings=4)
    K.lathe(m.bits, hp(0, 0.01, 0.02), V((0, 0.15, 1)), [(0, 0.15), (0, 0.172), (0.05, 0.172), (0.05, 0.15), (0, 0.15)], LEATHER, 'head', sides=16)
    # the harness: a broad red strap over the left shoulder, the canisters on his back
    pts = []
    for t in np.linspace(0, 1, 7): x = 0.3 - 0.52 * t; z = m.HD.z + 0.02 - 0.62 * t; f = m.front(x, z); pts.append((f or V((x, -0.3, z))) + V((0, -0.022, 0)))
    N.panel(m.bits, pts, 0.075, 0.016, HAIR, ['chest'] * 4 + ['spine'] * 3)
    if arm:      # two tall tanks standing over his head, the strap's buckle, a cap; one eye behind a red lens
        for x in (-0.17, 0.15): c = V((x, 0.4, m.CH.z - 0.1)); K.lathe(m.bits, c, V((0, 0.03, 1)), [(0, 0.0), (0, 0.14), (0.3, 0.145), (0.31, 0.165), (0.38, 0.165), (0.39, 0.145), (0.74, 0.145), (0.75, 0.17), (0.86, 0.17), (0.86, 0.12), (0.8, 0.1), (0.8, 0.0)], WING, 'chest', sides=10)
        K.lathe(m.bits, hp(0, 0.03, 0.06), V((0, 0.35, 1)), [(0, 0.185), (0.06, 0.18), (0.12, 0.13), (0.15, 0.0)], METAL, 'head', sides=14); tg(hp(-0.14, 0.06, 0.05), (-0.8, 0.5, -0.4), 0.24, 0.05, METAL, flat=0.4, rings=5)
        b_ = pts[-2]; K.lathe(m.bits, b_ + V((0, -0.01, 0)), V((0, -1, 0)), [(0, 0.06), (0, 0.12), (0.035, 0.115), (0.035, 0.06)], BONE, 'spine', sides=4); m.ball(b_ + V((0, -0.02, 0)), (0.06, 0.02, 0.06), GLOW, 'spine', g=1)
        for k in range(3): [tg(V((0.13 * j, (m.front(0.13 * j, m.HP.z + 0.1) or V((0, -0.35, 0))).y - 0.05 + 0.015 * k, m.HP.z + 0.1 - 0.13 * k)), (0.08 * j, -0.1, -1), 0.26, 0.15, METAL, 'hips', flat=0.25, rings=5, profile=lambda t: 1 - t ** 3) for j in (-1, 0, 1)]
    for i, x in enumerate(() if arm else (-0.2, 0.0, 0.2)):
        c = V((x, 0.42 + (0.05 if x == 0 else 0), m.CH.z + 0.02)); K.lathe(m.bits, c, V((0, 0.12, 1)), [(0, 0.0), (0.0, 0.08), (0.05, 0.1), (0.3, 0.1), (0.34, 0.085), (0.36, 0.05), (0.42, 0.05), (0.42, 0.0)], METAL, 'chest', sides=12); K.lathe(m.bits, c + V((0, 0.0, 0.1)), V((0, 0.12, 1)), [(0, 0.09), (0.01, 0.112), (0.1, 0.112), (0.11, 0.09)], GLOW, 'chest', sides=12); tg(c + V((0, 0.04, 0.42)), (0, 0.2, 1), 0.24, 0.05, GLOW, 'chest', rings=5, bend=V((0.3 * (i - 1), 1, 0.4)), bendk=0.7)
    m.belt(0.14, 0.13, LEATHER, th=0.05); f = m.front(0, m.HP.z + 0.14) or m.HP; m.ball(f + V((0, -0.06, 0)), (0.1, 0.04, 0.09), METAL, 'hips', g=0.9)
    for s, x in SIDES:
        for k in range(4): a = s * (0.5 + 0.45 * k); loc, q = m.at(a, m.HP.z + 0.12, m.wtree); loc and tg(loc, (q.x * 0.5, q.y * 0.5, -1), 0.32, 0.13, LEATHER, 'hips', flat=0.25, rings=5, bend=V((0, 0, -1)), bendk=0.4, profile=lambda t: 1 - t ** 5)
    # the right arm: a shoulder boiler and the shear; the left: sleeves of plate running down into a drill
    m.shell(1, 'l', (0.02, 0, 0.05), (0.3, 0.31, 0.2), METAL, 0.3, 0.5); m.shell(-1, 'r', (0.02, 0, 0.04), (0.28, 0.29, 0.18), METAL, 0.3, 0.5)
    for k in (-1, 0, 1): tg(bh('upperarm.r') + V((-0.04, 0.12 * k, 0.24)), (-0.5, 0.35 * k, 1), 0.34, 0.06, BONE, 'upperarm.r', bend=V((0.4, 0, 1)), bendk=0.5)
    m.cuff('upperarm.l', 0.5, 1.0, 0.07, 0.1, METAL); m.cuff('lowerarm.l', 0.0, 0.35, 0.12, 0.16, METAL, sides=15); m.cuff('lowerarm.l', 0.35, 0.45, 0.1, 0.1, GLOW, sides=15); m.cuff('lowerarm.l', 0.45, 0.95, 0.17, 0.13, METAL, sides=15)
    h, e = bh('hand.l'), bt('hand.l'); d = (e - h).normalized(); a = h - d * 0.05; prof = []
    if arm:
        L = lambda c, q, pr, pid, n=14: K.lathe(m.bits, c, q, pr, pid, 'hand.l', sides=n)
        def saw(c, ax, r, bone):
            K.lathe(m.bits, c - ax * 0.02, ax, [(0, 0), (0, r * 0.8), (0.04, r * 0.8), (0.04, 0)], BONE, bone, sides=18); K.lathe(m.bits, c - ax * 0.045, ax, [(0, 0), (0, r * 0.3), (0.09, r * 0.3), (0.09, 0)], METAL, bone, sides=10); u_, w_ = K.frame(ax); [tg(c + (u_ * math.cos(t) + w_ * math.sin(t)) * r * 0.72, (u_ * math.cos(t) + w_ * math.sin(t)) + (u_ * -math.sin(t) + w_ * math.cos(t)) * 0.7, r * 0.42, r * 0.16, BONE, bone, flat=0.35, rings=4, sides=5) for t in np.linspace(0, math.tau, 13)[:-1]]
        L(a, d, [(-0.1, 0.0), (-0.1, 0.2), (0.0, 0.25), (0.05, 0.25), (0.06, 0.22), (0.24, 0.24), (0.26, 0.27), (0.32, 0.27), (0.34, 0.22)] + ([(0.62, 0.19), (0.64, 0.21), (0.7, 0.21), (0.7, 0.14), (0.6, 0.13), (0.6, 0.0)] if arm == 'cannon' else [(0.46, 0.13), (0.46, 0.0)]), METAL); L(a + d * 0.2, d, [(0, 0.235), (0.0, 0.262), (0.04, 0.262), (0.04, 0.235)], GLOW)
        if arm == 'cannon': m.ball(a + d * 0.62, (0.13, 0.13, 0.13), GLOW, 'hand.l', g=1)
        if arm == 'saw': [tg(a + d * 0.4 + V((0, 0.1 * j, 0)), d, 0.5, 0.05, METAL, 'hand.l', rings=4, profile=lambda t: 1.0) for j in (-1, 1)]; saw(a + d * 0.86, V((0, 1, 0)), 0.3, 'hand.l'); up = bh('upperarm.r') + V((-0.04, 0.02, 0.2)); tg(up, (-0.35, 0, 1), 0.5, 0.055, METAL, 'chest', rings=4, profile=lambda t: 1.0); saw(up + V((-0.17, 0, 0.5)), V((0, 1, 0)), 0.24, 'chest')
        if arm == 'hammer': q = V((0, 0, 1)); L(a + d * 0.42, d, [(0, 0.08), (0.2, 0.08)], METAL); K.lathe(m.bits, a + d * 0.72 - q * 0.34, q, [(0, 0.0), (0, 0.17), (0.05, 0.21), (0.2, 0.21), (0.22, 0.17), (0.46, 0.17), (0.48, 0.21), (0.63, 0.21), (0.68, 0.17), (0.68, 0.0)], WING, 'hand.l', sides=8)
    else:
        for k in range(15): t = k / 14; prof.append((0.72 * t, (0.2 * (1 - t) + 0.004) * (1.16 if k % 2 else 0.9)))
        K.lathe(m.bits, a, d, [(0, 0.24), (-0.03, 0.18)][::-1] + prof, BONE, 'hand.l', sides=12)
    m.cuff('lowerarm.r', 0.05, 0.95, 0.07, 0.12, METAL, sides=15); h, e = bh('hand.r'), bt('hand.r'); d = (e - h).normalized(); m.ball(h.lerp(e, 0.2), (0.17, 0.19, 0.15), METAL, 'hand.r', g=0.5)
    for sg, L in ((1, 0.62), (-1, 0.5)): tg(h.lerp(e, 0.5) + V((0, -0.11 * sg, 0)), d + V((0, -0.75 * sg, 0)), L, 0.1, BONE, 'hand.r', bend=V((d.x, 0.95 * sg, 0)), bendk=1.7, flat=0.55, rings=9, profile=lambda t: 1 - 0.85 * t ** 1.6)
    for x in ('l', 'r'): m.cuff(f'lowerleg.{x}', 0.45, 0.75, 0.02, 0.03, LEATHER)
    m.toeclaws(0.1, 0.05, pid=BONE)
    def paint(b):
        sk = b.hide(rgb(96, 78, 66), rgb(206, 184, 146), rgb(242, 230, 188), 4.0) * b.occ; sk = mix(sk, rgb(120, 190, 70), ss(0.55, 0.8, b.noise(3.0, 2, 6)) * 0.4); legc = b.hide(rgb(48, 32, 26), rgb(120, 84, 62), rgb(170, 128, 96), 4.0) * b.occ
        st = b.metal(rgb(52, 42, 82), rgb(150, 142, 190)); st = mix(st, rgb(80, 150, 160), ss(0.5, 0.7, b.noise(3.0, 2, 8)) * 0.5); lea = b.hide(rgb(30, 24, 34), rgb(80, 66, 84), rgb(126, 108, 126)) * b.occ; steel = b.metal(rgb(70, 78, 100), rgb(214, 222, 236)); strap = b.hide(rgb(90, 24, 14), rgb(196, 70, 36), rgb(240, 130, 76)) * b.occ
        if arm: st = b.metal(rgb(62, 30, 58), rgb(168, 116, 156)); st = mix(st, rgb(56, 112, 128), ss(0.6, 0.75, b.noise(3.0, 2, 8)) * 0.6); lea = st; sk = mix(sk, rgb(110, 200, 80), np.exp(-(((b.x) / 0.26) ** 2 + ((b.z - m.HP.z - 0.25) / 0.2) ** 2)) * ss(0.0, 0.5, b.front) * 0.55 * (b.pid == 1)[..., None])
        hd = mix(sk, rgb(76, 34, 46), np.exp(-((b.ax / 0.09) ** 2 + ((b.z - HC.z + 0.1) / 0.014) ** 2)) * ss(0.1, 0.5, b.front) * 0.9)
        return b.layer(sk, ((LEGS, legc), (HEAD, hd), (METAL, st), (LEATHER, lea), (HAIR, strap), (BONE, steel), (WING, mix(b.metal(rgb(20, 60, 24), rgb(96, 168, 78)), rgb(60, 200, 40), ss(0.55, 0.8, b.noise(3.0, 2, 5)) * 0.35)), (GLOW, mix(rgb(60, 220, 40), rgb(200, 255, 120), b.up * 0.5 + 0.5) * one(b)), (EYE, rgb(255, 60, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


def rockflayer():
    m = Man(KK, OUT, 'Rockflayer', leg=1.8, sh=0.3, arm=1.35, w=0.9, ak=0.75, lk=0.72, hk=0.8, fk=1.0, waist=0.62, bend={'spine': 8, 'chest': 16, 'head': -18}, digi=1.0, toes=3)
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.15, 0.95, 1.15, 1.0); hb(0, -0.08, -0.04, 0.12, 1.05, 1.1, 0.95); hb(0, -0.2, -0.05, 0.085, 1.0, 1.0, 1.15, neg=True, stiff=3)
        for s in (1, -1): hb(0.08 * s, -0.1, 0.08, 0.05, 1.2, 1.2, 0.7)
    m.head((0, -0.1, 0.13), sculpt, 1.05); hp, tg, HC = m.hp, m.tg, m.HC
    m.eyes(0.075, 0.055, (0.026, 0.014, 0.016), -0.35)
    for k in range(9): a = math.tau * k / 9; tg(hp(0.068 * math.cos(a), -0.15, -0.05 + 0.078 * math.sin(a)), (-0.5 * math.cos(a), -0.6, -0.5 * math.sin(a)), 0.075, 0.016, BONE, rings=4)
    for k in range(9): u = (k - 4) / 4; tg(hp(0.11 * u, 0.05, 0.13 - 0.04 * abs(u)), (0.5 * u, 0.7, 1), 0.3 - 0.06 * abs(u), 0.05, FUR, part=m.hair, bend=V((0, 1, 0)), bendk=0.7, flat=0.6)
    for s, x in SIDES:
        ua = bh(f'upperarm.{x}')
        for k, (dx, dy, L, w, lean) in enumerate(((0.0, 0.06, 0.62, 0.1, 0.25), (0.13, 0.0, 0.46, 0.085, 0.6), (-0.09, 0.13, 0.42, 0.075, 0.0), (0.05, -0.1, 0.3, 0.065, 0.45))): tg(ua + V((dx * s, dy, 0.06)), (lean * s, 0.2, 1), L, w, GLOW, f'upperarm.{x}', sides=5, rings=4, profile=lambda t: 0.8 + 0.35 * t - 1.1 * t ** 3)      # crystals
        m.shell(s, x, (0.03, 0, 0.0), (0.2, 0.2, 0.12), LEATHER, 0.4, 0.5)
        m.cuff(f'lowerarm.{x}', 0.1, 1.0, 0.03, 0.1, LEATHER, sides=11, wob=lambda a, t: 1 + 0.08 * math.sin(a * 4))
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized(); m.ball(h.lerp(e, 0.3), (0.13, 0.12, 0.11), LEATHER, f'hand.{x}', g=0.5)
        tg(h.lerp(e, 0.5), d + V((0, -0.1, 0.12)), 0.95, 0.115, CLAW, f'hand.{x}', bend=V((-0.1 * s, -0.35, -1)), bendk=1.5, flat=0.42, rings=10, sides=7, profile=lambda t: 0.85 + 0.45 * t - 1.3 * t ** 2.6)       # the scythe
        # the lesser arms, folded before the ribs
        r = V((0.2 * s, -0.14, m.CH.z - 0.1)); el = r + V((0.24 * s, -0.1, -0.2)); ha = el + V((0.0 * s, -0.3, 0.02)); tg(r, el - r, (el - r).length * 1.1, 0.062, HEAD, 'chest', profile=lambda t: 1 - 0.3 * t); tg(el, ha - el, (ha - el).length, 0.055, HEAD, 'chest', profile=lambda t: 1 - 0.3 * t); m.ball(ha, (0.055, 0.06, 0.05), LEATHER, 'chest', seg=8, rings=6); tg(ha, (0.0, -1, -0.1), 0.34, 0.05, CLAW, 'chest', bend=V((0, -0.2, -1)), bendk=1.5, flat=0.45)
        m.cuff(f'lowerleg.{x}', 0.15, 0.85, 0.03, 0.03, LEATHER, sides=10)
    m.toeclaws(0.16, 0.042); a = K.hit(m.btree, V((0, 3, m.HP.z + 0.05)), V((0, -1, 0)))[0]; tg((a or m.HP) - V((0, 0.05, 0)), (0, 1, -0.6), 0.85, 0.05, HEAD, 'hips', bend=V((0, 0.3, 1)), bendk=1.2, rings=9); tg((a or m.HP) + V((0, 0.68, -0.07)), (0, 0.7, 1), 0.28, 0.07, FUR, 'hips', part=m.hair, rings=5)
    def paint(b):
        sk = b.hide(rgb(34, 36, 48), rgb(98, 104, 122), rgb(162, 168, 180), 6.0) * b.occ; belly = ss(0.17, 0.08, b.ax) * ss(0.0, 0.5, b.front) * ss(m.HP.z, m.HP.z + 0.1, b.z) * (b.pid == 1)[..., None]; sk = mix(sk, b.hide(rgb(120, 78, 74), rgb(206, 160, 146), rgb(240, 208, 190)) * b.occ, belly * 0.85)
        pl = b.hide(rgb(92, 70, 60), rgb(196, 168, 142), rgb(244, 228, 204), 5.0) * b.occ; cl = mix(rgb(210, 190, 170), rgb(54, 74, 130), ss(0.15, 0.8, b.g)) * b.occ * (0.9 + 0.2 * b.noise(8.0)); cry = mix(rgb(90, 110, 220), rgb(226, 206, 255), ss(0.0, 0.9, b.g)) * (0.8 + 0.3 * ss(0.3, 0.6, b.noise(6.0)))
        mouth = np.exp(-(((b.x) / 0.07) ** 2 + ((b.z - HC.z + 0.05) / 0.08) ** 2)) * ss(HC.y - 0.06, HC.y - 0.1, b.y); hd = mix(sk, rgb(30, 8, 14), np.clip(mouth * 1.4, 0, 1))
        return b.layer(sk, ((HEAD, hd), (LEATHER, pl), (CLAW, cl), (BONE, b.horn(rgb(150, 130, 100), rgb(226, 214, 184), rgb(255, 250, 230))), (FUR, b.fur(rgb(60, 60, 80), rgb(150, 160, 186), rgb(226, 236, 246))), (GLOW, cry * one(b)), (EYE, rgb(255, 210, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.4)


def fungalgiant():
    m = Man(KK, OUT, 'Fungal', leg=1.95, sh=0.46, arm=1.6, w=1.4, ak=1.25, lk=1.4, hk=1.35, fk=1.5, bend={'spine': 10, 'chest': 26, 'head': -16}, hump=1.5, wide=1.6, waist=0.62)
    def sculpt(hb):       # the cap: long, ridged and pointed, sunk between the shoulders
        hb(0, 0.14, 0.12, 0.22, 1.1, 1.2, 0.95); hb(0, -0.02, 0.08, 0.2, 1.15, 1.1, 1.0); hb(0, -0.17, -0.05, 0.135, 1.05, 1.1, 1.1); hb(0, -0.27, -0.16, 0.08, 1.0, 1.0, 1.4); hb(0, -0.31, -0.27, 0.045, 1, 1, 1.3); hb(0, 0.32, 0.08, 0.14, 1, 1.2, 0.8)
        for s in (1, -1): hb(0.13 * s, -0.14, 0.02, 0.06, 1.0, 1.3, 0.6)
    m.head((0, -0.24, 0.08), sculpt, 1.25); hp, tg, HC = m.hp, m.tg, m.HC
    m.eyes(0.1, -0.03, (0.034, 0.016, 0.018), -0.4)
    for k in range(8): u = (k - 3.5) / 3.5; p = K.hit(m.htree, hp(0.1 * u, -3, -0.17 + 0.03 * abs(u)), V((0, 1, 0)))[0]; p and tg(p + V((0, 0.01, 0)), (0, -0.25, -1), 0.16 - 0.04 * abs(u), 0.022, BONE, rings=5, bend=V((0, 1, 0)), bendk=0.6)
    rr = R
    for s, x in SIDES:       # spores: domes crusting the shoulders and back
        ua = bh(f'upperarm.{x}')
        for k in range(13):
            a, b_ = rr.uniform(0, math.tau), rr.uniform(0.0, 1.15); q = V((math.sin(b_) * math.cos(a), math.sin(b_) * math.sin(a), math.cos(b_))); loc, n = K.hit(m.btree, ua + V((-0.05 * s, 0.02, 0.02)) + q * 1.2, -q)
            if loc: r = rr.uniform(0.045, 0.1); m.ball(loc, (r, r, r * 0.95), GLOW if k % 3 == 0 else FIN, f'upperarm.{x}' if (loc.x * s) > abs(ua.x) - 0.06 else 'chest', g=0.8, seg=9, rings=6)
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.05, 0.17, LEATHER, sides=12, wob=lambda a, t: 1 + 0.12 * math.sin(a * 5))
        for k in range(5): a = math.tau * k / 5 + 0.3; c, d, r = m.on(f'lowerarm.{x}', 0.35); u, w = K.frame(d); q = u * math.cos(a) + w * math.sin(a); tg(c + q * (r + 0.04), -d * 0.7 + q, 0.26, 0.075, LEATHER, f'lowerarm.{x}', flat=0.5, bend=-d, bendk=0.6)
        for t0, w_ in ((0.0, 0.05), (0.28, 0.03)): K.lathe(m.bits, m.on(f'lowerarm.{x}', t0)[0], m.on(f'lowerarm.{x}', t0)[1], [(0, m.on(f'lowerarm.{x}', t0)[2] - 0.01), (0.02, m.on(f'lowerarm.{x}', t0)[2] + w_ + 0.1), (0.13, m.on(f'lowerarm.{x}', t0)[2] + w_ + 0.03)], LEATHER, f'lowerarm.{x}', sides=11, wob=lambda a, t: 1 + 0.16 * math.sin(a * 4))
    m.claws(0.86, 0.12, n=3, spread=0.16, droop=0.55)
    def paint(b):
        body = b.hide(rgb(24, 32, 70), rgb(74, 98, 168), rgb(140, 170, 216), 3.5) * b.occ; belly = ss(0.24, 0.1, b.ax) * ss(0, 0.5, b.front); body = mix(body, rgb(176, 206, 226), belly * 0.5 * (0.7 + 0.3 * np.sin(b.z * 50)))
        moss = b.hide(rgb(14, 36, 38), rgb(48, 98, 88), rgb(108, 164, 128), 4.0) * b.occ; legc = mix(moss, body, 0.25); bk = b.noise(2.5, 2, 4); legc = legc * (0.8 + 0.22 * ss(-0.7, 0.3, np.sin(b.x * 34 + b.y * 21 + 9 * bk + 2 * np.sin(b.z * 5)))); cap = b.hide(rgb(48, 16, 78), rgb(132, 62, 168), rgb(206, 140, 222), 4.0) * b.occ; ridge = 0.5 + 0.5 * np.sin(b.x * 62); cap = cap * (0.78 + 0.26 * ridge); cap = mix(cap, rgb(20, 10, 34), np.exp(-(((b.ax - 0.11) / 0.06) ** 2 + ((b.z - HC.z + 0.035) / 0.04) ** 2)) * ss(0.1, 0.5, b.front) * 0.85)
        bark = b.hide(rgb(30, 20, 42), rgb(86, 62, 104), rgb(140, 112, 150), 5.0) * b.occ
        return b.layer(body, ((LEGS, legc), (HEAD, cap), (LEATHER, bark), (CLAW, b.horn(rgb(66, 46, 84), rgb(60, 44, 66), rgb(24, 18, 34))), (BONE, mix(cap, rgb(230, 190, 230), b.g)), (FIN, b.hide(rgb(70, 110, 130), rgb(150, 200, 206), rgb(228, 250, 240), 8.0) * (0.65 + 0.35 * b.occ)), (GLOW, mix(rgb(90, 190, 255), rgb(226, 255, 255), ss(-0.3, 0.8, b.up)) * one(b)), (EYE, rgb(255, 196, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


def terrorfiend():
    def bones(eb):
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.1 * s, 0.2, 0.12)); a.tail = c + V((0.45 * s, 0.4, 0.85)); a.parent = eb['chest']
    m = Man(KK, OUT, 'Terrorfiend', leg=1.25, sh=0.38, arm=1.2, w=1.3, ak=1.2, lk=1.15, hk=1.2, fk=1.2, bend={'spine': 4, 'chest': 8, 'head': -8}, belly=1.15, hump=0.8, wide=1.35, fingers=3, bones=bones, digi=0.5)
    def sculpt(hb):
        hb(0, 0.02, 0.05, 0.16, 1.0, 1.0, 0.95); hb(0, -0.09, -0.06, 0.12, 1.2, 1.0, 0.85); hb(0, -0.17, 0.0, 0.045, 1.2, 1, 0.9)
        for s in (1, -1): hb(0.065 * s, -0.14, 0.07, 0.045, 1.5, 0.9, 0.7, rot=rot((0, 1, 0), 0.35 * s))
    m.head((0, -0.13, 0.12), sculpt, 1.15); hp, tg, HC = m.hp, m.tg, m.HC
    m.eyes(0.068, 0.025, (0.026, 0.014, 0.016), -0.3)
    for s, x in SIDES:
        tg(hp(0.12 * s, 0.02, 0.12), (1 * s, 0.1, 0.35), 0.5, 0.072, BONE, bend=V((-0.2 * s, -0.5, 1)), bendk=1.6, rings=9); tg(hp(0.14 * s, 0.0, 0.03), (1 * s, 0.2, -0.05), 0.24, 0.05, HEAD, flat=0.4); tg(hp(0.07 * s, -0.17, -0.1), (0.15 * s, -0.3, 1), 0.13, 0.024, BONE, rings=4)
        # the wings, held high and half folded: an arm, three spines, the web between
        a, t = bh(f'wing.{x}'), bt(f'wing.{x}'); tg(a, t - a, (t - a).length, 0.075, HEAD, f'wing.{x}', sides=7, profile=lambda q: 1 - 0.4 * q); tg(t, (0.2 * s, -0.1, 1), 0.22, 0.05, BONE, f'wing.{x}', rings=5, bend=V((s, 0, 0)), bendk=0.8)
        tips = [t + V((0.75 * s, 0.1, 0.12)), t + V((0.72 * s, 0.2, -0.5)), t + V((0.38 * s, 0.25, -0.95))]
        for q in tips: tg(t, q - t, (q - t).length, 0.045, HEAD, f'wing.{x}', rings=7, bend=V((0, 0.3, 0.6)), bendk=0.4)
        root = a + V((0.02 * s, 0.05, -0.35)); pts = [t, tips[0], tips[0].lerp(tips[1], 0.5) + V((-0.13 * s, 0, 0.03)), tips[1], tips[1].lerp(tips[2], 0.5) + V((-0.1 * s, 0, 0.12)), tips[2], tips[2].lerp(root, 0.5) + V((0, 0, 0.12)), root]; k = len(pts); d = V((0, 0.012, 0)); m.bits.add([p + d for p in pts] + [p - d for p in pts], [(0, i, i + 1) for i in range(1, k - 1)] + [(k, k + i + 1, k + i) for i in range(1, k - 1)] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], WING, [0.2, 1, .8, 1, .8, 1, .6, .4] * 2, f'wing.{x}')
        m.shell(s, x, (0.02, 0, 0.05), (0.26, 0.28, 0.16), METAL, 0.35, 0.6)
        for k in (-1, 0, 1): tg(bh(f'upperarm.{x}') + V((0.1 * s, 0.13 * k, 0.24)), (0.8 * s, 0.4 * k, 0.7), 0.26, 0.055, BONE, f'upperarm.{x}', bend=V((0, 0, 1)), bendk=0.8)
        m.cuff(f'lowerarm.{x}', 0.25, 0.95, 0.05, 0.05, METAL); m.cuff(f'lowerleg.{x}', 0.3, 0.85, 0.05, 0.04, METAL); c, d_, r = m.on(f'lowerarm.{x}', 0.5); tg(c + V((0, 0.05, r + 0.04)), (-0.2 * s, 0.6, 1), 0.22, 0.05, BONE, f'lowerarm.{x}')
    # the maw in his belly
    zc = m.SP.z + 0.16; f = m.front(0, zc) or V((0, -0.35, zc)); m.ball(f + V((0, 0.05, 0)), (0.25, 0.1, 0.16), MOUTH, 'spine', g=0.0, seg=16)
    for k in range(9):
        u = (k - 4) / 4
        for sg in (1, -1): z = zc + sg * 0.145 * math.sqrt(max(0.05, 1 - u * u)); p = m.front(0.24 * u, z); p and tg(p + V((0, -0.012, 0)), (0, -0.22, -sg), 0.16 if k % 2 == (sg > 0) else 0.1, 0.032, BONE, 'spine', rings=4)
    for sg in (1, -1): m.ball(f + V((0.1 * sg, -0.0, 0.24)), (0.045, 0.02, 0.025), EYE, 'chest', rot((0, 1, 0), -0.4 * sg), 1)
    m.belt(0.08, 0.1, METAL, th=0.045); N.panel(m.bits, [(m.front(0, m.HP.z + 0.05) or m.HP) + V((0, -0.05, 0)), m.HP + V((0, -0.36, -0.12)), m.HP + V((0, -0.3, -0.3))], 0.13, 0.014, LEATHER, 'hips', taper=0.3)
    m.claws(0.16, 0.045, n=3, spread=0.1); m.toeclaws(0.16, 0.05)
    for c, k, a in (('Idle', 1, 5), ('Running_A', 1, 12), ('Hit_A', 0.5, 16)): O.key(c, lambda t: {f'wing.{x}': ((0, 1, 0), s * a * O.S(t, k)) for s, x in SIDES})
    O.key('1H_Melee_Attack_Chop', lambda t: {f'wing.{x}': ((0, 1, 0), -s * 24 * O.S(min(1, t * 1.2), 0.5)) for s, x in SIDES}); O.key('Death_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * 48 * float(ss(0.1, 0.8, t))) for s, x in SIDES})
    def paint(b):
        sk = b.hide(rgb(16, 48, 14), rgb(72, 146, 44), rgb(150, 214, 84), 4.5) * b.occ; sk = mix(sk, rgb(22, 50, 22), ss(0.55, 0.72, b.noise(6.0, 2, 6)) * 0.45); br = b.metal(rgb(60, 44, 24), rgb(206, 176, 110)); knot = 0.5 + 0.5 * np.sin(b.x * 90 + 3 * np.sin(b.z * 60)) * np.sin(b.y * 80); br = br * (0.72 + 0.4 * knot)
        hd = mix(sk, rgb(36, 8, 8), np.exp(-(((b.ax - 0.078) / 0.05) ** 2 + ((b.z - HC.z - 0.03) / 0.03) ** 2)) * ss(0.1, 0.5, b.front) * 0.85); hd = mix(hd, rgb(60, 14, 14), np.exp(-((b.ax / 0.08) ** 2 + ((b.z - HC.z + 0.095) / 0.014) ** 2)) * ss(0.1, 0.5, b.front))
        web = mix(rgb(14, 46, 20), rgb(58, 140, 52), b.g) * (0.8 + 0.3 * b.noise(5.0)) * b.occ
        return b.layer(sk, ((LEGS, mix(sk, rgb(56, 26, 22), ss(bh('lowerleg.l').z, bh('lowerleg.l').z - 0.2, b.z) * 0.7)), (HEAD, hd), (METAL, br), (WING, web), (LEATHER, b.hide(rgb(20, 14, 18), rgb(56, 44, 52), rgb(96, 80, 88)) * b.occ), (BONE, b.horn(rgb(60, 40, 30), rgb(170, 146, 112), rgb(246, 234, 204))), (CLAW, b.horn(rgb(50, 34, 28), rgb(70, 54, 46), rgb(30, 22, 20))), (MOUTH, mix(rgb(20, 60, 40), rgb(60, 200, 120), ss(0.2, 0.9, b.front)) * one(b)), (EYE, rgb(110, 255, 190) * one(b))))
    m.paint(FORM, paint, glow=[EYE, MOUTH])


def gronn(form):
    m = Man(KK, OUT, 'Gronn', leg=1.6, sh=0.56, arm=1.95, w=1.6, ak=1.6, lk=1.5, hk=1.45, fk=1.6, bend={'spine': 14, 'chest': 34, 'head': -36}, belly=0.5, hump=2.3, wide=1.75, waist=0.62, fingers=3, toes=2)
    def sculpt(hb):       # a small one-eyed face low between the shoulders: heavy brow, gaping underbite
        hb(0, 0.05, 0.08, 0.17, 1.05, 1.1, 1.0); hb(0, -0.06, -0.14, 0.15, 1.12, 1.15, 0.8); hb(0, -0.13, -0.22, 0.09, 1.3, 1.0, 0.75); hb(0, -0.14, 0.115, 0.06, 2.0, 0.9, 0.6); hb(0, -0.17, -0.035, 0.038, 1.3, 1, 0.8)
        hb(0, -0.2, -0.13, 0.075, 1.35, 1.0, 0.75, neg=True, stiff=4); hb(0, -0.17, 0.05, 0.05, 1.2, 0.9, 0.9, neg=True, stiff=3)
        for s in (1, -1): hb(0.13 * s, -0.02, -0.03, 0.065, 1, 1, 1.2)
    m.head((0, -0.36, -0.06), sculpt, 1.35, voxel=0.013); hp, tg, HC = m.hp, m.tg, m.HC
    m.ball(hp(0, -0.12, 0.05), (0.066, 0.046, 0.052), EYE, 'head', g=1, seg=14, rings=9); m.ball(hp(0, -0.158, 0.05), (0.018, 0.012, 0.02), MOUTH, 'head', g=0.0, seg=8, rings=6); m.ball(hp(0, -0.12, -0.13), (0.125, 0.05, 0.075), MOUTH, 'head', g=0.0)
    for k in range(7): u = (k - 3) / 3; tg(hp(0.085 * u, -0.19 + 0.03 * abs(u), -0.19), (0.05 * u, -0.1, 1), 0.1 + 0.09 * (abs(k - 3) == 2), 0.026, BONE, rings=4); abs(k - 3) < 3 and tg(hp(0.08 * u, -0.17 + 0.03 * abs(u), -0.075), (0, -0.05, -1), 0.085, 0.022, BONE, rings=4)
    for s, x in SIDES:
        tg(hp(0.15 * s, 0.03, 0.06), (1 * s, 0.3, 0.7), 0.26, 0.08, HEAD, flat=0.4, bend=V((0, 0.1, 1)), bendk=0.5)
        for t0, t1, o0, o1 in ((0.3, 0.5, 0.05, 0.06), (0.47, 0.68, 0.04, 0.07), (0.65, 0.98, 0.035, 0.08)): m.cuff(f'lowerarm.{x}', t0, t1, o0, o1, LEATHER, sides=15, wob=lambda a, t: 1 + 0.03 * math.sin(a * 5 + t0 * 20))
        for k in range(4):
            a = math.tau * k / 4 + 0.4; c, d, r = m.on(f'lowerarm.{x}', 0.4); u, w = K.frame(d); q = u * math.cos(a) + w * math.sin(a); c = c + q * (r + 0.07); t_ = V((0, -1, 0)).rotation_difference(q); m.ball(c, (0.085, 0.07, 0.09), BONE, f'lowerarm.{x}', t_, 0.9, 10, 7); e_ = q.cross(d).normalized()
            m.ball(c + d * 0.085 + q * 0.01, (0.05, 0.045, 0.045), BONE, f'lowerarm.{x}', None, 0.7, 8, 6)
            for sg in (1, -1): m.ball(c + q * 0.052 + e_ * 0.037 * sg + d * 0.01, 0.028, MOUTH, f'lowerarm.{x}', None, 0, 6, 5)
        c, d, r = m.on(f'lowerarm.{x}', 0.2)
        for k in range(3): tg(c + d * 0.13 * k + V((0, 0.08, r * 0.8)), (0.2 * s, 0.6, 1), 0.3, 0.075, FIN, f'lowerarm.{x}')
        pass
        for k in range(4): p = K.hit(m.btree, bh(f'upperarm.{x}') + V(((0.02 + 0.11 * k) * s, 0.12, 2)), V((0, 0, -1)))[0]; p and tg(p - V((0, 0, 0.05)), (0.45 * s, 0.35, 1), 0.34 - 0.05 * k, 0.085, FIN, f'upperarm.{x}', bend=V((0, 1, 0)), bendk=0.6)
    for row in range(6):          # the black ridge down the back
        o = m.HD.lerp(m.SP, row / 5.5)
        for u in (-1, 0, 1): p = K.hit(m.btree, o + V((0.17 * u, 2.5, 1.6)), V((0, -2.5, -1.6)))[0]; p and tg(p - V((0, 0.04, 0.03)), (0.3 * u, 0.75, 1), (0.5 if u == 0 else 0.36) * (1 - 0.07 * row), 0.13 if u == 0 else 0.1, FIN, 'chest' if row < 4 else 'spine', bend=V((0, 0.6, -0.8)), bendk=0.7, flat=0.75)
    m.belt(0.16, 0.13, LEATHER, off=-0.01, th=0.06)
    loc, q = m.at(0, m.HP.z + 0.13)
    if loc:
        c = loc + q * 0.09; m.ball(c, (0.11, 0.09, 0.115), BONE, 'hips', None, 0.9); m.ball(c + q * 0.03 + V((0, 0, -0.09)), (0.065, 0.06, 0.055), BONE, 'hips', None, 0.7, 8, 6)
        for sg in (1, -1): m.ball(c + q * 0.08 + V((0.042 * sg, 0, 0)), 0.027, MOUTH, 'hips', None, 0, 6, 5)
    for a0, n_, L in ((0.0, 5, 0.75), (math.pi, 5, 0.65)):       # a ragged loincloth before and behind
        for k in range(n_): a = a0 + (k - (n_ - 1) / 2) * 0.24; loc, q = m.at(a, m.HP.z + 0.1, m.wtree); loc and tg(loc + q * 0.02, (q.x * 0.1, q.y * 0.2, -1), L - 0.1 * abs(k - 2) - 0.08 * (k % 2), 0.13, LEATHER, 'hips', flat=0.25, rings=6, bend=V((0, 0, -1)), bendk=0.4, profile=lambda t: 1.05 - 0.75 * t ** 3)
    m.toeclaws(0.14, 0.07, n=2, pid=FIN)
    if form == 'grulloc': loc, q = m.at(1.9, m.HP.z + 0.05); c = (loc or m.HP) + q * 0.17 + V((0, 0, -0.12)); m.ball(c, (0.2, 0.2, 0.25), CLOTH, 'hips', None, 0.5, 14, 9, lump=0.25, seed=3); ring(m.bits, c + V((0, 0, 0.2)), V((0, 0, 1)), 0.07, 0.06, 0.04, LEATHER, 'hips', sides=10); tg(c + V((0, 0, 0.22)), (0, 0, 1), 0.16, 0.1, CLOTH, 'hips', profile=lambda t: 0.6 + 0.6 * t, rings=4)
    C = dict(durn=((54, 30, 22), (142, 92, 66), (198, 148, 108)), grulloc=((92, 44, 20), (204, 128, 70), (244, 186, 120)), gronn=((44, 46, 56), (116, 118, 132), (176, 178, 186)))[form]
    def paint(b):
        sk = b.hide(*(rgb(*q) for q in C), 3.0) * b.occ; sk = mix(sk, rgb(*C[0]), ss(0.55, 0.72, b.noise(5.0, 2, 6)) * 0.4); belly = ss(0.32, 0.14, b.ax) * ss(0, 0.5, b.front) * (b.pid == 1)[..., None]; sk = mix(sk, rgb(*C[2]) * (0.8 + 0.2 * b.occ), belly * 0.5); mo = (N.line(b.x, 0.014) + N.line(np.mod(b.z - m.HP.z, 0.17) - 0.085, 0.012) * ss(0.26, 0.15, b.ax)) * belly; sk = mix(sk, rgb(*C[0]), np.clip(mo, 0, 1) * 0.55)
        sk = mix(sk, rgb(40, 32, 34) * b.occ, ss(0.75, 0.2, b.z) * 0.8); sk = mix(sk, rgb(34, 28, 30) * b.occ, ss(0.42, 0.18, b.ax) * ss(0.25, -0.35, b.front) * ss(m.SP.z, m.CH.z, b.z) * 0.85)
        ua = bh('upperarm.l'); dx, dz = b.ax - ua.x + 0.02, b.z - ua.z + 0.02; rd = np.sqrt(dx ** 2 + dz ** 2); sp = np.sin(math.tau * rd / 0.13 - np.arctan2(dz, dx)); sk = mix(sk, rgb(*C[0]) * 0.75, ss(0.6, 0.85, sp) * ss(0.36, 0.28, rd) * ss(-0.2, 0.2, b.front) * 0.85)
        hd = mix(sk, rgb(*C[0]) * 0.55, np.exp(-((b.ax / 0.14) ** 2 + ((b.z - HC.z - 0.07) / 0.09) ** 2)) * ss(HC.y - 0.05, HC.y - 0.12, b.y) * 0.75)
        return b.layer(sk, ((HEAD, hd), (FIN, b.horn(rgb(60, 46, 46), rgb(38, 32, 40), rgb(92, 84, 96))), (LEATHER, b.hide(rgb(38, 12, 10), rgb(116, 42, 34), rgb(168, 82, 58), 6.0) * b.occ), (CLOTH, b.hide(rgb(90, 56, 24), rgb(206, 140, 60), rgb(214, 194, 148), 6.0) * b.occ), (BONE, b.horn(rgb(120, 98, 68), rgb(212, 196, 158), rgb(246, 238, 212))), (MOUTH, rgb(24, 8, 8) * one(b)), (EYE, mix(rgb(255, 150, 40), rgb(255, 232, 150), ss(0.0, 0.9, b.up)) * one(b))))
    m.paint(FORM, paint)


def voidwraith():
    m = Man(KK, OUT, 'Voidwraith', leg=1.5, lift=0.1, sh=0.36, arm=1.45, w=1.05, ak=0.85, lk=0.6, hk=0.9, waist=0.5, bend={'spine': 10, 'chest': 16, 'head': -20}, hump=0.6)
    def sculpt(hb): hb(0, 0.02, 0.05, 0.15, 0.9, 1.15, 1.1); hb(0, -0.08, -0.07, 0.1, 0.85, 1.0, 1.2)
    m.head((0, -0.13, 0.13), sculpt, 1.1); hp, tg, HC = m.hp, m.tg, m.HC
    m.eyes(0.055, 0.02, (0.034, 0.016, 0.02), -0.3)
    m.legs = []           # (no legs: the waist runs down into a tail of smoke)
    tg(m.HP + V((0, 0, 0.16)), (0, 0.05, -1), m.HP.z + 0.05, 0.2, 13, 'hips', sides=11, rings=11, bend=V((0, 1, 0.2)), bendk=0.5, profile=lambda t: 1 - 0.95 * t ** 0.8)
    for k in range(9): a = math.tau * k / 9; tg(m.HP + V((0.15 * math.sin(a), -0.13 * math.cos(a), 0.1)), (0.5 * math.sin(a), -0.5 * math.cos(a), -1), 0.5 + 0.12 * (k % 3), 0.06, WING, 'hips', rings=6, bend=V((0, 0.4, -1)), bendk=0.8)
    for s, x in SIDES:
        m.shell(s, x, (0.03, 0, 0.03), (0.17, 0.18, 0.11), WING, 0.4, 0.3)
        for k in range(3): c, d, r = m.on(f'lowerarm.{x}', 0.2 + 0.25 * k); tg(c + V((0, 0.03, r * 0.7)), (-0.5 * s, 0.4, 1), 0.2, 0.05, WING, f'lowerarm.{x}')
    for k in range(6): p = K.hit(m.btree, m.HD.lerp(m.SP, k / 6) + V((0, 3, 1.2)), V((0, -3, -1.2)))[0]; p and tg(p, (0, 0.8, 1), 0.24, 0.055, WING, 'chest' if k < 4 else 'spine', bend=V((0, 1, 0)), bendk=0.6)
    m.claws(0.42, 0.045, n=3, spread=0.09, droop=1.2, pid=CLAW); m.wtree = m.btree
    def paint(b):
        v = np.abs(b.noise(5.0, 3, 4) - 0.5); vein = ss(0.06, 0.0, v) * ss(0.38, 0.55, b.noise(2.2, 2, 9)); dark = b.hide(rgb(6, 4, 16), rgb(26, 20, 58), rgb(66, 54, 128), 4.0); c = mix(dark, rgb(170, 150, 255), vein)
        hd = mix(c, rgb(60, 60, 220), ss(0.0, 0.8, b.front) * 0.45); smoke = mix(rgb(34, 26, 80), rgb(6, 4, 16), b.g) * one(b)
        return b.layer(c, ((HEAD, hd), (WING, mix(dark, rgb(88, 70, 190), ss(0.6, 1.0, b.g) * 0.7)), (13, smoke), (CLAW, mix(dark, rgb(150, 130, 255), ss(0.5, 1, b.g) * 0.6)), (GLOW, rgb(140, 110, 255) * one(b)), (EYE, rgb(226, 230, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


def blocks(m, bone, items, pid, ids=None):
    """Faceted slabs riding a bone: (middle, half sizes, turn about x y z)."""
    for i, (c, h, t) in enumerate(items):
        q = rot((0, 0, 1), t[2]) @ rot((0, 1, 0), t[1]) @ rot((1, 0, 0), t[0]); vs = []; ch = 0.72
        for z, k in ((-1, ch), (-0.62, 1), (0.62, 1), (1, ch)):
            for x, y in ((-1, -0.6), (-0.6, -1), (0.6, -1), (1, -0.6), (1, 0.6), (0.6, 1), (-0.6, 1), (-1, 0.6)): vs.append(V(c) + q @ V((x * h[0] * k, y * h[1] * k, z * h[2])))
        fs = [tuple(range(8))[::-1], tuple(range(24, 32))] + [(j * 8 + k, j * 8 + (k + 1) % 8, j * 8 + 8 + (k + 1) % 8, j * 8 + 8 + k) for j in range(3) for k in range(8)]; m.bits.add(vs, fs, pid, [0.1] * 8 + [0.4] * 8 + [0.75] * 8 + [1.0] * 8, bone)


def colossus(crystals=False, crown=False):      # (crystals: Tavarok, pale stone with dark crystal standing off his back and shoulders; crown: Ormorok and Krystallus, long shards off the head and shoulders)
    m = Man(KK, OUT, 'Colossus', leg=1.15, sh=0.5, arm=1.4, w=1.2, ak=0.9, lk=0.9, hk=1.0, fk=1.2, bend={'chest': 10, 'head': -8}, wide=1.5, hump=1.0); tg = m.tg
    CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD; B = lambda bone, it, pid=METAL: blocks(m, bone, it, pid)
    B('chest', [((0, -0.12, CH.z + 0.08), (0.42, 0.26, 0.22), (0.15, 0, 0)), ((0, 0.16, CH.z + 0.16), (0.44, 0.26, 0.28), (-0.2, 0, 0)), ((0.2, -0.3, CH.z + 0.14), (0.2, 0.12, 0.16), (0.2, 0.15, 0.1)), ((-0.2, -0.3, CH.z + 0.13), (0.2, 0.12, 0.16), (0.2, -0.15, -0.1))])
    B('spine', [((0, -0.04, SP.z + 0.1), (0.3, 0.24, 0.16), (0, 0, 0.1))]); B('hips', [((0, 0, HP.z + 0.04), (0.33, 0.25, 0.15), (0, 0, 0)), ((0, -0.24, HP.z - 0.05), (0.13, 0.06, 0.2), (0.1, 0, 0))])
    hz = HD.z + 0.12; hy = HD.y - 0.2; B('head', [((0, hy, hz), (0.17, 0.17, 0.17), (0.1, 0, 0)), ((0, hy - 0.07, hz - 0.13), (0.15, 0.14, 0.07), (0, 0, 0)), ((0, hy - 0.14, hz + 0.08), (0.17, 0.07, 0.04), (0.25, 0, 0))])
    for s in (1, -1): m.ball((0.07 * s, hy - 0.175, hz + 0.01), (0.042, 0.025, 0.02), EYE, 'head', rot((0, 1, 0), 0.3 * s), 1)
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        B(f'upperarm.{x}', [(ua + V((0.04 * s, 0, 0.12)), (0.27, 0.27, 0.23), (0, 0.35 * s, 0.1 * s)), (ua.lerp(ue, 0.7), (0.2, 0.17, 0.16), (0.2, 0, 0))]); B(f'lowerarm.{x}', [(la.lerp(le, 0.35), (0.23, 0.22, 0.2), (0.1, 0, 0)), (la.lerp(le, 0.85), (0.16, 0.25, 0.23), (0, 0, 0.1 * s))])
        B(f'hand.{x}', [(ha.lerp(he, 0.6), (0.16, 0.2, 0.14), (0, 0, 0)), (he + V((0.1 * s, -0.09, -0.02)), (0.1, 0.075, 0.09), (0, 0.4 * s, 0)), (he + V((0.1 * s, 0.09, -0.02)), (0.1, 0.075, 0.09), (0, 0.4 * s, 0))])
        B(f'upperleg.{x}', [(ul.lerp(ll, 0.45), (0.2, 0.2, 0.2), (0, 0.1 * s, 0))]); B(f'lowerleg.{x}', [(ll.lerp(f, 0.35), (0.21, 0.22, 0.19), (0, 0, 0))]); B(f'foot.{x}', [(V((f.x, f.y - 0.07, 0.1)), (0.21, 0.28, 0.1), (0, 0, 0))])
        for k, (dx, dy, L, w, lx, pid) in enumerate(((0.02, 0.02, 0.62, 0.11, 0.35, METAL), (0.2, 0.0, 0.5, 0.1, 0.9, METAL), (-0.1, 0.16, 0.45, 0.09, 0.05, METAL), (0.1, -0.16, 0.36, 0.075, 0.5, GLOW), (0.14, 0.14, 0.4, 0.075, 0.7, GLOW)) if not crown else ()): tg(ua + V((dx * s, dy, 0.22)), (lx * s, 0.25 if dy > 0 else -0.15, 1), L, w, pid, f'upperarm.{x}', sides=5, rings=4, profile=lambda t: 1 - t ** 1.6)
        for k in range(3): c = la.lerp(le, 0.25 + 0.25 * k); tg(c + V((0, 0.05, 0.16)), (-0.3 * s, 0.3, 1), 0.26, 0.055, GLOW if k == 1 else METAL, f'lowerarm.{x}', sides=5, rings=4)
        tg(ll + V((0, -0.17, 0)), (0, -0.8, 0.8), 0.2, 0.06, GLOW, f'lowerleg.{x}', sides=5, rings=4)
    for x, z, r in ((0.0, CH.z + 0.1, 0.075), (0.18, CH.z - 0.03, 0.05), (-0.16, CH.z + 0.22, 0.05), (0.05, SP.z + 0.06, 0.05)): tg(V((x, -0.36, z)), (0.2 * x, -1, 0.1), r * 2.6, r, GLOW, 'chest' if z > CH.z - 0.05 else 'spine', sides=5, rings=4, profile=lambda t: 1 - 0.8 * t)
    if crown:
        spire = lambda c, d, L, r, bone: tg(c, d, L, r, METAL, bone, sides=5, rings=5, profile=lambda t: 0.8 + 0.5 * min(t / 0.35, 1) - 1.3 * max(0, t - 0.35) / 0.65)
        for dx, dy, L, r in ((0.05, 0.3, 1.0, 0.24), (0.55, 0.25, 0.75, 0.19), (-0.5, 0.25, 0.7, 0.19)): spire(V((0.14 * dx, hy + 0.12, hz + 0.02)), (dx, dy, 1), L, r, 'head')
        for s, x in SIDES: u = bh(f'upperarm.{x}'); [spire(u + V((a * s, b_, 0.12)), (l * s, 0.2 * (b_ > 0), 1), L, r, f'upperarm.{x}') for a, b_, l, L, r in ((0.0, 0.0, 0.15, 0.95, 0.24), (0.18, 0.08, 0.7, 0.85, 0.21), (0.26, -0.06, 1.4, 0.65, 0.18), (0.06, 0.24, 0.35, 0.8, 0.2))]
    elif crystals:
        for x, y, z, dx, L, r in ((0.0, 0.3, 0.3, 0.0, 1.35, 0.2), (0.24, 0.28, 0.28, 0.35, 0.95, 0.17), (-0.24, 0.28, 0.28, -0.35, 1.0, 0.17), (0.46, 0.2, 0.26, 0.75, 0.7, 0.14), (-0.46, 0.2, 0.26, -0.75, 0.75, 0.14), (0.12, 0.42, 0.1, 0.2, 0.7, 0.13), (-0.14, 0.42, 0.08, -0.2, 0.7, 0.13)): tg(V((x, y, CH.z + z)), (dx, 0.3, 1), L, r, GLOW, 'chest', sides=6, rings=5, profile=lambda t: 0.85 + 0.35 * min(t / 0.3, 1) - 1.2 * max(0, t - 0.3) / 0.7)
        for s, x in SIDES: u = bh(f'upperarm.{x}'); [tg(u + V((dx * s, dy, 0.24)), (lx * s, dy, 1), L, 0.1, GLOW, f'upperarm.{x}', sides=6, rings=4) for dx, dy, lx, L in ((0.05, -0.1, 0.3, 0.5), (0.2, 0.06, 0.9, 0.55), (0.1, 0.2, 0.5, 0.6))]
    for k in range(0 if crown else 4): tg(V((0.14 * (-1) ** k, 0.36, CH.z + 0.36 - 0.16 * k)), (0.3 * (-1) ** k, 0.9, 0.8), 0.4, 0.09, GLOW if k % 2 else METAL, 'chest' if k < 3 else 'spine', sides=5, rings=4)
    def paint(b):
        n = b.noise(4.0, 3, 5); rock = mix(rgb(24, 24, 32), rgb(84, 84, 98), 0.25 * n + 0.45 * ss(-0.3, 0.9, b.up) + 0.3 * b.g); rock = mix(rock, rgb(150, 154, 168), ss(0.86, 1.0, b.g) * 0.35); cr = ss(0.035, 0.0, np.abs(b.noise(3.0, 3, 8) - 0.5)); rock = mix(rock, rgb(14, 12, 18), cr * 0.7) * b.occ
        core = b.hide(rgb(16, 16, 22), rgb(48, 48, 58), rgb(86, 88, 100), 4.0) * b.occ
        if crystals:
            pale = mix(rgb(96, 88, 80), rgb(226, 220, 208), 0.25 * n + 0.5 * ss(-0.4, 0.8, b.up) + 0.25 * b.g); pale = mix(pale, rgb(84, 72, 66), cr * 0.35) * b.occ
            if crown:      # (Ormorok pale to the tips; Krystallus brown, amber shards)
                def stone(lo, hi, tip, spark): r_ = mix(rgb(*lo), rgb(*hi), 0.25 * n + 0.5 * ss(-0.4, 0.8, b.up) + 0.25 * b.g); r_ = mix(r_, rgb(*lo) * 0.8, cr * 0.35) * b.occ; q = np.maximum(ss(CH.z + 0.42, CH.z + 0.6, b.z), ss(0.55, 1.0, b.g) * 0.3); r_ = mix(r_, rgb(*tip) * (0.6 + 0.4 * b.occ), q); return b.layer(r_ * 0.75, ((METAL, r_), (GLOW, mix(rgb(*spark) * 0.4, rgb(*spark), b.g)), (EYE, rgb(*spark) * one(b))))
                K.save_tex(stone((44, 26, 20), (134, 92, 66), (246, 168, 52), (255, 186, 70)), f'{OUT}/{FORM}-krystallus_texture.png'); return stone((96, 88, 80), (226, 220, 208), (255, 250, 236), (150, 220, 255))
            return b.layer(pale * 0.7, ((METAL, pale), (GLOW, mix(rgb(38, 26, 32), rgb(126, 100, 108), ss(0.1, 1.0, b.g) * 0.7 + 0.3 * n) * b.occ), (EYE, rgb(70, 40, 40) * one(b))))
        return b.layer(core, ((METAL, rock), (GLOW, mix(rgb(20, 120, 100), rgb(150, 255, 210), ss(0.0, 1.0, b.g)) * (0.75 + 0.35 * n)), (EYE, rgb(140, 255, 210) * one(b))))
    m.paint(FORM, paint, glow=[EYE] if crown else [] if crystals else [EYE, GLOW], strength=0.45)


def felreaver(brass):
    m = Man(KK, OUT, 'Reaver', leg=1.45, sh=0.52, arm=1.35, w=0.8, ak=0.62, lk=0.62, hk=0.7, fk=1.1, waist=0.6, wide=1.7, toes=0); tg = m.tg; CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD; B = lambda bone, it, pid=METAL: blocks(m, bone, it, pid)
    L = lambda c, d, prof, pid, bone, sides=16, **k: K.lathe(m.bits, V(c), V(d), prof, pid, bone, sides=sides, **k)
    # the trunk: a yoke across the shoulders, the furnace caged beneath, a plated pelvis
    B('chest', [((0, 0.05, CH.z + 0.24), (0.4, 0.26, 0.14), (0.12, 0, 0)), ((0, -0.2, CH.z + 0.16), (0.24, 0.12, 0.12), (0.4, 0, 0)), ((0, 0.26, CH.z + 0.04), (0.3, 0.13, 0.26), (-0.1, 0, 0))])
    fc = V((0, -0.05, SP.z + 0.26)); m.ball(fc, (0.25, 0.24, 0.3), GLOW, 'spine', g=0.5, seg=16, rings=11)
    for k in range(9):
        a = -1.75 + 3.5 * k / 8; q = V((math.sin(a), -math.cos(a), 0)); vs = [fc + V((q.x * r, q.y * r, z)) for r, z in ((0.13, 0.32), (0.27, 0.2), (0.31, 0.02), (0.25, -0.18), (0.1, -0.33))]
        for i in range(4): d = vs[i + 1] - vs[i]; tg(vs[i], d, d.length * 1.08, 0.032, METAL, 'spine', rings=3, sides=5, profile=lambda t: 1.0)
    L(fc + V((0, 0, 0.27)), (0, 0, 1), [(0, 0.1), (0, 0.2), (0.07, 0.2), (0.07, 0.1)], METAL, 'spine'); tg(fc + V((0, -0.02, -0.28)), (0, -0.1, -1), 0.34, 0.12, METAL, 'hips', sides=7); B('hips', [((0, 0, HP.z + 0.06), (0.34, 0.2, 0.12), (0, 0, 0))])
    for s in (1, -1): m.ball((0.075 * s, -0.33, CH.z + 0.2), (0.045, 0.025, 0.026), EYE, 'chest', rot((0, 1, 0), 0.35 * s), 1); tg(V((0.1 * s, -0.27, CH.z + 0.24)), (0.5 * s, -0.7, 0.7), 0.26, 0.05, BONE, 'chest', bend=V((0, 0, 1)), bendk=0.9)
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        for row, (ox, oz, q) in enumerate(((0.0, 0.14, 1.0), (0.13, 0.03, 0.88))): m.ball(ua + V((ox * s, 0, oz)), (0.27 * q, 0.3 * q, 0.2 * q), METAL, f'upperarm.{x}', rot((0, 1, 0), (0.25 + 0.4 * row) * s), 0.7 - 0.3 * row, 14, 8)
        for k, (dx, dy, H, r) in enumerate(((-0.16, 0.12, 0.62, 0.1), (0.05, 0.18, 0.46, 0.085))):       # the stacks
            c = ua + V((dx * s, dy, 0.18)); dd = V((0.12 * s, 0.18, 1)); L(c, dd, [(0, r), (H * 0.35, r), (H * 0.36, r * 1.22), (H * 0.46, r * 1.22), (H * 0.47, r), (H * 0.85, r * 0.92), (H * 0.86, r * 1.2), (H, r * 1.2), (H, r * 0.7), (H * 0.9, r * 0.6)], METAL, f'upperarm.{x}', 12); L(c + dd.normalized() * H * 0.92, dd, [(0, r * 0.68), (0.001, 0.0)], GLOW, f'upperarm.{x}', 12)
            tg(c + dd.normalized() * H * 0.95, dd, 0.36, r * 0.8, GLOW, f'upperarm.{x}', rings=6, bend=V((0, 1, 0.4)), bendk=0.7)
        for k in range(3): tg(ua + V((0.12 * s, -0.16 + 0.16 * k, 0.24)), (0.85 * s, 0.3 * (k - 1), 0.75), 0.42, 0.07, BONE, f'upperarm.{x}', bend=V((0, 0, 1)), bendk=0.8)
        L(ua.lerp(ue, 0.45), ue - ua, [(0, 0.1), (0.02, 0.12), (0.15, 0.12), (0.17, 0.1)], LEATHER, f'upperarm.{x}', 10); m.ball(la, (0.13, 0.13, 0.13), LEATHER, f'lowerarm.{x}', g=0.6)
        d = (le - la); D = d.length + 0.12; r = 0.25; a = la + d.normalized() * 0.02       # the forearm: a banded barrel, fel light between its bands
        L(a, d, [(0, 0.1), (0, r * 0.8), (0.05, r), (D, r), (D + 0.04, r * 0.8), (D + 0.04, 0.05)], GLOW, f'lowerarm.{x}', 18)
        for k in range(5): L(a + d.normalized() * (0.02 + (D - 0.03) * k / 4.6), d, [(0, r - 0.01), (0, r + 0.035), (0.075, r + 0.035), (0.075, r - 0.01)], METAL, f'lowerarm.{x}', 18)
        u, w = K.frame(d)
        for k in range(8): q = u * math.cos(math.tau * k / 8) + w * math.sin(math.tau * k / 8); tg(a + q * (r + 0.012), d, D + 0.03, 0.034, METAL, f'lowerarm.{x}', rings=3, sides=5, profile=lambda t: 1.0)
        B(f'hand.{x}', [(ha.lerp(he, 0.55), (0.13, 0.16, 0.11), (0, 0, 0))])
        for dy in (-0.12, 0.0, 0.12): tg(he + V((-0.02 * s, dy, 0)), (s, dy, -0.2), 0.3, 0.06, METAL, f'hand.{x}', bend=V((-0.4 * s, 0, -1)), bendk=1.3, sides=5)
        B(f'upperleg.{x}', [(ul.lerp(ll, 0.35), (0.16, 0.18, 0.17), (0, 0.12 * s, 0))]); m.ball(ll + V((0, -0.08, 0)), (0.15, 0.13, 0.15), METAL, f'lowerleg.{x}', g=0.8)
        h = ll.z - 0.14; L((f.x, f.y - 0.02, 0.14), (0, 0, 1), [(0, 0.16), (0.02, 0.24), (h * 0.3, 0.22), (h * 0.32, 0.17), (h * 0.5, 0.17), (h * 0.52, 0.22), (h * 0.95, 0.24), (h, 0.14)], METAL, f'lowerleg.{x}', 12); L((f.x, f.y - 0.02, 0.14 + h * 0.31), (0, 0, 1), [(0, 0.18), (0.001, 0.19), (h * 0.18, 0.19), (h * 0.181, 0.18)], GLOW, f'lowerleg.{x}', 12)
        B(f'foot.{x}', [(V((f.x, f.y - 0.06, 0.09)), (0.23, 0.26, 0.09), (0, 0, 0))])
        for k in (-1, 0, 1): tg(V((f.x + 0.13 * k, f.y - 0.27, 0.07)), (0.2 * k, -1, 0.1), 0.22, 0.075, METAL, f'foot.{x}', sides=5, rings=4, bend=V((0, 0, -1)), bendk=0.5)
        for k in range(3): a_ = s * (0.4 + 0.5 * k); tg(V((0.3 * math.sin(a_), -0.2 * math.cos(a_), HP.z + 0.04)), (0.6 * math.sin(a_), -0.6 * math.cos(a_), -1), 0.36, 0.12, METAL, 'hips', flat=0.35, rings=5, profile=lambda t: 1 - t ** 3)
    ir, lt, tr = (rgb(26, 22, 22), rgb(98, 88, 82), rgb(154, 132, 104)) if not brass else (rgb(48, 34, 18), rgb(158, 124, 74), rgb(232, 200, 130))
    def paint(b):
        n = b.noise(4.0, 3, 5); iron = mix(ir, lt, 0.25 * n + 0.4 * ss(-0.4, 0.9, b.up) + 0.35 * b.g); iron = mix(iron, tr, ss(0.8, 0.97, b.g) * 0.6); iron = mix(iron, rgb(74, 130, 40), ss(0.62, 0.8, b.noise(3.0, 2, 9)) * 0.22) * b.occ
        fel = mix(rgb(60, 190, 20), rgb(214, 255, 110), ss(0.3, 0.75, b.noise(5.0, 2, 3))) * one(b)
        return b.layer(iron * 0.5, ((METAL, iron), (LEATHER, iron * 0.7), (BONE, mix(lt * 0.8, rgb(206, 192, 166), ss(0.1, 1, b.g)) * b.occ), (GLOW, fel), (EYE, rgb(200, 255, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.55)


FORMS = {'themaker': lambda: moarg('cannon'), 'gyrokill': lambda: moarg('saw'), 'ironhand': lambda: moarg('hammer'), 'tavarok': lambda: colossus(True), 'ormorok': lambda: colossus(True, True), 'moarg': moarg, 'rockflayer': rockflayer, 'fungalgiant': fungalgiant, 'terrorfiend': terrorfiend, 'voidwraith': voidwraith, 'colossus': colossus, 'gronn': lambda: gronn('gronn'), 'durn': lambda: gronn('durn'), 'grulloc': lambda: gronn('grulloc'), 'felreaver': lambda: felreaver(False), 'doomwalker': lambda: felreaver(True)}
if __name__ == '__main__': FORMS[FORM]()
