# Rare elites that wear or carry what no other of their kind does, on their kind's own finished body (rarekit.py: the
# mob's GLB opened at rest, its atlas recoloured, new pieces set on it). The body itself is never reshaped.
#
#   emissary   Coilfang Emissary, on the Coilskar sorceress (nagacaster): a white and green striped top, long wrapped
#              sleeves, a gold crown band, a rust-red belly, a green horned staff.
#   brogaz     Bro'Gaz the Clanless, on the ogre mage: an orange robe over one shoulder hanging to the feet, a hood on his
#              second head, white and green plate at one shoulder, the forearms and the shins, a red mace.
#   margrom    Speaker Mar'grom: the same on grey-blue skin, with a gold-leaved staff round a violet crystal.
#   skarr      Skarr the Unbreakable, on the warlord ogre (rareogre): dark rounded shoulders rimmed in red, breast discs
#              on chains, fur at wrist and knee under red straps, a spiked mace.
#   jerrikar   Ambassador Jerrikar, on the satyr: a curved blue steel sword.
#   okrek      Okrek, on the arakkoa mage: a crown of teal plates marked with pale eyes, a teal mantle, a green gown over
#              magenta feathers, a horned staff across the back.
#   firebird   Greater Firebird, on the vulture: black leading edges and quill tips, a white ruff, two long striped plumes.
#   kraator    Kraator, on the infernal: fires at the shoulders, elbows, hips and knees, molten hands and feet.
#   behemoth   The Behemoth, on the dire troll: stone-pale skin mottled teal, a teal-daubed face, bronze and brown straps
#              and collar, tusks hanging to the chest.
#   sludge, meshlok   the Sludge Beast and Meshlok the Harvester, on the bog beast: a shaggy mantle of moss over limbs of
#              bare wood, rust-red with orange blooms, or pale blue-green.
#   verek      Verek, on the plaguehound: bright red, a mane of flame from ears to back, dark legs.
#   fulgorge   Fulgorge, on the jormungar: rust and tan rings under a back, jaws and spines of crimson.
#   nuramoc    Nuramoc, on the chimaera: violet from head to foot, dark teal plates along the necks, legs and wings.
#   lochcroc   Large Loch Crocolisk, on the crocolisk: a green back barred dark, orange sides and legs, a webbed crest.
#   rippa      Rippa, on the frenzy: a bright turquoise head and spines, a deep blue back over a cream belly, orange at the
#              fins' edges and gills.
#
#   python scripts/blender/rareparts.py <dir with the hosts' glb> <out dir> <form>
# writes <out>/<form>.glb (every clip), .blend and _kit.png. (Pictures: warcraft.wiki.gg, each by its own name.)
import colorsys, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
import numpy as np
import rarekit as R
from gnollkit import V
B, K = R.B, R.K
BOTH = (1, -1)
SIDE = {1: '.l', -1: '.r'}


def tone(c):
    """A ramp round one colour: its shade, itself, its light."""
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)); h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return [''.join(f'{round(x * 255):02x}' for x in colorsys.hsv_to_rgb(h, min(1, s * a), min(1, v * q))) for a, q in ((1.15, .28), (1.05, .72), (1, 1.0), (.75, 1.25))]



def cloth(sw, want, uv, off=.03, planes=(), bones=None, light=.16):
    """Clothes cut from the body's own skin: the faces want(point) takes, trimmed clean by `planes` ((point, way): what
    lies that way stays), stood `off` the skin, their edges turned in to it. uv(point): 0..1 across and up its swatch."""
    for o in list(R.mob):
        bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world; mi = mw.inverted(); ws = R.weights(o); bm.verts.ensure_lookup_table()
        def bone(f):
            t = {}
            for v in f.verts:
                for b, x in ws[v.index].items(): t[b] = t.get(b, 0) + x
            return max(t, key=t.get) if t else ''
        gone = [f for f in bm.faces if (bones and bone(f) not in bones) or not want(mw @ f.calc_center_median())]
        bmesh.ops.delete(bm, geom=gone, context='FACES')
        for p, n in planes:
            if bm.faces: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=mi @ V(*p), plane_no=mi.to_3x3() @ V(*n), clear_inner=True)
        if not bm.faces: bm.free(); continue
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4 / mw.median_scale); bm.normal_update()
        for v in bm.verts: v.co = mi @ (mw @ v.co + (mw.to_3x3() @ v.normal).normalized() * (off * .15 if v.is_boundary else off))
        lay = bm.loops.layers.uv.verify()
        for f in bm.faces:
            f.material_index = 0; f.smooth = True
            for l in f.loops: a, b = uv(mw @ l.vert.co); l[lay].uv = K.swatch_uv(R.swatches[sw], min(1, max(0, a)), min(1, max(0, b)))
        n = o.copy(); n.data = o.data.copy(); n.name = f'{R.name}_{sw}_cloth'; bpy.context.scene.collection.objects.link(n)
        bm.to_mesh(n.data); bm.free(); n.data.validate(); n.data.materials.clear(); n.data.materials.append(R.part(sw).mat)
        # Cut from the full body's fine mesh, it needs a third of it at most.
        if len(n.data.polygons) > 60:
            d = n.modifiers.new('Light', 'DECIMATE'); d.ratio = max(light, 60 / len(n.data.polygons)); bpy.context.view_layer.objects.active = n; bpy.ops.object.modifier_move_to_index(modifier='Light', index=0); bpy.ops.object.modifier_apply(modifier='Light')


def split(part, bones):
    """What hangs on these bones as a piece of its own, to be coated by itself (R.coat(..., only=[part]))."""
    for o in list(R.mob):
        ws = R.weights(o); mine = lambda p: sum(sum(ws[v].get(b, 0) for b in bones) for v in p.vertices) > .5 * len(p.vertices); take = {p.index for p in o.data.polygons if mine(p)}
        if not take: continue
        n = o.copy(); n.data = o.data.copy(); n.name = f'{o.name}_{part}'; bpy.context.scene.collection.objects.link(n); R.mob.append(n)
        for ob, keep in ((n, True), (o, False)):
            bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if (f.index in take) != keep], context='FACES'); bm.to_mesh(ob.data); bm.free()


def dome(sw, c, r, lo, w, wide=1.12, tall=.72, m=14, n=3):
    """A round shell over a shoulder, `lo` radians down from its crown."""
    vs, fs, uv = [], [], []
    for i in range(m):
        for j in range(n + 1): th = lo * j / n; a = 2 * math.pi * i / m; vs.append(V(*c) + V(math.sin(th) * math.cos(a) * r * wide, math.sin(th) * math.sin(a) * r, math.cos(th) * r * tall))
    for i in range(m):
        for j in range(n): i2 = (i + 1) % m; k = n + 1; fs.append((i * k + j, i2 * k + j, i2 * k + j + 1, i * k + j + 1)); uv.append([K.swatch_uv(R.swatches[sw], .5, 1 - y / n) for y in (j, j, j + 1, j + 1)])
    R.part(sw).add(vs, fs, uv, w)


def sheet(sw, top, foot, z0, z1, bones, folds=3, deep=.045, nu=12, nv=4, t=.02):
    """A length of hanging cloth: from the line top(u) at z1 to foot(u) at z0 (points across it, u 0..1), in folds."""
    P, F, U, W = [], [], [], []; o = (nu + 1) * (nv + 1)
    for side in (0, 1):
        for j in range(nv + 1):
            for i in range(nu + 1):
                u, v = i / nu, j / nv; a, b = V(*top(u)), V(*foot(u)); p = a.lerp(b, v); p.z = a.z + (b.z - a.z) * v
                y = math.sin(u * math.pi * 2 * folds) * deep * (.35 + v); P.append(p + V(0, -y + side * t, 0)); W.append(bones(p, v))
    c = lambda i, j: K.swatch_uv(R.swatches[sw], i / nu, 1 - j / nv)
    for j in range(nv):
        for i in range(nu):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; F += [tuple(y * (nu + 1) + x for x, y in q), tuple(o + y * (nu + 1) + x for x, y in q[::-1])]; U += [[c(*x) for x in q], [c(*x) for x in q[::-1]]]
    rim = [(i, 0) for i in range(nu + 1)] + [(nu, j) for j in range(1, nv + 1)] + [(i, nv) for i in range(nu - 1, -1, -1)] + [(0, j) for j in range(nv - 1, 0, -1)]
    for p, q in zip(rim, rim[1:] + rim[:1]): a, b = (x[1] * (nu + 1) + x[0] for x in (p, q)); F.append((a, o + a, o + b, b)); U.append([c(*p), c(*p), c(*q), c(*q)])
    R.part(sw).add(P, F, U, W)


def swirl(sw, pts, r=.016):
    """Paint on the skin: a line through points (x, z) on the front."""
    H = [R.front(x, z) for x, z in pts]
    if all(H): K.tube(R.part(sw), R.swatches[sw], [h.p + h.n * r * .2 for h in H], [r * .5] + [r] * (len(H) - 2) + [r * .3], [h.w for h in H], sides=3)


def flame(at, w, L, r, n=3, out='fire', core='core', up=(0, 0, 1), seed=1):
    """A fire: tongues leaning out round a brighter heart."""
    g = np.random.default_rng(seed); c = V(*at); body = (.55, 1, .92, .6, .28, 0)
    def tongue(sw, p, tip, r_): K.tube(R.part(sw), R.swatches[sw], [p.lerp(tip, k) + V(0, 0, 0) + (p - c) * .5 * math.sin(k * math.pi) for k in (0, .16, .36, .6, .82, 1)], [r_ * k for k in body], w, sides=6)
    for i in range(n): q = 2 * math.pi * (i + .3 * g.random()) / n; d = V(math.cos(q), math.sin(q), 0); tongue(out, c + d * r * .55, c + d * r * .5 + V(0, 0, L * g.uniform(.6, .95)), r * .85)
    tongue(core, c + V(0, 0, L * .02), c + V(r * .15, 0, L * 1.15), r * 1.05)


def band(sw, c, h, w, off=.04, n=28, reach=1.1):
    """A smooth belt round the body, `h` either side of the height of `c`: as wide as what it goes round, no closer."""
    c = V(*c); far = []
    for i in range(n): o = V(math.sin(2 * math.pi * i / n), -math.cos(2 * math.pi * i / n), 0); hits = [R.round_(c + V(0, 0, z), o, reach) for z in (-h, 0, h)]; far.append(max([(x.p - c).dot(o) for x in hits if x] or [0]))
    far = [max(far[(i + k) % n] * (1 - abs(k) * .02) for k in (-1, 0, 1)) for i in range(n)]; far = [sum(far[(i + k) % n] for k in (-1, 0, 1)) / 3 for i in range(n)]; vs, fs, uv = [], [], []; rows = ((-1, .3), (-.85, 1), (.85, 1), (1, .3))
    for i in range(n): o = V(math.sin(2 * math.pi * i / n), -math.cos(2 * math.pi * i / n), 0); vs += [c + o * (far[i] + off * k) + V(0, 0, h * z) for z, k in rows]
    for i in range(n):
        j = (i + 1) % n
        for k in range(3): fs.append((i * 4 + k, j * 4 + k, j * 4 + k + 1, i * 4 + k + 1)); uv.append([K.swatch_uv(R.swatches[sw], .5, .12 + .25 * x) for x in (k, k, k + 1, k + 1)])
    R.part(sw).add(vs, fs, uv, w)


