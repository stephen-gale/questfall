# The players' own figures for outkit.py's kit (Steve, 2026-12-24: "Any boss that shares the same race as the player characters should
# use the same models. Humans, orcs etc shouldn't look different because it's a boss aside from being scaled up"). Hero stands where Man
# does in a boss's script, but its body, limbs and head are the race's Knight, Rogue or Mage as race.py made them, on the same bones, so
# a boss is a player's figure in his own WoW outfit. The game draws it as it does the players' (CHARACTERS in models.ts: a smaller head).
#
# A script dresses the head in Man's head units (m.hp, sizes and all): whatever hangs on the head bone is laid out there and carried on
# to the hero's bigger head once it's painted. The face, hair, ears and tusks are the hero's own, in its own paint; hair, skin and eyes
# may be dyed for one character (`dye`), and what the script lays for a face of its own (hair, brows, eyes, ears) is left out.
import bpy, math, os
import numpy as np
import elemkit as K, northkit as N, outkit as O
from elemkit import V, Part
from northkit import bh, bt
from outkit import LEGS, HAIR, EYE, HEAD

SRC = os.environ.get('HEROES', '/home/user/questfall-models/mobs')      # (a checkout of questfall-models)
# Each head's skull: its middle and half its size over Man's (0.14 across, 0.155 deep, 0.185 high)
SKULL = {'human': ((0, -0.05, 1.62), (2.55, 2.4, 2.3)), 'orc': ((0, -0.13, 1.42), (1.95, 1.95, 2.05)), 'troll': ((0, -0.16, 1.44), (1.7, 2.0, 2.1)), 'tauren': ((0, -0.2, 1.4), (2.3, 2.3, 2.3))}
CELL = {'skin': (0, 0), 'hair': (0, 1), 'eyes': (0, 2), 'own': (3, 0), 'owneyes': (3, 7), 'beard': (3, 0), 'braid': (3, 1), 'band': (3, 2), 'ear': (3, 3), 'nose': (3, 4)}


