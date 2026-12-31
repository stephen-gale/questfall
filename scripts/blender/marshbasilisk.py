# Outland's basilisk (WoW's `basilisk` of Zangarmarsh, Terokkar, Blade's Edge and Netherstorm: Ironspine Gazer, Dampscale Basilisk, Scalded Basilisk, Marshrock
# Threshalisk): long and flat with its belly on the ground, no shell and no crystals. A mane of ragged dark spines like torn bark from its brow to the tail's tip,
# highest over the shoulders; bright hide bulging over six squat legs, each shoulder thorned, dark clawed feet; a blue plated belly; a small blunt head slung low with
# three pale eyes, a dark beard of thorns curling up round the jaw and a blue fan at each cheek.
# Its bones, tools and moves are basilisk.py's: that script is run up to its geometry, this one's own put in, then the rest of it run.
#
#   python scripts/blender/marshbasilisk.py <Spider.glb> <out dir>
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'basilisk.py')).read().replace("KEY = 'basilisk'", "KEY = 'marshbasilisk'")
_a, _b = _src.index('# ---- The trunk: from the neck'), _src.index('parts = [body.build()')
_c, _d = _src.index("for vname in ('variant-a'"), _src.index("P = PALETTES['main']")
exec(compile(_src[:_c] + _src[_d:_a], 'basilisk.py (tools)', 'exec'))

# ---- Its own paint: green over blue, the mane near-black and streaked like bark ----
G = dict(hd=rgb(16, 70, 34), h=rgb(34, 118, 54), hl=rgb(92, 186, 88), bd=rgb(16, 62, 92), b=rgb(38, 136, 172), bl=rgb(110, 206, 224),
         md=rgb(18, 14, 8), m=rgb(70, 62, 34), ml=rgb(158, 146, 84), fd=rgb(22, 18, 22), f=rgb(74, 66, 78))
_rng = np.random.default_rng(5)
_n = lambda a=0.06: blotch(SH, SW, _rng, cells=(9, 18), amt=a)[..., None]
def _top(u): return 1 - np.abs(u - 0.5) * 2
def m_hide(u, v):   # (u: round from the belly to the spine)
    t = _top(u); pores = 0.5 + 0.5 * np.sin(u * 130 + np.sin(v * 60) * 1.6) * np.sin(v * 170 + np.sin(u * 50) * 1.6)
    c = mix(G['bd'], G['b'], ss(0.0, 0.3, t)); plate = ss(0.0, 0.12, 0.5 - np.abs((v * 11) % 1 - 0.5))
    c = c * (0.6 + 0.4 * plate); c = mix(c, G['bl'], 0.25 * ss(0.5, 1.0, (v * 11) % 1) * ss(0.5, 0.2, t))
    g = mix(G['hd'], G['h'], ss(0.44, 0.62, t)); g = mix(g, G['hl'], 0.4 * ss(0.6, 0.8, t)); g = g * (0.86 + 0.14 * pores)
    return mix(c, g, ss(0.42, 0.56, t)) * _n()
def m_lump(u, v):   # (a shoulder: lit on its top, dark round its foot)
    pores = 0.5 + 0.5 * np.sin(u * 90 + np.sin(v * 30)) * np.sin(v * 110 + np.sin(u * 24))
    c = mix(G['hd'] * 0.8, G['h'], ss(0.1, 0.5, v)); c = mix(c, G['hl'], 0.6 * ss(0.55, 0.95, v)); return c * (0.86 + 0.14 * pores) * _n()
def m_bark(u, v):
    s = 0.5 + 0.5 * np.sin(u * 60 + np.sin(v * 9) * 2.0); c = mix(G['md'], G['m'], ss(0.0, 0.9, v) * (0.45 + 0.55 * s)); return mix(c, G['ml'], ss(0.72, 1.0, v) * (0.3 + 0.7 * s) * 0.8) * _n()