# ---- The naga ----
def emissary():
    split('tail', ['hips'] + [f'tail_{i}' for i in range(6)]); R.coat((dict(hue=(145, 207), sat=(.25, 1)), ['54140c', '9c3818', 'd0603c', 'f09c80'], 1.0), (dict(hue=(5, 54), sat=(.5, 1)), ['3c1068', '7038d0', 'a878f0'], 1.0), only=['tail'])
    from_coats('nagacaster', dict(hide='d8a894', hair='6c34d0')); R.lamp('glow', (.85, .6, 1), .9)
    R.swatch('silk', '5c9c34', 'f4f8ec'); R.paint(R.swatches['silk'], stripes('5c9434', 'f2f6ea', 3)); R.swatch('sail', '381c90', '8c54f0'); R.swatch('wrap', 'b8c89c', 'fbfdf4', bands=4); R.swatch('gold', '7c5414', 'f0cc58'); R.swatch('green', '143c18', '58b048', bands=5)
    # The top: cut low at the breast, down over the hips to a point, short sleeves to the elbow and wraps to the wrist.
    cloth('silk', lambda p: 1.0 < p.z < 1.92 and abs(p.x) < .36 and p.y < .5, lambda p: (.5 + p.x / .7, (p.z - 1.0) / .9), .014,
          planes=(((0, 0, 1.06), (0, 0, 1)), ((0, 0, 1.83), (0, 0, -1))), bones=('hips', 'spine', 'chest', 'upperarm.l', 'upperarm.r', 'tail_0'))
    for s in BOTH:
        cloth('silk', lambda p: .2 < p.x * s < .7 and p.z > 1.5, lambda p: ((abs(p.x) - .2) / .45, .5), .02, planes=(((s * .24, 0, 0), (s, 0, 0)), ((s * .58, 0, 0), (-s, 0, 0))), bones=('chest', 'upperarm' + SIDE[s], 'lowerarm' + SIDE[s]))
        cloth('wrap', lambda p: .5 < p.x * s < 1.1, lambda p: (.5, (abs(p.x) - .6) / .4), .016, planes=(((s * .66, 0, 0), (s, 0, 0)), ((s * .98, 0, 0), (-s, 0, 0))))
    # The purple sail down her back, a gold spine to each fold.
    for z in np.linspace(1.02, 1.84, 6):
        h = R.back(0, z)
        if h: R.feather('sail', h, (0, .8, .45), .42, .13, (0, -.5, 1), t=.03); B.horn(R.part('gold'), R.swatches['gold'], [h.p, h.p + V(0, .24, .16), h.p + V(0, .5, .3)], .025, h.w, sides=5)
    # The crown: a band round the brow, a tall point over it and two swept to each side.
    c = R.middle('head'); h = R.front(0, c.z + .1); w = {'head': 1.0}
    R.ring('gold', (0, c.y, c.z + .08), (0, c.y, c.z + .15), .165, .17, w, sides=14); B.horn(R.part('gold'), R.swatches['gold'], [h.p, h.p + V(0, -.06, .16), h.p + V(0, -.02, .52)], .045, w, sides=6)
    for s in BOTH:
        for a, L in ((.10, .46), (.02, .36)): B.horn(R.part('gold'), R.swatches['gold'], [(s * .14, c.y - .02, c.z + a), (s * .3, c.y - .04, c.z + a + .08), (s * (.14 + L), c.y + .02, c.z + a + .26)], .035, w, sides=5)
    # The staff's head: a green crook with a pale horn curling back over it.
    hand = {'handslot.r': 1.0} if 'handslot.r' in R.rig.data.bones else {'hand.r': 1.0}; tip = min((o.matrix_world @ v.co for o in R.mob for v, w_ in zip(o.data.vertices, R.weights(o)) if p_hand(w_) and (o.matrix_world @ v.co).x < -1.1), key=lambda p: p.y)
    t = V(tip.x, tip.y, tip.z)
    R.cut(lambda p: p.x < -1.05 and p.y < t.y + .16); q = t + V(0, .2, 0)
    K.tube(R.part('green'), R.swatches['green'], [q, q + V(0, -.3, 0), q + V(0, -.5, .06), q + V(0, -.62, .2)], [.035, .05, .07, .05], hand, sides=7)
    B.horn(R.part('wrap'), R.swatches['wrap'], [q + V(0, -.55, .1), q + V(0, -.72, .34), q + V(0, -.4, .52), q + V(0, -.08, .36)], .075, hand, sides=7)
    for s in BOTH: B.horn(R.part('green'), R.swatches['green'], [q + V(s * .03, -.45, .02), q + V(s * .2, -.5, .1), q + V(s * .16, -.72, .24)], .045, hand, sides=5)


def p_hand(w): return sum(x for b, x in w.items() if b in ('hand.r', 'handslot.r')) > .6


def stripes(dark, light, n):
    """Cloth in bold swept stripes."""
    d, l = (R.rgb(*(int(x[i:i + 2], 16) for i in (0, 2, 4))) for x in (dark, light))
    def fn(u, v): k = np.sin((np.abs(u - .5) * 2 + (v - .5) * .35) * math.pi * n); return R.mix(d, l, R.ss(-.25, .1, k)) * (.8 + .2 * v)
    return fn