class Hero(O.Man):
    """fig: knight (a man), rogue or mage (a woman; mage_f in longer hair); race: a playable one; dye: {swatch: (dark, light)}; bald: his hair off;
    keep: ids of the head's own pieces to keep (a beard laid as HAIR); grip: how big what he holds is; bare: his chest and arms
    smoothed of the clothes KayKit modelled on them; tuck: his face drawn in, under a closed helm;
    pad: how big his shoulders' armour is beside what the script laid for a broader frame; beast: a head of the script's own sculpting (Zul'Aman's trolls, each wearing his god's);
    without: the race's own parts left off ('Hair' under a shut helm, 'Beard'...); light: his eyes' colour, when it isn't his race's"""
    def __init__(m, kk, out, name, fig='knight', race='human', dye=None, bald=False, keep=(), grip=0.85, bare=False, tuck=1.0, beast=False, pad=1.0, without=(), light=None, **_):
        K.OUT = out; os.makedirs(out, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); K.scene = bpy.context.scene
        base, _, sex = fig.partition('_'); key = '_'.join(q for q in (base, race if race != 'human' else '', sex) if q); bpy.ops.import_scene.gltf(filepath=f'{SRC}/{key}/{key}.glb')
        m.rig = K.rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); m.rig.name = f'{name}_Rig'; m.name, m.race, m.fig = name, race, fig
        m.fk = m.lk = m.hk = 1.0; m.light = None; m.wash = 1.0; m.shin = {'dwarf': 0.66, 'gnome': 0.5}.get(race, 1.0); m.keep, m.grip, m.tuck, m.beast, m.pad = keep, grip, tuck, beast, pad
        if m.rig.animation_data:
            m.rig.animation_data.action = None
        for pb in m.rig.pose.bones: pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1); pb.custom_shape = None
        m.rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
        m.CH, m.SP, m.HP, m.HD = CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head'); mid = CH.lerp(HD, 0.5); m.up = (HD - CH).normalized(); f = m.up.cross(V((1, 0, 0))); m.fwd = f if f.y < 0 else -f; m.mid = mid
        P = {o.name.split('_', 1)[1].split('.')[0]: o for o in bpy.data.objects if o.type == 'MESH' and o.name.lower().startswith(('knight_', 'rogue_', 'mage_'))}
        own = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('Race_')]      # (a dwarf's beard, an elf's ears)
        for o in [o for o in own if any(o.name.startswith(f'Race_{w}') for w in without)]: own.remove(o); bpy.data.objects.remove(o)
        limbs = [o for o in own if o.name.startswith(('Race_Hooves', 'Race_Tail'))]; own = [o for o in own if o not in limbs]      # (a draenei's, on his feet and hips)
        if own: P['Head'] = K.join([P['Head'], *own], 'Head')
        m.img = next(n.image for n in P['Body'].data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE'); m.dye(dye or {})
        want = {'Body', 'ArmLeft', 'ArmRight', 'LegLeft', 'LegRight', 'Head'}
        for o in list(bpy.data.objects):
            if o.type == 'MESH' and o not in limbs and o not in [P.get(w) for w in want]: bpy.data.objects.remove(o)
        for i, o in enumerate(limbs): P[f'limb{i}'] = o
        for w in (*want, *(f'limb{i}' for i in range(len(limbs)))):
            o = P[w]; o.data.transform(o.matrix_world); o.parent = None; o.matrix_world.identity(); [o.modifiers.remove(q) for q in list(o.modifiers)]; bpy.context.view_layer.update()
            uv = o.data.uv_layers; uv[0].name = 'orig'
            if bald and w == 'Head': m.shave(o)
            lit = {i for i, q in enumerate(o.data.materials) if q and q.name.split('.')[0].endswith('_glow')}; pid = HEAD if w == 'Head' or w.startswith('limb') else LEGS if 'Leg' in w else 1
            for a, v in (('pid', pid), ('grad', 0.5)):
                q = o.data.attributes.new(a, 'FLOAT', 'POINT'); q.data.foreach_set('value', [float(v)] * len(o.data.vertices))
            if lit:      # (eyes that burn: the race's own light)
                q = o.data.attributes['pid'].data
                for f in o.data.polygons:
                    if f.material_index in lit:
                        for i in f.vertices: q[i].value = EYE
                e = next(n for n in o.data.materials[min(lit)].node_tree.nodes if n.type in ('BSDF_PRINCIPLED', 'EMISSION')); m.light = np.array((e.inputs['Emission Color'] if e.type == 'BSDF_PRINCIPLED' else e.inputs[0]).default_value[:3], np.float32) ** (1 / 2.2)
            n = uv.new(name='UVMap'); uv.active = n; n.active_render = True
        if light is not None: m.light = np.array(light, np.float32)
        m.body = K.join([P['Body'], P['ArmLeft'], P['ArmRight']], 'body'); m.legs = [P['LegLeft'], P['LegRight']]; m.headm = P['Head']; m.headm.name = 'head'
        if bare: m.strip()
        for o in (m.body, m.headm, *m.legs): u = o.data.uv_layers; u.active = u['UVMap']; u['UVMap'].active_render = True
        m.btree, m.wtree = K.surface([m.body]), K.surface([m.body] + m.legs); m.LT = {'l': K.surface([m.legs[0]]), 'r': K.surface([m.legs[1]])}
        m.bits, m.hair, m.extra = Part('bits'), Part('hair'), list(limbs); m.head((0, -0.03, 0.19), None, 1.1)
        c = m.cell('own' if race in ('orc', 'troll', 'tauren') else 'skin'); K.SKIN = c
        print('HERO', key, 'tris', K.tris(m.body) + sum(K.tris(o) for o in m.legs) + K.tris(m.headm), 'skin', [np.round(q * 255) for q in c])
    def on(m, bone, t):      # (a hero's shin bone is a stub: a greave runs from under his knee to his ankle)
        if 'lowerleg' not in bone: return super().on(bone, t)
        f = bh(f'foot.{bone[-1]}'); a, b = V((f.x, f.y - 0.02, 0.36 * m.shin)), V((f.x, f.y - 0.02, 0.1 * m.shin)); c = a.lerp(b, t); rs = []
        for k in range(8):
            q = V((math.sin(k * math.pi / 4), math.cos(k * math.pi / 4), 0)); loc = K.hit(m.LT[bone[-1]], c + q * 0.6, -q)[0]
            if loc: rs.append((loc - c).length)
        return c, V((0, 0, -1)), min(0.125, sorted(rs)[len(rs) // 2]) if rs else 0.11
    # ---- Its atlas ----
    def rect(m, name):
        w, h = m.img.size; r, c = CELL[name]; return slice(h - (r + 1) * h // 4, h - r * h // 4), slice(c * w // 8, (c + 1) * w // 8)
    def pixels(m): w, h = m.img.size; return np.array(m.img.pixels[:], np.float32).reshape(h, w, 4)
    def cell(m, name): p = m.pixels()[m.rect(name)][..., :3].reshape(-1, 3); q = p[np.argsort(p.sum(1))]; n = len(q); return q[: n // 6].mean(0), q[n // 3: 2 * n // 3].mean(0), q[-n // 6:].mean(0)
    def dye(m, D):
        px = m.pixels(); own = m.race in ('orc', 'troll', 'tauren'); D = {q: v for k, v in D.items() for q in (('skin', 'own', 'ear') + (('nose',) if m.race == 'troll' else ()) if k == 'skin' and own else ('hair', 'beard', 'braid') if k == 'hair' and m.race in ('dwarf', 'gnome') else ('skin', 'ear') if k == 'skin' and m.race in ('nightelf', 'gnome', 'draenei', 'bloodelf') else (k,))}
        for k, (d, l) in D.items():
            s = px[m.rect(k)]; t = s[..., :3] @ np.array([0.3, 0.59, 0.11], np.float32); t = ((t - t.min()) / max(1e-4, t.max() - t.min()))[..., None]; s[..., :3] = K.mix(d, l, t)
        if D: im = bpy.data.images.new('dyed', *m.img.size); im.pixels = px.ravel(); im.update(); im.pack(); m.img = im
    def shave(m, o):
        """Bald: his hair laid down on his skull and painted as skin; his brows stay."""
        import bmesh
        bm = bmesh.new(); bm.from_mesh(o.data); u = bm.loops.layers.uv[0]; orc = m.race == 'orc'; cells = [CELL['hair']] + [CELL['band']] * orc; bm.faces.ensure_lookup_table()      # (an Orc's crest and the band it's tied with)
        hair = {f for f in bm.faces if (int((1 - sum(l[u].uv.y for l in f.loops) / len(f.loops)) * 4), int(sum(l[u].uv.x for l in f.loops) / len(f.loops) * 8)) in cells}
        C, R = (V((0, -0.12, 1.42 + m.HD.z - 1.235)), (0.25, 0.27, 0.29)) if orc else (V((0, -0.03, 1.62 + m.HD.z - 1.235)), (0.345, 0.35, 0.345)); done = set()
        for f in list(hair):
            if f in done: continue
            isle, todo = set(), [f]
            while todo:
                g = todo.pop()
                if g in isle: continue
                isle.add(g); todo += [h for e in g.edges for h in e.link_faces if h in hair and h not in isle]
            done |= isle
            if max(v.co.z for g in isle for v in g.verts) < C.z + 0.18: continue      # (a brow)
            for v in {v for g in isle for v in g.verts}:
                d = v.co - C; q = V((d.x / R[0], d.y / R[1], d.z / R[2])); v.co = C + d * (1 / max(q.length, 0.2)) if q.length > 0.9 or d.z > 0.1 else v.co
            for g in isle:
                g.smooth = True
                for l in g.loops: l[u].uv = (0.06, 0.12 if orc else 0.88)
        bm.to_mesh(o.data); bm.free()
    # ---- The head, laid out in Man's units ----
    def head(m, at, sculpt, k=1.0, **_):
        if m.beast and sculpt:
            bpy.data.objects.remove(m.headm); K.BODY = getattr(K, 'BODY', 1); super().head(at, sculpt, k, **_); m.fit(k); return
        if hasattr(m, 'C'): m.warp([m.headm], both=False)
        m.HC, m.hs = m.HD + V(at), k; m.fit(k)
        m.hp = lambda x, y, z: m.HC + V((x, y, z)) * m.hs
        for v in m.headm.data.vertices: d = v.co - m.C; v.co = m.HC + V((d.x / m.S.x, d.y / m.S.y, d.z / m.S.z))
        m.headm.data.update(); m.htree = K.surface([m.headm])
    def fit(m, k):
        C, S = SKULL.get(m.race, SKULL['human']); drop = m.HD.z - 1.235; m.C, m.S = V(C) + V((0, m.HD.y if m.race not in SKULL else 0, drop)), V(S) / k
    def strip(m):
        o = m.body; bpy.ops.object.select_all(action='DESELECT'); old = o.copy(); old.data = o.data.copy(); bpy.context.collection.objects.link(old); bpy.context.view_layer.objects.active = o; o.select_set(True)
        for kind, q in (('REMESH', dict(mode='VOXEL', voxel_size=0.016)), ('SMOOTH', dict(factor=0.6, iterations=9)), ('DECIMATE', dict(ratio=0.12))):
            d = o.modifiers.new(kind, kind); [setattr(d, k, v) for k, v in q.items()]; bpy.ops.object.modifier_apply(modifier=d.name)
        o.vertex_groups.clear(); [o.vertex_groups.new(name=g.name) for g in old.vertex_groups]; d = o.modifiers.new('w', 'DATA_TRANSFER'); d.object = old; d.use_vert_data = True; d.data_types_verts = {'VGROUP_WEIGHTS'}; d.vert_mapping = 'POLYINTERP_NEAREST'; bpy.ops.object.modifier_apply(modifier=d.name); bpy.data.objects.remove(old)
        for a, v in (('pid', 1.0), ('grad', 0.5)):
            q = o.data.attributes.get(a) or o.data.attributes.new(a, 'FLOAT', 'POINT'); q.data.foreach_set('value', [v] * len(o.data.vertices))
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
        [o.data.uv_layers.new(name=n) for n in ('orig', 'UVMap')]; [setattr(p, 'use_smooth', True) for p in o.data.polygons]
    def eyes(m, *a, **k): m.beast and super().eyes(*a, **k)
    def warp(m, parts, both=True):
        """What hangs on the head carried on to the hero's own; what's held brought down to size (`grip`)."""
        for o in parts:
            G = {g.index: g.name for g in o.vertex_groups}; H = {x: bh(f'handslot.{x}') for x in 'lr'}
            for v in o.data.vertices:
                w = {G[g.group]: g.weight for g in v.groups if g.weight > 0}
                if o is m.headm or w.get('head', 0) > 0.5 and o is not m.body: d = (v.co - m.HC) * (m.tuck if both and o is m.headm else 1); v.co = m.C + V((d.x * m.S.x, d.y * m.S.y, d.z * m.S.z))
                elif both and o not in (m.body, *m.legs) and v.index in m.held.get(o.name, ()):
                    x = 'l' if 'hand.l' in w else 'r'; v.co = H[x] + (v.co - H[x]) * m.grip
            o.data.update()
    # ---- The paint: the head's (and any skin's) its own, the rest the script's ----
    def paint(m, form, painter, glow=(EYE,), strength=0.6):
        def clean(p, whole):
            drop = {HAIR, HEAD, EYE} - (set(m.keep) if whole else set(m.keep) - {HAIR}) if not m.beast else set(); F = [f for f in p.faces if not all(p.bone[i] == 'head' and p.pid[i] in drop for i in f)]
            used = sorted({i for f in F for i in f}); at = {i: k for k, i in enumerate(used)}; p.faces = [tuple(at[i] for i in f) for f in F]
            for a in ('verts', 'pid', 'g', 'bone'): L = getattr(p, a); setattr(p, a, [L[i] for i in used])
            return p.verts
        m.held = {}
        # (what hangs from the hips was cut for longer legs: taken up to clear the ground)
        for p in (m.bits, m.hair):
            I = [i for i, b in enumerate(p.bone) if b in ('hips', 'spine') and p.verts[i][2] < m.HP.z]; lo = min((p.verts[i][2] for i in I), default=1)
            if lo < 0.09:
                q = (m.HP.z - 0.09) / (m.HP.z - lo)
                for i in I: v = p.verts[i]; p.verts[i] = (v[0], v[1], m.HP.z - (m.HP.z - v[2]) * q)
        for p in (m.bits, m.hair):
            I = [i for i, b in enumerate(p.bone) if b and 'leg' in b and p.verts[i][2] < 0.3]; lo = min((p.verts[i][2] for i in I), default=1)
            if lo < 0.03:
                for i in I: v = p.verts[i]; p.verts[i] = (v[0], v[1], 0.3 - (0.3 - v[2]) * 0.27 / (0.3 - lo))
        # (and nothing he wears reaches under his soles: the game stands him on his lowest point)
        for p in (m.bits, m.hair):
            for g in set(p.bone):
                if not g or g.startswith(('hand', 'wrist', 'lowerarm')): continue
                I = [i for i, b in enumerate(p.bone) if b == g]; lo = min(p.verts[i][2] for i in I); top = min(0.75, max(p.verts[i][2] for i in I))
                if lo < 0.02 and top > 0.1:
                    for i in I:
                        v = p.verts[i]
                        if v[2] < top: p.verts[i] = (v[0], v[1], top - (top - v[2]) * (top - 0.02) / (top - lo))
        for q in m.extra:
            if not q.name.startswith('Race_'):
                for v in q.data.vertices: v.co.z = max(v.co.z, 0.02)
        if m.pad != 1:
            U = {1: bh('upperarm.l'), -1: bh('upperarm.r')}
            for p in (m.bits, m.hair):
                for i, b in enumerate(p.bone):
                    if b and (b.startswith('upperarm') or b == 'chest' and p.verts[i][2] > m.CH.z - 0.12):
                        v = V(p.verts[i]); u = U[1 if v.x > 0 else -1]; w = 1 if b != 'chest' else K.ss(0.06, 0.2, abs(v.x)); p.verts[i] = tuple(v.lerp(u + (v - u) * m.pad, float(w)))
        P = []
        for p in (m.bits, m.hair):
            if clean(p, p is m.hair):
                reach = {x: bh(f'hand.{x}') for x in 'lr'}; o = p.build(); P.append(o); m.held[o.name] = {i for i, b in enumerate(p.bone) if b in ('hand.l', 'hand.r')}
        parts = [m.body, m.headm] + m.legs + m.extra + P; old = K.bake
        def bake(ps, **k):
            r = old(ps, **k); m.src = m.own(ps); return r
        K.bake = bake
        def both(b):
            b.src = m.src; c = painter(b); c = c if m.beast else np.where(b.pid[..., None] == HEAD, np.clip(m.src * m.wash, 0, 1), c); return c if m.light is None else np.where(b.pid[..., None] == EYE, np.clip(m.light, 0, 1), c)
        if m.light is not None and EYE not in glow: glow, strength = [*glow, EYE], strength or 0.6
        N.finish(form, parts, both, glow=list(glow), strength=strength, warp=lambda ps: (m.warp(ps), [o.data.uv_layers.remove(o.data.uv_layers['orig']) for o in ps if 'orig' in o.data.uv_layers])); K.bake = old
    def own(m, parts):
        """The hero's own colours, baked on to the new atlas."""
        im = bpy.data.images.new('_own', K.RES, K.RES, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; mat = bpy.data.materials.new('_own'); mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear(); n, L = nt.nodes.new, nt.links.new
        e, u, t, q = n('ShaderNodeEmission'), n('ShaderNodeUVMap'), n('ShaderNodeTexImage'), n('ShaderNodeTexImage'); u.uv_map = 'orig'; m.img.colorspace_settings.name = 'Non-Color'; t.image = m.img; L(u.outputs[0], t.inputs[0]); L(t.outputs[0], e.inputs[0]); L(e.outputs[0], n('ShaderNodeOutputMaterial').inputs[0]); q.image = im; nt.nodes.active = q
        for o in parts: o.data.materials.clear(); o.data.materials.append(mat)
        K.scene.cycles.samples = 1; bpy.ops.object.bake(type='EMIT'); a = np.array(im.pixels[:], np.float32).reshape(K.RES, K.RES, 4)[..., :3]
        for o in parts: o.data.materials.clear()
        return a


def seated(key, at, u, pids, bones=('rider', 'riderarm', 'hips'), arms=None, stretch=1.55, squash=(1, 1, 1)):
    """A player's figure sat on a mount, for a script whose rig is the beast's own (naxxbeasts.py, mandokir.py): laid in place at the
    game's proportions, each vertex held by the rider's bone, his sword arm's or the saddle's. `pids`: {'skin' 'hair' 'eyes' 'body' 'legs': id}.
    Returns his meshes, his joints {s: {'sh' 'el' 'ha' 'hip' 'kn' 'an'}}, and his skull's middle and how big it is beside Man's."""
    from mathutils import Matrix, Quaternion
    have, acts = set(bpy.data.objects), set(bpy.data.actions); bpy.ops.import_scene.gltf(filepath=f'{SRC}/{key}/{key}.glb'); new = [o for o in bpy.data.objects if o not in have]
    rig = next(o for o in new if o.type == 'ARMATURE'); rig.data.pose_position = 'POSE'; rig.animation_data_clear(); race = key.split('_')[1] if '_' in key else 'human'
    for a in set(bpy.data.actions) - acts: bpy.data.actions.remove(a)
    for pb in rig.pose.bones: pb.rotation_mode = 'QUATERNION'; pb.matrix_basis = Matrix(); [pb.constraints.remove(c) for c in list(pb.constraints)]
    up = bpy.context.view_layer.update; up(); PB = rig.pose.bones; hd0 = PB['head'].head.copy()
    def aim(n, d, k=1.0):
        up(); pb = PB[n]; q = (pb.tail - pb.head).normalized().rotation_difference(V(d).normalized()); M = pb.matrix.copy(); R = q.to_matrix().to_4x4() @ M.to_3x3().normalized().to_4x4(); pb.matrix = Matrix.Translation(M.translation) @ R; up()
        if k != 1: pb.scale = (1, k, 1); up()
    A = arms or {1: ((0.55, -0.4, -0.75), (-0.45, -1, 0.05)), -1: ((-0.65, -0.1, -0.75), (-0.1, -1, 0.2))}
    for s, x in ((1, 'l'), (-1, 'r')):
        aim(f'upperarm.{x}', A[s][0]); aim(f'lowerarm.{x}', A[s][1]); [aim(f'{b}.{x}', A[s][1]) for b in ('wrist', 'hand') if f'{b}.{x}' in PB]
        aim(f'upperleg.{x}', (0.85 * s, -0.75, -0.12), stretch); aim(f'lowerleg.{x}', (0.12 * s, 0.25, -1), stretch * 0.85); aim(f'foot.{x}', (0.15 * s, -1, -0.35))
        f = PB.get(f'toes.{x}'); f and aim(f'toes.{x}', (0.1 * s, -1, 0.05))
    hips = PB['hips'].head.z + 0.05; B = 0.95
    to = lambda p: V(at) + V((p[0] * B * squash[0], p[1] * B * squash[1], (p[2] - hips) * 1.06 * squash[2])) * u
    J = {s: {k: to(PB[f'{b}.{x}'].head) for k, b in (('sh', 'upperarm'), ('el', 'lowerarm'), ('ha', 'hand'), ('hip', 'upperleg'), ('kn', 'lowerleg'), ('an', 'foot'))} for s, x in ((1, 'l'), (-1, 'r'))}
    for s, x in ((1, 'l'), (-1, 'r')): J[s]['ha'] = to(PB[f'hand.{x}'].head.lerp(PB[f'hand.{x}'].tail, 0.6))
    H = PB['head'].head.copy(); C, S = SKULL.get(race, SKULL['human']); drop = hd0.z - 1.235; skull = to(H + (V(C) + V((0, 0, drop)) - hd0) * 0.65); size = V(S) * 0.65 * B
    out = []; name_ = {v: k for k, v in CELL.items() if k in ('skin', 'hair', 'eyes')} | ({(3, 0): 'hair', (3, 1): 'hair'} if race == 'dwarf' else {(3, 0): 'skin', (3, 7): 'eyes', (3, 3): 'skin', (3, 4): 'skin'} if race != 'human' else {})
    for o in new:
        w = o.name.split('_', 1)[1].split('.')[0] if '_' in o.name else ''
        if o.type != 'MESH' or not (o.name.startswith('Race_') or w in ('Body', 'ArmLeft', 'ArmRight', 'LegLeft', 'LegRight', 'Head')): continue
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); q = bpy.data.objects.new(f'seat_{o.name}', me); K.scene.collection.objects.link(q)
        head = w == 'Head' or o.name.startswith('Race_'); G = {g.index: g.name for g in o.vertex_groups}; uv = me.uv_layers[0].data; at_ = {}
        for f in me.polygons:
            c = sum((uv[l].uv for l in f.loop_indices), V((0, 0, 0)).to_2d()) / len(f.loop_indices); cell = (int((1 - c.y % 1) * 4), int(c.x % 1 * 8)); glow = o.data.materials and me.materials[f.material_index].name.split('.')[0].endswith('_glow')
            for i in f.vertices: at_[i] = 'eyes' if glow else name_.get(cell, 'skin') if head else 'legs' if 'Leg' in w else 'body'
        q.vertex_groups.clear()       # (the figure's own groups come over with its mesh, and its `head` would be the horse's)
        gb = {n: q.vertex_groups.new(name=n) for n in bones}
        for v, v0 in zip(me.vertices, o.data.vertices):
            c = v.co.copy(); v.co = to(H + (c - H) * 0.65 if head else c); b = max(v0.groups, key=lambda g: g.weight); n = G[b.group]; gb[bones[1] if n.endswith('.r') and 'arm' in n or n in ('wrist.r', 'hand.r') else bones[2] if 'leg' in n or 'foot' in n or 'toes' in n else bones[0]].add([v.index], 1, 'REPLACE')
        for a, fn in (('pid', lambda i: float(pids[at_.get(i, 'body')])), ('grad', lambda i: 0.5)): d = me.attributes.new(a, 'FLOAT', 'POINT').data; [setattr(d[i], 'value', fn(i)) for i in range(len(me.vertices))]
        while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
        me.materials.clear(); me.shade_smooth(); out.append(q)
    for o in new: bpy.data.objects.remove(o)
    print('SEATED', key, {k: [round(c, 2) for c in v] for k, v in J[-1].items()}, 'skull', [round(c, 2) for c in skull], [round(c, 2) for c in size]); return out, J, skull, size