paint(S_HIDE, m_hide); paint(S_HEAD, m_hide); paint(S_JAW, m_bark); paint(S_LEG, m_lump); paint(S_SHELL, m_bark)
paint(S_BELLY, lambda u, v: mix(G['fd'], G['f'], ss(0.1, 1.0, v)) * _n(0.1))
paint(S_CLAW, lambda u, v: mix(rgb(40, 34, 34), rgb(12, 10, 10), v))
paint(S_FIN, lambda u, v: mix(G['bd'], G['bl'], ss(0.2, 1, v)) * (0.75 + 0.25 * ss(0.1, 0.3, np.abs((u * 3) % 1 - 0.5))))
img.pixels[:] = px.ravel(); img.save(); img.pack()
for i_ in ('Base Color', 'Emission Color'): gb.inputs[i_].default_value = (1.0, 0.93, 0.62, 1)

# ---- The trunk: long, low, its belly on the ground, tapering from the hips to a whip of a tail ----
ty = [-1.3, -1.08, -0.8, -0.4, 0.05, 0.5, 0.95, 1.4, 1.9, 2.45, 3.0, 3.45, 3.8]
tz = [0.5, 0.52, 0.56, 0.6, 0.6, 0.6, 0.6, 0.58, 0.5, 0.38, 0.26, 0.16, 0.12]
trx = [0.3, 0.4, 0.52, 0.6, 0.62, 0.62, 0.58, 0.44, 0.32, 0.22, 0.14, 0.07, 0.0]
tup = [0.24, 0.32, 0.4, 0.42, 0.4, 0.4, 0.36, 0.3, 0.23, 0.17, 0.11, 0.06, 0.0]
tdn = [0.3, 0.36, 0.42, 0.45, 0.44, 0.45, 0.42, 0.34, 0.26, 0.18, 0.11, 0.05, 0.0]
sweep(body, S_HIDE, [V(0, y, z) for y, z in zip(ty, tz)], trx, tup, tdn, [trunk_w(y) for y in ty], sides=14)
at = lambda y, r: float(np.interp(y, ty, r))

# ---- The mane: a dark saddle down the spine, humped over the shoulders, and row on row of torn spines laid back over one another ----
hump = lambda y: float(np.interp(y, (-1.45, -1.0, -0.55, 0.0, 0.6, 1.4, 3.6), (0.1, 0.34, 0.42, 0.24, 0.17, 0.13, 0.03)))
my = [-1.42, -1.15, -0.8, -0.45, 0.0, 0.5, 1.0, 1.6, 2.3, 3.0, 3.6]
sweep(shell, S_SHELL, [V(0, y, at(y, tz) + at(y, tup) * 0.7) for y in my], [max(0.03, at(y, trx) * 0.66) for y in my], [at(y, tup) * 0.3 + hump(y) * 0.72 for y in my],
      [0.05] * len(my), [trunk_w(y) for y in my], sides=10)
def blade(part, root, D, L, w, bones, wide, bend=0.0, sw=S_SHELL, t=0.3):
    """A flat torn spine from `root` along D, `wide` the way its broad side runs, arching up by `bend`."""
    D = D.normalized(); N = D.cross(wide).normalized(); N = N if N.z >= 0 else -N
    pts = [root + D * (L * s) + N * (bend * L * s * s) for s in (0, 0.4, 0.75, 1.0)]
    sweep(part, sw, pts, [w * 0.8, w, w * 0.6, 0], [w * t * q for q in (1, 1, 0.7, 0)], [w * t * q for q in (1, 1, 0.7, 0)], bones, up=N, sides=5)