def from_coats(kind, colours):
    """The kind's atlas by the parts its coats go by (PARTS, scripts/rares/coats.py), in these colours."""
    import importlib.util
    f = os.path.join(R.HERE, '..', 'rares', 'coats.py'); sys.path.insert(0, os.path.dirname(f)); s = importlib.util.spec_from_file_location('coats', f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    rows = []
    for part, sets in m.PARTS[kind].items():
        if part in colours: rows += [(dict(hue=(a, b), sat=s_, val=v), tone(colours[part]), 1.05) for a, b, s_, v in sets]
    R.coat(*rows)


# ---- The ogre magi ----
def magus(skin, mark, orb):
    from_coats('ogremage', dict(skin=skin, cloth='282828')); R.lamp('glow', (.25, 1, .45), 1.0)
    R.swatch('robe', '8c3806', 'f88a1c'); R.swatch('fold', '6c2804', 'e06c10', bands=6); R.swatch('plate', '8c948c', 'f4f6f0', rim='30343a'); R.swatch('dark', '101216', '484c54'); R.swatch('mark', mark, mark); R.swatch('gem', '0c8040', '6cffa8')
    # What the ordinary one wears that these don't: the apron, the bone across the chest, the second head's horn and ears.
    R.cut(lambda p: abs(p.x) < .42 and p.z < 1.02 and (p.y < -.5 or p.y > .42)); R.cut(lambda p: p.x > .02 and p.z > 2.33 and p.y > -.5 and p.x < .4)
    # The robe: from the left shoulder across to the right hip, front and back, and falling to the feet.
    n = V(.9, 0, -.6).normalized()
    cloth('robe', lambda p: .8 < p.z < 2.2 and -.8 < p.x < .9 and not (p.z > 1.9 and p.y < -.1 and p.x < .45), lambda p: (.5 + p.x / 1.4, (p.z - .9) / 1.1), .05, planes=(((-.42, 0, 1.1), n), ((.78, 0, 0), (-1, 0, .25)), ((0, 0, .98), (0, 0, 1))), bones=('hips', 'spine', 'chest', 'upperarm.l', 'upperleg.l', 'upperleg.r'))
    leg = lambda p, v: {'hips': 1 - .55 * v, 'upperleg.l': .55 * v * min(1, max(0, .5 + p.x)), 'upperleg.r': .55 * v * (1 - min(1, max(0, .5 + p.x)))}
    f0 = min((R.front(x, 1.02).p.y for x in (-.2, 0, .2))); sheet('robe', lambda u: (-.46 + .8 * u, f0 - .02 + .3 * (u - .45) ** 2, 1.06), lambda u: (-.4 + .72 * u, f0 - .1, .16 + .16 * abs(u - .45)), 0, 0, leg)
    b0 = max((R.back(x, 1.02).p.y for x in (-.2, 0, .2))); sheet('robe', lambda u: (-.42 + .84 * u, b0 + .03 - .2 * abs(u - .5), 1.06), lambda u: (-.4 + .8 * u, b0 + .06, .2), 0, 0, leg)
    for d in (-.1, .1): h = R.front(.42 + d, 1.8); R.sac('plate', h, .07, .2) if d > 0 else None
    sheet('robe', lambda u: (.62 + .2 * u, -.42 + .5 * u, 1.86), lambda u: (.66 + .22 * u, -.46 + .56 * u, 1.18), 0, 0, lambda p, v: {'upperarm.l': .7, 'chest': .3}, folds=2, nu=8, nv=3)
    # His belt, wide and white.
    band('plate', (0, -.12, 1.04), .065, {'hips': 1.0}, .03)
    K.tube(R.part('robe'), R.swatches['robe'], [(.23 + .33 * math.cos(q), -.13 + .33 * math.sin(q), 1.93 + .05 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 19)], [.085] * 19, {'chest': 1.0}, sides=8, cap_end=False)
    # The hood: over the second head, its face left open, a point at the nape.
    face = lambda p: p.y < -.2 and abs(p.x - .22) < .165 and p.z < 2.24
    cloth('robe', lambda p: p.x > .035 and p.z > 1.86 and not face(p) and p.x < .43, lambda p: (.5 + (p.x - .22) / .5, (p.z - 1.86) / .5), .045, planes=(((.035, 0, 0), (1, 0, 0)),), bones=('head',))
    K.ball(R.part('robe'), R.swatches['robe'], (.225, -.13, 2.24), (.2, .22, .17), {'head': 1.0}, rings=7, sides=14)
    R.K.tube(R.part('robe'), R.swatches['robe'], [(.22 + .2 * math.sin(a), -.31 + .03 * math.cos(a), 2.08 + .21 * math.cos(a)) for a in np.linspace(-2.3, 2.3, 13)], [.035] * 13, {'head': 1.0}, sides=6)
    B.horn(R.part('robe'), R.swatches['robe'], [(.22, .0, 2.2), (.22, .12, 2.1), (.24, .2, 1.92)], .16, {'head': 1.0}, sides=8)
    # White plate over black: the right shoulder in two lames with three points, forearms and shins, a green gem in each.
    w = {'upperarm.r': .6, 'chest': .4}
    c = V(-.7, -.05, 1.9); dome('dark', c, .47, 1.5, w); dome('plate', c + V(0, 0, .03), .485, 1.15, w); dome('dark', c + V(0, 0, .075), .475, .62, w); dome('plate', c + V(0, 0, .1), .47, .5, w)
    for a in (-.85, 0, .85): R.spike('plate', R.Hit(c + V(-.46 * math.cos(a), .42 * math.sin(a), .14), V(-math.cos(a), math.sin(a), .5).normalized(), w), .3, .075, sides=4)
    R.sac('gem', R.Hit(c + V(-.1, -.36, .22), V(-.2, -.8, .5).normalized(), w), .08, .3)
    for s in BOTH:
        a = 'lowerarm' + SIDE[s]; h = R.round_((s * 1.12, -.04, 1.82), (0, -1, .25))
        cloth('plate', lambda p: 1.0 < p.x * s < 1.45, lambda p: ((abs(p.x) - 1.02) / .3, .5), .035, planes=(((s * 1.12, 0, 0), (s, 0, 0)), ((s * 1.36, 0, 0), (-s, 0, 0))))
        for y in (-.17, .1): R.spike('plate', R.round_((s * 1.2, -.05, 1.82), (0, y * 5, .7)), .16, .05, d=(s, 0, .3), lean=.5, sides=4)
        for q in ((0, -1, .3), (0, -.2, 1)): R.sac('gem', R.round_((s * 1.24, -.05, 1.82), q), .055, .2)
        shin = {'lowerleg' + SIDE[s]: 1.0}; band('plate', (s * .3, 0, .36), .1, shin, .04, 18, .34)
        for z in (.25, .47): band('dark', (s * .3, 0, z), .025, shin, .05, 18, .34)
        R.sac('gem', R.Hit(R.front(s * .3, .36).p + V(0, -.05, 0), V(0, -1, .1).normalized(), shin), .06, .2)
    # Paint on the bare side of the chest and on the arms.
    spiral = lambda cx, cz, r, t0, turns, n=11: [(cx + r * (1 - .75 * i / n) * math.cos(t0 + turns * 2 * math.pi * i / n), cz + r * (1 - .75 * i / n) * math.sin(t0 + turns * 2 * math.pi * i / n)) for i in range(n)]
    swirl('mark', spiral(-.28, 1.62, .11, 0, 1.4)); swirl('mark', [(-.42, 1.42), (-.36, 1.36), (-.3, 1.4), (-.26, 1.3)]); swirl('mark', [(-.12, 1.72), (-.05, 1.62), (-.1, 1.54)]); swirl('mark', spiral(.68, 1.84, .09, 1, 1.4)); swirl('mark', spiral(-.62, 1.8, .07, 1, 1.2))
    R.cut(lambda p: 1.14 < p.z < 1.78 and p.x < .5 and n.dot(p - V(-.42, 0, 1.1)) > .13)   # (skin the robe hides)
    # What the staff ends in.
    hand = {'handslot.r': 1.0}; R.cut(lambda p: p.x < -1.4 and p.y < -.82); t = V(-1.66, -.8, 1.6); d = V(0, -1, -.16).normalized(); x, y = V(1, 0, 0), d.cross(V(1, 0, 0))
    if orb == 'mace':
        R.swatch('red', '6c1c14', 'e86c58', bands=2); R.swatch('blue', '28485c', 'a8d8e8')
        K.tube(R.part('red'), R.swatches['red'], [t, t + d * .2], [.05, .06], hand, sides=8); K.ball(R.part('red'), R.swatches['red'], tuple(t + d * .42), .21, hand, rings=7, sides=12)
        K.ball(R.part('plate'), R.swatches['plate'], tuple(t + d * .62), .09, hand, rings=5, sides=10)
        for a in range(4): q = a * math.pi / 2 + .4; o = x * math.cos(q) + y * math.sin(q); K.blade_geo(R.part('blue'), R.swatches['blue'], t + d * .16 + o * .04, o - d * .35, d, .4, .09, t=.04, bones=hand, profile=(.5, 1, .9, .6, 0))
    else:
        R.swatch('gold', '8c5814', 'fbdc84'); R.swatch('violet', '4c18b0', 'c090ff'); R.swatch('grip', '281048', '5c2c94', bands=6)
        K.tube(R.part('gold'), R.swatches['gold'], [t, t + d * .12, t + d * .26], [.05, .1, .06], hand, sides=8); R.crystal('violet', R.Hit(t + d * .3, d, hand), .5, .13)
        for ring, L, n_, k in ((0, .52, 5, .55), (1, .4, 5, 1.1)):
            for a in range(n_): q = 2 * math.pi * (a + ring * .5) / n_; o = x * math.cos(q) + y * math.sin(q); K.blade_geo(R.part('gold'), R.swatches['gold'], t + d * .2 + o * .06, d + o * k, d.cross(o), L, .1, t=.035, bend=-o * L * .15 + d * L * .1, bones=hand, profile=(.4, .9, 1, .6, 0))


def twohead(skin, cloth_, mark, bands=None, held=None, pads=None, eye='58b8e0'):
    """The other two-headed ones: bare to the waist but for bound upper arms, an apron and painted coils on their arms, one crest
    of horn between them; `held` what's in the hand (none: his fists), `pads` spiked shoulders."""
    from_coats('ogremage', dict(skin=skin, cloth=cloth_)); R.swatch('mark', mark, mark); R.swatch('band', bands or cloth_, tone(bands or cloth_)[2], rim='d8d0c0')
    # The ordinary one's bone across the chest, his mace and its spikes, the cuffs at his wrists, and all but one eye and a stub of
    # horn on his left head: that one is a cyclops.
    def off(lo, hi):
        if -.5 < lo.x < -.2 and .3 < hi.x < .5 and 1.0 < lo.z < 1.2 and 2.0 < hi.z < 2.2 and hi.z - lo.z > .8: return None
        if hi.x < -1.45 and lo.y < -.7: return None
        if lo.x > .1 and hi.x < .4 and (2.14 < lo.z and hi.z < 2.21 or lo.z > 2.34 and hi.z > 2.5): return None
        return None if min(abs(lo.x), abs(hi.x)) > .93 and max(abs(lo.x), abs(hi.x)) < 1.42 and .4 < hi.y - lo.y < .7 else 0
    islands(off)
    R.swatch('eyeball', eye, eye); R.swatch('horn', '5c3420', 'dcc8a0'); h = R.front(.235, 2.205); K.ball(R.part('eyeball'), R.swatches['eyeball'], tuple(h.p + V(0, .014, 0)), .05, {'head': 1.0}, rings=5, sides=10); K.ball(R.part('dark'), R.swatches['mark'], tuple(h.p + V(0, -.022, 0)), .017, {'head': 1.0}, rings=4, sides=8)
    B.horn(R.part('horn'), R.swatches['horn'], [(.235, -.24, 2.36), (.235, -.24, 2.42), (.235, -.22, 2.47)], .055, {'head': 1.0}, sides=8)
    rgb = lambda h: np.array(R.rgb(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))); tones = tone(skin); ink, ramp_ = rgb(mark), [rgb(tones[0]), rgb(skin), rgb(tones[-1])]
    step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
    def skin_(P, N, C, B):      # the bare skin from the belt up, painted afresh: folds and paps, coils and a row of teeth on each arm
        x, y, z = P.T; ax = np.abs(x); arm = np.char.find(B.astype(str), 'arm') >= 0; on = (arm & (ax < 1.45)) | np.isin(B, ('spine', 'chest')) | ((B == 'hips') & (z > 1.05)); front = N[:, 1] < -.1
        lit = .55 + .28 * N[:, 2] - .1 * N[:, 1]; line = lambda d, w: step(w, 0, np.abs(d)); body = front & (ax < .55) & ~arm
        lit = lit - body * (.3 * line(z - 1.6 + .12 * np.cos(ax * 9), .035) + .2 * line(x, .025) * step(1.3, 1.4, z) + .22 * line(z - 1.3 + .1 * ax, .025) * step(.42, .3, ax) + .16 * line(z - 1.44, .02) * step(.3, .2, ax) + .5 * step(.035, .015, np.hypot(x, z - 1.16)))
        c = np.where((lit < .5)[:, None], ramp_[0] + (ramp_[1] - ramp_[0]) * np.clip(lit * 2, 0, 1)[:, None], ramp_[1] + (ramp_[2] - ramp_[1]) * np.clip(lit * 2 - 1, 0, 1)[:, None])
        u, v = ax - .8, y + .05; q = np.maximum(np.abs(u), np.abs(v)); turn = ((q / .17 * 2.2 - np.arctan2(v, u) / (2 * math.pi)) % 1); coil = arm & (N[:, 2] > .15) & (q < .17) & (turn < .45)
        teeth = arm & (N[:, 2] > -.2) & (z > 1.7) & (ax > .53) & (ax < .61) & (np.abs(((np.arctan2(N[:, 1], N[:, 2]) * 1.6) % 1) - .5) < (.61 - ax) / .08 * .42)
        c[coil | teeth] = c[coil | teeth] * .15 + ink * .85
        if pads:                # a cloth of dark hide over his breast, ragged below and streaked with red, and the like on his hips
            jag = 1.56 + .1 * np.abs(np.sin(x * 11)) + .16 * ax; chest = ~arm & (z > jag); flame = np.abs(np.sin(x * 22 + 1.5 * np.sin(z * 14))) > .82
            c[chest] = (rgb('30080c') * (.6 + .6 * lit[:, None]))[chest]; f_ = chest & flame & front & (z < 1.86) & (z > jag + .03); c[f_] = rgb('e0281c')
        out = np.where(on[:, None], c, C)
        if pads: leg = np.isin(B, ('upperleg.l', 'upperleg.r')) & (z > .66 + .05 * np.sin(x * 25)) & (y > -.6); out[leg] = rgb('30080c'); g = leg & (np.sin(x * 34 + 3 * np.sin(z * 22)) > .55); out[g] = rgb('e0281c')
        return out
    R.byplace(skin_); R.swatch('pale', 'a09c98', 'ece6da')
    for s in BOTH:             # one broad cloth bound round each forearm, pale at both its edges
        for sw, a, b, d in (('pale', .99, 1.07, .045), ('band', 1.06, 1.27, .03), ('pale', 1.26, 1.34, .045)):
            cloth(sw, lambda p: a - .08 < p.x * s < b + .08, lambda p: ((abs(p.x) - a) / (b - a), .5), d, planes=(((s * a, 0, 0), (s, 0, 0)), ((s * b, 0, 0), (-s, 0, 0))))
    hand = {'handslot.r': 1.0}; t = V(-1.66, -.05, 1.6); d = V(0, -1, -.1).normalized(); x = V(1, 0, 0); y = d.cross(x)
    rod_ = lambda sw, a, b, r: K.tube(R.part(sw), R.swatches[sw], [t + d * (a + (b - a) * k / 4) for k in range(5)], [r] * 5, hand, sides=8)
    if held == 'maul':     # a stone head, four-square, bound with iron on a long haft
        R.swatch('wood', '2c1c10', '7c5430', bands=5); R.swatch('stone', '4c4c50', 'b4b0a8'); R.swatch('iron', '1c1c22', '74747c'); rod_('wood', -.45, 1.0, .045)
        for q in (-1, 1):
            for j, (r, L) in enumerate(((.2, .16), (.15, .3))): K.tube(R.part('stone'), R.swatches['stone'], [t + d * 1.0, t + d * 1.0 + y * q * L], [r, r * .92], hand, sides=5 + j)
        for a in range(4): o = x * math.cos(a * math.pi / 2) + d * math.sin(a * math.pi / 2); R.spike('stone', R.Hit(t + d * 1.0 + o * .15, o, hand), .16, .08, sides=4)
        R.ring('iron', t + d * .84, t + d * .92, .07, .07, hand)
    elif held:             # a staff or a mace of red wood, its head alight
        long = held == 'staff'; R.swatch('wood', '3c0c0c', 'a83c30', bands=6); R.swatch('gold', '5c3c14', 'c89c54'); R.glow('coal', (1, .22, .12), .9); rod_('wood', -.95 if long else -.3, .85 if long else .5, .045 if long else .04); q = .9 if long else .56
        for a in range(5): o = x * math.cos(a * 1.257) + y * math.sin(a * 1.257); B.horn(R.part('wood'), R.swatches['wood'], [t + d * (q - .1) + o * .05, t + d * (q + .08) + o * .16, t + d * (q + .28) + o * .08], .045, hand, sides=5)
        K.ball(R.part('coal'), R.swatches['coal'], tuple(t + d * (q + .08)), .12, hand, rings=6, sides=10); R.ring('gold', t + d * (q - .16), t + d * (q - .08), .07, .08, hand)
    if pads:               # shoulders of dark red plate, three pale blades swept up off each, a gold boss before, a violet scarf hanging under
        R.swatch('hide', '2c080c', '7c1c20', rim='c82c20'); R.swatch('blade', '58707c', 'dcecec'); R.swatch('gold', '5c4c20', 'd4bc78'); R.swatch('scarf', '3c1438', '84306c', bands=4)
        for s in BOTH:
            w = {'upperarm' + SIDE[s]: .5, 'chest': .5}; c = V(s * .6, -.05, 1.9); dome('hide', c, .4, 1.35, w, 1.05, .72)
            for a, L in ((-.75, .32), (0, .42), (.75, .32)):
                for k, up in ((0, .25), (1, .95)):
                    if k and a: continue
                    o = V(s * math.cos(a), math.sin(a), up).normalized(); B.horn(R.part('blade'), R.swatches['blade'], [c + V(o.x * .33, o.y * .33, .06 + .12 * k), c + V(o.x * (.33 + L * .5), o.y * (.33 + L * .5), .08 + .14 * k + L * up * .4), c + V(o.x * (.3 + L), o.y * (.33 + L), .2 + .14 * k + L * up)], .1, w, sides=6)
            K.ball(R.part('gold'), R.swatches['gold'], tuple(c + V(-s * .1, -.38, -.02)), .1, w, rings=5, sides=6)
            sheet('scarf', lambda u: (s * (.4 + .13 * u), -.44, 1.84), lambda u: (s * (.42 + .16 * u), -.62, 1.12 + .2 * u), 0, 0, lambda p, v: {'chest': 1.0}, folds=2, nu=8, nv=6)


def logrosh(): twohead('3c4860', '5c1c4c', '2c3444', pads=True, eye='ff3018')
def gorgonoch(): twohead('c49848', '24407c', '1c8490', held='maul')
def mojo(): twohead('b04834', '283c74', '2c1c3c', held='staff')
def cyclok(): twohead('6c8486', '3c2434', '34303c')
def lordmagus(): twohead('c8a454', '1c3884', '1c7c8c', held='mace')
def brogaz(): magus('d8cfb8', 'b85c30', 'mace')
def margrom(): magus('7c94a0', '34485c', 'staff')


# ---- The warlord ogre ----
def furcuff(sw, a, b, r, w, n=18, out=.09, seed=1):
    """A fringe of fur round a limb from a to b: it stands out from the skin and ends in points, the way b lies."""
    g = np.random.default_rng(seed); a, b = V(*a), V(*b); d = (b - a).normalized(); f = d.orthogonal().normalized(); h = d.cross(f); L = (b - a).length; vs, fs, uv = [], [], []
    rows = ((0, .0, 0), (.22, out, .25), (.6, out * 1.15, .6), (1, out * .75, 1), (.7, -.01, .05))
    for t, o, _ in rows:
        for k in range(n * 2): q = math.pi * k / n; tip = (.32 if k % 2 else -.05 - .12 * g.random()) if t == 1 else 0; vs.append(a + d * L * (t - tip) + (f * math.cos(q) + h * math.sin(q)) * (r + o * (1 if k % 2 == 0 or t in (0, .7) else .72)))
    for i in range(len(rows) - 1):
        for k in range(n * 2): k2 = (k + 1) % (n * 2); fs.append((i * n * 2 + k, i * n * 2 + k2, (i + 1) * n * 2 + k2, (i + 1) * n * 2 + k)); v = lambda q, c: (.5 + .4 * math.sin(c * 2.1), rows[q][2]); uv.append([K.swatch_uv(R.swatches[sw], .15 if c % 2 else .85, v(q, c)[1] * .9 + .05) for q, c in ((i, k), (i, k + 1), (i + 1, k + 1), (i + 1, k))])
    R.part(sw).add(vs, fs, uv, w)
