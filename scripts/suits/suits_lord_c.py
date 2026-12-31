# The Illidari Council, Leotheras, Prince Valanar, Hex Lord Malacrass and Julianne (scripts/villains/lords/c.json), sheets 924 to 931, each after WoW's own model of them turned right round.
# WoW gives five of them a class set in colours of their own: what's the same shape there is `borrow`ed, repainted; the rest is drawn here.
import colorsys, copy, re
from bosshide import *
from tailor import NOW, SUITS, SHEET, TALL_ROBE, fingers as _fingers
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat, bh
from suits_set_paladin import tilt, around, sho, bootp
from suits_people_e import size
from suits_people_h1 import bust, arm, neck, ink, FRONT, BACK, BAND, darkkilt, wraps, shoes, blindfold, bk, wr, fl
from suits_zone_b import palms
import suits_set_mage_b, suits_set_priest_b, suits_set_warlock_b
SHO, HEA, CHE = dict(slot='shoulders', on='pad'), dict(slot='head', on='head'), dict(slot='chest', on='chest', both=False)
STUFF_ = re.compile(r'^[a-z]+(:[0-9a-f]{6})?$'); MAT = ('m', 'e', 'to', 'm2', 'pat', 'inlay', 'wrap', 'rings', 'set')
def borrow(of, slots, paint, keep=lambda p: True, slot=None):
    """Pieces of a sheet already drawn, on the sheet in hand, every colour put through paint(stuff, h, s, v) -> (h, s, v), or 'stuff:rrggbb' whole. slot: another slot to wear them in."""
    seen = {}
    def rgb(h, k):
        c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; q = paint(k, *colorsys.rgb_to_hsv(*c)); return q if isinstance(q, str) else ''.join(f'{round(min(1, max(0, x)) * 255):02x}' for x in colorsys.hsv_to_rgb(q[0] % 1, min(1, q[1]), min(1, q[2])))
    def sw(m):
        if isinstance(m, (list, tuple)): return type(m)(sw(x) for x in m)
        if not isinstance(m, str) or not STUFF_.match(m) or m.partition(':')[0] not in G.STUFF: return m
        if m not in seen: k, _, h = m.partition(':'); q = rgb(h or f'{G.STUFF[k][0]:06x}', k); seen[m] = q if ':' in q else f'{k}:{q}'
        return seen[m]
    out = []
    for p in SUITS[of].pieces:
        d = isinstance(p, dict); s = p['slot'] if d else p.slot
        if s not in slots or not keep(p): continue
        q = copy.deepcopy(p)
        if d:
            q['slot'] = slot or s; q['m'] = rgb(q['m'], 'light') if 'light' in q else sw(q['m'])
            if 'rings' in q: q['rings'] = max(3, round(q['rings'] * .75)); q['sides'] = max(4, q.get('sides', 6) - 1)
        else:
            q.slot = slot or s
            if q.where.startswith('form'): NOW[0].forms = getattr(NOW[0], 'forms', 0) + 1; w = f'form{NOW[0].forms}:{NOW[0].name}'; SHEET[w] = SHEET[q.where][:6] + (0, 0); q.where = w; st = q.k.get('step') or (8, 7); q.k['step'] = (st[0] * 1.65, st[1] * 1.65)   # (cut a little coarser: he wears no more triangles than the class set does)
            if q.where in ('skirt', 'gown'): NOW[0].tall = TALL_ROBE
            for one in q.arm.parts:
                for k in MAT:
                    if k in one: one[k] = sw(one[k])
        NOW[0].pieces.append(q); out.append(q)
    return out
def cap(m):
    """The top of a bare arm where it meets the chest, painted as smooth as the rest of him."""
    with form(*[' '.join(f'{o:.3f},{u + r_ * math.cos(q):.3f},{r_ * math.sin(q):.3f}' for q in np.linspace(math.pi, -math.pi, 13)) for o, u, r_ in ((.115, 1.125, .098), (.16, 1.118, .107), (.21, 1.110, .106), (.25, 1.107, .088))], slot='chest', on='pad', thick=.01, step=(13, 22)): P('-52,-4! 52,-4! 52,84! -52,84!', m, t=1, b=.5)
class more:
    """Paint laid on over a borrowed piece."""
    def __init__(s, p): s.p = p
    def __enter__(s): G.ME[0] = s.p.arm; G.SYM[0] = 0; s.p.arm.piece = s.p; return s.p
    def __exit__(s, *e): G.ME[0] = None; return False
at_ = lambda ps, w: next(p for p in ps if not isinstance(p, dict) and p.where == w)
def cloak(paint, w=(0.17, 0.25, 0.32, 0.40), up=(1.32, 1.02, 0.62, 0.22), z=(-0.26, -0.36, -0.43, -0.52), fold=0.02, wrap=0.05, step=(6, 11)):
    """A cloak down the back: x across it (50 on his left), y 0 its collar, 80 its hem."""
    with form(*[' '.join(f'{a*wi:.3f},{u:.3f},{q-wrap*(1-a*a)+math.cos(a*12)*fold*i/3:.3f}' for a in np.linspace(-1, 1, 13)) for i, (wi, u, q) in enumerate(zip(w, up, z))], thick=0.014, rise=0.3, step=step, **CHE): paint()
def hangs(xs, y0, y1, w=6, d=0.45, l=0.5): [S(f'~{x*.72:.0f},{y0} {x*.88+(i%3-1)*2:.0f},{(y0+y1)/2} {x},{y1}', [w * .4, w, w * 1.2], d, l, 1.6) for i, x in enumerate(xs)]
ALLX = (-44, -36, -27, -18, -9, 0, 9, 18, 27, 36, 44)
def dia(x, y, w, h, m, rim_, t=9): pl(f'{x},{y-h}! {x+w},{y}! {x},{y+h}! {x-w},{y}!', m, rim_, t, 3, 2.6); I(f'{x-w*.45:.1f},{y-h*.1:.1f} {x},{y-h*.55:.1f}', 1.1, D(m, 1.6))

# ── Gathios the Shatterer: Lightbringer in crimson under lemon gold, a red cloak worked in thread, a cloth hung before ──────────────────────────────
def gath(k, h, s, v):
    if k in ('gold', 'light') or (k == 'copper' and v > .6): return 0.148, min(1, s * .86), v * 1.08
    if k == 'glow': return (.115, .97, v) if v > .9 and s > .5 else (h * .6 + .045, s, v)
    if .55 < h < .8 and s > .25: return 0.965, .66, v * .98
    return h, s, v