rng = np.random.default_rng(3); y = -1.42; row = 0
while y < 3.5:
    h = hump(y); rx = at(y, trx) * 0.66; z0 = at(y, tz) + at(y, tup) * 0.7
    n = 5 if y < 1.3 else 3
    for i in range(n):
        a = math.radians((i - (n - 1) / 2) * (38 if n == 5 else 48) + (9 if row % 2 else -9)); top = math.cos(a)
        L = (0.24 + 0.95 * h) * (0.75 + 0.35 * rng.random()) * (1.05 if abs(a) < 0.5 else 0.8)
        root = V(math.sin(a) * rx * 0.95, y, z0 + top * (at(y, tup) * 0.3 + h * 0.62))
        blade(hard, root, V(math.sin(a) * 0.55, 1.0, 0.25 + 0.5 * top), L, 0.05 + 0.16 * h + 0.02, trunk_w(y), V(math.cos(a), 0, -math.sin(a)), bend=0.16)
    # the comb: one tall spine on the ridge of every row
    blade(hard, V(0, y, z0 + at(y, tup) * 0.3 + h * 0.6), V(0, 0.75, 1), 0.15 + 0.62 * h, 0.05 + 0.1 * h, trunk_w(y), V(0, 1, -0.75), t=0.3)
    # the ragged fringe hanging over the flank
    if y < 2.2:
        for sx in (-1, 1): blade(hard, V(sx * at(y, trx) * 0.62, y, at(y, tz) + at(y, tup) * 0.86), V(sx * 0.75, 0.6, -0.42), 0.2 + 0.06 * rng.random(), 0.075, trunk_w(y), V(0.1, 1, 0), t=0.25)
    y += 0.2 + (0.05 if y > 1.3 else 0); row += 1

# ---- The head: small and blunt, slung low between the shoulders; three eyes; thorns for a beard ----
hy = [-1.18, -1.36, -1.56, -1.74, -1.88, -1.95]
hz = [0.5, 0.5, 0.5, 0.48, 0.46, 0.45]
sweep(headp, S_HEAD, [V(0, y, z) for y, z in zip(hy, hz)], [0.32, 0.36, 0.34, 0.27, 0.17, 0.0], [0.26, 0.28, 0.25, 0.18, 0.1, 0.0], [0.1, 0.1, 0.1, 0.09, 0.07, 0.0], [lerp_w(NECK, SKULL, 0.5)] + [SKULL] * 5, sides=14)
jy = [-1.18, -1.4, -1.62, -1.8, -1.94]
sweep(headp, S_JAW, [V(0, y, 0.36) for y in jy], [0.31, 0.37, 0.36, 0.26, 0.0], [0.07, 0.07, 0.06, 0.05, 0.0], [0.17, 0.2, 0.19, 0.14, 0.0], [lerp_w(NECK, JAW, 0.6)] + [JAW] * 4, sides=12)
sweep(headp, S_MOUTH, [V(0, y, 0.41) for y in (-1.25, -1.5, -1.72, -1.86)], [0.28, 0.32, 0.26, 0.1], [0.04] * 4, [0.04] * 4, [lerp_w(SKULL, JAW, 0.5)] * 4, sides=8)
ball(eyes, S_HEAD, V(0, -1.62, 0.722), (0.06, 0.05, 0.035), SKULL, rings=5, sides=8)   # the third eye, in the brow
for sx in (-1, 1):
    ball(eyes, S_HEAD, V(sx * 0.235, -1.68, 0.585), (0.045, 0.062, 0.04), SKULL, rings=5, sides=8)
    tube(headp, S_HEAD, [V(sx * 0.08, -1.8, 0.62), V(sx * 0.2, -1.7, 0.66), V(sx * 0.3, -1.52, 0.68)], [0.045, 0.06, 0.05], SKULL, sides=8)   # a scowling brow
    for i, (yy, x, L) in enumerate(((-1.94, 0.05, 0.24), (-1.9, 0.15, 0.3), (-1.8, 0.25, 0.32), (-1.66, 0.33, 0.3), (-1.5, 0.36, 0.26), (-1.34, 0.35, 0.22))):   # the beard, curling forward and up
        spike(hard, V(sx * x, yy, 0.27), V(sx * (0.25 + 0.1 * i), -0.9 + 0.1 * i, -0.1), L, 0.055, JAW, bend=V(0, 0, 0.62), sw=S_SHELL, sides=5)
        spike(hard, V(sx * x * 0.9, yy + 0.02, 0.43), V(sx * 0.1, -0.2, -1), 0.09, 0.025, SKULL, sw=S_TOOTH, sides=4)
    for i in range(5):    # the fan at the cheek
        a = math.radians(-35 + 24 * i)
        blade(hard, V(sx * 0.33, -1.38, 0.5), V(sx * 0.75, 0.75 * math.cos(a), math.sin(a) + 0.15), 0.42 - 0.03 * abs(i - 2), 0.075, SKULL, V(0, -math.sin(a), math.cos(a)), sw=S_FIN, t=0.15)
    for yy, L in ((-1.6, 0.2), (-1.45, 0.28), (-1.3, 0.34)): blade(hard, V(sx * 0.16, yy, 0.72), V(sx * 0.3, 0.8, 0.8), L, 0.06, SKULL, V(1, 0, 0))   # brow thorns running up into the mane