def islands(what):
    """The body's loose pieces, each by its lowest and highest corner: what(lo, hi) gives None to take it away, a function to move its points, or 0."""
    R._tree = None
    for o in R.mob:
        bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world; mi = mw.inverted(); seen = set(); at = {}
        for v in bm.verts: at.setdefault(tuple(round(q, 3) for q in mw @ v.co), []).append(v)
        gone = []
        for v0 in bm.verts:
            if v0 in seen: continue
            todo, got = [v0], []; seen.add(v0)
            while todo:
                v = todo.pop(); got.append(v)
                for u in [e.other_vert(v) for e in v.link_edges] + at[tuple(round(q, 3) for q in mw @ v.co)]:
                    if u not in seen: seen.add(u); todo.append(u)
            P = [mw @ v.co for v in got]; lo, hi = (V(*(f(p[i] for p in P) for i in range(3))) for f in (min, max)); do = what(lo, hi)
            if len(got) > 20: print('ISLE', [round(q, 2) for q in (*lo, *hi)], len(got), do is None and 'gone' or do and 'moved' or '')
            if do is None: gone += got
            elif do:
                for v, p in zip(got, P): v.co = mi @ do(p)
        bmesh.ops.delete(bm, geom=gone, context='VERTS'); bm.to_mesh(o.data); bm.free()
def pelt(u, v): k = .5 + .5 * np.sin(u * 40 + 3 * np.sin(v * 7)); return R.mix(R.rgb(96, 84, 74), R.rgb(214, 206, 196), R.ss(0, .9, v) * (.55 + .45 * k))
def skarr():
    from_coats('rareogre', dict(gold='a83020', helm='7c2014', face='d8b08c', skin='e0bc94', steel='b4b2aa', fur='a89c8c', dark='34302e'))
    R.swatch('iron', '101012', '8c8e94'); R.swatch('rim', '5c1008', 'b83424'); R.swatch('stud', '8c8c88', 'f8f8f4'); R.swatch('fur', '4c443c', 'd0c8bc'); R.paint(R.swatches['fur'], pelt); R.swatch('strap', '4c0c08', 'a82c1c'); R.swatch('spike', 'b0a48c', 'fffcf0'); R.swatch('ice', '6c94c0', 'e0f0ff'); R.swatch('hide', 'b48c68', 'ecc8a0')
    R.cut(lambda p: abs(p.x) > .47 and p.z > 1.99)   # (the ordinary warlord's square pads, and the fur at his elbows)
    R.cut(lambda p: .62 < abs(p.x) < 1.25 and math.hypot(p.y + .05, p.z - 1.82) > .235)
    # His belly plate a broad oval, clear of the discs over it; none at the knees.
    def belly(lo, hi):
        if abs(lo.x + hi.x) < .08 and .55 < hi.x - lo.x < 1.1 and 1.1 < (lo.z + hi.z) / 2 < 1.6 and hi.y < -.25 and hi.z - lo.z > .5: return lambda p: V(p.x * .98, p.y, (lo.z + hi.z) / 2 - .12 + (p.z - (lo.z + hi.z) / 2) * .76)
        if abs(lo.x + hi.x) > .2 and hi.z < .8 and lo.z > .15 and hi.y < -.1 and .2 < hi.x - lo.x < .5: return None
        if hi.x < -1.25: return None      # (what was left of the warlord's own weapon)
        return 0
    islands(belly)
    for s in BOTH:
        w = {'upperarm' + SIDE[s]: .2, 'chest': .8}; c = V(s * .6, -.05, 1.9)
        # The shoulder: a small dark cap, a red skirt flaring under it to one point at the side, a pale stud there.
        dome('iron', c, .33, 1.15, w, wide=1.05, tall=.8, m=8, n=2)
        n = 10; a0, a1 = ([c + V(s * math.cos(q) * r * 1.05, math.sin(q) * r, z) for q in (2 * math.pi * k / n for k in range(n))] for r, z in ((.3, .13), (.4, -.07))); a1[0] = c + V(s * .74, 0, -.2); a1[1] += V(s * .05, -.03, -.03); a1[-1] += V(s * .05, .03, -.03)
        for k in range(n): k2 = (k + 1) % n; q = (a0[k], a1[k], a1[k2], a0[k2]); R.part('rim').add(list(q), [(0, 1, 2, 3)[::s], (0, 1, 2, 3)[::-s]], [[K.swatch_uv(R.swatches['rim'], .5, v) for v in (.9, .25, .25, .9)]] * 2, w)
        K.ball(R.part('stud'), R.swatches['stud'], tuple(c + V(s * .46, -.1, -.05)), .055, w, rings=4, sides=8); B.horn(R.part('spike'), R.swatches['spike'], [c + V(s * .6, 0, -.13), c + V(s * .74, 0, -.19), c + V(s * .9, 0, -.27)], .06, w, sides=5)
        # A cuff of fur at the wrist and one at the elbow, both combed down, a studded red strap between; bare skin above.
        arm = {'lowerarm' + SIDE[s]: 1.0}
        for k, x0 in enumerate((.98, 1.24)): furcuff('fur', (s * x0, -.05, 1.82), (s * (x0 + .2), -.05, 1.82), .16, arm, 10, .1, k + 1)
        cloth('strap', lambda p: 1.0 < p.x * s < 1.4 and p.y > -.45, lambda p: (.5, .7), .085, planes=(((s * 1.14, 0, 0), (s, 0, 0)), ((s * 1.27, 0, 0), (-s, 0, 0))))
        for q in ((0, -1, .2), (0, -.4, 1)): h = R.round_((s * 1.2, -.05, 1.82), q); R.sac('stud', R.Hit(h.p + h.n * .09, h.n, arm), .045, .3)
        # Red straps round his dark breeches.
        for z0, z1 in ((.78, .85), (.56, .62)): cloth('strap', lambda p: z0 - .06 < p.z < z1 + .06 and p.x * s > .02, lambda p: (.5, .75), .03, planes=(((0, 0, z0), (0, 0, 1)), ((0, 0, z1), (0, 0, -1))), bones=('upperleg' + SIDE[s], 'lowerleg' + SIDE[s]))
        # The arm's red paint, under the shoulder.
        for z in (0, .1): swirl('strap', [(s * (.86 + z), 1.9 - z), (s * (.9 + z), 1.8 - z), (s * (.98 + z), 1.76 - z)], .02)
    # The mace: an iron head in red with a great pale point and small ones, a wing of blue steel behind it.
    hand = {'handslot.r': 1.0}; P = [o.matrix_world @ v.co for o in R.mob for v, w_ in zip(o.data.vertices, R.weights(o)) if p_hand(w_)]; y0 = min(p.y for p in P)
    R.cut(lambda p: p.x < -1.3 and (p.y < -.36 or p.y > .3)); t = V(-1.66, -.6, 1.62); d = V(0, -1, -.14).normalized(); x, y = V(1, 0, 0), d.cross(V(1, 0, 0))
    K.tube(R.part('iron'), R.swatches['iron'], [t + d * -.4, t + d * .2], [.05, .06], hand, sides=8); K.ball(R.part('iron'), R.swatches['iron'], tuple(t + d * .45), .25, hand, rings=7, sides=12)
    for k in (.24, .64): R.ring('rim', t + d * k, t + d * (k + .07), .19, .19, hand, sides=12)
    B.horn(R.part('spike'), R.swatches['spike'], [t + d * .6, t + d * .8, t + d * 1.12], .14, hand, sides=6)
    for a in range(5): q = 2 * math.pi * a / 5; o = x * math.cos(q) + y * math.sin(q); B.horn(R.part('spike'), R.swatches['spike'], [t + d * .45 + o * .18, t + d * .5 + o * .34, t + d * .6 + o * .52], .085, hand, sides=5)
    for s in BOTH: K.blade_geo(R.part('ice'), R.swatches['ice'], t + d * .1, y * s, d, .42, .12, t=.05, bones=hand, profile=(.5, .8, 1, .7, 0))


# ---- The satyr ----
def jerrikar():
    from_coats('satyr', dict(skin='404854', fur='8c1c1c')); R.swatch('steel', 'c8e4f8', '4c6c94', bands=0); R.swatch('hilt', '1c1838', '5c5498', bands=5)
    hand = {'handslot.r': 1.0}; c = V(-1.51, -.04, 1.94)
    K.tube(R.part('hilt'), R.swatches['hilt'], [c + V(0, .2, 0), c + V(0, 0, 0), c + V(0, -.2, 0)], [.05, .035, .045], hand, sides=8)
    B.horn(R.part('hilt'), R.swatches['hilt'], [c + V(0, -.2, 0), c + V(0, -.26, .13), c + V(0, -.16, .26)], .05, hand); B.horn(R.part('hilt'), R.swatches['hilt'], [c + V(0, -.2, 0), c + V(0, -.26, -.13), c + V(0, -.16, -.26)], .05, hand)
    # A curved single edge, broadest past the middle, its point swept up.
    prof = [(-.2, .05, -.06), (-.5, .03, -.12), (-.8, .04, -.18), (-1.1, .1, -.17), (-1.35, .22, -.04), (-1.55, .4, .3), (-1.62, .5, .48)]
    from mathutils import Matrix
    B.blade(R.part('steel'), R.swatches['steel'], Matrix.Translation(c), prof, hand, T=.028)


# ---- The arakkoa ----
def okrek():
    from_coats('arakkoamage', dict(robe='3c2040', orange='d87820'))
    R.swatch('teal', '1c6c60', '58d8b0', rim='c8f0dc'); R.swatch('gown', '0c5434', '2ca06c', bands=0); R.swatch('eye', '5c94a0', 'f0fffb'); R.swatch('band', '1c1c3c', '5c5c94', bands=3); R.swatch('magenta', '5c0c5c', 'd428b8'); R.swatch('gold', '8c5c14', 'f8d468'); R.swatch('bone', '8c6830', 'f0dca0'); R.swatch('wood', '2c1838', '7c4c84', bands=6); R.swatch('gem', '0c7c74', '70f8e0')
    head = {'head': 1.0}; c = V(0, -.32, 1.44)
    R.cut(lambda p: p.z > 1.5 and p.y > -.42)   # (the white quills: his is a made crown)
    K.ball(R.part('band'), R.swatches['band'], (0, -.32, 1.44), (.19, .2, .15), head, rings=6, sides=12); R.ring('band', (0, -.33, 1.44), (0, -.31, 1.56), .2, .23, head, sides=14)
    for r_, z, n, L, wd in ((.21, 1.54, 9, .34, .095), (.13, 1.58, 7, .42, .09)):
        for i in range(n):
            a = math.radians(-115 + 230 * i / (n - 1)); o = V(math.sin(a), -math.cos(a) * .85, 0); p = V(0, -.31, z) + o * r_; dr = (V(0, 0, 1) + o * .32).normalized(); ac = V(math.cos(a), math.sin(a), 0)
            K.blade_geo(R.part('teal'), R.swatches['teal'], p, dr, ac, L, wd, t=.03, bones=head, profile=(.75, .95, 1, .95, .6))
            for e in (.62,): q = p + dr * L * e + o * .03; K.tube(R.part('eye'), R.swatches['eye'], [q + (ac * math.cos(b) * .055 + dr * math.sin(b) * .085) for b in np.linspace(0, 2 * math.pi, 9)], [.014] * 9, head, sides=4, cap_end=False)
    # The mantle: teal flames edged pale over the shoulders and breast, a gem at the throat.
    cloth('teal', lambda p: p.z > 1.12 and .1 < abs(p.x) < .6 and p.y < .1, lambda p: ((abs(p.x) * 5) % 1, (p.z - 1.0) * 1.6), .014, bones=('chest', 'upperarm.l', 'upperarm.r'))
    for s in BOTH: h = R.round_((s * .3, -.25, 1.2), (s * .2, -1, .3)); h and R.sac('gem', h, .06, .3)
    R.sac('gold', R.Hit(V(0, -.47, 1.16), V(0, -1, .2).normalized(), {'chest': 1.0}), .075, .2); R.sac('gem', R.Hit(V(0, -.54, 1.17), V(0, -1, .2).normalized(), {'chest': 1.0}), .045, .2)
    # The green gown over the dark one, open at the sides, magenta quills under its hem.
    cloth('gown', lambda p: p.z < .8 and abs(math.atan2(p.x, -p.y)) < 1.1, lambda p: (.5 + p.x / 1.4, p.z / .75), .035, planes=(((0, 0, .12), (0, 0, 1)), ((0, 0, .74), (0, 0, -1))), bones=('hips', 'spine', 'upperleg.l', 'upperleg.r', 'lowerleg.l', 'lowerleg.r'))
    cloth('gown', lambda p: p.z < .8 and abs(math.atan2(p.x, -p.y)) > 2.0, lambda p: (.5 + p.x / 1.4, p.z / .75), .035, planes=(((0, 0, .12), (0, 0, 1)), ((0, 0, .74), (0, 0, -1))), bones=('hips', 'spine', 'upperleg.l', 'upperleg.r', 'lowerleg.l', 'lowerleg.r'))
    for s in BOTH:
        for i in range(6): a = 1.15 + .15 * i; o = V(s * math.sin(a), -math.cos(a), 0); h = R.round_((0, 0, .34), o); h and R.feather('magenta', R.Hit(h.p + o * .02, h.n, h.w), o * .55 + V(0, 0, -1), .34, .06, (o.y, -o.x, 0), t=.03)
    # The staff slung behind the left shoulder, a pair of horns at its head.
    b = {'chest': 1.0}; p0, p1 = V(-.42, .2, .55), V(.62, .16, 1.72); d = (p1 - p0).normalized(); K.tube(R.part('wood'), R.swatches['wood'], [p0, p0.lerp(p1, .5), p1], [.03, .036, .045], b, sides=8); K.ball(R.part('bone'), R.swatches['bone'], tuple(p1), .085, b, rings=5, sides=10); u = V(-d.z, 0, d.x)
    for s in BOTH: B.horn(R.part('bone'), R.swatches['bone'], [p1, p1 + u * s * .2 + d * .06, p1 + u * s * .24 + d * .24, p1 + u * s * .1 + d * .34], .055, b, sides=7)