with suit('plate924', 'knight'):
    ST, W_, CR, GD, BZ, DK = 'steel:6e6a74', 'steel:a8a4b0', 'cloth:8c2c40', 'gold:c0b030', 'leather:6c4024', 'steel:3a363e'; g_ = lambda q, w=4.6: edge(q, w, GD); g2 = lambda *Q, w=4.6: [g_(q, w) for x in Q for q in (x, neg(x))]
    borrow('plate228', ('head', 'shoulders', 'chest'), gath); size(0.94, slots=('shoulders',))
    def back_():
        R = 'cloth:902c28'; P('~-50,-3! 50,-3! 50,83! -50,83!', R, t=3, b=2); hangs(ALLX, 20, 66, 6, .32, .28); [I(f'~{x*.7:.0f},24 {x*.86:.0f},44 {x},64',   .7, D(R, 1.15)) for x in (-31, -13, 5, 23, 41)]; Z('~-20,24 20,24 24,60 -24,60', 1.18, 10)
        P('~-46,-3! 46,-3! 36,14 20,25 0,30! -20,25 -36,14', 'cloth:7c1c1c', t=5, b=4); [edge(q, 1.8, 'copper:b85c30') for q in two('~46,0 36,15 20,26 0,31', '~34,0 26,12 12,18 0,14', '~10,2 24,6 16,14 4,8', '~22,2 8,12 0,22')]; [S2(q, 4, .5, .5) for q in ('~40,20 28,30 8,37', '~42,28 30,38 12,42')]
        P('~-50,69! -26,66 0,61! 26,66 50,69! 50,83! -50,83!', 'cloth:701c1c', t=4, b=3); [edge(q, 1.3, 'copper:a06050') for q in two('~50,69 26,66 0,61', '~50,72 34,73 18,69 0,65', '~50,77 34,71 18,76 0,72', '~44,80 26,75 10,80 0,78')]; [P(q, 'steel:b8c0cc', t=6, b=2) for q in ('0,67! 3.6,71! 0,75! -3.6,71!', '-29,74! -25,73! -23,76! -27,77!', '29,74! 25,73! 23,76! 27,77!')]
        X_ = 'copper:a85030'; edge('-49,81 49,81', 2.2, X_); [edge(f'{s*49},0 {s*49},80', 1.6, X_) for s in (1, -1)]
    cloak(back_, w=(0.16, 0.25, 0.33, 0.40), up=(1.30, 0.98, 0.54, 0.13))
    with gown(off=0.012, flare=[(0, 0), (115, 0)]):   # crimson sleeves strapped in brown under the plates
        X('gown', 40, 112, CR, t=2); [S(f'~-73,{y} -20,{y+3} 37,{y-1} 73,{y}', 7) for y in (62, 72, 82)]
    with bracers(off=0.022, flare=[(56, 0.03), (66, 0.034), (76, 0.004), (96, 0.004), (109, 0.016)]):   # a plate elbow, straps, an amber window outside
        X('fore', 74, 100, CR, t=1); [S(f'~-73,{y} -36,{y+3} 0,{y}', 7) for y in (80, 94)]; X('fore', 84, 90, BZ, t=3, b=2); [O(x, 87, 1.3, 'gold:c8a050') for x in (-62, -48, -34, -20, -6)]
        X('fore', 56, 75, W_, t=5, b=5); X('fore', 97, 110, W_, t=5, b=4); [g_(f'-73,{y} 73,{y}', 4) for y in (57.5, 74, 98, 108)]; [S(q, 6) for q in ('~-66,64 -36,69 -4,64',)]; scr(-70, 58, 70, 74, W_, 18, 3)
        P('~37,54! 64,64! 62,92! 37,106! 12,92! 10,64!', W_, t=8, b=4); g_('~37,55 63,65 61,91 37,105 13,91 11,65 37,55', 4.4); P('~37,63! 55,70! 53,87! 37,96! 21,87! 19,70!', 'steel:4c3828', t=9, b=2); P('~37,65! 53,71! 51,86! 37,94! 23,86! 21,71!', 'glow:f08c10', t=9.5, b=4); P('~37,68! 47,73! 45,88! 40,90! 40,80! 34,80! 34,90! 29,88! 27,73!', 'glow:ffdc30', t=10, b=2); I('~29,74 37,70 45,74', 1.2, 'glow:fff4a0')
    halo('0.50,0.86,0.02', 0.14, 'ffb020', slot='wrists', on='pad', alpha=0.3)
    with gloves(off=0.016, flare=[(92, 0.0), (112, 0.006), (124, 0.0), (170, 0)]):
        X('hand', 98, 173, D(ST, .62), t=2); _fingers('black:0c0a10'); X('hand', 98, 112, BZ, t=4, b=3); P('~4,110! 70,110! 66,128 37,133 8,128', ST, t=5, b=4); [P(f'~{x-6},{118}! {x+6},{118}! {x+5},132 {x-5},132', W_, t=7, b=4, dome=True) for x in (10, 28, 46, 64)]; [S(f'~{x-8},{y} {x+8},{y+1}', 4, .6, .6) for x in (2, 25, 48, 66) for y in (142, 152)]; S('~-60,122 -34,126 -8,122', 6)
    with belt(off=0.04):   # silver, engraved: a gold square between two red stones
        X('belt', 106, 136, 'steel:8c8a80', t=4, b=3); [g_(f'-200,{y} 200,{y}', 5) for y in (108, 134)]; [L3(f'~{s*(x-10)},128 {s*(x-4)},116 {s*(x+4)},116 {s*(x+2)},124', 2.4, GD) for x in range(54, 200, 22) for s in (1, -1)]; X_ = 'steel:c0bcac'; P('~-50,106! 50,106! 46,136! -46,136!', X_, t=7, b=3); g_('~-49,107 49,107 45,135 -45,135 -49,107', 3); dia(0, 121, 13, 12, 'gold:b89820', 'gold:ecdc70', 10); dia(0, 121, 6, 6, 'gem:c86c10', D(GD, .5), 12); [(O(s * 31, 121, 8, GD), O(s * 31, 121, 5.6, 'gem:a01818')) for s in (1, -1)]; [I2(q, 1.4, D(GD, .5)) for q in ('16,110 22,121 16,132',)]
    with hips():
        X('torso', 118, 178, ST, t=2); P2('~40,118! 124,118! 122,152 108,166 80,160 56,146', CR, t=5, b=6); [S2(q, 9) for q in ('~60,124 78,146 110,158', '~80,122 96,142 118,150', '~100,120 110,132')]; g2('~54,148 80,163 108,168 122,176', '~36,118 46,150 60,178'); seat(ST, GD); scr(-110, 120, 110, 176, ST, 24, 6)
    with form(*[' '.join(f'{x*w:.3f},{u:.3f},{z-0.05*x*x:.3f}' for x in (1, .5, 0, -.5, -1)) for u, z, w in ((0.735, .275, .15), (0.60, .315, .162), (0.44, .33, .17), (0.335, .335, .172))], slot='legs', on='chest', both=False, thick=0.014, rise=0.4, step=(10, 14)):   # the cloth hung before: crimson running down into black
        P('-50,-3! 50,-3! 50,78! 24,81! 0,70! -24,81! -50,78!', CR, t=3, b=2, to='cloth:241c24', way='v'); [S(f'~{x*.8:.0f},2 {x*.9:.0f},24 {x},44', 7, .5, .45) for x in (-38, -22, -6, 10, 26, 40)]; [L3(q, w, D(GD, .7)) for q, w in (('~-49,34 -26,38 0,28 26,38 49,34', 4), ('~-49,60 -24,66 0,50 24,66 49,60', 3), ('~0,50 5,62 0,70 -5,62 0,50', 2))]; P('~-49,40! -26,44 0,34! 26,44 49,40! 49,48! 24,54 0,42! -24,54 -49,48!', 'leather:2a2430', t=4, b=3); [edge(f'{s*48},0 {s*48},77', 2.4, D(GD, .6)) for s in (1, -1)]
    with legs():
        X('leg', -4, 88, CR, t=2); P('~-20,-4! 66,-4! 66,30 40,44 16,34 -10,20', ST, t=5, b=7); X('leg', 26, 32, BZ, t=3, b=2); g_('~-20,-4 -8,20 16,34 40,45 66,30', 5); [S(q, 8) for q in ('~4,4 20,14 40,8', '~20,20 40,28 60,18', '~-60,6 -44,16', '~-60,40 -40,46')]; pl('~18,2! 34,-2! 50,10! 36,26! 22,18!', W_, GD, 7, 6, 3)
    with boots(flare=[(30, 0.05), (44, 0.064), (56, 0.032), (72, 0.02), (90, 0.016), (100, 0.028), (108, 0.004), (150, 0)]):   # a broad steel knee, a silver tongue set with crimson down the shin, the calf wound in red and brown
        shoe = D(ST, .62); X('boot', 28, 156, shoe, t=2); X('boot', 52, 98, CR, t=2, b=3); [X('boot', y, y + 7, BZ, t=3, b=2) for y in (64, 80)]; [S(f'~-66,{y} -40,{y+3}', 6) for y in (60, 76, 92)]; [S(f'~40,{y+3} 66,{y}', 6) for y in (60, 76, 92)]
        X('boot', 28, 54, ST, t=6, b=6); [g_(f'-66,{y} 66,{y}', 3.6) for y in (30, 53)]; Z2('~20,34 50,34 46,48 24,48', 1.3, 5); P('~-34,30! 0,42! 34,30! 26,72 22,96! 0,102! -22,96! -26,72', W_, t=8, b=5); P('~-22,42! 0,52! 22,42! 14,72 10,90! 0,94! -10,90! -14,72', ST, t=9, b=3); P('~0,46! 4,60 14,58! 7,68 5,78 0,93! -5,78 -7,68 -14,58! -4,60!', 'steel:c8c0cc', t=11, b=2); P('~0,54! 2.4,66 5,69 2.4,74 0,86! -2.4,74 -5,69 -2.4,66!', 'cloth:84283c', t=12, b=2); [L3(q, 1.4, 'cloth:9c5c78') for q in two('~14,46 18,54 14,64', '~8,82 12,74 16,68')]; g_('~-34,30 -26,72 -22,96', 5); g_('~34,30 26,72 22,96', 5); g_('~-34,31 0,43 34,31', 4)
        X('boot', 97, 108, ST, t=6, b=4); [g_(f'-66,{y} 66,{y}', 3) for y in (98, 107)]; P('~-16,108! 16,108! 14,128! -14,128!', D(ST, .8), t=5, b=3); g_('~-16,108 -14,128 14,128 16,108', 2.6); [S(q, 6) for q in ('~-40,134 0,140 40,134', '~-52,116 -34,130', '~52,116 34,130')]; X('boot', 151, 157, D(shoe, .5), t=4, b=2); scr(-60, 30, 60, 150, ST, 24, 6)

# ── High Nethermancer Zerevor: the Tempest's robes in ivory, dun and rose ─────────────────────────────────────────────────────────────────────
def zer(k, h, s, v):
    if k == 'light': return .80, .32, v
    if k == 'glow': return (.94, .34, v) if .5 < h < .68 else (.82, s * .45, v)
    if k == 'copper' or (k == 'leather' and h < .12): return .085, .34, v * .92
    if k == 'silver' or (k == 'steel' and .55 < h < .75): return .09, .30, v * .80
    if .7 < h < .78 and s > .5: return .09, .14, v * .70        # (the violet: grey-brown)
    if .77 <= h < .9 and s > .35: return .06, .07, v * .86       # (plum: charcoal)
    if .77 <= h < .9: return .85, s * .55, v * .92
    if h < .12 and .3 < s < .5: return .10, .15, v * 1.26       # (tan: ivory silk)
    return h, s, v
def zers(k, h, s, v):   # (his shoulders: slate and pale lilac, bronze only at their rims)
    if k == 'cloth': return (.81, .17, min(.80, v * 1.38)) if v > .4 else (.80, .08, v * 1.05)
    if k == 'silver': return (.08, .20, v * .78) if .5 < v < .8 else (.83, .08, v * .95)
    return zer(k, h, s, v)
def ring3(k, h, s, v): return zer(k, h, s, v) if k in ('light', 'glow') else (.90, .10, v * .72)
with suit('cloth925', 'mage'):
    IV, TP, CH, BZ, HI, RS = 'cloth:c6bca8', 'cloth:6c625c', 'cloth:484444', 'gold:70603c', 'bone:d8ccb0', 'gem:d89098'; b_ = lambda q, w=5: edge(q, w, BZ)
    borrow('cloth208', ('head',), ring3); borrow('cloth208', ('shoulders',), zers); ps = borrow('cloth208', ('chest',), zer, lambda p: isinstance(p, dict) or p.where in ('torso', 'collar', 'skirt'))
    with more(at_(ps, 'skirt')):   # (his front is one broad dark panel swelling into a foot, worked in pale knots; leaves woven into the dun behind)
        P('~-26,66! 0,84! 26,66! 30,84 36,93 62,97 66,105 56,111! -56,111! -66,105 -62,97 -36,93 -30,84', CH, t=8, b=4); [b_(q, 4.6) for q in two('~26,66 30,84 36,93 62,97 66,105 56,112',)]; b_('-56,112 56,112', 4); [L3(q, 2.1, HI) for q in two('~4,86 14,92 20,82', '~3,92 16,98 26,88', '~4,98 12,104 24,100', '~30,99 44,100 52,104', '~8,108 18,106 26,109')]; dia(0, 100, 7, 7, TP, HI, 10); Z('~-14,86 14,86 20,106 -20,106', 1.25, 6)
        [(P2(f'~{x},64! {x+9},78 {x+4},96 {x},106! {x-8},94 {x-8},78', D(TP, .82), t=4, b=3), I2(f'~{x},66 {x+8},79 {x+3},96 {x},104', 1.2, D(TP, 1.5)), I2(f'~{x-2},76 {x+3},84 {x-3},92', 1.2, D(TP, 1.4))) for x in (110, 134, 158, 184)]; [S2(f'~96,{y} 150,{y+3} 200,{y}', 4, .4, .3) for y in (84, 98)]
    with gown(off=0.02, flare=[(0, 0.0), (55, 0.004), (80, 0.008), (104, 0.032), (113, 0.036)]):   # wide ivory sleeves, a dark cap laid on the shoulder, a bronze cuff set with rose lozenges
        X('gown', -4, 113, IV, t=2); [S(q, 9, .45, .45) for q in ('~-40,28 -30,48 -42,72', '~8,40 26,56 16,80', '~50,40 60,60 48,84', '~-8,34 -2,60 -12,88', '~-66,40 -60,64 -70,88')]; [L3(q, 2.4, 'bone:9c8a68') for q in ('~20,34 34,52 24,74 40,90', '~56,36 50,56 62,74', '~-50,40 -36,60 -52,84', '~-22,36 -16,56 -28,78')]
        for y, m in ((24, CH), (2, D(CH, 1.15))): P(f'~-73,{y-6}! 73,{y-6}! 70,{y+8}! 37,{y+18} 4,{y+8}! -73,{y+4}!', m, t=6, b=5); b_(f'~-73,{y+4} 4,{y+8} 37,{y+18} 70,{y+8}', 4.4)
        X('gown', 92, 113, CH, t=5, b=3); [b_(f'-73,{y} 73,{y}', 5) for y in (93, 111)]; [dia(x, 102, 6, 7, RS, BZ, 9) for x in (-55, -18, 19, 55)]; [I(f'{x+a*s},97 {x+(a+4)*s},102 {x+a*s},107', 2, HI) for x in (-55, -18, 19, 55) for a in (10,) for s in (1, -1)]
    with belt(off=0.056):   # a flat silver-dun belt, a long rose stone before, a lozenge behind
        X('belt', 107, 135, 'steel:8c8474', t=4, b=3); [b_(f'-200,{y} 200,{y}', 5) for y in (108.5, 133)]; [I2(f'{x},114 {x+6},121 {x},128', 2.6, 'steel:c4bca8') for x in range(34, 190, 13)]; P('~-26,109! 26,109! 34,121! 26,133! -26,133! -34,121!', BZ, t=8, b=3); pl('~-22,112! 22,112! 28,121! 22,130! -22,130! -28,121!', RS, HI, 11, 4, 2); I('-18,115.5 18,115.5', 1.8, 'gem:fcd8dc'); [dia(c, 121, 10, 11, RS, HI, 10) for c in (200, -200)]
    borrow('cloth208', ('feet',), lambda k, h, s, v: 'leather:6c6050' if k == 'gem' or (k == 'glow') else (.09, .25, v * .8) if s > .1 else (h, s, v))
    size(0.92, slots=('shoulders',))

