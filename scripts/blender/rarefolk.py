# The rare elites' own bodies that go on two legs, on KayKit's Barbarian rig (outkit.py: the body and what dresses it), so
# they play the Adventurers' clips:
#
#   anubisath    the obsidian guardians of Ahn'Qiraj: a black jackal-headed colossus under a white and gold striped cloth, a
#                gold collar, bracers and kilt, great gold sandals.
#   eredar       a man'ari warlord: brick red and bare-chested, a crest of bone, tendrils from the chin, violet steel on
#                shoulders and forearms, a mail kilt, cloven hooves.
#   rammachine   Gnomeregan's crowd pummeler: a boiler on stub legs, two piston rams for arms, a lamp for an eye, stacks behind.
#   carvedone    a jack-o'-lantern on a stalk: vines for arms, leaves for a skirt, roots for feet, alight inside.
#   monkey       a little long-armed ape in a red fez, pale ruffed about the face.
#
#   python scripts/blender/rarefolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Brief: mobs/rarebodies/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outkit as O, elemkit as K, northkit as N
from outkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
one = lambda b: np.ones_like(b.pos)

def kilt(m, z0, z1, pid, n=9, w=.1, spread=.12, g1=1.0, out=.02):
    """Strips hung from the belt all round, each on the leg it falls over."""
    for k in range(n):
        a = math.tau * (k + .5) / n; loc, q = m.at(a, z0, m.wtree); L = z0 - z1
        if loc: bone = 'hips' if abs(math.sin(a)) < .35 else f"upperleg.{'l' if math.sin(a) > 0 else 'r'}"; N.panel(m.bits, [loc + q * (out + spread * t) + V((0, 0, -L * t)) for t in (0, .35, .7, 1)], w, .014, pid, ['hips', 'hips', bone, bone], taper=.05)