# ---- The roc ----
def firebird():
    # A broad bird with its legs tucked up under it: WoW's shows only a short dark shin and its big talons.
    legs = {b + s: 1 for b in ('shin', 'tarsus', 'toes') for s in ('.L', '.R')}
    def tuck(p, k):
        if p.z > .95: return p
        q = V(p.x, p.y + .06 * (.95 - p.z), .95 - (.95 - p.z) * .4)
        if p.z < .2: c = V(math.copysign(.13, p.x), .1, q.z); q = V(c.x + (q.x - c.x) * 1.5, c.y + (q.y - c.y) * 1.35, .65 + (p.z - .13) * .8)
        return p.lerp(q, k)
    R.bulk(legs, tuck); R.swell(['hips', 'chest', 'thigh.L', 'thigh.R'], (0, .1, 1.3), (1.4, 1.15, 1.22)); R.swell(['head', 'jaw'], (0, -.35, 1.93), 1.12)
    R.coat((dict(hue=(195, 280)), ['3c0806', 'a01c12', 'd83824', 'f07850'], 2.0), (dict(hue=(20, 60), sat=(.05, .4)), tone('a88c54'), 1.1), (dict(hue=(350, 20), sat=(.6, 1)), tone('44403c'), 1.0)); R.swatch('black', '08080a', '3c3e42'); R.swatch('plume', '141618', '8c9294'); R.paint(R.swatches['plume'], lambda u, v: R.mix(R.rgb(18, 22, 24), R.rgb(150, 162, 164), R.ss(.1, .5, np.sin(v * 95) + .15 * np.sin(u * 30)))); R.swatch('white', 'b0a89c', 'fffdf6')
    def plumes(P, N, C, B):      # (rows of feathers over the breast and thighs)
        red = C[:, 0] > 2 * np.maximum(C[:, 1], C[:, 2]); e = R.scales(P, N, np.full(len(P), .085)); return np.where(red[:, None], C * (.5 + .75 * R.ss(0, .6, e))[:, None], C)
    R.byplace(plumes, only=['Body'])
    wings = [b.name for b in R.rig.data.bones if b.name.startswith('wing')]; W = [(o.matrix_world @ v.co, w) for o in R.mob for v, w in zip(o.data.vertices, R.weights(o)) if sum(w.get(b, 0) for b in wings) > .5]
    # Where the wing's foremost edge runs, out along it: the hand's breadth behind that is black, and the quills' tips.
    lo, hi = {}, {}
    for p, _ in W: k = round(abs(p.x) / .1); lo[k] = min(lo.get(k, 9), p.y); hi[k] = max(hi.get(k, -9), p.y)
    at = lambda t, x: t.get(round(abs(x) / .1), 0)
    cloth('black', lambda p: p.y < at(lo, p.x) + .10 + .04 * math.sin(abs(p.x) * 24), lambda p: (abs(p.x) / 2.4, .5 + .4 * math.sin(p.x * 40)), .012, bones=wings, light=.6)
    cloth('black', lambda p: p.y > at(hi, p.x) - .09, lambda p: (abs(p.x) / 2.4, .5 + .4 * math.sin(p.x * 40)), .01, bones=wings, light=.5)
    for i in range(13): a = 2 * math.pi * i / 13; h = R.round_((0, -.16, 1.68), (math.cos(a), .1, math.sin(a))); h and h.p.z > 1.55 and R.feather('white', h, V(math.cos(a) * 1.1, .55, math.sin(a) * 1.1), .22, .05, (-math.sin(a), 0, math.cos(a)), t=.03)
    for s in BOTH: K.tube(R.part('plume'), R.swatches['plume'], [(s * .05, .7, .98), (s * .16, 1.1, .96), (s * .3, 1.55, 1.05), (s * .46, 2.0, 1.22), (s * .58, 2.4, 1.36)], [.05, .055, .05, .04, 0], {'tail_1': 1.0}, sides=7)


# ---- The infernal ----
def crag(c0, axis, L, prof, w, seed, n=9, spike=0, out=(0, 0, 0), squash=1.0, skip=(), hot=0.0, sw='rock', lean=.25, front=(0, -1, 0)):
    """A broken boulder: flat faces round an axis from its split top (`c0`) to its foot, no two alike, the top torn up into
    splinters `spike` long; `skip`: columns left open (from the front round); `hot`: how much of its foot glows."""
    g = np.random.default_rng(seed); a = V(*axis).normalized(); f = (V(*front) - a * V(*front).dot(a)).normalized(); r = a.cross(f); c0 = V(*c0); m = len(prof)
    P = [[c0 + a * (L * (i / (m - 1)) + (0 if i in (0, m - 1) else L * g.uniform(-.06, .06))) + (f * math.cos(q) + r * math.sin(q) * squash) * R_ * g.uniform(.86, 1.12) for q in (2 * math.pi * (k + .5 * (i % 2)) / n for k in range(n))] for i, R_ in enumerate(prof)]
    def melt(ts): R.part('molten').add([P[i][k % n] for i, k in ts], [tuple(range(3))], [[K.swatch_uv(R.swatches['molten'], min(.98, max(.02, (k + .5 * (i % 2)) / n * .97)), min(.97, max(.03, 1 - (i / (m - 1) - 1 + hot + .5 / (m - 1)) / hot))) for i, k in ts]], w)
    def face(vs, v0, name=sw): u = g.uniform(.1, .9); q = v0 + g.uniform(-.2, .2); R.part(name).add(vs, [tuple(range(len(vs)))], [[K.swatch_uv(R.swatches[name], u, min(.97, max(.03, q + .08 * (t % 2)))) for t in range(len(vs))]], w)
    for i in range(m - 1):
        for k in range(n):
            if k in skip: continue
            k2 = (k + 1) % n; A, B_, C, D = P[i][k], P[i][k2], P[i + 1][k2], P[i + 1][k]; h = (i + .5) / (m - 1) > 1 - hot
            if h and hot > .5 and i >= m - 2: [R.part('fireglow').add(list(t), [(0, 1, 2)], [[K.swatch_uv((0, 0), .5, .5)] * 3], w) for t in ((A, D, C), (A, C, B_))]; continue
            if h and hot <= .5: [R.part('emberglow').add(list(t), [(0, 1, 2)], [[K.swatch_uv((0, 0), .5, .5)] * 3], w) for t in ((A, D, C), (A, C, B_))]; continue
            if h: melt(((i, k), (i + 1, k), (i + 1, k + 1))); melt(((i, k), (i + 1, k + 1), (i, k + 1))); continue
            for t in ((A, D, C), (A, C, B_)): face(t, .3 + .45 * (1 - i / m))
    for k in range(n):
        if k in skip: continue
        A, B_ = P[0][k], P[0][(k + 1) % n]; mid = (A + B_) / 2; o = (mid - c0).normalized(); tip = mid - a * spike * g.uniform(.45, 1.1) + o * spike * lean + V(*out) * g.uniform(.5, 1); inn = mid - o * (mid - c0).length * .3 + a * L * .06
        if spike:
            for t in ((A, B_, tip), (B_, inn, tip), (inn, A, tip)): face(t, .62)
    if not skip: q = [p - (p - c0) * .3 + a * L * .08 for p in P[0]]; R.part('fireglow').add(q, [tuple(range(n))], [[K.swatch_uv((0, 0), .5, .8)] * n], w)
    under = 'fireglow' if hot > .5 else 'emberglow' if hot else sw; R.part(under).add(P[-1], [tuple(range(n))[::-1]], [[K.swatch_uv(R.swatches[under], .5, .1)] * n], w)
def claws(c, d, w, n, L, r, across, seed=1):
    g = np.random.default_rng(seed)
    for i in range(n): u = 2 * i / (n - 1) - 1; B.horn(R.part('fireglow'), R.swatches['fireglow'], [V(*c) + V(*across) * u, V(*c) + V(*across) * u * 1.15 + V(*d) * L * .5, V(*c) + V(*across) * u * 1.05 + V(*d) * L * g.uniform(.85, 1.1)], r, w, sides=4)
def kraator():      # (none of the infernal's round stones: his own broken boulders on its bones, fire between them (BURNING, mounts.ts))
    R.swatch('rock', '1e1410', '7a5846'); R.swatch('ember', 'd84008', 'ffc83c'); R.swatch('hot', 'ff9010', 'fff2a0'); R.swatch('molten', '6a2c14', 'fff08c'); R.paint(R.swatches['molten'], molten); R.swatch('face', '1c1210', '543a2e')
    R.cut(lambda p: True); R.glow('fireglow', (1.0, .36, .0), .75); R.glow('emberglow', (1.0, .13, .01), .7)
    for s in BOTH:
        x = SIDE[s]; ua, la, ha, ul, ll, ft = ({b + x: 1.0} for b in ('upperarm', 'lowerarm', 'hand', 'upperleg', 'lowerleg', 'foot'))
        crag((s * .3, -.1, 1.36), (s, 0, -.08), .5, (.24, .3, .29, .2, .08), ua, 3 + s, 9, .3, (0, 0, .1), hot=.24)
        crag((s * .78, -.1, 1.32), (s, 0, 0), .3, (.13, .175, .185, .17), la, 5 + s, 8, .14, (0, 0, .03))
        crag((s * 1.05, -.11, 1.31), (s, 0, 0), .24, (.17, .185, .17, .13), ha, 7 + s, 8, 0, hot=.99); claws((s * 1.27, -.11, 1.31), (s, -.15, -.1), ha, 4, .2, .055, (0, .13, 0)); claws((s * 1.12, -.25, 1.3), (s * .5, -1, 0), ha, 2, .13, .05, (0, 0, .04))
        crag((s * .19, -.02, .78), (s * .12, 0, -1), .32, (.13, .16, .15, .08), ul, 9 + s, 8, .16, (s * .06, 0, 0), hot=.2)
        crag((s * .2, -.02, .42), (0, 0, -1), .26, (.13, .16, .175, .19), ll, 11 + s, 8, .2, (0, -.03, 0)); crag((s * .2, -.05, .2), (0, -.05, -1), .2, (.19, .2, .22, .25), ft, 13 + s, 9, 0, hot=.99)
    # The chest: a split shell, open down the front on a glowing heart barred with stone; a dark little face in the fire.
    ch = {'chest': 1.0}; crag((0, -.04, 1.5), (0, .03, -1), .6, (.27, .31, .29, .23, .1), ch, 21, 11, .26, skip=(0, 10), lean=.05, squash=1.12)
    K.tube(R.part('fireglow'), R.swatches['fireglow'], [V(0, -.08, 1.5), V(0, -.12, 1.35), V(0, -.13, 1.15), V(0, -.06, .93)], [.13, .17, .16, .05], ch, sides=8)
    for i, z in enumerate((1.22, 1.13, 1.04, .96)):
        for s in BOTH: k = 1 - i * .12; B.horn(R.part('rock'), R.swatches['rock'], [V(s * .24 * k, -.2, z + .04), V(s * .15 * k, -.31, z + .01), V(s * .035, -.33, z - .02)], .05, ch, sides=4)
    hd = {'head': 1.0}; crag((0, -.17, 1.6), (0, .08, -1), .26, (.05, .11, .115, .06), hd, 23, 7, .07, sw='face', squash=.9, lean=0)
    for s in BOTH: B.horn(R.part('fireglow'), R.swatches['fireglow'], [V(s * .02, -.285, 1.475), V(s * .05, -.285, 1.495), V(s * .085, -.265, 1.515)], .014, hd, sides=4)
    K.ball(R.part('ember'), R.swatches['ember'], (0, -.262, 1.4), .042, hd, rings=4, sides=7)
    crag((0, -.02, .92), (0, 0, -1), .26, (.13, .17, .13, .02), {'hips': 1.0}, 25, 8, 0, hot=.35)