# ── Lady Malande: Absolution in ink and ox-blood, blue enamel ─────────────────────────────────────────────────────────────────────────────
def mal(k, h, s, v):
    if k in ('glow', 'light'): return h, s, v
    if k == 'cloth' and .55 < h < .7: return .665, s * .52, v * .72
    if k == 'copper': return .6, .12, v * .8
    if k == 'leather': return .93, .08, v * .92
    if k == 'stone': return .66, .22, v * .66
    return h, s, v
def mask_(k, h, s, v): return 'cloth:a01c1c' if (k, round(v, 2)) == ('cloth', .33) else (.655, .42, v * .78) if k == 'stone' else mal(k, h, s, v)
with suit('cloth926', 'mage'):
    B, NV, SL, MV, SV, TQ, RD = 'cloth:3c3c5a', 'cloth:26263c', 'steel:7c7c88', 'leather:746e76', 'steel:b4c4dc', 'steel:20a4e4', 'cloth:6c1816'; s_ = lambda *Q, w=3.4: [edge(q, w, SL) for x in Q for q in (x, neg(x))]; TQ_ = 'glow:1c90d8'
    borrow('cloth228', ('head',), lambda k, h, s, v: (.655, .34, v * .95) if k == 'leather' or (k == 'cloth' and s > .1) else mal(k, h, s, v)); borrow('cloth228', ('shoulders',), mask_); size(0.64, slots=('shoulders',))
    with chest(bulge=lambda x, y: .035 * (np.exp(-((np.abs(x) - 30) / 17) ** 2 - ((y - 44) / 14) ** 2))):
        X('torso', -4, 126, B, t=2); [S2(q, 8) for q in ('~30,60 50,68 84,60', '~36,80 60,88 92,80', '~60,96 64,122', '~130,66 150,82 172,78', '~150,40 172,50 194,46', '~120,96 126,122')]; Z2('~20,46 56,46 60,62 24,64', 1.35, 7); Z2('~140,54 190,54 180,90 146,86', 1.2, 10)
        X('torso', -5, 30, RD, t=4, b=3); P2('~100,20! 140,24 200,34! 200,40! 140,36! 100,34!', RD, t=4, b=2); [S2(q, 7) for q in ('~10,16 40,14 70,20', '~110,8 150,14 194,10', '~120,22 160,28 196,24')]; [I2(f'{x},-4 {x+1},28', 1.6, D(RD, .5)) for x in (124, 176)]
        for s in (1, -1): [O(s * (12 + i * 7.5), 10 + (i - 1.5) ** 2 * -.9 + 8, 4.2, 'iron:74706c', ry=3) for i in range(4)]; [O(s * (12 + i * 7.5), 10 + (i - 1.5) ** 2 * -.9 + 8, 2, RD, ry=1.3) for i in range(4)]
        O(0, 16, 8.4, SL, ry=7.4); O(0, 16, 6, TQ_, ry=5); P('~-104,28! 0,27 104,28! 104,40! 12,42! 0,46! -12,42! -104,40!', SL, t=7, b=4); [P2(q, m, t=9, b=3) for q, m in (('~11,30! 32,30! 28,38! 12,39!', TQ_), ('~35,30! 62,30! 58,38! 31,38!', D(TQ, .8)), ('~65,30! 100,30.5! 100,37.5! 61,38!', TQ_))]; P('~-8,29! 8,29! 9,39! 0,45! -9,39!', TQ_, t=10, b=3); [I2(f'{x},30 {x-4},38', 1.4, SV) for x in (20, 48, 76, 90)]; s_('~100,40.6 12,42.6 0,46.5', w=2.4)
        P('~-9,46! 9,46! 11,90 9,126! -9,126! -11,90', D(B, 1.25), t=5, b=3); s_('~9.5,46 11.5,90 9.5,126', w=3); [(P(f'~-6,{y}! 6,{y}! 5.4,{y+4.4}! -5.4,{y+4.4}!', SL, t=8, b=3), I(f'-5,{y+1.2} 5,{y+1.2}', 1.2, D(SL, 1.7))) for y in (52, 64, 76, 88, 100, 112)]; P2('~14,84! 22,78! 26,126! 12,126!', RD, t=3, b=2); P2('~28,80! 34,82! 40,126! 30,126!', RD, t=3, b=2); s_('~12,72 34,78 50,64 92,58 104,64', w=3.6); s_('~23,80 27,126', '~36,82 42,126', w=2.6)
        for q in bk('~-16,100! 16,100! 20,126! -20,126!'): P(q, RD, t=5, b=3)
        for q in bk('~-30,102 -16,98 16,98 30,102', '~-17,100 -21,126', '~17,100 21,126'): edge(q, 3, SL)
        for c in (200, -200): [(O(c + s * 17, 100, 5.4, SL, ry=7), O(c + s * 17, 100, 3.6, TQ_, ry=5)) for s in (1, -1)]; [O(c + x, 112 - abs(x) * .4, 3.6, 'iron:78747c', ry=2.6) for x in (-12, -6, 0, 6, 12)]
        for q in bk('~-100,42 -40,46 40,46 100,42',): edge(q, 3, SL)
    co(RD, SL, lean=0.03)
    with gown(off=0.012, flare=[(0, 0.0), (90, 0.004), (115, 0.006)]):
        X('gown', -4, 113, B, t=2); wr('gown', 24, 92, 12, 5, d=.45, l=.5); Z('~14,6 58,6 56,44 16,44', 1.2, 9); P('~-10,-4! 73,-4! 66,12 37,30! 8,12', RD, t=4, b=3); edge('~-10,-4 8,12 37,30.5 66,12 73,-4', 3, SL); S('~20,2 36,14 54,2', 6)
    with bracers(off=0.018, flare=[(60, 0.01), (90, 0.004), (109, 0.018)]):   # tall cuffs of blue enamel, their outer tile standing up the arm
        P('~-73,84! -20,82! 20,78! 24,58! 50,58! 54,78! 73,84! 73,110! -73,110!', SV, t=5, b=3); pl('~28,62! 46,62! 48,82! 37,92! 26,82!', TQ_, D(SV, .7), 9, 4, 2.4); I('~30,66 37,64 44,66', 1.3, 'glow:a0e4ff'); [P(q, TQ_, t=8, b=2) for q in ('~18,86! 24,86! 33,96! 30,106! 16,106!', '~56,86! 50,86! 41,96! 44,106! 58,106!', '~62,88! 72,88! 72,106! 62,106!', '~4,86! 13,86! 12,106! 2,106!')]; [P(f'~{x},{88}! {x+7},{86+i%2*3}! {x+6},106! {x+1},106!', 'glow:2cb0f0' if i % 2 else D(TQ, .7), t=7, b=2) for i, x in enumerate(range(-71, -2, 9))]; [edge(f'-73,{y} 73,{y}', 2.4, SV) for y in (108.5,)]
    with belt(off=0.058):
        X('belt', 104, 138, D(TQ, .55), t=4, b=3); [edge(f'-200,{y} 200,{y}', 3.4, SV) for y in (107, 134)]; [I(f'-200,{y} 200,{y}', 2, TQ_) for y in (113, 121, 128)]; P('~-62,108! 62,108! 58,133! -58,133!', D(TQ, .5), t=6, b=2); pl('~-13,110! 13,110! 20,121! 13,132! -13,132! -20,121!', TQ_, SV, 11, 5, 3); I('-9,113.5 9,113.5', 1.6, 'glow:a8e8ff'); [dia(s * 36, 121, 11, 9, TQ_, SV, 10) for s in (1, -1)]; [I2(q, 2, SV) for q in ('24,110 30,115', '24,132 30,127', '48,121 60,110', '48,121 60,132')]
    with robe(wide=0.085, fold=0.03, off=0.012):   # ox-blood skirt under an ink apron, its border of worn hide meeting in a blue-stoned point, a chain slung over it
        X('skirt', -4, 134, RD, t=2); [S2(f'~{x*.92:.0f},40 {x*.97:.0f},80 {x},122', 6, .5, .5) for x in (8, 18, 28, 38, 48, 62, 76, 110, 122, 134, 150, 162, 174, 186)]
        for f in (lambda q: q, lambda q: bk(q)):
            L_ = lambda q: [f(q)] if isinstance(f(q), str) else [*f(q)]
            def pp(q, m, **k): [P(x, m, **k) for y in (q, neg(q)) for x in L_(y)]
            def ss(*Q, w=3.2, m=SL): [edge(x, w, m) for q in Q for y in (q, neg(q)) for x in L_(y)]
            behind = f('~0,0 1,1') != '~0,0 1,1'; tip = 88 if not behind else 96
            pp('~54,50! 63,46! 88,122! 74,122!', MV, t=4, b=3); ss('~54,50 74,122', '~63,46 88,122', w=2.2, m=D(SL, .8)); [S(x, 5, .5, .4) for i in range(5) for q in (f'{57+i*3.6:.0f},{62+i*13} {66+i*4:.0f},{58+i*13}',) for y in (q, neg(q)) for x in L_(y)]
            pp(f'~0,-4! 70,-4! 72,26 62,40 34,60 0,{tip-10}!', RD, t=4, b=3); pp('~26,-4! 78,-4! 80,24 70,30! 56,24 34,12' if behind else '~42,-4! 78,-4! 80,30 68,34! 56,20', B, t=5, b=3)
            pp(f'~0,-4! 13,-4! 18,40 14,{tip-22}! 0,{tip-14}!', B, t=6, b=3); ss(f'~13,-4 18,40 14,{tip-22}', w=2.8); [ss(q, w=1.6, m=D(SL, .8)) for q in ('~26,34 24,50', '~32,30 32,48', '~40,28 38,44')]
            for x in ([0] if not behind else [200, -200]): [(P(f'~{x-7},{y}! {x+7},{y}! {x+6},{y+4}! {x-6},{y+4}!', SL, t=9, b=3), I(f'{x-6},{y+1} {x+6},{y+1}', 1.1, D(SL, 1.7))) for y in ((4, 12, 28, 40, 52) if not behind else (24, 36, 48))]
            pp(f'~72,20! 80,38! 46,64 18,{tip}! 0,{tip+2}! 0,{tip-20}! 16,{tip-24}! 40,46', MV, t=6, b=4); ss('~70,22 42,45 16,64', f'~80,38 46,64 18,{tip-1} 0,{tip+1}', w=3); [S(x, 5, .5, .4) for q in ('52,38 57,49', '42,45 47,56', '32,52 36,64', '61,31 67,41') for y in (q, neg(q)) for x in L_(y)]
            pp(f'~0,{tip-30}! 14,{tip-34}! 34,{tip-32}! 28,{tip-16}! 19,{tip-1}! 9,{tip+4}! 0,{tip+5}!', SV, t=8, b=3); pp(f'~11,{tip-28}! 19,{tip-31}! 20,{tip-20}! 10,{tip-17}!', TQ_, t=10, b=2); pp(f'~22,{tip-30}! 31,{tip-30}! 26,{tip-18}! 22,{tip-15}!', D(TQ, .8), t=10, b=2); pp(f'~12,{tip-14}! 19,{tip-16}! 15,{tip-3}! 10,{tip-2}!', TQ_, t=10, b=2)
            for x in ([0] if not behind else [200, -200]): P(f'~{x-8},{tip-28}! {x+8},{tip-28}! {x+6},{tip-14}! {x-6},{tip-14}!', TQ_, t=10, b=2); O(x, tip - 4, 7, D(SV, .6), ry=7); O(x, tip - 4, 5.2, TQ_, ry=5.4); O(x, tip - 6, 2, 'glow:a0e0ff')
            if behind: ss('~0,10! 20,12 40,22 60,24 74,38'.replace('!', ''), w=4.4)
        P2('~84,-4! 200,-4! 200,14 176,16 150,26! 132,30 118,54 110,70! 98,48 86,26', B, t=6, b=4); s_('~200,14 176,16 150,26 132,30 118,54 110,70 98,48 85,24', w=3); [S2(q, 8) for q in ('~94,2 100,34', '~118,2 114,44', '~140,2 136,22', '~170,2 166,14')]
        [(O(s * 36, 9, 6.6, SV, ry=8), O(s * 36, 9, 4.6, TQ_, ry=6)) for s in (1, -1)]; [(O(x, 27 - (abs(x) / 34) ** 2 * 11, 4.8, 'bone:948c80', ry=3.4), O(x, 27 - (abs(x) / 34) ** 2 * 11, 2.4, 'black:1c181c', ry=1.4)) for x in range(-32, 33, 8)]
        X('skirt', 118, 134, MV, t=6, b=4); [S(f'{x},119 {x+3},133', 3, .6, .5) for x in range(-196, 200, 12)]; [edge(f'-200,{y} 200,{y}', 2.6, SL) for y in (118.5, 133)]
        for c in (0, 200, -200):
            P(f'~{c-10},104! {c+10},104! {c+15},118! {c+26},124! {c+22},134! {c+9},134! {c},126! {c-9},134! {c-22},134! {c-26},124! {c-15},118!', SV, t=9, b=3); pl(f'~{c-7},107! {c+7},107! {c+10},117! {c},124! {c-10},117!', TQ_, D(SV, .6), 11, 4, 2); O(c, 116, 2.4, 'glow:0c50c0', ry=3.4); [P(f'~{c+s*14},121! {c+s*22},125! {c+s*19},132! {c+s*11},131!', TQ_, t=11, b=2) for s in (1, -1)]
    with bt(RD, None, None, [(60, 0.012), (96, 0.004), (112, 0), (150, 0)], (58, 62), D(RD, 0.4)): [S(q, 7) for q in ('~-40,112 0,106 40,112', '~-34,124 0,119 34,124')]; toe(D(RD, .9), 134, 3)