def anubisath():
    m = Man(KK, OUT, 'Anubisath', leg=1.55, sh=.36, arm=1.32, w=1.12, ak=1.0, lk=1.0, hk=1.15, fk=1.35, waist=.8, fingers=4, toes=4, wide=1.15); hp = lambda *a: m.hp(*a); tg = m.tg
    def sculpt(hb):
        hb(0, .02, .05, .145, .95, 1.1, 1.0)
        for i in range(6): t = i / 5; hb(0, -.12 - .24 * t, .02 - .055 * t, .088 - .04 * t, 1.0 - .1 * t, 1.1, .95)
        hb(0, -.36, -.03, .04, 1.05, .9, .9); hb(0, -.2, -.075, .05, .8, 2.2, .6); hb(0, -.08, .1, .05, 1.5, 1.2, .6)
    m.head((0, -.05, .16), sculpt, 1.25); m.eyes(.075, .062, (.03, .014, .016), -.35)
    for s in (1, -1): tg(hp(.09 * s, .05, .13), (.22 * s, .1, 1), .5, .085, HEAD, flat=.45, rings=7, bend=V((-.1 * s, -.1, 1)), bendk=.3, profile=lambda t: (.75 + .7 * t) if t < .4 else 1.03 * (1 - ((t - .4) / .62) ** 1.5)); tg(hp(.09 * s, .02, .16), (.22 * s, .06, 1), .33, .045, GLOW, flat=.35, rings=5)
    # the cloth: over the crown between the ears, down behind, two long fronts banded in gold
    for s in (1, -1):
        P = [hp(.07 * s, -.02, .2), hp(.17 * s, .08, .1), hp(.24 * s, .04, -.12)]; f = [m.front(.2 * s, z) for z in (m.CH.z + .22, m.CH.z + .06, m.CH.z - .1, m.CH.z - .26)]; P += [(q or V((.2 * s, -.3, 0))) + V((.02 * s, -.045, 0)) for q in f]
        N.panel(m.bits, P, .095, .02, CLOTH, ['head', 'head', 'chest', 'chest', 'chest', 'chest', 'spine'], taper=-.1); N.panel(m.bits, [p + V((0, -.02, 0)) for p in P[-2:]], .1, .02, METAL, ['chest', 'spine'])
        tg(P[1] + V((0, 0, -.02)), (.3 * s, .2, -1), .34, .1, CLOTH, 'head', flat=.5, rings=5, profile=lambda t: 1 - .4 * t)
    m.ball(hp(0, .08, .1), (.17, .16, .15), CLOTH, 'head'); b_ = m.CH + V((0, .3, .1)); N.panel(m.bits, [hp(0, .2, .05), hp(0, .26, -.15), b_ + V((0, .06, 0)), b_ + V((0, .05, -.3))], .2, .02, CLOTH, ['head', 'chest', 'chest', 'spine'])
    for k in range(9): a = -1.25 + 2.5 * k / 8; loc, q = m.at(a, m.CH.z + .2 - .1 * math.cos(a)); loc and m.ball(loc + q * .015, (.055, .03, .06), GLOW if k == 4 else METAL, 'chest', rot((0, 0, 1), a))
    for s, x in SIDES:
        m.cuff(f'upperarm.{x}', .5, .68, .02, .02, METAL); m.cuff(f'lowerarm.{x}', .45, .95, .035, .045, METAL); m.cuff(f'lowerarm.{x}', .56, .84, .052, .056, HAIR); m.cuff(f'lowerleg.{x}', .3, .92, .03, .035, METAL)
        for t in (.4, .58, .76): m.cuff(f'lowerleg.{x}', t, t + .07, .055, .055, LEATHER)
        f = bh(f'foot.{x}'); m.ball((f.x, f.y - .09, .035), (.19, .3, .04), METAL, f'foot.{x}'); [N.panel(m.bits, [V((f.x + .16 * j, f.y - .08 - .1 * i, .06)) if abs(j) == 1 else V((f.x + .1 * j, f.y - .08 - .1 * i, .16)) for j in (-1, -.5, .5, 1)], .035, .012, METAL, f'foot.{x}') for i in range(2)]
    m.belt(.13, .13, METAL, th=.04); m.belt(.13, .06, HAIR, th=.055); kilt(m, m.HP.z + .1, m.HP.z - .42, CLOTH, 9, .13)
    f = m.front(0, m.HP.z + .1); N.panel(m.bits, [f + V((0, -.05, 0)), f + V((0, -.09, -.2)), f + V((0, -.09, -.45)), f + V((0, -.06, -.66))], .13, .02, METAL, ['hips'] * 4, taper=-.25); N.panel(m.bits, [f + V((0, -.075, -.06)), f + V((0, -.115, -.2)), f + V((0, -.115, -.45)), f + V((0, -.085, -.58))], .085, .02, HAIR, ['hips'] * 4, taper=-.25)
    m.claws(.06, .025, 4, .1)
    def paint(b):
        n = b.noise(4, 3, 5); sk = mix(rgb(20, 26, 30), rgb(70, 84, 86), ss(-.1, 1, b.up) * .5 + .3 * n + .2 * ss(.2, 1, b.front)); vein = ss(.03, .0, np.abs(b.noise(2.4, 3, 8) - .5)); sk = mix(sk, rgb(64, 170, 120), vein * .5) * b.occ
        gold = b.metal(rgb(104, 66, 18), rgb(244, 200, 92)); cl = b.hide(rgb(150, 140, 120), rgb(224, 218, 202), rgb(255, 252, 244), 3) * b.occ
        return b.layer(sk, ((HEAD, sk), (METAL, gold), (CLOTH, cl), (HAIR, b.hide(rgb(44, 78, 44), rgb(96, 136, 74), rgb(158, 186, 106)) * b.occ), (LEATHER, rgb(70, 42, 26) * b.occ), (CLAW, rgb(24, 26, 30) * one(b)), (GLOW, rgb(74, 220, 140) * one(b)), (EYE, rgb(120, 255, 170) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=.4)

def eredar():
    m = Man(KK, OUT, 'Eredar', leg=1.5, sh=.36, arm=1.25, w=1.2, ak=1.12, lk=1.1, hk=1.15, fk=1.1, waist=.82, fingers=4, toes=0, digi=.9, lift=.12, wide=1.15); hp = lambda *a: m.hp(*a); tg = m.tg
    def sculpt(hb): hb(0, .02, .05, .15, .9, 1.05, 1.1); hb(0, -.05, -.08, .105, .95, 1, 1.0); hb(0, -.1, -.13, .05, 1.1, .8, .9); hb(0, -.145, -.01, .03, .75, .9, 1.4); [hb(.05 * s, -.11, .075, .035, 1.4, .8, .6) for s in (1, -1)]
    m.head((0, -.04, .16), sculpt, 1.15); m.eyes(.05, .03, (.026, .012, .012), -.3)
    for i in range(5): tg(hp(0, -.1 + .055 * i, .17 + .02 * i - .006 * i * i), (0, .15 + .25 * i, 1), .24 - .015 * i, .055, HEAD, flat=.5, rings=5)            # the crest
    for s in (1, -1):
        tg(hp(.12 * s, .04, .02), (s, .5, .35), .24, .045, HEAD, flat=.4, rings=5, bend=V((0, .2, 1)), bendk=.5)
        for x, L in ((.03, .36), (.075, .42), (.115, .34)): tg(hp(x * s, -.12 + .03 * (x > .1), -.13), (.1 * s, -.35, -1), L, .032, HEAD, 'head', bend=V((.1 * s, .5, -1)), bendk=.5, rings=6, g0=.2, g1=.9, profile=lambda t: 1 - .75 * t)
    for s, x in SIDES:
        m.shell(s, x, (.05, 0, .06), (.27, .28, .17), CLOTH, .4, .5); m.shell(s, x, (.12, 0, -.06), (.22, .25, .13), METAL, .65, .5); u = bh(f'upperarm.{x}')
        for c, r, L in (((.03, -.2, .2), .05, .3), ((.06, .0, .26), .06, .36), ((.03, .2, .2), .05, .3)): tg(u + V((c[0] * s, c[1], c[2])), (.6 * s, c[1] * 1.5, .8), L, r, METAL, f'upperarm.{x}', bend=V((-1 * s, 0, .6)), bendk=1.2)
        K.lathe(m.bits, u + V((.06 * s, -.27, .1)), V((.15 * s, -1, .1)), [(-.02, .1), (.03, .1), (.04, .065), (.02, .05), (.04, .03), (.06, 0)], METAL, f'upperarm.{x}', sides=12)
        m.cuff(f'lowerarm.{x}', .3, 1.0, .03, .06, CLOTH); m.cuff(f'lowerarm.{x}', .25, .36, .055, .055, METAL); m.cuff(f'lowerarm.{x}', .88, 1.0, .08, .085, METAL); c, d, r = m.on(f'lowerarm.{x}', .35); tg(c + V((0, .02, r + .03)), (-.8 * s, .1, .7), .28, .07, METAL, f'lowerarm.{x}', flat=.5)
        m.cuff(f'lowerleg.{x}', .15, .75, .03, .03, CLOTH); m.cuff(f'lowerleg.{x}', .1, .2, .05, .05, METAL); m.cuff(f'lowerleg.{x}', .7, .8, .05, .05, METAL)
        f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - .1, 0)), V((0, .12, 1)), [(0, .0), (0, .155), (.05, .16), (.16, .115), (.2, .08)], CLAW, f'foot.{x}', sides=12); K.lathe(m.bits, V((f.x, f.y - .245, .02)), V((0, .3, 1)), [(0, 0), (0, .03), (.1, .02), (.13, 0)], LEATHER, f'foot.{x}', sides=6)
    m.belt(.12, .12, LEATHER, th=.045); kilt(m, m.HP.z + .1, m.HP.z - .3, LEATHER, 10, .1); f = m.front(0, m.HP.z + .12)
    for k in range(10):
        a = math.tau * (k + .5) / 10; loc, q = m.at(a, m.HP.z + .06, m.wtree)
        if loc:
            for j in range(3): m.ball(loc + q * (.05 + .035 * j) + V((0, 0, -.02 - .11 * j)), (.05, .02, .055), METAL, 'hips', rot((0, 0, 1), a), .5, 8, 6)
    m.ball(f + V((0, -.06, 0)), (.11, .035, .1), METAL, 'hips'); m.ball(f + V((0, -.09, 0)), (.045, .025, .045), GLOW, 'hips', g=1); m.claws(.075, .028, 4, .1)
    def paint(b):
        sk = b.hide(rgb(92, 16, 12), rgb(186, 48, 34), rgb(236, 108, 74), 3.5) * b.occ; hd = mix(sk, rgb(96, 14, 12), ss(.4, 1, b.g) * .35); st = b.metal(rgb(62, 60, 78), rgb(196, 196, 214)); vi = b.metal(rgb(38, 26, 66), rgb(116, 88, 160)); le = b.hide(rgb(26, 20, 22), rgb(66, 52, 50), rgb(116, 96, 88)) * b.occ
        return b.layer(sk, ((HEAD, hd), (METAL, st), (CLOTH, vi), (LEATHER, le), (CLAW, rgb(38, 22, 22) * (.6 + .6 * ss(-.5, 1, b.up))), (GLOW, rgb(150, 255, 80) * one(b)), (EYE, rgb(170, 255, 80) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=.5)

def rammachine():
    m = Man(KK, OUT, 'Rammer', leg=1.2, sh=.5, arm=1.3, w=.55, ak=.35, lk=.35, hk=.4, fk=.6, wide=1.7, toes=0); tg = m.tg; CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD
    L = lambda c, d, prof, pid, bone, sides=16, **k: K.lathe(m.bits, V(c), V(d), prof, pid, bone, sides=sides, **k)
    def box(c, h, pid, bone, t=(0, 0, 0), ch=.82):
        q = rot((0, 0, 1), t[2]) @ rot((0, 1, 0), t[1]) @ rot((1, 0, 0), t[0]); vs = [V(c) + q @ V((x * h[0] * (ch if e else 1), y * h[1] * (ch if e else 1), z * h[2])) for z, e in ((-1, 1), (-.8, 0), (.8, 0), (1, 1)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        m.bits.add(vs, [(3, 2, 1, 0), (12, 13, 14, 15)] + [(j * 4 + k, j * 4 + (k + 1) % 4, j * 4 + 4 + (k + 1) % 4, j * 4 + 4 + k) for j in range(3) for k in range(4)], pid, [.1] * 4 + [.35] * 4 + [.8] * 4 + [1.] * 4, bone)
    def bolts(c, r, d, n, bone, k=.022):
        u, w = K.frame(V(d))
        for i in range(n): a = math.tau * i / n; m.ball(V(c) + (u * math.cos(a) + w * math.sin(a)) * r, (k, k, k), BONE, bone, None, 1, 6, 4)
    # a hull like a plough's share, narrow below; a small peaked head with one lamp set to the side; a barrel on each shoulder, a slatted vent standing off behind it
    z = CH.z; keel = [V((0, -.1, HP.z - .3)), V((0, -.08, HP.z)), V((0, -.04, SP.z + .1)), V((0, 0, z + .12)), V((0, .04, z + .34))]; R_ = [(.05, .1), (.2, .24), (.3, .33), (.36, .4), (.22, .26)]
    vs = [c + V((math.sin(a) * w, -math.cos(a) * d * (1.25 if abs(a) < .1 else 1), 0)) for c, (w, d) in zip(keel, R_) for a in np.linspace(0, math.tau, 9)[:-1]]; m.bits.add(vs, [(q * 8 + k, q * 8 + (k + 1) % 8, q * 8 + 8 + (k + 1) % 8, q * 8 + 8 + k) for q in range(4) for k in range(8)] + [tuple(range(7, -1, -1)), tuple(range(32, 40))], METAL, [.2 + .15 * (q // 8) for q in range(40)], 'chest')
    for dz, w in ((-.02, .3), (.2, .33)): box((0, -.02, SP.z + dz), (w, w * 1.08, .035), CLOTH, 'chest', ch=1)
    box((0, .05, HP.z + .02), (.3, .16, .09), CLOTH, 'hips'); box((0, -.36, z - .02), (.16, .05, .13), CLOTH, 'chest', (.25, 0, 0)); bolts((0, -.42, z - .02), .1, (0, -1, .2), 4, 'chest')
    hz = z + .46; box((0, -.2, hz), (.2, .24, .12), CLOTH, 'head', (.1, 0, 0)); box((0, -.42, hz - .05), (.12, .06, .07), CLOTH, 'head', (.25, 0, 0)); m.bits.add([V(q) for q in ((-.26, -.5, hz + .1), (.26, -.5, hz + .1), (.26, .1, hz + .14), (-.26, .1, hz + .14), (0, -.56, hz + .26), (0, .1, hz + .3))], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5), (3, 2, 1, 0)], METAL, .5, 'head')
    L((.13, -.4, hz + .02), (.15, -1, 0), [(0, .1), (.05, .1), (.06, .07), (.03, .06), (.03, 0)], METAL, 'head', 10); m.ball((.135, -.44, hz + .02), (.068, .035, .068), EYE, 'head', g=1)
    for s in (1, -1): box((.24 * s, .34, z + .72), (.085, .035, .3), CLOTH, 'chest', (-.35, .22 * s, 0), 1); [box((.24 * s + .02 * s * q, .31 + .05 * q, z + .7 + .13 * q), (.055, .02, .025), LEATHER, 'chest', (-.35, .22 * s, 0), 1) for q in (-1, 0, 1)]
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        c = ua + V((.06 * s, -.42, .12)); L(c, (0, 1, 0), [(0, 0), (0, .16), (.05, .22), (.12, .3), (.2, .3), (.2, .33), (.27, .33), (.27, .3), (.62, .3), (.62, .33), (.69, .33), (.69, .3), (.84, .2), (.84, 0)], METAL, f'chest+upperarm.{x}', 12); L(c - V((0, .05, 0)), (0, 1, 0), [(0, 0), (0, .1), (.07, .1)], CLOTH, f'chest+upperarm.{x}', 8); bolts(c + V((0, .02, 0)), .13, (0, 1, 0), 6, f'chest+upperarm.{x}', .03)
        L(ua.lerp(ue, .3), ue - ua, [(0, .08), ((ue - ua).length * .8, .08)], LEATHER, f'upperarm.{x}', 8); d = (he - la).normalized(); D = (ha - la).length; m.ball(la, (.12, .12, .12), CLOTH, f'lowerarm.{x}', seg=10, rings=6)
        L(la, d, [(0, .08), (.02, .12), (D * .98, .13), (D, .0)], METAL, f'lowerarm.{x}', 8); [L(la + d * D * t, d, [(0, .12), (0, .16), (.09, .16), (.09, .12)], CLOTH, f'lowerarm.{x}', 8) for t in (.1, .5, .84)]; L(la + V((0, 0, -.16)), d, [(0, 0), (0, .05), (D * .9, .05), (D * .9, 0)], BONE, f'lowerarm.{x}', 6)
        L(ha, d, [(0, .13), (.08, .17), (.14, .1), (.14, 0)], METAL, f'hand.{x}', 8); u_, w_ = K.frame(d); [tg(ha + d * .06 + (u_ * math.cos(a) + w_ * math.sin(a)) * .11, d * .8 + (u_ * math.cos(a) + w_ * math.sin(a)) * .7, .5, .085, CLOTH if q else METAL, f'hand.{x}', bend=d * .6 - (u_ * math.cos(a) + w_ * math.sin(a)) * 1.2, bendk=1., rings=6, sides=5, profile=lambda t: 1 - .9 * t ** 1.6) for q, a in enumerate((.5, 2.6, 4.7))]
        L(ul + V((0, 0, .02)), ll - ul, [(0, .09), (.02, .13), ((ll - ul).length * .8, .1), ((ll - ul).length, .07)], METAL, f'upperleg.{x}', 8); m.ball(ll + V((0, -.03, 0)), (.12, .13, .13), CLOTH, f'lowerleg.{x}', seg=10, rings=6); L(ll, f - ll, [(0, .07), ((f - ll).length, .07)], LEATHER, f'lowerleg.{x}', 8); tg(ll + V((0, -.12, .05)), (0, -.2, -1), (ll.z - f.z) * .85, .13, METAL, f'lowerleg.{x}', flat=.4, sides=6)
        # the feet: a great pale plate each, pointed before and behind, high at the ankle
        o = [(0, -.62), (.2, -.36), (.27, 0), (.2, .24), (0, .34), (-.2, .24), (-.27, 0), (-.2, -.36)]; vs = [V((f.x + a_ * k_, f.y - .02 + b_ * k_ + o_, z_)) for k_, z_, o_ in ((1, 0, 0), (1, .08, 0), (.45, .24, .03), (.3, .27, .03)) for a_, b_ in o]; m.bits.add(vs, [(q * 8 + k, q * 8 + 8 + k, q * 8 + 8 + (k + 1) % 8, q * 8 + (k + 1) % 8) for q in range(3) for k in range(8)] + [tuple(range(8)), tuple(range(31, 23, -1))], CLOTH, [.3] * 8 + [.6] * 8 + [1.] * 16, f'foot.{x}'); bolts((f.x, f.y - .05, .16), .2, (0, 0, 1), 6, f'foot.{x}', .028)
    def paint(b):
        n = b.noise(6, 3, 4); a = mix(rgb(26, 36, 50), rgb(98, 122, 146), ss(-.6, .9, b.up) * .6 + .25 * n + .15 * b.g); a = mix(a, rgb(96, 62, 40), ss(.62, .78, b.noise(4, 3, 8)) * .4) * b.occ; t = mix(rgb(58, 56, 48), rgb(168, 164, 132), ss(-.6, .9, b.up) * .7 + .2 * n) * b.occ
        return b.layer(a * .6, ((METAL, a), (CLOTH, t), (LEATHER, rgb(34, 36, 42) * (.7 + .6 * ss(-.5, 1, b.up))), (BONE, rgb(196, 204, 210) * (.6 + .4 * ss(-.5, 1, b.up)) * b.occ), (GLOW, rgb(255, 150, 50) * one(b)), (EYE, rgb(255, 214, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=.4)

def carvedone():
    m = Man(KK, OUT, 'Pumpkin', leg=1.05, sh=.17, arm=1.25, w=.36, ak=.4, lk=.4, hk=.4, fk=.5, waist=.8, wide=.5, toes=0); tg = m.tg; HD, CH, HP = m.HD, m.CH, m.HP
    # the pumpkin: ten ribs round, hollow, its face cut through to the light within
    C = HD + V((0, -.02, .3)); A, H = 40, 14; r0 = .44; vs, gs, fs = [], [], []
    def skin(a, h, k=1.): p = math.pi * h / H; rr = r0 * (1 + .075 * abs(math.cos(a * 5)) ** .6 - .05) * k; return C + V((math.sin(a) * rr * math.sin(p) ** .85, -math.cos(a) * rr * math.sin(p) ** .85, (math.cos(p) * .8 - .1 * math.exp(-(p / .35) ** 2)) * r0 * k))
    for h in range(H + 1):
        for k in range(A): vs.append(skin(math.tau * k / A, min(H - .15, max(.15, h)))); gs.append(abs(math.cos(math.tau * k / A * 5)))
    for h in range(H):
        for k in range(A): fs.append((h * A + k, (h + 1) * A + k, (h + 1) * A + (k + 1) % A, h * A + (k + 1) % A))
    fs += [tuple(range(A)), tuple(H * A + A - 1 - k for k in range(A))]; m.bits.add(vs, fs, HEAD, gs, 'head')
    def carved(us, lo, hi, fat=.045):
        """A cut in the face: strips from lo(u) to hi(u), alight, on a darker lip a little wider."""
        for pid, k, e in ((LEATHER, 1.006, fat), (EYE, 1.014, 0.)):
            n = len(us); v, f = [], []; mid = sum(us) / n
            for u in us:
                a, b = lo(u) - e, hi(u) + e; uu = u + e * .8 * max(-1, min(1, (u - mid) / (abs(us[-1] - us[0]) / 2)))
                for j in range(5): z = a + (b - a) * j / 4; v.append(skin(uu * .95, (1 - z) * H / 2, k))
            f = [(i * 5 + j, i * 5 + 5 + j, i * 5 + 6 + j, i * 5 + 1 + j) for i in range(n - 1) for j in range(4)]; m.bits.add(v, f, pid, 1., 'head')
    for s in (1, -1): U = [s * u for u in np.linspace(.17, .8, 9)][::s]; carved(U, lambda u: .02 + .3 * max(0, abs(u) - .5) ** 1.2, lambda u: .06 + .56 * (abs(u) - .17))
    carved(list(np.linspace(-.13, .13, 5)), lambda u: -.2, lambda u: -.18 + .2 * (1 - abs(u) / .13)); saw = lambda u, p: abs((u * 3.6 + p) % 1 - .5) * 2
    carved(list(np.linspace(-.92, .92, 53)), lambda u: -.7 + .52 * u * u + .15 * saw(u, 0), lambda u: max(-.68 + .52 * u * u + .15 * saw(u, 0), -.3 + .3 * u * u - .15 * saw(u, .5)) if abs(u) < .9 else -.68 + .52 * u * u + .15 * saw(u, 0), .035)
    tg(C + V((0, 0, .27)), (.1, .1, 1), .3, .07, BONE, 'head', bend=V((.4, .3, .3)), bendk=.7, sides=7, profile=lambda t: 1 - .35 * t)
    for k in range(6): a = k * 1.05 + .3; tg(C + V((0, 0, .29)), (math.sin(a), math.cos(a), .1), .24, .07, FIN, 'head', flat=.3, bend=V((0, 0, -1)), bendk=.7)
    # the stalk: one thin twisted stem swelling to its foot, long leaves for a collar, thorned withies for arms, roots spread wide
    leaf = lambda p, d, L, w, bone, droop=.8, up=V((0, 0, -1)): tg(p, d, L, w, FIN, bone, flat=.22, bend=up, bendk=droop, rings=6, profile=lambda t: math.sin(min(1, t * .98 + .1) * math.pi) ** .8 + .02)
    for j in range(3):
        pts = [V(((.05 + .07 * (1 - t) ** 3) * math.sin(t * 5 + j * 2.1), (.05 + .07 * (1 - t) ** 3) * math.cos(t * 5 + j * 2.1) + HP.y + (HD.y - HP.y) * t, HP.z - .1 + (HD.z + .1 - HP.z + .1) * t)) for t in np.linspace(0, 1, 9)]
        for i in range(8): d = pts[i + 1] - pts[i]; tg(pts[i], d, d.length * 1.8, .062, BONE, 'hips' if i < 3 else 'spine' if i < 5 else 'chest', rings=3, sides=6, profile=lambda t: 1.)
    for k in range(6): a = math.tau * (k + .5) / 6; leaf(HD + V((0, 0, .06)), (math.sin(a), -math.cos(a), .05), .62, .16, 'chest', .7)
    for k in range(8): a = math.tau * (k + .4) / 8; leaf(HP + V((0, 0, -.02)), (math.sin(a), -math.cos(a), -.25), .72, .13, 'hips', .55)
    for s, x in SIDES:
        for bone, q in ((f'upperarm.{x}', .062), (f'lowerarm.{x}', .05), (f'hand.{x}', .04)): a, b_ = bh(bone), bh(f'hand.{x}') if 'lower' in bone else bt(bone); tg(a, b_ - a, (b_ - a).length * 1.12, q, BONE, bone, rings=4, sides=6, profile=lambda t: 1 - .25 * t)
        for bone in (f'upperarm.{x}', f'lowerarm.{x}'):
            for t in (.3, .75): c, d, r = m.on(bone, t); tg(c + V((0, 0, r * .6)), (.5 * s, .3 * (1 if t < .5 else -1), 1), .2, .028, BONE, bone, rings=3, sides=5)
        f = bh(f'foot.{x}')
        for k in range(4): a = -1.2 + .8 * k; leaf(V((f.x * .6, f.y, .16)), (math.sin(a) + .7 * s, -math.cos(a) + .25, .1), .8, .11, f'foot.{x}', .25)
    def paint(b):
        rib = ss(.05, .75, b.g); n = b.noise(6, 3, 5); pk = mix(rgb(62, 28, 8), rgb(158, 82, 22), rib); pk = mix(pk, rgb(196, 122, 46), ss(.3, 1, b.up) * .35 + .2 * n) * b.occ; vine = b.hide(rgb(34, 38, 18), rgb(84, 92, 40), rgb(136, 146, 70), 5) * b.occ; leaf = mix(rgb(38, 62, 20), rgb(134, 156, 52), ss(0, 1, b.g) * .7 + .3 * n) * (.6 + .4 * b.occ)
        return b.layer(vine, ((LEGS, vine), (HEAD, pk), (BONE, vine), (LEATHER, rgb(196, 84, 8) * one(b)), (FIN, leaf), (EYE, mix(rgb(232, 84, 4), rgb(255, 172, 28), ss(-.75, -.1, (b.z - m.HD.z - .3) / .44) * .4 + ss(.0, .5, (b.z - m.HD.z - .3) / .44) * .4 + .2 * n))))
    m.paint(FORM, paint, glow=[EYE], strength=.45)

def monkey():
    m = Man(KK, OUT, 'Monkey', leg=.72, sh=.27, arm=1.3, w=.92, ak=.92, lk=.95, hk=1.15, fk=1.2, bend={'spine': 14, 'chest': 16, 'head': -28}, belly=.75, fingers=4, toes=4, wide=1.25); hp = lambda *a: m.hp(*a); tg = m.tg
    def sculpt(hb): hb(0, .03, .05, .165, 1, 1, 1); hb(0, -.09, -.06, .11, 1.15, .95, .85); hb(0, -.1, .06, .075, 1.6, .8, .8); hb(0, -.15, -.085, .07, 1.25, .8, .6); [hb(.17 * s, .03, .03, .055, .5, 1, 1.25) for s in (1, -1)]
    m.head((0, -.08, .14), sculpt, 1.2)
    for s in (1, -1): m.ball(hp(.058 * s, -.145, .052), (.047, .03, .05), CLOTH, 'head'); m.ball(hp(.058 * s, -.165, .052), (.028, .02, .03), EYE, 'head', g=1)
    for k in range(15): a = -2.2 + 4.4 * k / 14; tg(hp(.135 * math.sin(a), -.06, .0 - .125 * math.cos(a)), (math.sin(a), -.05, -math.cos(a)), .17, .06, FUR, 'head', flat=.5, rings=4, bend=V((0, .6, 0)), bendk=.4)
    for k in (-1, 1): m.ball(hp(.018 * k, -.185, -.01), (.014, .012, .012), HAIR, 'head'); tg(hp(.022 * k, -.19, -.078), (0, -.1, -1), .05, .022, BONE, 'head', rings=3)
    N.panel(m.bits, [hp(-.1, -.165, -.105), hp(-.04, -.205, -.112), hp(.04, -.205, -.112), hp(.1, -.165, -.105)], .018, .012, HAIR, ['head'] * 4)
    c = hp(0, .01, .16); K.lathe(m.bits, c, V((0, .12, 1)), [(0, 0), (0, .165), (.03, .165), (.3, .125), (.31, .0)], LEATHER, 'head', sides=18); m.ball(c + V((0, .04, .31)), (.02, .02, .02), METAL, 'head'); tg(c + V((0, .035, .32)), (.9, -.2, .1), .24, .014, METAL, 'head', bend=V((0, 0, -1)), bendk=1.5, profile=lambda t: .7 if t < .75 else 2.2)
    for s, x in SIDES:
        for bone, n in ((f'upperarm.{x}', 3), (f'lowerarm.{x}', 4)):
            for i in range(n):
                p, d, r = m.on(bone, .15 + .75 * i / n)
                for a in (-.9, 0, .9): q = V((0, math.sin(a), math.cos(a))); tg(p + q * r * .8, d + q * .3, .2, .06, FUR if False else LEGS, bone, flat=.5, rings=4, bend=V((0, 0, -1)), bendk=.4)
    T = [m.HP + V((0, .2, 0))]; dirs = [(0, 1, .1), (0, .9, .6), (0, .3, 1), (.1, -.2, 1), (.1, .4, .9), (0, 1, .3)]
    for d in dirs: v = V(d).normalized() * .17; tg(T[-1], d, .2, .05, LEGS, 'hips', rings=3, profile=lambda t: 1.); T.append(T[-1] + v)
    def paint(b):
        s = b.strands(9.0, 5); fur = mix(b.hide(rgb(28, 24, 14), rgb(78, 70, 42), rgb(126, 116, 74), 5), rgb(138, 128, 84), .3 * s) * b.occ; face = b.hide(rgb(120, 74, 40), rgb(196, 146, 88), rgb(232, 192, 130), 5) * b.occ
        hz = b.z - m.HC.z; isface = ss(-.02, -.09, (b.y - m.HC.y)) * ss(.14, .09, hz); hd = mix(fur, face, isface); chest = ss(.1, .75, b.front) * ss(m.HP.z, m.HP.z + .1, b.z) * ss(.2, .12, b.ax); body = mix(fur, face * .8, chest * .7)
        return b.layer(body, ((HEAD, hd), (LEGS, fur), (FUR, mix(rgb(142, 134, 80), rgb(232, 226, 168), b.g) * b.occ), (CLOTH, rgb(244, 240, 220) * one(b)), (HAIR, rgb(40, 20, 16) * one(b)), (BONE, rgb(250, 246, 226) * one(b)), (LEATHER, b.hide(rgb(110, 12, 12), rgb(196, 30, 26), rgb(236, 78, 60), 6) * b.occ), (METAL, rgb(236, 188, 60) * b.occ), (EYE, mix(rgb(70, 190, 100), rgb(16, 30, 18), ss(.75, .95, b.front)) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=.15)

if __name__ == '__main__': globals()[FORM]()