def molten(u, v):
    """Rock cracked through by fire, hotter toward its foot."""
    g = np.random.default_rng(4); q = g.random((16, 2)); d = np.sort(np.stack([np.hypot(np.minimum(abs(u - a), 1 - abs(u - a)), v - b) for a, b in q]), 0); e = d[1] - d[0]
    hot = R.mix(R.rgb(252, 120, 16), R.rgb(255, 232, 110), 1 - R.ss(.1, .75, v)); rock = R.rgb(96, 58, 38) * np.ones_like(hot); k = R.ss(.015, .06, e) * R.ss(.12, .5, v); return rock * k + hot * (1 - k)


# ---- Those a new coat alone couldn't make ----
def every(c, light=1.0, **k): return dict(**k), tone(c), light


def behemoth():
    # WoW's: a weathered grey-tan giant, thin turquoise swirls on his shoulders, a pale-daubed face, his head sunk in a leather
    # collar edged with bronze, bronze plates on brown at his wrists and shins.
    skin = ['302820', '685c4c', '8c806a', 'b8ac90']
    R.cut(lambda p: p.z > 2.12 and abs(p.x) < .13)   # (the ordinary one's crest of hair)
    split('head', ['head']); R.coat((dict(hue=(270, 24), sat=(.08, 1), val=(.3, 1)), skin, 1.0), (dict(hue=(120, 200), val=(.4, 1)), skin, .9), only=['head'])
    R.coat((dict(hue=(205, 329), sat=(.05, 1), val=(0, .5)), ['1c0c06', '4c2414', '7c4024', 'a86838'], 1.4), (dict(hue=(330, 14), sat=(.6, 1)), ['3c1c0c', '6c3820', '94502c'], 1.0), (dict(hue=(290, 329), sat=(.3, 1)), skin, 1.3), (dict(hue=(150, 185), sat=(.1, 1), val=(0, .85)), skin, .95), (dict(sat=(0, .08), val=(0, .78)), ['3c2008', '845018', 'b88038', 'e0b468'], 1.1), (dict(), skin, .9))
    c_ = lambda *v: np.array(v, dtype=np.float32) / 255
    def hide(P, N, C, B):
        mx, mn = C.max(-1), C.min(-1); bare = (mx - mn) / np.maximum(mx, .01) < .4; X = np.abs(P[:, 0]); z = P[:, 2]
        # The muscle: darker under, in the folds and down the limbs, paler on the crown of each mass.
        out = C * (.74 + .3 * R.ss(-.5, .8, N[:, 2]) + .2 * (R.grain(P, .16, 3) - .5) + .1 * (R.grain(P, .05, 8) - .5))[:, None] * (.86 + .2 * R.ss(.3, 1.6, z))[:, None]
        # Turquoise thorns curling over the shoulder and arm.
        arm = np.isin(B, ['upperarm.l', 'upperarm.r', 'chest']) & (X > .45); th = np.arctan2(P[:, 1] + .1, z - 1.65); r = np.hypot(P[:, 1] + .1, z - 1.65)
        for k, (x0, bend) in enumerate(((.66, .1), (.86, -.08))):
            t = (th - (-2.1 + k * .5)) / 2.6; line = x0 + bend * np.sin(t * 5); thick = .055 * np.sin(np.clip(t, 0, 1) * math.pi) ** .7 * (.55 + .45 * np.abs(np.sin(t * 9)))
            m = arm & (t > 0) & (t < 1) & (np.abs(X - line) < thick); edge = m & (np.abs(X - line) > thick - .012); out[m] = R.mix(out, c_(70, 158, 170) * (.6 + .7 * mx)[:, None], .82)[m]; out[edge] *= .55
        # His face daubed in pale stripes, a turquoise bar under each eye.
        head = (B == 'head') & (P[:, 1] < -.3) & (X < .24)
        s = head & (np.abs(np.sin(X * 21 + .5)) > .8) & (z > 1.86); out[s] = R.mix(out, c_(214, 212, 196), .7)[s]
        s = head & (np.abs(z - 1.9 + X * .35) < .02) & (X > .06); out[s] = R.mix(out, c_(74, 168, 180), .85)[s]
        return np.where(bare[:, None], out * np.array([.74, .72, .64]), C * (.75 + .4 * R.grain(P, .07, 5))[:, None])
    R.byplace(hide, only=['head']); R.byplace(hide)
    R.swatch('leather', '2c140c', '7c4024', rim='b88038'); R.swatch('tusk', '7c6848', 'ece0bc', bands=4); R.swatch('gold', '6c4412', 'd09c44'); R.swatch('teal', '1c6474', '58b4c0'); R.swatch('skin', '6c604e', '988c74'); K.ball(R.part('skin'), R.swatches['skin'], (0, -.16, 2.07), (.2, .34, .1), {'head': 1.0}, rings=7, sides=14)
    # The collar: a broad leather ruff standing round his jaw, bronze at both edges, a turquoise stone at the throat.
    w = {'chest': 1.0}; loop = lambda rx, ry, y0, z0, tilt: [(rx * math.sin(a), y0 - ry * math.cos(a), z0 + tilt * (1 - math.cos(a)) / 2) for a in np.linspace(0, 2 * math.pi, 25)]
    lo, hi = loop(.52, .56, -.26, 1.42, .4), loop(.6, .66, -.3, 1.62, .42)
    R.part('leather').add(lo[:-1] + hi[:-1], [(i, (i + 1) % 24, 24 + (i + 1) % 24, 24 + i) for i in range(24)] + [(24 + i, 24 + (i + 1) % 24, (i + 1) % 24, i) for i in range(24)], [[K.swatch_uv(R.swatches['leather'], x, y) for x, y in ((.1, .3), (.9, .3), (.9, .7), (.1, .7))]] * 48, w)
    for q, r in ((lo, .035), (hi, .045)): K.tube(R.part('gold'), R.swatches['gold'], q, [r] * 25, w, sides=6, cap_end=False)
    K.ball(R.part('teal'), R.swatches['teal'], (0, -.92, 1.52), .085, w, rings=5, sides=10); R.ring('gold', (0, -.9, 1.52), (0, -.95, 1.52), .115, .1, w, sides=10)
    R.cut(lambda p: p.y < -.78 and p.z < 1.78 and abs(p.x) < .6)
    for s in BOTH:   # (his tusks: out of the corners of his mouth, ringed, down over the collar to his chest)
        B.horn(R.part('tusk'), R.swatches['tusk'], [(s * .15, -.62, 1.74), (s * .27, -.9, 1.72), (s * .35, -1.0, 1.46), (s * .33, -1.0, 1.16), (s * .22, -1.1, .98)], .085, {'head': 1.0}, sides=8); R.ring('gold', (s * .26, -.88, 1.725), (s * .32, -.97, 1.62), .1, .1, {'head': 1.0}, sides=10)


def moss(coat_, bark, flowers=None):
    limbs = [b + s for s in SIDE.values() for b in ('lowerarm', 'wrist', 'hand', 'handslot', 'upperleg', 'lowerleg', 'foot', 'toes')]
    split('limbs', limbs); R.coat((dict(hue=(20, 60), sat=(0, .5), val=(.5, 1)), tone(bark[2]), 1.0), (dict(), bark, 2.3), only=['limbs'])
    R.coat((dict(hue=(20, 55), sat=(.05, 1), val=(.6, 1)), tone('e8d890'), 1.0), (dict(hue=(340, 20), sat=(.4, 1)), bark, 1.1), (dict(), coat_, 1.7))
    R.swatch('moss', coat_[0], coat_[2], bands=0); R.swatch('moss2', coat_[1], coat_[3]); R.swatch('bark', bark[0], bark[3], bands=7)
    # Moss hanging in long tongues from the shoulders, the breast, the brow and the wrists.
    for ring_, (z, r, n, L, wd) in enumerate(((1.42, .62, 17, .52, .1), (1.2, .55, 15, .5, .1), (1.52, .4, 12, .42, .1))):
        for i in range(n):
            a = 2 * math.pi * (i + .5 * (ring_ % 2)) / n
            if abs(((a + math.pi) % (2 * math.pi)) - math.pi) < .42: continue   # (his face)
            o = V(math.sin(a), -math.cos(a), 0); h = R.round_((0, -.1, z), o)
            if h: R.feather('moss2' if (i + ring_) % 3 == 0 else 'moss', R.Hit(h.p + o * .03, h.n, h.w), V(0, 0, -1) + o * .16, L * (1 - .3 * (i % 2)), wd, (o.y, -o.x, 0), t=.035)
    for i in range(7): x = -.18 + .06 * i; h = R.front(x, .98 + .02 * (i % 2)); h and R.feather('moss' if i % 2 else 'moss2', R.Hit(h.p + V(0, -.03, 0), h.n, {'head': 1.0}), (0, -.1, -1), .5 - .5 * abs(x), .05, (1, 0, 0), t=.03)
    for s in BOTH:
        for i in range(9): a = 2 * math.pi * i / 9; o = V(0, math.cos(a), math.sin(a)); h = R.round_((s * .72, -.16, 1.08), o); h and R.feather('moss', h, V(s * .9, 0, 0) + o * .3, .26, .08, (0, -math.sin(a), math.cos(a)), t=.03)
        # Split wood standing out at elbow and shin.
        for x, q, L in ((.86, (0, .3, 1), .34), (.95, (0, -1, .3), .3), (1.05, (0, .6, .8), .26)): h = R.round_((s * x, -.16, 1.08), q); h and R.board('bark', h, V(s * .8, 0, 0) + V(*q) * .5, V(0, -q[2], q[1]), L, .07, t=.05, shape=(.8, 1, .8, .45, 0))
        for z, y in ((.36, -1), (.28, .4)): h = R.round_((s * .22, 0, z), (s * .5, y, 0)); h and R.board('bark', h, (s * .35, y * .3, .9), (y, -s * .5, 0), .3, .07, t=.05, shape=(.8, 1, .8, .45, 0))
    if flowers:
        R.swatch('petal', *flowers)
        for x, y in ((-.42, -.3), (.05, -.2), (.4, -.32), (-.1, .12), (.62, -.05), (-.66, -.1)):
            h = R.top(x, y)
            for i in range(6): a = i * math.pi / 3; o = V(math.cos(a), math.sin(a), .55); R.feather('petal', h, o, .17, .05, (-math.sin(a), math.cos(a), 0), t=.02)


def sludge(): moss(['14160a', '34380f', '60661c', '949a38'], ['32140a', '7c3818', 'b8602c', 'e8a068'], ('b04008', 'ffa428')); R.lamp('glow', (1, .25, .08), .9)
def meshlok(): moss(['101a08', '2c4410', '547820', '88a838'], ['143438', '347074', '68a8a4', 'b0dcd0']); R.lamp('glow', (.4, .95, 1), .9)