# ── Veras Darkshadow: bare but for a violet brand, one Malefic wing, its skirt in blue fire ───────────────────────────────────────────────────────
def ver(k, h, s, v):
    if k == 'light': return h, s, v
    if k == 'glow': return (.72, .10, 1) if v > .95 and h > .1 else (.655, .85, min(1, v * 1.05)) if v > .9 else (.645, .94, v * .8)
    if k in ('copper', 'bone') or (k == 'cloth' and .03 < h < .16): return .575, .58, v * .80
    if k == 'steel': return .62, .2, v
    if h > .93 or h < .03: return .985, .82, v * .62
    if .75 < h < .93: return .72, .62, v * 1.05
    return h, s, v
def verk(k, h, s, v): return (.70, .72, v * .9) if .75 < h < .93 and k != 'light' else ver(k, h, s, v)
def wing(k, h, s, v):
    if k == 'light': return h, s, v
    if k in ('copper', 'bone') or (k == 'cloth' and .03 < h < .16): return .56, .62, v * .82
    if h > .93 or h < .03: return .74, .62, v * .7
    if .75 < h < .93: return .76, .62, v * 1.08
    return h, s, v
def half(ps, side='pad'):
    """Shoulders worn on his left only."""
    for p in ps:
        if isinstance(p, dict): p['both'] = False
        else: p.both = False
def cuffs(BIND, BAND_, HAND, HOT, seed=3):
    """Forearms wound in strips, a stone alight on the outside, another on a blue plate over the hand."""
    with bracers(off=0.024, flare=[(56, 0.012), (66, 0.004), (109, 0.004)]):
        X('fore', 56, 110, D(BIND, .5), t=2); [(P(f'~-73,{y+d}! -30,{y-d} 10,{y+d} 73,{y-d}! 73,{y+7-d}! 10,{y+8+d} -30,{y+7-d} -73,{y+7+d}!', D(BIND, c), t=4 + i % 2, b=3), S(f'~-73,{y+4+d} 0,{y+4} 73,{y+4-d}', 4, .5, .6)) for i, (y, d, c) in enumerate(((64, 3, 1), (71, -4, .75), (78, 4, 1.1), (85, -3, .8), (92, 3, 1)))]; X('fore', 55, 64, BAND_, t=6, b=4); S('-73,59 73,59', 4); X('fore', 100, 111, BAND_, t=6, b=4); I('-73,102 73,102', 1.4, D(BAND_, 1.5)); O(37, 82, 8, HOT[0], ry=9); O(37, 82, 5.6, HOT[1], ry=6.4); O(37, 82, 3.6, HOT[2], ry=4.2)
    with gloves(off=0.016, flare=[(100, 0.004), (124, 0.0), (170, 0)]):
        X('hand', 104, 173, 'leather:1c1828', t=2); _fingers('black:08060c'); P('~6,108! 68,108! 66,128 50,138! 37,134 24,138! 8,128', HAND, t=6, b=4); O(37, 120, 7, HOT[0], ry=8); O(37, 120, 5, HOT[1], ry=6); O(37, 120, 3, HOT[2], ry=3.8); [L3(q, 2.6, 'cloth:a81c30') for q in ('~10,126 20,134 22,144', '~64,126 54,134 52,144')]; [P(f'~{x-6},146! {x+6},146! {x+5},158! {x-5},158!', D(HAND, .7), t=4, b=3) for x in (2, 25, 48, 68)]; S('~-60,122 -34,126 -8,122', 6)
BLU = 'glow:2430c0', 'glow:7070ff', 'glow:fff4ec'
with suit('leather927', 'rogue'):
    SKN = fl('a86650')
    half(borrow('cloth248', ('shoulders',), wing)); size(0.86, slots=('shoulders',))
    with chest(): bust(SKN); ink(FRONT, 'glow:7818d8', 'cloth:2c1050', 1.3); ink(BACK, 'glow:6420e0', 'cloth:2c1050', 1.3)
    neck(SKN); cap(SKN)
    with gown(off=0.012): arm(SKN); ink([BAND], 'glow:7818d8', 'cloth:2c1050', 1.3, P)
    cuffs('cloth:7c1c34', 'leather:5c3c50', 'cloth:28309c', BLU)
    with belt(off=0.058):
        N = 'cloth:28286c'; X('belt', 105, 136, N, t=4, b=3); [edge(f'-200,{y} 200,{y}', 3, 'steel:4870ac') for y in (106.5, 134)]; I('-200,120 200,120', 1.4, 'steel:3c5088'); P2('~8,108! 34,108! 18,126! 10,126!', 'cloth:841c2c', t=6, b=3); [edge(q, 2.6, 'steel:5888b8') for q in two('~40,106 22,128 8,136', '~60,106 72,120 60,134', '~110,106 122,120 110,134')]; P('-8,110! 8,110! 8,130! -8,130!', 'steel:787888', t=9, b=3); [I(f'-6,{y} 6,{y}', 1.8, 'black:14101c') for y in (115, 120, 125)]; [P(q, 'glow:2438c8', t=6, b=2) for q in bk('~-14,108! 14,108! 0,126!')]; [edge(q, 2.4, 'steel:5888b8') for q in bk('~-24,106 0,130 24,106')]
    ps = borrow('cloth248', ('chest',), verk, lambda p: not isinstance(p, dict) and p.where == 'skirt', 'legs')
    with more(at_(ps, 'skirt')):
        [(O(x, 116, 13, 'glow:1010a0', ry=15), O(x, 116, 9.5, 'glow:2830f0', ry=11), O(x, 116, 5.5, 'glow:f4ecff', ry=7.4)) for x in (66, -66, 118, -118, 170, -170)]
        P('~-206,82! -160,88 -110,82 -60,88! -60,98! -84,106! -100,98! -126,108! -150,98! -176,108! -206,100!', 'glow:1420b8', t=5, b=9); P('~206,82! 160,88 110,82 60,88! 60,98! 84,106! 100,98! 126,108! 150,98! 176,108! 206,100!', 'glow:1420b8', t=5, b=9); [Z(q, .6, 7) for q in two('~70,92 90,92 84,106', '~120,92 140,92 130,106', '~160,92 180,92 172,106')]
        P('~-22,92! 0,103 22,92! 17,118 0,133! -17,118', 'glow:1414b0', t=10, b=4); P('~-15,100! 0,106 15,100! 11,116 0,126! -11,116', 'glow:3040ff', t=11, b=3); O(0, 110, 8.6, 'glow:c090ff', ry=6.6); O(0, 110, 6.6, 'glow:fff8f0', ry=5); L3('~-21,92 0,103 21,92', 2.6, 'steel:70b0c8')
    with boots(off=0.02): X('boot', 60, 157, 'leather:241c28', t=2); [S(q, 8, 0.4, 0.5) for q in ('~-40,112 0,106 40,112', '~-34,124 0,119 34,124')]; toe('leather:302834', 134, 3)