# ---- Six squat legs: a great bulge of hide at the shoulder, a dark forearm, a flat foot of claws ----
J1 = {b.name: J(b.name) for b in rig.data.bones}
for leg in LEGSET:
    for side in 'LR':
        sx = 1 if side == 'L' else -1
        b1, b2, b3 = f'{leg}.{side}', f'{leg}2.{side}', f'{leg}3.{side}'
        hip, knee, ank = J1[b1], J1[b2], J1[b3]; tip = LEGM[(leg, side)] @ foot_of(leg, side); tip = V(tip.x * 0.74, hip.y * 0.95 + (tip.y - hip.y) * 0.55, 0)
        W1, W2, W3 = {b1: 1}, {b2: 1}, {b3: 1}
        c = V(sx * 0.58, hip.y * 0.95, 0.52)
        ball(legs, S_LEG, c, (0.33, 0.34, 0.42), lerp_w(BODY, W1, 0.45), rings=6, sides=10)
        ball(legs, S_LEG, c + V(sx * 0.14, 0, -0.14), (0.27, 0.28, 0.32), W1, rings=5, sides=9)
        el = c + V(sx * 0.22, 0.02, -0.2)
        tube(legs, S_BELLY, [el, el.lerp(tip, 0.6) + V(0, 0, 0.05), tip + V(0, 0, 0.1)], [0.2, 0.17, 0.15], [W2, lerp_w(W2, W3, 0.5), W3], sides=8, v0=1.0, v1=0.3)
        out = V(tip.x - hip.x, tip.y - hip.y, 0).normalized(); fwd = (out + V(0, -1.4, 0)).normalized(); sv = fwd.cross(V(0, 0, 1)).normalized()
        ball(legs, S_BELLY, tip + V(0, 0, 0.08) + fwd * 0.05, (0.2, 0.2, 0.09), W3, rings=4, sides=8)
        for k in (-1, 0, 1): spike(hard, tip + V(0, 0, 0.08) + fwd * 0.14 + sv * k * 0.12, fwd + sv * k * 0.45, 0.26, 0.065, W3, bend=V(0, 0, -0.18), sides=5)
        for k, (dy, L) in enumerate(((-0.1, 0.24), (0.1, 0.28))): blade(hard, c + V(sx * 0.2, dy, 0.26), V(sx * 0.8, 0.45, 0.75), L, 0.09, lerp_w(BODY, W1, 0.45), V(0.2, 1, 0))   # the shoulder's thorns
        spike(hard, el + V(sx * 0.12, 0.05, 0.0), V(sx * 0.6, 0.9, 0.5), 0.22, 0.06, W2, sides=5, sw=S_SHELL)
exec(compile(_src[_b:].replace('legs.build()', 'legs.build(subdiv=0)').replace('headp.build()', 'headp.build(subdiv=0)'), 'basilisk.py (moves)', 'exec'))