def verek():
    legs = [b.name for b in R.rig.data.bones if b.name.startswith(('FrontLowerLeg', 'BackLowerLeg', 'FF', 'BackUpperLeg'))]
    split('legs', legs); R.coat((dict(), ['0c0606', '2c1614', '4c2c28', '7c5850'], .75), only=['legs'])
    R.coat((dict(hue=(110, 200), sat=(.5, 1), val=(.45, 1)), tone('c02410'), 1.0), (dict(hue=(62, 200), sat=(.12, 1)), ['3c0402', '9c1006', 'dc2812', 'f04c28'], 1.9), (dict(hue=(20, 75), sat=(.02, .4), val=(.15, .8)), ['8c1c02', 'd84404', 'ff8c0c', 'ffc020'], 1.05))
    R.swatch('fire', 'c82404', 'ff9410'); R.swatch('core', 'ff8c04', 'ffee38')
    for i, y in enumerate(np.linspace(-1.95, .35, 13)):
        k = math.sin(math.pi * min(1, (i + 2.5) / 14)); h = R.top(0, y)
        if h:
            R.feather('core', h, (0, 1, .75), .78 * k, .21, (0, -.6, .8), bend=(0, -.12, .1), t=.07)
            for s in BOTH: g = R.top(s * .13, y + .05); g and R.feather('fire', g, (s * .55, 1, .7), .6 * k, .17, (0, -.6, .8), t=.06)


def fulgorge():
    R.coat((dict(hue=(200, 330), sat=(.05, 1)), ['1c0410', '6c1028', 'a8243c', 'd86068'], 1.6), (dict(hue=(170, 220), sat=(.1, 1)), ['3c0614', '94142c', 'd03848', 'f08c80'], 1.0), (dict(hue=(0, 45), sat=(.35, 1)), ['2c1008', '84401c', 'b8743c', 'dcb078'], 1.0))
    R.swatch('red', '4c0818', 'cc3040'); R.swatch('hood', '6c0c24', 'dc4450')
    # Long curved spines in pairs up the neck, and the four-pointed hood its jaws open in.
    for i, (b, z) in enumerate((('sp2', 1.6), ('sp3', 1.95), ('sp3', 2.25), ('sp4', 2.55), ('sp4', 2.8))):
        for s in BOTH: h = R.side(s, .1, z); h and B.horn(R.part('red'), R.swatches['red'], [h.p, h.p + V(s * .3, -.1, -.02), h.p + V(s * .55, -.12, .2), h.p + V(s * .66, -.1, .5)], .09 + .01 * i, h.w, sides=6)
    c = R.middle('head')
    for a in (35, 80, 125): 
        for s in BOTH: q = math.radians(a); o = V(s * math.sin(q), 0, math.cos(q)); h = R.round_(tuple(c), o); h and R.feather('hood', h, o * .75 + V(0, -.6, 0), .62, .2, (math.cos(q) * s, 0, -math.sin(q)), bend=(0, -.2, 0), t=.06)


def nuramoc():
    R.coat((dict(hue=(200, 260)), ['061c24', '10444c', '2c7c80', '74c0bc'], 1.7), (dict(hue=(23, 46), sat=(.5, 1), val=(.55, 1)), ['4c1468', '9c38b0', 'dc6cdc', 'f8b0f4'], 1.0), (dict(hue=(340, 34), sat=(.4, 1)), ['240c38', '5c2484', '9444b8', 'd084e0'], 1.35), (dict(hue=(20, 60), sat=(.05, .5)), ['2c1048', '6c3498', 'a45ccc', 'e4b0f0'], 1.0))
    R.swatch('plate', '082830', '3c98a0', rim='8cdcd8'); R.swatch('blade', '103c48', '98f0f0')
    wings = [b.name for b in R.rig.data.bones if b.name.startswith(('wing', 'finger')) and not b.name.startswith('fingers')]; lo = {}
    for o in R.mob:
        for v, w in zip(o.data.vertices, R.weights(o)):
            if sum(w.get(b, 0) for b in wings) > .5: p = o.matrix_world @ v.co; k = round(abs(p.x) / .15); lo[k] = min(lo.get(k, 9), p.y)
    cloth('plate', lambda p: p.y < lo.get(round(abs(p.x) / .15), 0) + .22, lambda p: ((abs(p.x) * 2.2) % 1, .55), .02, bones=wings, light=.6)
    for s in BOTH:
        for x in np.linspace(.5, 2.9, 9): h = R.top(s * x, lo.get(round(x / .15), 0) + .1); h and R.spike('blade', h, .3, .07, d=(s * .7, .5, .5), lean=.7, sides=4)
        for b in ('forearm', 'shin', 'thigh', 'upperarm'):
            m = R.middle(b + ('.L' if s > 0 else '.R'))
            for q in ((s, -.6, .1), (0, -1, .2)): h = R.round_(tuple(m), q, .3); h and R.board('plate', R.Hit(h.p + h.n * .02 + V(0, 0, .14), h.n, h.w), (0, 0, -1), (q[1], -q[0], 0), .34, .11, t=.05, shape=(.7, 1, .9, .5, 0))
    for y in np.linspace(-.35, 1.2, 9): h = R.top(0, y); h and R.board('plate', h, (0, .8, .35), (1, 0, 0), .34, .17, t=.05, shape=(.8, 1, .8, .45, 0))


def lochcroc():
    # WoW's: a short broad snout, a yellow-green back in plates barred with black, gold and orange scales with dark edges down
    # the sides and legs, a webbed crest either side.
    bulk = lambda p, k: V(p.x * (1 + .3 * k * min(1, max(0, (-1.0 - p.y) / .5))), min(p.y, -1.0) * .72 - .28 if p.y < -1.0 else p.y, p.z)
    R.bulk({b.name: 1 for b in R.rig.data.bones if b.name.split('.')[0] in ('head', 'jaw', 'snout', 'neck')}, bulk)
    c_ = lambda *v: np.array(v, dtype=np.float32) / 255
    def hide(P, N, C, B):
        mx, mn = C.max(-1), C.min(-1); sat = (mx - mn) / np.maximum(mx, .01); X, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; keep = (C[:, 0] > C[:, 1] * 1.5) | ((sat < .2) & (mx > .55))   # (his mouth, claws and teeth)
        legs = np.array([b.split('.')[0] in ('upperarm', 'forearm', 'hand', 'fingers', 'midarm', 'midfore', 'midhand', 'midfingers', 'thigh', 'shin', 'foot') for b in B]); lump = R.grain(P, .12, 2); up = R.ss(.25, .8, N[:, 2] + .25 * (lump - .5)) * (X < .34)
        e = R.scales(P, N, np.where(legs, .06, .075)[:, None][:, 0]); lit = R.ss(.02, .5, e)[:, None]
        # Sides and legs: orange to gold, patches of moss green, a dark edge to each scale; the belly pale.
        out = R.mix(c_(158, 84, 26), c_(238, 180, 72), R.ss(.2, .8, R.grain(P, .1, 5))[:, None]); out = R.mix(out, c_(104, 116, 36), (R.ss(.56, .74, R.grain(P, .17, 9)) * .85)[:, None]); out = R.mix(c_(58, 34, 14), out, .3 + .7 * lit)
        out = R.mix(out, c_(232, 204, 136), (R.ss(-.35, -.8, N[:, 2]) * (~legs))[:, None] * .9)
        # The back: plates running across it in a shallow arrow, green to yellow, every fourth line of them black.
        q = (y + X * .35) / .085; row = np.floor(q); f = q - row; plate = R.mix(c_(84, 104, 22), c_(206, 206, 74), (R.ss(0, .7, f) * (.55 + .45 * lump))[:, None]); plate = np.where((row % 3 == 0)[:, None], plate * np.array([.26, .24, .2]), plate); plate = plate * (1 - .35 * (R.ss(.1, .2, X) * R.ss(.3, .2, X)))[:, None]
        out = R.mix(out, plate, (up * (~legs) * (y > -1.0))[:, None])
        # The head gold, dark round the eyes and down the nose.
        out = np.where(((y < -.98) & ~legs)[:, None], R.mix(R.mix(c_(150, 84, 26), c_(244, 204, 84), R.ss(-.2, .7, N[:, 2])[:, None]) * (.75 + .35 * lit), c_(48, 40, 16), (R.ss(.62, .78, R.grain(np.stack([X, y, z], -1), .055, 4)) * .8)[:, None]), out)
        return np.where(keep[:, None], C, out * (.68 + .22 * R.ss(-.6, .9, N[:, 2]))[:, None])
    R.byplace(hide, only=['Body'])
    R.swatch('web', '5c3c14', 'c89848', bands=3); R.swatch('spine', '6c4c1c', 'f8e8b0')
    # The crest: a tall web either side of the back from the brow to the haunch, stiffened by pale spines.
    for s in BOTH:
        ys = np.linspace(-.92, .75, 12); H = [R.top(s * .17, y) for y in ys]; top = []
        for i, h in enumerate(H): L = .27 * math.sin(math.pi * (i + 1.6) / 14.5) ** .8; top.append(h.p + V(s * .16, .1, 1).normalized() * L); B.horn(R.part('spine'), R.swatches['spine'], [h.p - V(0, 0, .02), h.p.lerp(top[-1], .55), top[-1] + V(s * .02, .05, .06)], .022, h.w, sides=3)
        for i in range(11):
            a, b, c, d = H[i].p, H[i + 1].p, top[i + 1].lerp(H[i + 1].p, .12), top[i].lerp(H[i].p, .12); m = (c + d) / 2 - V(0, 0, .07); u = lambda x, y: K.swatch_uv(R.swatches['web'], x, y)
            for q in (0, .012): R.part('web').add([p + V(s * q, 0, 0) for p in (a, b, c, m, d)], [(0, 1, 2, 3, 4) if q else (4, 3, 2, 1, 0)], [[u(0, 0), u(1, 0), u(1, 1), u(.5, .8), u(0, 1)] if q else [u(0, 1), u(.5, .8), u(1, 1), u(1, 0), u(0, 0)]], [H[i].w, H[i + 1].w, H[i + 1].w, H[i].w, H[i].w])


def rippa():
    split('face', ['head', 'jaw']); faces = [o.name for o in R.mob if o.name.endswith('face')]
    # Every texel by its hue along one scale, so what ran from teal to gold to rust runs from blue to cream to orange as smoothly.
    at = (10, 24, 31, 38, 60, 100, 150, 166, 178, 194); to = np.array([R.rgb(*(int(c[i:i + 2], 16) for i in (0, 2, 4))) for c in ('d86410', 'f08c24', 'f09830', 'fcf09c', 'e0f0a8', '90dcc0', '3cdcc8', '2cd4c8', '1c98bc', '1464a8')], dtype=np.float32)
    if to.max() > 2: to /= 255
    sea, spine, chin = (np.array(c, dtype=np.float32) / 255 for c in ((64, 230, 208), (72, 214, 214), (176, 240, 232)))
    def noise(h, w, n, seed):
        g = np.random.default_rng(seed).random((n + 1, n + 1)); y, x = np.linspace(0, n - 1e-3, h), np.linspace(0, n - 1e-3, w); i, j = y.astype(int), x.astype(int); fy, fx = (v * v * (3 - 2 * v) for v in (y - i, x - j)); fy = fy[:, None]
        return (g[i][:, j] * (1 - fx) + g[i][:, j + 1] * fx) * (1 - fy) + (g[i + 1][:, j] * (1 - fx) + g[i + 1][:, j + 1] * fx) * fy
    for only in (faces, None):      # (the head first, then what hasn't been painted)
        for im, nodes in R.images(only).values():
            w, h = im.size; px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4); c = px[..., :3]; mx, mn = c.max(-1), c.min(-1); d = np.where(mx == mn, 1, mx - mn); r, g, b = c[..., 0], c[..., 1], c[..., 2]
            hue = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60; sat = (mx - mn) / np.where(mx == 0, 1, mx)
            new = np.stack([np.interp(hue, at, to[:, k]) for k in range(3)], -1); n1, n2 = noise(h, w, 34, 5), noise(h, w, 60, 9)
            back = R.ss(172, 180, hue); new = R.mix(new, sea, (back * R.ss(.5, .68, n1) * .85)[..., None]); new = R.mix(new, to[1], (back * R.ss(.72, .8, n2) * .9)[..., None])      # (turquoise dapples and orange flecks on the blue)
            shade = np.interp(hue, (20, 38, 100, 166, 185), (.8, .74, .7, .6, .42)); new = new * np.clip(.45 + .55 * mx / shade, .3, 1.15)[..., None]
            pale = (hue > 28) & (hue < 62) & (sat < .36) & (mx > .3)
            if only is not faces: new = np.where(pale[..., None], spine * (.35 + .72 * mx)[..., None], new)
            else: keep = pale | (hue > 330) | (hue < 8) | (mx < .15) | ((hue > 36) & (hue < 56) & (sat > .7)); low = (hue > 140) & (sat < .42); new = np.where(low[..., None], chin * (.5 + .7 * mx)[..., None], new); new = np.where(keep[..., None], c, new)
            new = np.where((mx < .13)[..., None], c, new); px[..., :3] = np.clip(new, 0, 1); ni = bpy.data.images.new(('rippa_face_' if only else 'rippa_') + im.name, w, h); ni.pixels[:] = px.ravel(); ni.pack()
            for q in nodes: q.image = ni