# ── Leotheras the Blind: a demon hunter's brand gone grey, rust-red bindings, a black moulded kilt ────────────────────────────────────────────────────
with suit('leather928', 'rogue'):
    SKN = fl('d1977e'); blindfold('cloth:34506c', 5)
    with chest(): bust(SKN); ink(FRONT, 'leather:545450', 'leather:302c2c', .9); ink(BACK, 'leather:545450', 'leather:302c2c', .9)
    neck(SKN); cap(SKN)
    with gown(off=0.012): arm(SKN); ink([BAND], 'leather:545450', 'leather:302c2c', .9, P)
    with belt(off=0.062):
        V = 'leather:3c3054'; X('belt', 104, 136, V, t=4, b=3); [(edge(f'-200,{y} 200,{y}', 3.6, 'steel:5c5c6c')) for y in (106, 134)]; I('-200,111 200,111', 1.2, 'steel:747084'); I('-200,129 200,129', 1.2, 'steel:747084'); [P(f'~{x-6},{116}! {x+6},{116}! {x+3},125! {x-3},125!', D(V, 1.5 if i % 2 else .6), t=6, b=2) for i, x in enumerate(range(-192, 200, 16)) if abs(x) > 34]
        P('~-34,134! -24,108! 24,108! 34,134! 14,137 0,132 -14,137', 'steel:74747e', t=8, b=4); scr(-28, 108, 28, 134, 'steel:74747e', 18, 2); [L3(q, 2, 'steel:a8a8b4') for q in two('~2,112 16,114 22,124 12,130', '~0,118 10,120 6,128')]; pl('0,113 7,121 0,130 -7,121', 'steel:4c4c5c', 'steel:b0b0bc', 11, 3, 1.8)
    darkkilt()
    with more([p for p in NOW[0].pieces if not isinstance(p, dict) and p.where == 'skirt'][0]): [P(q, 'cloth:54307c', t=7, b=4) for q in ['~-30,-4! 30,-4! 14,8 0,18! -14,8', *bk('~-24,-4! 24,-4! 10,8 0,18! -10,8')]]; [edge(q, 1.6, 'leather:8c84ac') for q in two('~40,2 48,12 46,28', '~14,60 0,50')]; [S(q, 9, .5, .5) for q in two('~20,30 34,60 30,100', '~60,10 70,50 66,100', '~110,20 120,60 116,100', '~160,20 164,60 160,100')]; [I(q, 1.4, 'leather:443c64') for q in two('~8,38 24,20 36,8', '~14,8 20,40 26,76', '~36,112 14,130 0,122')]
    with bracers(off=0.02):
        O_ = 'leather:9c401c'; X('fore', 60, 110, O_, t=2, b=1); wr('fore', 62, 108, 10, 4, d=.4, l=.5)
        for i, (y, m, h) in enumerate(((60, 'leather:8c4c2c', 8), (70, O_, 8), (78, 'leather:20100c', 4), (82, 'leather:b04c20', 7), (89, 'leather:28140c', 4), (93, O_, 7), (100, 'leather:7c3018', 9))): k = (-1) ** i * 1.6; P(f'~-74,{y+k}! -30,{y-k} 20,{y+k} 74,{y+k}! 74,{y+h+k}! 20,{y+h+k} -30,{y+h-k} -74,{y+h+k}!', m, t=4 + i % 3, b=2.5); I(f'~-74,{y+1.5+k} -30,{y+1.5-k} 20,{y+1.5+k} 74,{y+1.5+k}', 1, D(m, 1.5)); S(f'~-60,{y+h*.6} -20,{y+h*.5-k} 30,{y+h*.6}', 3, .5, .4)
        [L3(q, 1.8, 'bone:c8a088') for q in ('~-6,108 10,99 30,98 50,103 62,109', '~6,109 24,103 44,107')]; [L3(q, 1.6, 'leather:c46830') for q in ('~14,64 30,72 26,80', '~40,62 52,74 44,84')]
    shoes('leather:747c78')

# ── Hex Lord Malacrass: Malefic in poison green ────────────────────────────────────────────────────────────────────────────────────────
def hex_(k, h, s, v):
    if k == 'light': return (.155, s * .85, v) if v > .9 else (h, s, v)
    if k == 'glow': return (.145, .88, v) if v > .94 and h > .06 else (.24, .95, v * .92) if v > .85 else (.33, .9, v * .85)
    if k in ('copper',) or (k == 'cloth' and .03 < h < .16): return .165, .66, v * .82
    if k == 'bone': return .13, .42, v * .9
    if k == 'steel': return .78, .20, v * 1.05
    if h > .93 or h < .03: return .34, .82, v * .66
    if .75 < h < .93: return .38, .48, v * .62
    return h, s, v
def hexw(k, h, s, v):   # (the wings: violet hide over teal, olive bone)
    if k == 'horn': return .80, .40, v * 1.05
    if k == 'cloth' and (h > .93 or h < .07): return .42, .55, v * .72
    if k == 'cloth' and .75 < h < .93: return .765, .62, v * 1.05
    return hex_(k, h, s, v)
with suit('cloth930', 'mage'):
    VI, TE, GN, OL, LV, BK = 'cloth:44205c', 'cloth:24485c', 'cloth:1c6428', 'bone:a09448', 'steel:6c5874', 'cloth:201a1c'; o_ = lambda q, w=4: edge(q, w, OL); o2 = lambda *Q, w=4: [o_(q, w) for x in Q for q in (x, neg(x))]
    borrow('cloth248', ('shoulders',), hexw); size(0.66, slots=('shoulders',))
    with chest(bulge=lambda x, y: 0.03 * np.exp(-((np.abs(x) - 200) / 70) ** 2 - ((y - 14) / 34) ** 2)):   # violet laced in olive before, a stone alight at the heart; behind, leaves of teal down a green spine
        X('torso', -4, 126, TE, t=2); P('~-66,-4! 66,-4! 58,40 44,80 20,126! -20,126! -44,80 -58,40', VI, t=4, b=5); [S2(q, 7) for q in ('~10,30 24,50 20,80', '~54,10 46,40 36,66', '~70,50 80,80 72,116', '~90,30 96,70 90,110')]
        [L3(q, 2, LV) for q in two('~8,-2 26,10 40,8', '~14,16 34,28 44,20', '~50,-2 44,24 30,40', '~58,20 48,48 34,62', '~20,30 14,42 24,52')]; P2('~30,16! 44,12! 46,22! 34,26!', D(VI, 1.5), t=6, b=3); o2('~66,0 58,34 40,58 14,70', '~70,40 56,70 30,84 6,88', '~64,74 44,94 20,100', '~8,46 22,54 38,50', '~12,60 4,72 14,84', w=3.6); [P2(q, GN, t=5, b=3) for q in ('~16,32! 26,38! 16,46!', '~50,62! 56,68! 42,76!')]
        pl('~-10,44! 0,40 10,44! 12,54 0,64! -12,54', 'glow:d8d818', OL, 10, 4, 3); O(0, 51, 4, 'glow:fff860'); [(P(f'~-7,{y}! 7,{y}! 7,{y+9}! -7,{y+9}!', LV, t=9, b=3), P(f'~-3,{y+3}! 3,{y+3}! 3,{y+6}! -3,{y+6}!', 'black:140c18', t=10, b=1)) for y in (68, 84)]; [I2(f'{x},98 {x+6},126', 1.4, D(OL, .7)) for x in (10, 30, 52)]; I('-66,98 66,98', 1.4, OL); I('-66,103 66,103', 1.2, D(OL, .7))
        for g in (lambda q: bh(q), lambda q: bk(q)[1]):
            P(g('~-18,-4! 18,-4! 16,20 0,44! -16,20'), 'cloth:4c7018', t=6, b=4); P(g('~-8,46! 8,46! 5,74! -5,74!'), 'leather:4c3c28', t=5, b=3)
            for s in (1, -1):
                f = lambda q: g(q if s > 0 else neg(q)); P(f('~18,-4! 60,-4! 66,24 54,56! 44,40 34,64! 26,40 12,52! 20,20'), 'cloth:2c5c78', t=7, b=6); P(f('~8,44! 22,56 26,80! 14,72 4,88!'), 'cloth:2c7058', t=6, b=4); [S(f(q), 6) for q in ('~34,4 40,24 34,50', '~52,4 56,28 50,44')]; [o_(f(q), 2.6) for q in ('~18,-4 21,20 12,52', '~26,40 34,64 44,40 54,56', '~64,60 80,74 96,64', '~40,80 60,92 90,84')]
            P(g('~-6,92! 6,92! 9,108 0,126! -9,108'), 'glow:28b41c', t=6, b=3)
        X('torso', 90, 96, D(OL, .8), t=4, b=2) if 0 else None
    with sleeves(): X('arm', -4, 60, D(VI, .62), t=2); [S(q, 9, .5, .6) for q in ('~-73,10 0,18 73,10', '~-73,26 0,33 73,26', '~-73,42 0,48 73,42', '~10,4 24,20 14,50', '~58,4 50,24 62,48')]
    with collar(lean=0.10, root=8): P('~-200,-14! -40,-14 -10,4! 10,4! 40,-14 200,-14! 200,12! -200,12!', VI, t=5, b=4); [edge(q, 2.6, LV) for q in two('~200,-12 40,-12 12,4',)]
    ps = borrow('cloth248', ('chest',), hex_, lambda p: not isinstance(p, dict) and p.where == 'skirt')
    with more(at_(ps, 'skirt')):
        P2('~200,76! 180,82 150,78 120,84 92,78! 96,100! 110,106 130,98 150,108 176,100 200,106!', 'glow:148c14', t=5, b=8); [O2(x, 92, 5, 'cloth:101c0c', ry=6) for x in (128, 176)]; P2('~40,74! 46,96 40,112! 34,100', 'glow:20a418', t=6, b=3)
        [(O(x, 116, 13, 'glow:0c3c0c', ry=14), O(x, 116, 10, 'glow:1c9818', ry=11), O(x, 116, 6, 'glow:c8c410', ry=7.4), O(x, 116, 4, 'glow:f8e020', ry=5)) for x in (66, -66, 118, -118, 170, -170)]
        P('~-24,94! 0,103 24,94! 19,118 0,133! -19,118', 'glow:1c8c1c', t=10, b=4); P('~-18,99! 0,106 18,99! 14,116 0,128! -14,116', 'glow:58c818', t=11, b=3); O(0, 111, 11, 'glow:c8d010', ry=8); O(0, 111, 8.6, 'glow:fce41c', ry=6.2)
        for s in (1, -1): f = lambda q: q if s > 0 else neg(q); P(f('~18,2! 40,12 66,32 84,50! 98,56! 90,62! 100,76! 84,68 74,58! 70,68! 60,46 38,24 14,14!'), OL, t=9, b=4); I(f('~18,6 42,18 68,42 90,64'), 1.6, D(OL, 1.6)); P(f('~4,-2! 20,2! 16,16! 8,20! 2,12!'), OL, t=10, b=4); O(s * 11, 9, 5, 'glow:c8c818')
        for x in (200, -200):
            for s in (1, -1): f = lambda q: ' '.join(('~' if w[0] == '~' else '') + (lambda a, b: f'{x+s*float(a):g},{b}')(*w.lstrip('~').split(',')) for w in q.split()); P(f('~24,0! 34,14 28,34 20,44! 22,24'), 'cloth:4c7018', t=8, b=4); edge(f('~26,2 34,16 27,34 20,44'), 2.4, OL); edge(f('~14,20 16,40 0,62'), 3, OL); O(x + s * 9, 38, 2.4, 'glow:e8e020')
            P(f'~{x-6},-4! {x+6},-4! {x+3},16 {x},30! {x-3},16', 'glow:28b41c', t=9, b=3); O(x, 48, 6, 'glow:b8c010', ry=7); O(x, 48, 3.6, 'glow:fff040', ry=4.4)
    with bracers(off=0.026, flare=[(52, 0.0), (58, 0.085), (68, 0.074), (84, 0.044), (100, 0.034), (109, 0.05), (113, 0.05)]):   # great drums of cuffs: violet wound inside, a green plate outside with a stone alight
        X('fore', 52, 112, VI, t=2); [(P(f'~-73,{y}! -30,{y+4} 8,{y-3}! 8,{y+5}! -30,{y+12} -73,{y+7}!', D(VI, c), t=5, b=4), S(f'~-73,{y+4} -30,{y+8} 6,{y+2}', 4, .6, .7)) for y, c in ((66, 1.3), (76, 1), (86, 1.25))]; P('~4,64! 73,64! 73,102! 4,102!', 'cloth:1c5c24', t=6, b=5); [S(f'~6,{y} 37,{y+5} 70,{y}', 6, .55, .6) for y in (76, 86, 96)]; [S(f'~-66,{y} -50,{y+3}', 5) for y in (72, 90)]
        X('fore', 55, 65, LV, t=8, b=5); I('-73,57 73,57', 1.6, D(LV, 1.5)); S('-73,62 73,62', 4); X('fore', 101, 113, LV, t=8, b=5); I('-73,103 73,103', 1.4, D(LV, 1.5)); pl('~37,56! 56,68! 48,86! 37,92! 26,86! 18,68!', 'cloth:406018', D(OL, .8), 10, 4, 3); pl('~37,62! 48,70! 42,84! 37,87! 32,84! 26,70!', 'glow:e0c810', 'glow:709818', 11, 3, 2.4); O(37, 74, 4, 'glow:fff460', ry=6)
    halo('0.50,0.86,0.04', 0.16, 'c8e020', slot='wrists', on='pad', alpha=0.3)
    with gloves(off=0.016):
        X('hand', 104, 173, 'leather:2c3c1c', t=2); _fingers('black:0a0c06'); [P(f'~{x-7},152! {x+7},152! {x+6},164! {x-6},164!', 'cloth:446024', t=4, b=3) for x in (2, 25, 48, 70)]; P('~4,106! 70,106! 68,130 37,138 6,130', 'cloth:30501c', t=5, b=5); P('~10,126! 64,126! 62,146 37,154! 12,146!', 'cloth:3c5c20', t=6, b=4); O(37, 136, 11, 'glow:3c8414', ry=11); O(37, 136, 8.4, 'glow:c0b810', ry=8.6); O(37, 136, 5.6, 'glow:fcec38', ry=5.8); [L3(q, 2.4, 'bone:948a44') for q in ('~10,128 20,142 34,152', '~64,128 54,142 40,152')]; [S(f'~-64,{y} -34,{y+4} -6,{y}', 6) for y in (114, 126)]; [S(f'~{x-7},146 {x+7},147', 4) for x in (2, 25, 48, 66)]
    with belt(off=0.068):
        X('belt', 103, 139, TE, t=3, b=3); [o_(f'~-200,{y} -100,{y+d} -40,{y-d} 0,{y+d*2} 40,{y-d} 100,{y+d} 200,{y}', 3.4) for y, d in ((108, 1), (133, -1))]; [S2(f'~{x},112 {x+6},121 {x},130', 6) for x in (30, 60, 90, 120)]; P('~-5,106! 5,106! 7,135! -7,135!', 'leather:2c2018', t=6, b=2); [L3(q, 2.4, OL) for q in two('~6,112 26,118 34,130', '~6,122 16,126 20,134', '~70,110 90,122 110,112')]
        for q in bk('~-46,110! -12,114 0,110! 12,114 46,110! 42,128! 12,132 0,136! -12,132 -42,128!'): P(q, GN, t=6, b=4)
        for q in bk('~-47,110 -12,114 0,109 12,114 47,110', '~-43,129 -12,133 0,137 12,133 43,129'): o_(q, 3.4)
        for q in bk('0,112 7,120 0,134 -7,120'): P(q, 'glow:2cc020', t=9, b=3)