def marus():     # Marus, on the worgen: his coat pale blue-grey and his mane black; a striped waistcoat, ragged breeches, a great curved blade
    from_coats('worgen', dict(fur='7c94b4', cloth='6c6034', leather='4c3824'))
    # The ordinary one's gold: its rings at the arm and shin, its apron and belt, the claws at its elbows.
    def off(lo, hi):
        if lo.x * hi.x > 0 and .88 < min(abs(lo.x), abs(hi.x)) and max(abs(lo.x), abs(hi.x)) < 1.37 and 1.5 < lo.z: return None
        if lo.z > .1 and hi.z < .5 and .2 < hi.x - lo.x < .3 and hi.y - lo.y < .3: return None
        return None if lo.x < -.15 and hi.x > .15 and .2 < lo.z < 1.1 and hi.z < 1.17 else 0
    islands(off)
    R.coat((dict(sat=(0, .16), val=(.35, 1)), ('0c0c14', '20222e', '3c4052', '646a80'), 1.0), only=['Worgen']) if False else None
    def dark(P, N, C, B):     # the mane, by where it grows: over the head and down the spine
        x, y, z = P.T; m = (np.abs(x) < .19) & ((z > 1.93) & np.isin(B, ('head',)) & (np.hypot(x / .13, (z - 2.1) / .14) < 1.4) & (y < -.1) & ((np.abs(x) < .05) | (z > 1.99)) | np.isin(B, ('chest', 'spine')) & (y > .02) & (np.abs(x) < .17)); v = C.max(1)
        out = C.copy(); out[m] = (np.array(R.rgb(26, 28, 40))[None] * (.5 + 1.1 * v[:, None]))[m]; return out
    R.byplace(dark); R.swatch('vest', '3c3818', '8c8448', bands=5); R.swatch('rag', '1c120c', '64462c', bands=3); R.swatch('wrap', '1c1410', '5c4634', bands=5); R.swatch('steel', '5c6c74', 'd4e4e4', rim='f4fcfc'); R.swatch('gold', '6c4c14', 'd8b04c'); R.swatch('haft', '3c2c20', 'a48c74', bands=7)
    # The waistcoat, open at the neck, a belt under it with its buckle.
    cloth('vest', lambda p: 1.1 < p.z < 1.98 and abs(p.x) < .55 and not (p.y < -.2 and p.z > 1.72 - .5 * abs(p.x)), lambda p: (.5 + p.x / 1.0, (p.z - 1.1) / .9), .045, planes=(((0, 0, 1.12), (0, 0, 1)), ((.5, 0, 0), (-1, 0, 0)), ((-.5, 0, 0), (1, 0, 0))), bones=('hips', 'spine', 'chest', 'upperarm.l', 'upperarm.r'))
    band('wrap', (0, 0, 1.1), .05, {'hips': 1.0}, .05); h = R.front(0, 1.1); K.ball(R.part('gold'), R.swatches['gold'], tuple(h.p + V(0, -.07, 0)), .06, {'hips': 1.0}, rings=5, sides=8)
    # Breeches torn off at the thigh.
    for s in BOTH:
        b_ = ('hips', 'upperleg' + SIDE[s]); cloth('rag', lambda p: .62 < p.z < 1.12 and p.x * s > -.02, lambda p: (.5 + p.y / .7, (p.z - .6) / .5), .05, planes=(((0, 0, .7), (0, 0, 1)),), bones=b_)
        for a in np.linspace(0, 2 * math.pi, 8)[:7]: o = V(math.sin(a), -math.cos(a), 0); h = R.round_((s * .27, 0, .74), tuple(o)); h and R.spike('rag', R.Hit(h.p + o * .03, (o * .3 + V(0, 0, -1)).normalized(), {'upperleg' + SIDE[s]: 1.0}), .2, .1, sides=4)
        cloth('wrap', lambda p: 1.0 < p.x * s < 1.4 and p.z > 1.4, lambda p: ((abs(p.x) - 1.0) / .3, .5), .035, planes=(((s * 1.06, 0, 0), (s, 0, 0)), ((s * 1.3, 0, 0), (-s, 0, 0)))); band('wrap', (s * .28, .02, .32), .075, {'lowerleg' + SIDE[s]: 1.0}, .03, 16, .3)
    hand = {'handslot.r': 1.0}; t = V(-1.75, -.12, 1.62); d = V(0, -1, -.05).normalized(); up = V(0, 0, 1); side = d.cross(up)
    K.tube(R.part('haft'), R.swatches['haft'], [t + d * q for q in np.linspace(-.55, .95, 7)], [.045] * 7, hand, sides=8); [R.ring('gold', t + d * q, t + d * (q + .07), .055, .06, hand) for q in (.6, .9)]
    # The blade: standing off the haft's end, curved back on itself like a reaper's.
    P = [t + d * .78 - up * .04, t + d * .86 - up * .4, t + d * .8 - up * .78, t + d * .6 - up * 1.1, t + d * .34 - up * 1.32]; W = [.15, .17, .16, .11, .01]; vs, fs, uv = [], [], []
    for p, w, q in zip(P, W, range(5)):
        g = (P[min(q + 1, 4)] - P[max(q - 1, 0)]).normalized(); o = g.cross(side).normalized(); vs += [p - o * w, p + side * .03, p + o * w, p - side * .03]
    for q in range(4):
        for k in range(4): a, b = q * 4 + k, q * 4 + (k + 1) % 4; fs.append((a, b, b + 4, a + 4)); uv.append([K.swatch_uv(R.swatches['steel'], .5, (1 if i % 2 else .1)) for i in (k, (k + 1) % 4, (k + 1) % 4, k)])
    fs.append((3, 2, 1, 0)); uv.append([K.swatch_uv(R.swatches['steel'], .5, .5)] * 4); R.part('steel').add(vs, fs, uv, [hand] * len(vs))


def vigdis():     # Vigdis, on the Vrykul maiden: a deep brown hood with a pale roll at its edge, laced sleeves, breeches, a bow and its quiver
    from_coats('vrykulmaiden', dict(leather='5c3018'))
    def off(lo, hi):     # (her tail of hair and plaits, the sword and the shield)
        if lo.y > .06 and lo.z > 1.5 and hi.z < 2.3: return None
        if hi.x - lo.x < .12 and 1.3 < lo.z < 1.95 and hi.z < 1.99 and hi.y < -.03 and .07 < min(abs(lo.x), abs(hi.x)) < .2: return None
        return None if lo.x * hi.x > 0 and (max(abs(lo.x), abs(hi.x)) > .83 or hi.x - lo.x < .06 and lo.x > .55 and hi.y - lo.y < .06) else 0
    islands(off)
    def hose(P, N, C, B):
        m = np.isin(B, ('upperleg.l', 'upperleg.r', 'lowerleg.l', 'lowerleg.r')) & (P[:, 2] > .3) & (P[:, 2] < .95); arm = np.char.find(B.astype(str), 'upperarm') >= 0; v = C.max(1)[:, None]; out = C.copy()
        out[m] = (np.array(R.rgb(78, 72, 72))[None] * (.45 + .7 * v))[m]; out[arm] = (np.array(R.rgb(150, 120, 84))[None] * (.4 + .7 * v) * (.75 + .25 * (np.sin(P[:, 0] * 70) > 0))[:, None])[arm]; return out
    R.byplace(hose); R.swatch('sleeve', '5c4424', 'b8925c', bands=6)
    for s in BOTH: cloth('sleeve', lambda p: .3 < p.x * s < .68, lambda p: ((abs(p.x) - .3) / .35, .5), .02, planes=(((s * .6, 0, 0), (-s, 0, 0)),), bones=('upperarm' + SIDE[s], 'lowerarm' + SIDE[s]))
    R.swatch('hood', '30100c', '8c3c24'); R.swatch('roll', '6c3c1c', 'd49c5c'); R.swatch('bow', '3c200c', 'a87038', bands=5); R.swatch('string', 'b8a888', 'f0e4c8'); R.swatch('feather', '6c1c10', 'd86c3c')
    w = {'head': 1.0}; c = V(0, 0, 1.9)
    vs, fs, uv = [], [], []; n, k = 9, 11     # the hood: a shell from brow to nape, its two edges meeting under the chin
    for i in range(n):
        u = i / (n - 1); y = -.2 + .42 * u; r = .19 - .03 * abs(u - .45) - .12 * max(0, u - .7) / .3
        for j in range(k): a = math.pi * (-.86 + 1.72 * j / (k - 1)); vs.append(V(math.sin(a) * r * 1.02, y + .05 * max(0, -math.cos(a)) , 1.91 + math.cos(a) * r * (1.14 if math.cos(a) > 0 else 1.35)))
    for i in range(n - 1):
        for j in range(k - 1): a = i * k + j; fs.append((a, a + 1, a + k + 1, a + k)); uv.append([K.swatch_uv(R.swatches['hood'], .5, .85 - .5 * q / n) for q in (i, i, i + 1, i + 1)])
    m0 = len(fs); fs += [tuple(reversed(f)) for f in fs]; uv += [list(reversed(q)) for q in uv[:m0]]; R.part('hood').add(vs, fs, uv, [w] * len(vs)); K.tube(R.part('roll'), R.swatches['roll'], vs[:k], [.026] * k, w, sides=6)
    for s in BOTH: K.tube(R.part('hood'), R.swatches['hood'], [(s * .2 * math.sin(a), .02 - .17 * math.cos(a), 1.72 + .04 * -math.cos(a)) for a in np.linspace(0, math.pi, 10)], [.055] * 10, {'chest': 1.0}, sides=7)
    hand = {'handslot.l': 1.0}; g = R.hand('l') if hasattr(R, 'hand') else V(1.0, -.03, 1.54); P = [(-.2, .95), (.02, .78), (.1, .45), (.02, 0), (.1, -.45), (.02, -.78), (-.2, -.95)]; Q = [g + V(a, -b, 0) for a, b in P]
    K.tube(R.part('bow'), R.swatches['bow'], Q, [.016, .03, .036, .04, .036, .03, .016], hand, sides=7); K.tube(R.part('string'), R.swatches['string'], [Q[0], Q[-1]], [.008, .008], hand, sides=4); K.tube(R.part('roll'), R.swatches['roll'], [g + V(.02, .1, 0), g + V(.02, -.1, 0)], [.05, .05], hand, sides=8)
    b = {'chest': 1.0}; q0, q1 = V(-.16, .24, 1.2), V(.14, .24, 1.75); d = (q1 - q0).normalized(); K.tube(R.part('bow'), R.swatches['bow'], [q0, q0.lerp(q1, .5), q1], [.06, .075, .085], b, sides=9)
    for a in range(5): o = V(.045 * math.cos(a * 1.257), .045 * math.sin(a * 1.257), 0); R.spike('feather', R.Hit(q1 + o - d * .02, d, b), .26, .035, sides=4)


HOST = dict(rippa='frenzy', emissary='nagacaster', brogaz='ogremage', margrom='ogremage', logrosh='ogremage', gorgonoch='ogremage', mojo='ogremage', cyclok='ogremage', lordmagus='ogremage', skarr='rareogre', jerrikar='satyr', okrek='arakkoamage', firebird='vulture', kraator='infernal', behemoth='diretroll', sludge='bogbeast', meshlok='bogbeast', verek='plaguehound', fulgorge='jormungar', nuramoc='chimaera', lochcroc='crocolisk', marus='worgen', vigdis='vrykulmaiden')
if __name__ == '__main__':
    src, out, n = sys.argv[1:4]; R.open_mob(f'{src}/{HOST[n]}.glb', n); globals()[n](); R.done(out)