# ── Prince Valanar ─────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather929', 'rogue'):
    SKN, GD, HG, TE, DT, BR, SLT, GEM = fl('8c7678'), 'gold:6c5834', 'gold:a88c58', 'cloth:2c5c5c', 'cloth:283c44', 'cloth:3a281c', 'cloth:3c4254', 'glow:20d8c4'; g_ = lambda q, w=3.4, m=GD: edge(q, w, m); g2 = lambda *Q, w=3.4, m=GD: [g_(q, w, m) for x in Q for q in (x, neg(x))]; OG = 'gold:7c7c30'
    def stone(x, y, w, h, t=12): pl(f'~{x},{y-h}! {x+w},{y}! {x},{y+h}! {x-w},{y}!', 'glow:18b0a4', GD, t, 4, 2.6); P(f'~{x},{y-h*.62:.1f}! {x+w*.55:.1f},{y}! {x},{y+h*.62:.1f}! {x-w*.55:.1f},{y}!', GEM, t=t + 1, b=2); O(x - w * .15, y - h * .2, w * .22, 'glow:c0fff4')
    HA = 'cloth:8c8ca8'
    with helm(off=0.022, thick=0.014, bulge=lambda x, y: .012 * np.cos(x / 9.) * np.clip(y / 60., 0, 1)):   # (his hair, parted in the middle and kept short behind: a player's would hang out over the collar)
        P2('~0,-4! 304,-4! 304,226! 210,230 176,196 158,158! 132,146 112,140! 84,120 44,108 0,90!', HA, t=4, b=5)
        [S2(f'~{x*.35:.0f},6 {x*.8:.0f},50 {x},{y}', 9, .42, .4) for x, y in ((30, 78), (52, 92), (74, 106), (96, 122), (118, 138), (142, 146), (166, 176), (190, 212), (214, 224), (238, 224), (262, 222), (286, 222))]; [I2(f'~{x*.35:.0f},8 {x*.8:.0f},52 {x},{y}', 1.3, 'cloth:bcbcd4') for x, y in ((42, 84), (86, 114), (128, 142), (178, 194), (226, 224), (274, 222))]; I('0,-4 0,88', 2, D(HA, .4))
    def lock(s, out, up, z, w, n):
        with form(*[' '.join(f'{s*(o-d*wi):.3f},{u:.3f},{zz-abs(d)*.03:.3f}' for d in (-1, 0, 1)) for o, u, zz, wi in zip(out, up, z, w)], slot='head', on='head', both=False, thick=.03, rise=.5, step=(12, 9)): P('~-46,0! 46,0! 50,30 38,62 6,82! -24,66 -48,34!', 'cloth:8c8ca8', t=5, b=6); [S(q, 6, .5, .5) for q in ('~-30,2 -34,30 -14,64', '~-10,2 -8,36 4,74', '~14,2 18,36 10,72', '~32,2 34,30 22,60')]; [I(q, 1.2, 'cloth:b8b8d0') for q in ('~-20,4 -20,36 -4,70', '~24,4 26,34 16,64')]
    lock(1, (.10, .26, .33, .31, .25), (2.04, 1.88, 1.62, 1.36, 1.06), (.28, .36, .36, .38, .42), (.07, .11, .10, .09, .05), 5); lock(-1, (.08, .24, .33, .33), (2.04, 1.90, 1.68, 1.44), (.28, .35, .32, .32), (.07, .10, .08, .05), 4)
    # his collar: a bat's ear of a thing behind the head, brown hide in folds to a slate rim scalloped into three points, a stone in each; a tall crooked horn at either end
    R_ = lambda u, rx, z, d, n=13, a=1.0: ' '.join(f'{rx*x:.3f},{u:.3f},{z-d*(1-x*x):.3f}' for x in np.linspace(a, -a, n))
    with form(R_(2.36, .60, -.38, .10), R_(2.12, .56, -.38, .13), R_(1.84, .47, -.36, .14), R_(1.58, .35, -.31, .13), R_(1.34, .26, -.20, .10), thick=0.03, step=(10, 10), rise=.5, **CHE):
        up_ = '-50,34! -44,22 -36,6! -31,18 -24,24 -14,20 -5,8 0,0! 5,8 14,20 24,24 31,18 36,6! 44,22 50,34!'
        P(f'~{up_} 50,82! -50,82!', SLT, t=5, b=4); P('~-46,44! -34,34 -22,32! -12,28 0,22! 12,28 22,32! 34,34 46,44! 46,83! -46,83!', 'leather:3c2a1c', t=6, b=6); [Z(q, 1.5, 6) for q in ('~-34,40 -14,36 -12,58 -26,62', '~34,40 14,36 12,58 26,62')]; [S(q, 7, .55, .5) for q in two('~6,30 8,54 6,78', '~18,36 18,56 12,78', '~30,40 28,58 20,78', '~41,48 36,62 26,80')]; [P(q, 'leather:3c4420', t=6.2, b=8) for q in two('~10,34 24,36 28,48 14,52')]
        edge('~-46,44 -34,34 -22,32 -12,28 0,22 12,28 22,32 34,34 46,44', 2, D(SLT, 1.4)); [I(q, 1.5, 'cloth:7478a0') for q in two('~2,3 7,10 15,22 24,26 31,20 36,9', '~37,10 44,24 49,35')]; [S(q, 4, .6, .5) for q in two('~4,12 8,22', '~28,24 26,31', '~38,20 40,32')]; [(O(x, y, 4.2, 'black:14141c', ry=5.4), O(x, y, 3.2, GEM, ry=4.4), O(x, y - 1, 1.3, 'glow:c8fff4', ry=2)) for x, y in ((0, 13), (36, 20), (-36, 20))]
    for s in (1, -1):
        horn(f'{s*.27},1.36,-.16 {s*.42},1.66,-.24 {s*.58},1.90,-.31 {s*.72},2.16,-.33 {s*.80},2.42,-.32 {s*.70},2.62,-.30', [.05, .05, .048, .06, .07, .004], 'horn:3c4054', slot='chest', on='chest', both=False, sides=6, rings=9, flat=.6)
        horn(f'{s*.775},2.24,-.285 {s*.805},2.33,-.27 {s*.795},2.42,-.275', [.012, .042, .012], GEM, slot='chest', on='chest', both=False, sides=6, rings=4); horn(f'{s*.68},2.10,-.33 {s*.80},2.16,-.34 {s*.88},2.12,-.34', [.05, .03, .003], 'horn:4c4c64', slot='chest', on='chest', both=False, sides=5, rings=3)
        halo(f'{s*.80},2.33,-.25', .10, '30e8d0', slot='chest', on='chest', both=False, alpha=.4)
    with helm(off=0.02, tight=True, thick=0.012, bulge=lambda x, y: NOSE(x, y) + .035 * np.exp(-(x / 60) ** 2 - ((y - 200) / 20) ** 2)):   # a green mask of long teeth under his nose, tied behind
        P2('~0,158! 34,164 80,152 120,146! 200,140 304,140! 304,150! 200,152 122,162! 92,196 54,222! 0,232!', 'leather:1c2c24', t=3, b=2); P2('~0,156! 18,162! 40,162 76,150! 116,144! 116,156! 78,164 40,176 0,172!', 'gold:4c7c34', t=6, b=3); edge('~-112,148 -76,154 -40,166 -18,166 0,161 18,166 40,166 76,154 112,148', 2, 'gold:9cac58'); [P2(q, 'bone:b8c4a8', t=8, b=3) for q in ('~4,172! 14,173! 12,196 7,214!', '~20,174! 30,173! 26,192 18,208!', '~36,172! 45,169! 38,186 30,200!', '~52,167! 60,164! 52,178 44,190!')]; [I2(q, 1.6, 'black:0c140c') for q in ('~17,175 15,204', '~33,174 26,200', '~48,170 40,192')]; [stone(x, 162, 4, 4, 9) for x in (0,)]
    with form('0.13,1.43,0.32 0,1.44,0.38 -0.13,1.43,0.32', '0.14,1.29,0.22 0,1.28,0.31 -0.14,1.29,0.22', '0.06,1.14,0.20 0,1.12,0.24 -0.06,1.14,0.20', thick=0.03, step=(10, 10), **CHE): stone(0, 38, 26, 37, 5)   # the great stone at his throat
    halo('0,1.29,0.36', .11, '30e8d0', slot='chest', on='chest', both=False, alpha=.3)
    # his shoulders: flat broad wings, three gilt-edged lames of black shell, each ending in a hook, a stone set in a gold claw at the neck end before and behind
    TI = (8, 0)
    for i, (o, u, w) in enumerate(((0.0, 0.0, 1.0), (.05, -.10, .96))):
        with form(*tilt((ar(.20, 1.32 + u, 1.16 + u, .24 * w, 0, sq=.5, n=9), ar(.36 + o, 1.36 + u, 1.18 + u, .28 * w, 0, sq=.45, n=9), ar(.58 + o, 1.38 + u, 1.24 + u, .26 * w, 0, sq=.5, n=9), ar(.78 + o, 1.38 + u, 1.30 + u, .16 * w, 0, sq=.6, n=9)), *TI), thick=.035, step=(14, 14), **SHO):
            P('-50,0! 50,0! 50,70! 30,78! 0,82! -30,78! -50,70!', D(GD, .8), t=5, b=4); P('-43,0! 43,0! 42,70! 0,76! -42,70!', 'steel:283234', t=6, b=5); [S(q, 7, .5, .7) for q in ('~-26,10 -20,34 -28,60', '~26,10 20,34 28,60', '~0,20 0,60')]; [I(q, 1.6, 'steel:406058') for q in ('~-14,12 -8,36 -16,60', '~14,12 8,36 16,60')]; scr(-36, 4, 36, 64, 'steel:344040', 26, i + 2); [edge(f'{s*44},2 {s*43},70', 2, HG) for s in (1, -1)]; [I(f'{s*x},{y} {s*(x+5)},{y+5}', 1.2, D(GD, .45)) for s in (1, -1) for x, y in ((45, 12), (45, 30), (45, 50))]; O(0, 14, 5, D(GD, .7)); O(0, 14, 3.4, GEM) if i == 0 else None
        for z in (.20, -.20): horn(sho(f'{.62+o},{1.31+u},{z*1.1} {.80+o},{1.34+u},{z} {.95+o},{1.42+u},{z*.8} {.96+o},{1.54+u},{z*.7}', *TI), [.045, .04, .03, .003], 'bronze:5c4830', slot='shoulders', on='pad', sides=6, rings=5)
    for z in (1, -1):
        horn(sho(f'.24,1.10,{z*.30} .25,1.22,{z*.325} .27,1.34,{z*.29}', *TI), [.05, .095, .035], GD, slot='shoulders', on='pad', sides=6, rings=4, flat=.6); horn(sho(f'.245,1.14,{z*.335} .255,1.22,{z*.365} .265,1.30,{z*.335}', *TI), [.008, .058, .008], GEM, slot='shoulders', on='pad', sides=6, rings=3); halo(sho(f'.25,1.22,{z*.38}', *TI), .12, '30e8d0', slot='shoulders', on='pad', alpha=.4)
    with chest():
        bust(SKN); [L3(q, 2.8, GD) for q in two('~56,6 50,22 40,36 28,40 26,52 16,62', '~42,34 48,46 38,54', '~66,4 62,20 52,32', '~27,44 18,46 14,38')]; [P2(q, HG, t=5, b=2) for q in ('~24,48! 30,54! 18,66!', '~46,42! 50,48! 44,54!')]
        for i, y in enumerate((72, 80, 88)): P(f'~-203,{y+2}! -100,{y-2} 0,{y+3} 100,{y-2} 203,{y+2}! 203,{y+11}! 100,{y+8} 0,{y+12} -100,{y+8} -203,{y+11}!', D('cloth:7c7468', (1, .85, .95)[i]), t=4 + i % 2, b=3); S(f'~-100,{y+4} 0,{y+8} 100,{y+4}', 4, .5, .5)
        X('torso', 97, 126, TE, t=5, b=3); [S(f'~{x},100 {x*.9:.0f},124', 6, .5, .5) for x in range(-190, 200, 17)]
        P2('~88,-4! 200,-4! 200,122! 150,122! 128,80 104,60 90,40', BR, t=5, b=4); [S2(q, 9) for q in ('~110,10 130,60 156,110', '~150,6 166,60 176,110')]
    for s in (1, -1):   # (the teal leaves flaring out above his belt)
        with form(f'{s*.05},1.00,.36 {s*.16},1.04,.36 {s*.29},1.02,.31 {s*.40},.96,.17', f'{s*.03},.92,.30 {s*.13},.93,.29 {s*.235},.92,.25 {s*.29},.90,.12', f'{s*.01},.82,.255 {s*.10},.82,.25 {s*.19},.82,.215 {s*.235},.82,.10', thick=.02, step=(16, 15), **CHE): f = (lambda q: q); P('~-50,4! -34,10 -22,-2! -6,8 8,0! 24,8 36,2! 50,14! 50,82! -50,82!', TE, t=4, b=3); [S(f'~{x},{8} {x*.95:.0f},44 {x*.9:.0f},80', 6, .55, .6) for x in (-36, -20, -4, 12, 28, 42)]; I('~-49,7 -34,13 -22,2 -6,12 8,4 24,12 36,6 49,17', 1.8, 'cloth:648c90'); Z('-50,0 50,0 50,20 -50,20', 1.3, 6); [I(q, 1.4, 'cloth:16282c') for q in ('-22,0 -20,14', '24,8 22,20')]
    neck(SKN); cap(SKN)
    with gown(off=0.012, flare=[(0, .012), (40, .034), (48, .04), (52, 0), (115, 0)]):
        arm(SKN); P('~-74,-5! 74,-5! 74,40! 60,50! 48,42! 37,56! 24,44! 10,50! -6,40! -26,46! -44,38! -74,42!', BR, t=5, b=4); [S(q, 9, .5, .5) for q in ('~4,4 14,24 6,44', '~37,6 40,28 36,50', '~66,4 58,24 64,44', '~-30,4 -24,22 -34,40', '~-60,4 -52,22 -62,38')]; [L3(q, 2, GD) for q in ('~14,6 28,16 26,30 37,38', '~60,6 46,16 48,30 37,38', '~30,14 37,22 44,14')]
    with bracers(off=0.018):
        X('fore', 60, 110, 'cloth:6c6460', t=2, b=1); [(P(f'~-74,{y+k}! -30,{y-k} 20,{y+k} 74,{y-k}! 74,{y+9-k}! 20,{y+9+k} -30,{y+9-k} -74,{y+9+k}!', D('cloth:88807a', c), t=4 + i % 2, b=3), I(f'~-74,{y+8+k} -30,{y+8-k} 20,{y+8+k} 74,{y+8-k}', 1.1, 'cloth:38302e')) for i, (y, k, c) in enumerate(((60, 3, 1), (67, -3, .8), (75, 4, .95), (83, -3, .8), (91, 3, .9), (100, -2, .7)))]; [P(q, 'cloth:948c84', t=7, b=2) for q in ('~14,66! 30,62! 62,84! 58,92!',)]
    with gloves(off=0.013):
        X('hand', 102, 173, SKN, t=1); _fingers(D(SKN, .3), 134, 1.6); [(P(q, D('cloth:4c4442', c), t=4, b=3)) for q, c in (('~-74,103! 74,101! 74,112! -74,114!', 1), ('~-74,116! 0,112 30,122 74,114! 74,125! 34,132 0,122 -74,126!', .85), ('~2,130! 40,112 72,128! 72,136! 40,122 4,138!', 1.1))]; [S(q, 4) for q in ('~-60,108 0,107 60,108', '~-60,121 0,117 34,127 70,120')]; [P(f'~{x-5},160! {x},156 {x+5},160! {x+4},173! {x-4},173!', 'horn:2c2020', t=3, b=2) for x in (2, 25, 48, 70)]
    with belt(off=0.06):
        X('belt', 106, 135, 'leather:281c24', t=4, b=3); [g_(f'-200,{y} 200,{y}', 5) for y in (108.5, 133)]; g2('~100,121 66,118 48,110 20,106', '~100,121 66,124 48,131 20,136', '~190,121 150,115 120,121 150,127 190,121', w=3)
    with form('0.11,.92,.225 0,.95,.28 -0.11,.92,.225', '0.13,.80,.215 0,.80,.315 -0.13,.80,.215', '0.09,.64,.225 0,.60,.28 -0.09,.64,.225', slot='waist', on='chest', both=False, thick=.04, step=(10, 10)): stone(0, 38, 30, 38, 5)
    halo('0,.80,.335', .13, '30e8d0', slot='waist', on='chest', both=False, alpha=.3)
    def fringe_():
        P('~-50,-3! 50,-3! 50,70! 40,74 22,72! 8,66 0,58! -8,66 -22,72! -40,74 -50,70!', BR, t=5, b=3); hangs(ALLX, 16, 64, 6, .55, .45); [S(q, 6, .4, .45) for q in ('~-26,10 0,22 26,10', '~-20,22 0,34 20,22')]; [L3(q, 2.4, 'cloth:54546c') for q in two('~50,68 40,72 22,70 8,64 0,56', '~48,20 48,68')]
    cloak(lambda: (P('~-54,14! -50,12! -50,70! ' + ' '.join(f'{x},{(82 if i%2 else 76)-(x*7%4)}!' for i, x in enumerate(range(-50, 51, 4))) + ' 50,12! 54,14!', SLT, t=3, b=2), [I(f'{x},73 {x+1},80', .9, 'cloth:1c1c26') for x in range(-46, 48, 5)], fringe_()), w=(.17, .27, .32, .37), up=(1.34, 1.04, .72, .40), z=(-.29, -.37, -.42, -.50), step=(9, 14))
    with form('0.20,1.30,-.24 .1,1.29,-.325 0,1.28,-.345 -.1,1.29,-.325 -.20,1.30,-.24', '0.21,1.21,-.27 .1,1.17,-.36 0,1.15,-.38 -.1,1.17,-.36 -.21,1.21,-.27', thick=.03, step=(13, 18), **CHE): P('~-50,-2! 50,-2! 48,60 24,78 0,82 -24,78 -48,60', 'copper:6c4428', t=6, b=5); I('~-46,40 -22,58 0,62 22,58 46,40', 2, 'bone:b49878'); [I(f'{x},{66-abs(x)*.3:.0f} {x},{78-abs(x)*.34:.0f}', 1.2, 'black:241408') for x in range(-40, 44, 10)]
    with kilt(wide=0.085, fold=0.035):   # brown underskirt banded at the hem, slate strips over it, teal drapes gathered to the belt in gold, a long pointed panel down the middle
        X('skirt', -4, 134, BR, t=2, to='cloth:241812', way='v'); [S2(f'~{x*.94:.0f},30 {x*.98:.0f},80 {x},118', 9, .5, .5) for x in (8, 80, 96, 112, 130, 148, 166, 184)]; [(X('skirt', y, y + 4, 'cloth:343848', t=4, b=2), I(f'-200,{y+.8} 200,{y+.8}', 1, 'cloth:5c6078')) for y in (115, 122)]; X('skirt', 129, 134, 'cloth:18242c', t=3, b=2)
        P2('~12,50! 52,40! 60,134! 24,134! 18,90', DT, t=5, b=4); [S2(q, 8) for q in ('~32,60 38,100 40,128', '~46,60 50,100 52,128')]; Z2('~26,104 56,104 58,132 28,132', 1.5, 8); g2('~14,60 19,90 25,134', w=3.4, m=OG); g2('~52,44 60,134', w=2.6)
        P('~-44,24! 0,-4! 44,24! 42,54 26,82 0,104! -26,82 -42,54', 'cloth:3c3c48', t=7, b=4); P('~-12,0! 12,0! 20,30 10,52 18,78 0,100! -18,78 -10,52 -20,30', TE, t=8, b=4); Z('~-8,40 8,40 12,92 -12,92', 1.3, 6); [L3(q, 2.4, GD) for q in two('~15,28 26,38 24,54 12,62', '~28,34 34,48 26,62 14,70', '~38,44 30,52 34,62')]; [L3(q, 2.8, OG) for q in two('~19,32 11,52 19,78', '~13,24 6,34 0,42', '~8,50 0,60')]; g2('~43,30 42,54 26,82 0,105', w=4, m='gold:948c4c'); [stone(0, y, w, h, 11) for y, w, h in ((28, 5, 7), (54, 5, 8), (87, 7, 10))]
        P2('~0,-4! 106,-4! 200,-4! 200,86! 180,70 150,54 118,50! 86,60 62,54! 40,34 18,14', TE, t=9, b=5, to=SLT, way='h') if 0 else P2('~0,-4! 200,-4! 200,86! 180,68 150,52 118,46! 90,56 64,52! 40,34 16,14', SLT, t=9, b=5); P2('~4,-4! 126,-4! 122,44 90,55 63,51 40,32 16,12!', 'cloth:2c5660', t=9.4, b=12)
        [S2(q, 7, .5, .6) for q in ('~10,2 40,20 66,42', '~20,-2 50,12 84,34', '~40,-4 70,6 100,18', '~124,4 130,24 126,44', '~150,0 156,26 160,50', '~178,0 180,34 186,64')]; g2('~2,0 16,15 40,35 64,53 90,57 118,47 150,53 180,69 200,87', w=4.6, m=OG); g2('~4,0 30,10 60,16 96,14 120,18', w=3.2, m='gold:948c4c'); [g_(q, 4, 'copper:8c5c30') for q in two('~150,54 180,70 200,88 192,78')]; [P2('~190,80! 200,88! 200,112!', 'copper:8c5c30', t=9, b=3)]
    with boots(off=0.02): X('boot', 60, 157, 'leather:30262c', t=2); [S(q, 8, 0.45, 0.5) for q in ('~-40,112 0,106 40,112', '~-34,124 0,119 34,124')]; [P(q, 'glow:28b8ac', t=5, b=2) for q in ('~-12,102! 0,96 12,102! 0,112!',)]; g_('~-16,102 0,94 16,102 0,114 -16,102', 2.4); toe('leather:3a2e34', 134, 3)

# ── Julianne: a gown of blue silk high under the breast, cream at the bosom, lilac sleeves, a crimson sash tied before ──────────────────────────────────
with suit('cloth931', 'mage'):
    SKN, BL_, LI, PK, CRM, SA = 'linen:d8a47c', 'cloth:34327c', 'cloth:6c6084', 'cloth:b8a4b4', 'cloth:d8d4cc', 'cloth:8c1c34'; DB = 'cloth:1c2050'
    with chest(bulge=lambda x, y: .045 * np.exp(-((np.abs(x) - 30) / 18) ** 2 - ((y - 42) / 15) ** 2)):
        X('torso', -4, 126, BL_, t=2); X('torso', -5, 66, LI, t=2.5, b=2); P('~-18,-5! 18,-5! 10,28 3,58! 0,62! -3,58! -10,28', SKN, t=3, b=1); S('~0,30 0,58', 4, .45, .1); [Z(q, .82, 4) for q in ('~4,34 10,30 4,58', '~-4,34 -10,30 -4,58')]; [S2(q, 5, .18, .2) for q in ('~4,10 10,6 17,4',)]
        P2('~18,-5! 32,-5! 46,14 60,32 60,50 40,62 16,62 1,60! 9,30', CRM, t=6, b=5); [S2(q, 7, .35, .3) for q in ('~14,54 34,58 54,48', '~24,4 30,18 42,28', '~10,40 14,50 26,56')]; Z2('~22,24 44,26 48,44 24,46', 1.18, 7); Z2('~16,54 50,54 50,62 16,62', .75, 4); I2('~18,-4 10,28 2,58', 1.8, D(CRM, .65)); I2('~32,-4 47,14 61,32 61,50 42,62', 1.8, D(CRM, .55))
        [S2(q, 9, .4, .45) for q in ('~80,8 90,30 84,56', '~196,16 160,30 130,24', '~196,34 164,44 128,36', '~150,10 140,34 146,58', '~176,46 160,58')]; Z2('~140,8 186,8 180,50 150,54', .82, 10); [Z(q, .75, 6) for q in ('200,10 176,14 190,56 200,56', '-200,10 -176,14 -190,56 -200,56')]
        X('torso', 63, 70, D(BL_, 1.7), t=4, b=3); [S2(f'~{x},64 {x+2},69', 3) for x in range(10, 200, 12)]; X('torso', 69, 84, SA, t=6, b=4); [S(f'~-200,{y} -60,{y+2} 0,{y-1} 60,{y+2} 200,{y}', 4, .5, .5) for y in (73, 78)]
        [S2(q, 7, .4, .5) for q in ('~20,96 40,104 70,98', '~12,88 16,108 14,126', '~40,90 44,112 40,126', '~70,90 72,110', '~120,92 124,124', '~150,92 152,124', '~176,90 174,124')]; Z2('~20,92 60,92 56,120 24,120', 1.25, 9); [P(q, DB, t=3, b=3) for q in bk('~-14,84! 14,84! 12,126! -12,126!')]; [S(q, 5) for x in (-8, 0.1, 8) for q in bk(f'~{x},86 {x},126')]
    with collar(lean=0.02, root=6): P('~200,-12! 60,-10! 40,2! 40,10! 200,10!', D(CRM, 1.05), t=4, b=2); P('~-200,-12! -60,-10! -40,2! -40,10! -200,10!', D(CRM, 1.05), t=4, b=2)
    with gown(off=0.012, flare=[(0, .006), (50, .008), (110, 0)]):
        X('gown', -4, 113, PK, t=2, b=1); P('~-74,-5! 74,-5! 74,40! 58,46 37,62! 16,46 -10,38 -40,48 -74,40!', LI, t=3, b=2); [S(q, 8, .22, .3) for q in ('~4,8 37,20 70,8', '~6,22 37,34 68,22', '~-60,10 -36,18 -8,10', '~-60,26 -36,34 -8,26', '~14,70 37,78 60,70', '~8,86 34,92 62,86', '~-60,64 -36,72 -8,64', '~-60,84 -34,90 -8,84')]; Z('~20,60 54,60 52,96 22,96', 1.15, 8); X('gown', 92, 103, 'cloth:f0ecec', t=5, b=3); I('-73,93 73,93', 1.2, D(CRM, .7)); I('-73,101 73,101', 1, D(CRM, .75))
    palms(SKN)
    with robe(wide=0.06, fold=0.04, off=0.004):
        X('skirt', -4, 134, BL_, t=2, to=DB, way='v'); [S2(f'~{x*.86:.0f},4 {x*.95:.0f},66 {x},132', w, .32, .5) for x, w in ((8, 7), (17, 5), (28, 8), (40, 6), (54, 8), (70, 7), (90, 9), (112, 8), (134, 8), (152, 7), (166, 7), (178, 6), (190, 7))]; Z2('~60,0 110,0 116,50 64,50', 1.3, 12); X('skirt', 129, 134, D(DB, .8), t=3, b=2); I('-200,129.5 200,129.5', 1.1, D(BL_, 1.3))
    # the sash's bow and its two long tails
    with form('0.13,1.005,.225 0,1.005,.265 -0.13,1.005,.225', '0.13,.93,.235 0,.93,.27 -0.13,.93,.235', thick=.03, step=(9, 9), **CHE): P('~-8,16! -46,2! -50,40 -46,78! -8,62!', SA, t=6, b=5); P('~8,16! 46,2! 50,40 46,78! 8,62!', SA, t=6, b=5); [S(q, 7) for q in two('~10,36 26,30 42,20', '~10,46 26,52 42,60')]; P('~-10,12! 10,12! 12,68! -12,68!', D(SA, 1.2), t=9, b=5)
    for s in (1, -1):
        with form(*[' '.join(f'{s*(c+d):.3f},{u:.3f},{z:.3f}' for d in (.035 * k, 0, -.035 * k)) for u, c, k, z in ((.96, .025, .8, .262), (.78, .05, 1, .272), (.60, .065, 1.15, .298), (.42, .10, 1.4, .322))], thick=.016, step=(14, 8), **CHE): P('~-50,-2! 50,-2! 50,72! 0,82! -50,70!' if s > 0 else '~-50,-2! 50,-2! 50,70! 0,82! -50,72!', SA, t=4, b=3, to='cloth:5c1428', way='v'); [S(f'~{x},4 {x*1.1:.0f},40 {x},72', 8, .5, .6) for x in (-22, 18)]; [I(f'{x*46},0 {x*46},70', 2, D(SA, 1.35)) for x in (1, -1)]
    with boots(off=0.018):   # sandals: bare toes between dark straps on a tan sole
        X('boot', 84, 157, SKN, t=1, b=.5); [(S(f'~{x},138 {x},155', 5, .5, .3)) for x in (-26, -9, 9, 26)]; [P(q, 'leather:241814', t=4, b=3) for q in ('~-50,118! 0,110 50,118! 50,128! 0,122 -50,128!', '~-60,136! -30,132! -36,140! -60,146!', '~60,136! 30,132! 36,140! 60,146!')]; X('boot', 100, 105, 'leather:3c2414', t=3, b=2); X('boot', 149, 157, 'leather:a86c2c', t=5, b=2); I('-66,150 66,150', 1.4, 'leather:d89848')
