# Builds the bosses who aren't plain men (orcs, ogres, a centaur, a felguard, the risen, a troll, a quilboar, a dwarf, an elf: rift guardians to be: docs/guardians.md) on their families' own bodies, so any
# change to those carries over: bossmen.py's way of working, for the other peoples. Each is dressed from the pictures of that one
# character (his reference brief: mobs/<form>/reference-brief.md on the models branch), in our own shapes and paint.
#
#   gathilzog   Gath'Ilzog (Redridge): orc.blend. Swarthy, long black braids bound in red, great round steel pauldrons on
#               leather, brass bracers and knees, a short broad sword and a wooden shield.
#   nekrosk     Chieftain Nek'rosk (the Wetlands): orc.blend. Sallow, green war-paint across the brow, huge moss-green
#               pauldrons fringed with fleece, banded blue bracers, tall dark teal boots, a long blue two-handed sword.
#   kromzer     Warlord Krom'zer (the Barrens): centaur.blend. Rust-red plates riveted with steel on chest and shoulders,
#               shaven, a spiked brow band, and a spear with a great blue leaf of a head.
#   mugthul     Mug'thul (the Alterrac Mountains; as in Classic): ogre.blend. Pale, green paint round the eyes, green
#               wristbands and loincloth, a chin tuft, the iron Crown of Will, a hooked and toothed blade.
#   gordokk     King Gordokk (Dire Maul): ogre.blend. Pale, a horned red helm, chains to plates on his chest, a great round
#               belly plate, one spiked red gauntlet, furred leathers, a sword as long as he's wide.
#   taragamon   Taragamon the Hungerer (Ragefire): felguard.blend. Slate-skinned, faceless behind a red and ivory mask,
#               scarlet plate edged in ivory, a slab of a sword with a burning red heart.
#   helculer    Helculer (Hillsbrad): plaguebrewer.blend. A brown cowl over a dead white face, scarlet sleeves worn through
#               to the bone, a brown robe with a scarlet front edged in gold, his rod.
#   thalnus     Bloodmage Thalnus (the Scarlet graveyard): skeleton.blend. Blackened bones in chased pewter plate, rags of
#               magenta at hood and hip, a staff with a green crystal.
#   ukorz       Chief Ukorz Sandscalpe (Zul'Farrak): troll.blend. Dun skin, a scarlet mohawk, studded red pauldrons, black
#               breeches seamed in red, a long spiked club hung with teal and ivory feathers.
#   charlgah    Charlgah Razorflank (Razorfen Kraul): quilboar.blend. An old sow: a dark mane, forelocks over the eyes, a long
#               brown skirt with pale knotwork, a spiked scrying-glass in her fist.
#   thaurisson  Emperor Dagran Thaurisson (Blackrock Depths): dwarf.blend. Ash-black, a gold circlet with a red stone, a black
#               beard in gold rings, robes of red, black and gold under upswept shoulders, a great gold hammer.
#   tortheldrim Prince Tortheldrim (Dire Maul): nightelf.blend. Long white hair, lamp eyes, teal leathers flamed in orange,
#               upswept shoulders, wide cuffs and boot tops, two pale swords.
#   araj        Araj the Summoner (the west Plaguelands), a lich: skeleton.blend without its legs. A tall gold crown with a
#               violet veil, horned gold shoulders, chains across his ribs, a column of violet parting in four gemmed tails.
#   amnennar    Amnennar the Coldbringer (Razorfen Barrow), the same lich in colder cloth and light.
#   kazzek      Lord Kazzek (the Blasted Land; as in Classic), a doomguard: dreadlord.blend grown brawny. Tawny red, chased
#               white plate down his arms, long bound beards, black horns, great dark red wings.
#   kazrogal    Kaz'roggal (Hyjal), kazzek's brother in arms: gold-skinned, a great black sword with fire down its middle.
#   azrethok    Lord Azrethok (Desolance; as in Classic), a doomguard: orange, black and gold slabs of plate, tall horns, a
#               green stone at his belt, violet wings.
#   thermaplugg Mekgineer Thermaplugg (Gnomeragan): shredder.blend. A round machine of orange, red and steel with a porthole,
#               a drum for one fist and twin pistons for the other, a green gnome in goggles at the levers.
#   hexx        Vile Priestess Hex (the Hinterland): nightelf.blend. No picture of her is known, so she's dressed as her
#               tribe's shadowcasters: green, dark hood, black and red bodice, dark red cuffs, a long violet skirt.
#   archaedus   Archaedus (Uldamon): plaguebrewer.blend turned to stone. Hood and beard, light in the eyes, an open patterned
#               coat over a bare chest, cross-bound shins, knee plates, a stone maul.
#   theradris   Princess Theradris (Maraudan): ogre.blend as pale cracked rock. A fan of crystal for hair, four arms, brown
#               halter with a dark stone, a yellow fringe of a skirt, gold bracelets, blocks for feet.
#   rivendere   Baron Rivendere (Strathholme): centaur.blend, the torso become a rider and a dead horse's neck and long-horned
#               skull grown before him. Violet-grey plate, skulls on the barding, white hair, a masked face, a runed sword.
#
#   python scripts/blender/bossbrutes.py <dir holding the bodies' .blend files> <out dir> <form>
#
# Writes <out>/<form>.glb (every clip), .blend and _texture.png.
import bpy, math, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball, swatch_uv
import humankit as H
import bosskit as B

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], args[1], args[2]
OGRE = ['HeadLeft', 'HeadRight', 'Robe', 'Staff', 'Ember', 'Maul']   # (the Twinmage's parts are kept in the same file)
LORD = ['Bracers_L', 'Bracers_R', 'Breast', 'Claws_L', 'Claws_R', 'Ears_L', 'Ears_R', 'Fangs', 'Gems', 'Horns_L', 'Horns_R', 'Pauldron_L', 'Pauldron_R']
FORMS = {'gathilzog': ('Orc', ['Axe', 'Shield', 'Pauldron_L', 'WarCloth', 'Nails_L', 'Nails_R']),
         'nekrosk': ('Orc', ['Axe', 'Shield', 'Pauldron_L', 'WarCloth', 'Nails_L', 'Nails_R']),
         'kromzer': ('Centaur', ['Axe', 'Topknot', 'Pauldron_L', 'Pauldron_R', 'Thorns']),
         'mugthul': ('Ogre', OGRE), 'gordokk': ('Ogre', OGRE + ['Loincloth']),
         'taragamon': ('Felguard', ['Glaive', 'Rune']), 'helculer': ('Forsaken', ['Flask', 'FlaskNeck', 'Vials', 'Corks', 'Skirt', 'Jaw'], 'plaguebrewer'),
         'thalnus': ('Skeleton', ['Loincloth', 'Sword']), 'charlgah': ('Quilboar', ['Club']),
         'ukorz': ('Troll', ['Axe', 'AxeSling', 'Charm', 'Mask', 'Staff', 'Skirt', 'Spear', 'Pauldron', 'Necklace', 'Loincloth']),
         'thaurisson': ('Dwarf', ['Hammer', 'Shield', 'Helm', 'Breastplate', 'Pauldron_L', 'Pauldron_R', 'MailSkirt', 'Tassets', 'Belt']),
         'tortheldrim': ('Sentinel', ['Belt', 'Bracer_L', 'Bracer_R', 'Breastplate', 'Pauldron_L', 'Pauldron_R', 'Glaive'], 'nightelf'),
         'hexx': ('Sentinel', ['Belt', 'Bracer_L', 'Bracer_R', 'Breastplate', 'Pauldron_L', 'Pauldron_R', 'Glaive'], 'nightelf'),
         'araj': ('Skeleton', ['Loincloth', 'Sword']), 'amnennar': ('Skeleton', ['Loincloth', 'Sword']),
         'kazzek': ('Dreadlord', LORD), 'kazrogal': ('Dreadlord', LORD), 'azrethok': ('Dreadlord', LORD),
         'archaedus': ('Forsaken', ['Flask', 'FlaskNeck', 'Vials', 'Corks', 'Skirt', 'Jaw', 'Bones_L', 'Bones_R'], 'plaguebrewer'),
         'theradris': ('Ogre', OGRE + ['Loincloth']),
         'rivendere': ('Centaur', ['Axe', 'Topknot', 'Pauldron_L', 'Pauldron_R', 'Thorns', 'Band']),
         'thermaplugg': ('Shredder', ['Pod_L', 'Pod_R', 'Lamps_L', 'Lamps_R', 'Eyes', 'Pilot_Face'])}   # (body, what each sets aside, and the body's file if it's named otherwise)
KIN, HIDE, FILE = (*FORMS[FORM], FORMS[FORM][0].lower())[:3]
os.makedirs(OUT, exist_ok=True)
mat = K.open_parent(f'{SRC}/{FILE}.blend', FORM, hide=[f'{KIN}_{n}' for n in HIDE], rig_name=f'{KIN}_Rig', base_mat='forsaken' if KIN == 'Forsaken' else FILE)
rig = K.rig
OB = lambda n: bpy.data.objects[f'{KIN}_{n}']
AT = {b.name: rig.matrix_world @ b.head_local for b in rig.data.bones}
SLOT = {s: rig.matrix_world @ rig.data.bones[f'handslot.{s}'].matrix_local for s in 'lr'}
blot = lambda a=0.05: K.blotch(K.SH, K.SW, amt=a)
P = lambda n: Part(f'{KIN}_{n}')
def both(p, **k): p.build(**k); p.build(mirror=True, **k)
HB, CB, UA = {'head': 1.0}, {'chest': 1.0}, {'upperarm.l': 0.75, 'chest': 0.25}
GOLD_D, GOLD, GOLD_L = rgb(110, 72, 26), rgb(222, 172, 78), rgb(255, 232, 160)
STEEL_D, STEEL, STEEL_L = rgb(70, 78, 90), rgb(168, 178, 192), rgb(246, 250, 255)
BONE_D, BONE, BONE_L = rgb(132, 118, 90), rgb(232, 222, 196), rgb(255, 252, 236)

def two(d, l, a=0.05): return lambda u, v: mix(d, l, ss(0.0, 0.85, v)) * blot(a)
def metal(d, l, h): return lambda u, v: mix(d, l, ss(0.0, 0.8, v)) + (h - l)[None, None] * (np.abs(u - 0.5) < 0.08)
def leaf(d, m, l): return lambda u, v: mix(mix(l, m, ss(0.02, 0.14, np.minimum(u, 1 - u))), d, (1 - ss(0.0, 0.06, np.abs(u - 0.5))) * 0.7) * blot(0.04)   # (a two-edged blade: bright edges, a dark fuller)
def finish(): K.finish_atlas(f'{FORM}_texture', f'{OUT}/{FORM}_texture.png')

def shift(sws, d, l, war=None):
    """Recolour bare skin by its own light and shade; the ogre's blue war-paint on it goes to `war`, or is washed off."""
    for sw in sws:
        ys, xs = K.rect(*sw); s = K.px[ys, xs, :3]; blue = (s[..., 2] > s[..., 0] * 1.15) & (s[..., 2] > s[..., 1] * 1.15)
        lum = s @ np.array([0.3, 0.59, 0.11], dtype=np.float32); ok = lum[~blue] if (~blue).any() else lum
        t = np.clip((lum - ok.min()) / max(1e-4, ok.max() - ok.min()), 0, 1); t = np.where(blue, 0.55, t)[..., None]
        c = d[None, None] * (1 - t) + l[None, None] * t
        if war is not None: c = np.where(blue[..., None], war[None, None], c)
        K.px[ys, xs, :3] = np.clip(c, 0, 1)

def sword(s, sw, y0, L, w, guard, grip, prof=(0.85, 1.0, 0.95, 0.8, 0.0), t=0.07, g=0.16, butt=-0.2):
    """A two-edged blade in hand s, from y0 up the slot, with a cross-guard, a grip and a pommel."""
    we = P('BossBlade'); WB = {f'hand.{s}': 1.0}; S = SLOT[s]; hl = lambda x, y, z: S @ V(x, y, z); D, W = hl(0, 1, 0) - hl(0, 0, 0), hl(0, 0, 1) - hl(0, 0, 0)
    tube(we, grip, [hl(0, butt, 0), hl(0, y0, 0)], [0.036, 0.036], WB, sides=6); ball(we, guard, hl(0, butt - 0.03, 0), 0.055, WB, rings=4, sides=6)
    if g: tube(we, guard, [hl(0, y0 + 0.02, -g), hl(0, y0, 0), hl(0, y0 + 0.02, g)], [0.03, 0.05, 0.03], WB, sides=6)
    blade_geo(we, sw, hl(0, y0, 0), D, W, L, w, t=t, bones=WB, profile=prof); return we, WB, hl, D, W

def skirt(sw, spans, top, r0, flare, sq=0.95, y=0.0):
    """Plates hung from the belt round his left side (degrees from the front, and where each one's hem is)."""
    tl = P('Skirt_L')
    for a0, a1, z1 in spans:
        def fn(a, b, a0=a0, a1=a1, z1=z1):
            an = math.radians(a0 + (a1 - a0) * a); r = r0 + flare * (1 - b) ** 0.8; return V(math.sin(an) * r, y - math.cos(an) * r * sq, z1 + (top - z1) * b)
        B.shell(tl, sw, fn, 4, 3, 0.025, lambda a, b: {'hips': 0.45 + 0.55 * b, 'upperleg.l': 0.55 - 0.55 * b})
    both(tl)

def cast(obs, a, z, o=(0, 0)):
    """Where his body's skin is, seen from outside at angle a from the front and height z."""
    d = V(math.sin(a), -math.cos(a), 0); best = None
    for ob in obs:
        h = TREE.setdefault(ob.name, H.tree_of(ob)).ray_cast(V(*o, z) + d * 2, -d)[0]
        if h is not None and (best is None or (h - V(*o, z)).length > (best - V(*o, z)).length): best = h
    return best if best is not None else V(*o, z) + d * 0.3
TREE = {}

def robe(sw, z0, z1, r0, flare, y=0.0, sq=0.95, n=20, name='BossRobe', arc=360, dy=0.0):
    """A skirt to the ground, its swatch's middle at the front, each side following its own leg toward the hem."""
    p = P(name); half = math.radians(arc / 2)
    def fn(a, b): t = math.pi + half * (2 * a - 1) - math.pi; r = r0 + flare * (1 - b) ** 1.1; return V(math.sin(t) * r, y + dy * (1 - b) - math.cos(t) * r * sq, z0 + (z1 - z0) * b)
    def w(a, b):
        x = math.sin(half * (2 * a - 1)); k = 0.65 * float(ss(0.15, 0.9, 1 - b)) * min(1, abs(x) * 1.6 + 0.3); return {'hips': 1 - k, f"upperleg.{'l' if x > 0 else 'r'}": k} if k > 0 else {'hips': 1.0}
    B.shell(p, sw, fn, n, 5, 0.03, w); return p.build()

def lamp(name, colour, strength=1.2):
    """Recolour a glowing material (his eyes)."""
    b = bpy.data.materials[name].node_tree.nodes['Principled BSDF']
    for k in ('Base Color', 'Emission Color'):
        for l in list(b.inputs[k].links): bpy.data.materials[name].node_tree.links.remove(l)
        b.inputs[k].default_value = (*colour, 1)
    b.inputs['Emission Strength'].default_value = strength

def boots(sw, z1, ra, rb, x=0.17, y=0.0):
    bt = P('BootTop_L'); B.cuff(bt, sw, (x, y, 0.09), (x, y - 0.01, z1), ra, rb, {'lowerleg.l': 1.0}, up=(0, -1, 0)); both(bt)

def bracers(sw, x0, x1, ra, rb, bulge=0.0):
    a = AT['lowerarm.l']; cf = P('Bracer_L'); B.cuff(cf, sw, (x0, a.y, a.z), (x1, a.y, a.z), ra, rb, {'lowerarm.l': 1.0}, bulge=bulge); both(cf)

if KIN == 'Orc':
    SK, SH_ = ((rgb(48, 40, 20), rgb(158, 142, 84)) if FORM == 'gathilzog' else (rgb(82, 84, 40), rgb(208, 204, 138)))
    shift([(0, 0), (0, 5), (1, 0), (1, 1), (2, 7), (2, 5)], SK, SH_)
    S_STEEL, S_RIM, S_BOOT, S_VEST, S_BLADE, S_BRACE, S_SKIRT, S_RED, S_FUR = (3, 0), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 6), (3, 1)
    S_HAIR, S_WOOD, S_GRIP = (0, 1), (1, 4), (2, 4); SHO = AT['upperarm.l']; BOD = OB('Body')
    for s in ('Left', 'Right'): B.reswatch(OB(f'Leg{s}'), lambda c, n, sw: S_BOOT if sw in ((2, 3), (1, 1)) else None)

if FORM == 'gathilzog':
    LEA_D, LEA = rgb(34, 22, 14), rgb(112, 74, 42)
    recolour(0, 6, LEA_D, LEA * 1.1, 0.05); recolour(1, 7, LEA_D, LEA * 0.85, 0.05); recolour(0, 3, GOLD_D, GOLD_L)
    B.rimmed(S_STEEL, rgb(52, 56, 48), rgb(158, 160, 132), rgb(70, 40, 20), rgb(150, 96, 50), w=0.13, light=rgb(226, 224, 190))
    paint(S_BOOT, two(rgb(16, 12, 10), rgb(70, 50, 38))); paint(S_VEST, two(rgb(74, 40, 22), rgb(184, 136, 86)))
    B.rimmed(S_BRACE, rgb(84, 56, 24), rgb(196, 148, 74), rgb(60, 34, 18), rgb(120, 74, 38), w=0.15, light=GOLD_L, sides=False)
    B.rimmed(S_SKIRT, rgb(40, 18, 12), rgb(128, 52, 30), GOLD_D, GOLD, w=0.1)
    paint(S_RED, two(rgb(110, 14, 8), rgb(224, 54, 30))); paint(S_BLADE, leaf(rgb(110, 92, 60), rgb(210, 196, 160), rgb(255, 250, 230))); paint(S_RIM, metal(GOLD_D, GOLD, GOLD_L))
    # the shield's face: planks of red-brown wood
    paint(S_FUR, lambda u, v: mix(rgb(60, 28, 14), rgb(168, 92, 50), ss(0.0, 0.9, v)) * blot(0.06) * (1 - 0.55 * (np.abs(((v * 5) % 1) - 0.5) > 0.42)))
    finish()
    B.reswatch(BOD, lambda c, n, sw: S_VEST if sw == (1, 0) and c.z < 1.02 else None)
    pa = P('BossPauldron_L')
    B.pauldron(pa, S_STEEL, (0.42, SHO.y, 1.07), 0.27, 34, 74, {'upperarm.l': 1.0}, flare=0.02); B.pauldron(pa, S_STEEL, (0.33, SHO.y, 1.12), 0.29, 14, 78, UA, flare=0.02)
    for y in (-0.16, 0.0, 0.16): ball(pa, S_RIM, B.lame((0.33, SHO.y, 1.12), 0.29, 14, 78)(0.5 + y * 1.4, 0.12), 0.035, UA, rings=3, sides=6)
    both(pa)
    bracers(S_BRACE, 0.77, 0.5, 0.15, 0.225, 0.02); boots(S_BRACE, 0.33, 0.15, 0.185); skirt(S_SKIRT, ((16, 66, 0.27), (68, 122, 0.3), (124, 176, 0.27)), 0.56, 0.34, 0.09)
    # long braids bound in red from his temples down his chest, and one from the chin
    br = P('Braids_L')
    pts = [(0.15, -0.16, 1.43), (0.225, -0.27, 1.27), (0.215, -0.36, 1.1), (0.19, -0.4, 0.93), (0.185, -0.4, 0.78)]; w = [HB, HB, {'head': 0.4, 'chest': 0.6}, CB, CB]
    tube(br, S_HAIR, pts, [0.04, 0.046, 0.044, 0.04, 0.0], w, sides=6)
    for k, r in ((1.6, 0.052), (2.6, 0.05), (3.35, 0.045)):
        i = int(k); q = V(*pts[i]).lerp(V(*pts[i + 1]), k - i); q2 = V(*pts[i]).lerp(V(*pts[i + 1]), k - i + 0.28); tube(br, S_RED, [q, q2], [r, r], w[i + 1], sides=6)
    both(br)
    bd = P('Beard'); tube(bd, S_HAIR, [(0, -0.38, 1.13), (0, -0.44, 1.04), (0, -0.46, 0.92), (0, -0.46, 0.8)], [0.045, 0.045, 0.035, 0.0], [HB, HB, HB, HB], sides=6); tube(bd, S_RED, [(0, -0.455, 0.97), (0, -0.46, 0.92)], [0.047, 0.045], HB, sides=6); bd.build()
    we, *_ = sword('r', S_BLADE, 0.14, 0.86, 0.27, S_RIM, S_GRIP, prof=(0.7, 0.9, 1.0, 1.0, 0.0), t=0.08); we.build()
    sh = P('BossShield'); c = V(0.68, SHO.y - 0.2, 1.09); W = {'lowerarm.l': 1.0}   # (a round of planks, rimmed and bossed)
    N = 14; an = lambda i: 2 * math.pi * i / N
    B.shell(sh, S_FUR, lambda a, b: c + V(math.cos(2 * math.pi * a) * 0.3 * (1.0001 - b), -0.05 * b, math.sin(2 * math.pi * a) * 0.3 * (1.0001 - b)), N, 2, 0.04, W)
    tube(sh, S_STEEL, [c + V(math.cos(an(i)) * 0.3, 0, math.sin(an(i)) * 0.3) for i in range(N + 1)], [0.032] * (N + 1), W, sides=5); ball(sh, S_RIM, c + V(0, -0.06, 0), (0.09, 0.06, 0.09), W, rings=4, sides=8); sh.build()

if FORM == 'nekrosk':
    OL_D, OL = rgb(40, 38, 14), rgb(128, 122, 52)
    recolour(0, 6, rgb(46, 28, 14), rgb(140, 92, 48), 0.05); recolour(1, 7, OL_D, OL, 0.06); recolour(0, 3, STEEL_D, STEEL_L)
    # moss-green hide, stitched, on the pauldrons
    paint(S_STEEL, lambda u, v: mix(rgb(44, 58, 16), rgb(140, 156, 54), ss(0.0, 0.9, v)) * blot(0.1) * (1 - 0.5 * (np.abs(((u * 4 + v * 0.7) % 1) - 0.5) < 0.05)))
    paint(S_BOOT, two(rgb(6, 20, 22), rgb(44, 92, 92))); paint(S_VEST, two(OL_D, OL * 0.95)); paint(S_FUR, two(rgb(136, 132, 104), rgb(240, 236, 214)))
    paint(S_BRACE, lambda u, v: mix(mix(rgb(28, 26, 66), rgb(74, 72, 138), v), rgb(214, 204, 164) * np.ones((1, 1, 3)), ((np.abs(((v * 3) % 1) - 0.5) > 0.36)) * 1.0) * blot(0.05))
    B.rimmed(S_SKIRT, rgb(6, 20, 22), rgb(44, 92, 92), rgb(96, 104, 96), rgb(206, 212, 190), w=0.16, sides=False)
    paint(S_BLADE, leaf(rgb(34, 60, 96), rgb(112, 158, 204), rgb(226, 242, 255))); paint(S_RIM, metal(STEEL_D, STEEL, STEEL_L)); paint(S_RED, two(rgb(120, 40, 14), rgb(222, 108, 44)))
    ys, xs = K.rect(0, 0); u = np.linspace(0, 1, K.SW)[None, :]; v = np.linspace(0, 1, K.SH)[:, None]   # (the war-paint: a pale face, a green stripe over the brow)
    f = (ss(0.55, 0.75, u) * ss(0.12, 0.25, v))[..., None]; K.px[ys, xs, :3] = K.px[ys, xs, :3] * (1 - f * 0.5) + rgb(236, 226, 176) * f * 0.5
    g = ((u > 0.5) * (v > 0.68) * (v < 0.76))[..., None] * 0.9; K.px[ys, xs, :3] = K.px[ys, xs, :3] * (1 - g) + rgb(52, 116, 52) * g
    finish()
    B.reswatch(BOD, lambda c, n, sw: S_VEST if sw == (1, 0) and c.z < 1.05 else None)
    pa = P('BossPauldron_L'); fn = B.lame((0.35, SHO.y, 1.1), 0.33, 20, 78, flare=0.05)
    B.shell(pa, S_STEEL, fn, 9, 4, 0.04, UA)
    def hem(k):
        q = fn(k, 0.03); d = fn(k, 0.0) - fn(k, 0.25); return q, d.normalized() + V(0, 0, -0.5), fn(min(1, k + 0.05), 0.03) - fn(max(0, k - 0.05), 0.03)
    B.tufts(pa, S_FUR, hem, 13, 0.17, 0.12, UA); both(pa)
    bracers(S_BRACE, 0.79, 0.48, 0.15, 0.24, 0.02); boots(S_SKIRT, 0.36, 0.145, 0.2); skirt(S_VEST, ((14, 80, 0.32), (100, 172, 0.32)), 0.56, 0.34, 0.07)
    br = P('Braids_L'); pts = [(0.15, -0.16, 1.43), (0.22, -0.28, 1.25), (0.21, -0.36, 1.08), (0.2, -0.38, 0.94)]
    tube(br, S_HAIR, pts, [0.034, 0.04, 0.036, 0.0], [HB, HB, {'head': 0.4, 'chest': 0.6}, CB], sides=6); tube(br, S_RED, [(0.218, -0.3, 1.21), (0.212, -0.35, 1.11)], [0.047, 0.045], HB, sides=6); both(br)
    bd = P('Beard')
    for x in (-0.06, 0.0, 0.06): blade_geo(bd, S_HAIR, (x, -0.4 + abs(x) * 0.4, 1.17), V(x * 0.6, -0.25, -1), V(1, 0, 0), 0.26 - abs(x), 0.09, t=0.06, bones=HB, profile=(0.9, 1.0, 0.8, 0.45, 0.0))
    bd.build()
    we, WB, hl, D, W = sword('r', S_BLADE, 0.26, 1.45, 0.17, S_RIM, S_RED, prof=(1.0, 0.95, 0.9, 0.85, 0.0), t=0.06, g=0.15, butt=-0.34); we.build()

if FORM == 'kromzer':
    RU_D, RU, RU_L = rgb(70, 16, 12), rgb(188, 66, 44), rgb(244, 140, 104)
    shift([(0, 0), (0, 5), (1, 0), (1, 1), (2, 7), (0, 7)], rgb(70, 44, 34), rgb(192, 142, 112))
    S_PLATE, S_CUFF, S_BLADE, S_SHAFT, S_STUD = (1, 5), (1, 6), (2, 2), (1, 3), (1, 4)
    B.rimmed(S_PLATE, RU_D, RU, rgb(50, 12, 10), rgb(120, 34, 24), w=0.1, light=RU_L); B.rimmed(S_CUFF, RU_D, RU, rgb(50, 12, 10), rgb(120, 34, 24), w=0.14, light=RU_L, sides=False)
    paint(S_BLADE, leaf(rgb(26, 60, 84), rgb(84, 148, 180), rgb(206, 240, 250))); paint(S_SHAFT, two(rgb(20, 44, 40), rgb(72, 118, 104))); paint(S_STUD, metal(STEEL_D, STEEL, STEEL_L))
    finish()
    B.swell(OB('Head'), lambda c, sw: sw == (0, 1) and c.z < 2.33, (0, -0.1, 2.27), (0.86, 0.86, 0.5))
    B.reswatch(OB('Head'), lambda c, n, sw: (0, 0) if sw == (0, 1) and c.z < 2.33 else None)   # (clean-shaven)
    BOD = OB('Body'); sh = AT['upperarm.l']
    bib = P('Breastplate'); B.shell(bib, S_PLATE, lambda a, b: (lambda t: cast([BOD], t, 1.52 + 0.53 * b) + V(math.sin(t), -math.cos(t), 0) * 0.03)(math.radians(-75 + 150 * a)), 10, 5, 0.025, lambda a, b: CB if b > 0.55 else {'chest': 0.4, 'spine': 0.6})
    for x, z in ((-0.13, 1.9), (0.13, 1.9), (-0.1, 1.66), (0.1, 1.66)): ball(bib, S_STUD, cast([BOD], x * 3.4, z) + V(0, -0.04, 0), 0.036, CB, rings=3, sides=6)
    bib.build()
    pa = P('BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.45, 0, 1.93), 0.19, 40, 70, {'upperarm.l': 1.0}, flare=0.03); B.pauldron(pa, S_PLATE, (0.35, 0, 1.97), 0.25, 20, 76, UA, flare=0.06); B.pauldron(pa, S_PLATE, (0.25, 0, 2.02), 0.23, -4, 66, CB, flare=0.09)
    for y in (-0.1, 0.1): B.horn(pa, S_PLATE, [(0.37, y, 2.17), (0.46, y * 1.4, 2.3), (0.47, y * 1.6, 2.45)], 0.05, UA)
    both(pa); bracers(S_CUFF, 0.74, 0.5, 0.105, 0.17)
    bd = P('BrowSpike'); hd = OB('Head'); B.shell(bd, S_CUFF, lambda a, b: (lambda t: cast([hd], t, 2.62 + 0.09 * b) + V(math.sin(t), -math.cos(t), 0) * 0.03)(2 * math.pi * a), 16, 1, 0.03, HB); B.horn(bd, S_PLATE, [(0, -0.33, 2.68), (0, -0.38, 2.83), (0, -0.33, 2.99)], 0.07, HB)
    for s in (1, -1): B.horn(bd, S_PLATE, [(s * 0.17, -0.28, 2.68), (s * 0.21, -0.31, 2.79), (s * 0.2, -0.28, 2.89)], 0.05, HB)
    bd.build()
    we, WB, hl, D, W = sword('r', S_BLADE, 0.72, 0.95, 0.33, S_STUD, S_SHAFT, prof=(0.5, 1.0, 0.62, 0.78, 0.0), t=0.09, g=0.13, butt=-0.75); we.build()

if KIN == 'Ogre':
    SKIN = [(0, 0), (0, 5), (0, 6), (0, 7), (1, 0), (1, 1), (1, 2), (1, 7), (2, 0), (2, 1), (2, 3), (2, 7), (3, 0)]
    shift(SKIN, rgb(142, 86, 62), rgb(244, 196, 158), war=rgb(66, 112, 58) if FORM == 'mugthul' else None)
    BODY = [OB('Torso'), OB('Body')]; S_A, S_B, S_C, S_D, S_E, S_F, S_G = (3, 1), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 5)

if FORM == 'mugthul':
    GR_D, GR, GR_L = rgb(16, 48, 18), rgb(58, 132, 50), rgb(130, 196, 92)
    paint((1, 3), lambda u, v: mix(GR_D, GR, ss(0.0, 0.9, v)) * blot(0.06) * (1 - 0.35 * (np.abs(((v * 5 + np.abs(u - 0.5) * 1.6) % 1) - 0.5) < 0.12)))
    paint((2, 4), two(GR_D, GR * 0.9)); paint((1, 6), lambda u, v: mix(mix(GR_D, GR, ss(0, 0.8, v)), rgb(120, 74, 36) * np.ones((1, 1, 3)), (np.abs(v - 0.5) > 0.36) * 1.0))
    paint(S_A, lambda u, v: mix(rgb(24, 22, 28), rgb(110, 108, 122), ss(0.0, 0.9, v)) * blot(0.06) + rgb(120, 116, 130)[None, None] * (np.abs(u - 0.5) < 0.06))
    B.rimmed(S_B, rgb(24, 22, 28), rgb(96, 94, 108), rgb(60, 58, 70), rgb(186, 186, 200), w=0.16, sides=False)
    paint(S_C, two(rgb(84, 44, 16), rgb(204, 132, 58))); paint(S_D, lambda u, v: mix(mix(STEEL_L, STEEL, ss(0.02, 0.25, v)), STEEL_D * 0.7, ss(0.5, 1, v)) * blot(0.05))
    paint(S_E, metal(rgb(120, 10, 8), rgb(236, 40, 30), rgb(255, 190, 170)))
    finish()
    cr = P('Crown'); c = V(0, -0.27, 0); hd = OB('Head'); R = 12   # (cast to his skull, clear of his horn)
    ring = [cast([hd], 2 * math.pi * i / 24, 1.5, o=(0, -0.29)) - V(0, -0.29, 1.5) for i in range(24)]
    rr = lambda a: 0.02 + max(q.length for q in ring) * 0.93
    B.shell(cr, S_B, lambda a, b: V(math.sin(2 * math.pi * a) * rr(a), -0.29 - math.cos(2 * math.pi * a) * rr(a), 1.47 + 0.09 * b), 16, 2, 0.03, HB)
    for i in range(8):
        a = 2 * math.pi * i / 8; q = V(math.sin(a) * rr(a), -0.29 - math.cos(a) * rr(a), 1.54); o = V(math.sin(a), -math.cos(a), 0); L = 0.22 if i % 2 == 0 else 0.13
        B.horn(cr, S_A, [q, q + o * 0.05 + V(0, 0, L * 0.5), q + o * 0.03 + V(0, 0, L)], 0.04, HB, sides=5)
    ball(cr, S_E, (0, -0.29 - rr(0) - 0.01, 1.515), (0.045, 0.03, 0.045), HB, rings=4, sides=6); cr.build()
    tf = P('Tuft')
    for x in (-0.05, 0.0, 0.05): blade_geo(tf, S_C, (x, -0.47, 1.19), V(x, -0.35, -1), V(1, 0, 0), 0.2 - abs(x), 0.08, t=0.05, bones=HB, profile=(0.9, 1.0, 0.8, 0.45, 0.0))
    tf.build()
    # his blade: hooked at the point, saw teeth down its back
    we = P('BossBlade'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: S @ V(x, y, z)
    tube(we, (1, 4), [hl(0, -0.24, 0), hl(0, 0.2, 0)], [0.045, 0.045], WB, sides=6); ball(we, S_A, hl(0, -0.27, 0), 0.065, WB, rings=4, sides=6); tube(we, S_A, [hl(0, 0.2, -0.14), hl(0, 0.2, 0.12)], [0.05, 0.05], WB, sides=6)
    B.blade(we, S_D, S, [(0.2, 0.08, -0.12), (0.5, 0.07, -0.2), (0.8, 0.1, -0.2), (1.02, 0.18, -0.1), (1.16, 0.3, 0.08), (1.2, 0.42, 0.38)], WB, T=0.04)
    for y in (0.36, 0.5, 0.64, 0.78): blade_geo(we, S_D, hl(0, y, 0.06), hl(0, 0.35, 1) - hl(0, 0, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.12, 0.13, t=0.05, bones=WB, profile=(1.0, 0.8, 0.5, 0.25, 0.0))
    we.build()

if FORM == 'gordokk':
    RED_D, RED, RED_L = rgb(74, 10, 8), rgb(178, 40, 30), rgb(238, 120, 96); LEA_D, LEA = rgb(26, 18, 16), rgb(92, 66, 54)
    B.rimmed(S_A, RED_D, RED, rgb(30, 22, 22), rgb(94, 78, 74), w=0.12, light=RED_L); B.rimmed(S_G, RED_D, RED, rgb(30, 22, 22), rgb(94, 78, 74), w=0.15, light=RED_L, sides=False)
    B.rimmed(S_B, rgb(20, 18, 20), rgb(98, 92, 92), RED_D, RED, w=0.15, light=rgb(206, 200, 196)); paint(S_C, two(rgb(66, 46, 34), rgb(176, 140, 108)))
    paint(S_D, leaf(STEEL_D, rgb(206, 208, 206), rgb(255, 255, 250))); paint(S_E, metal(rgb(40, 38, 42), rgb(128, 124, 128), rgb(230, 228, 226))); paint(S_F, two(LEA_D, LEA, 0.08))
    paint((1, 6), two(LEA_D, LEA)); paint((0, 2), two(BONE_D, BONE)); paint((1, 3), two(RED_D, RED)); paint((2, 6), two(BONE_D, BONE))
    finish()
    # leathers from the belly down: trousers barred in red, dark boots
    for s in 'LR':
        B.reswatch(OB(f'Limbs_{s}'), lambda c, n, sw: None if c.z > 0.6 or abs(c.x) > 0.45 else S_F if c.z > 0.28 else (3, 2) if False else S_F)
    for s in ('Left', 'Right'): B.reswatch(OB(f'Leg{s}'), lambda c, n, sw: S_F)
    B.reswatch(OB('Body'), lambda c, n, sw: S_F if c.z < 0.62 else None)
    fu = P('Fur_L')
    for z, r, L in ((0.3, 0.17, 0.13), ):
        B.tufts(fu, S_C, lambda k, z=z, r=r: (V(0.17 + math.sin(k * 2 * math.pi) * r, -0.01 - math.cos(k * 2 * math.pi) * r, z), (math.sin(k * 2 * math.pi) * 0.5, -math.cos(k * 2 * math.pi) * 0.5, -1), (math.cos(k * 2 * math.pi), math.sin(k * 2 * math.pi), 0)), 11, L, 0.13, {'lowerleg.l': 1.0})
    both(fu)
    skirt(S_A, ((26, 78, 0.34), (82, 134, 0.36), (138, 178, 0.34)), 0.56, 0.38, 0.07, y=-0.03)
    # the belly plate, the breast plates and the chains that hold them
    pl = P('Plates')
    def disc(c, n, r, sw, w, d=0.05):
        x = n.cross(V(0, 0, 1)).normalized(); y = x.cross(n); N = 12
        B.shell(pl, sw, lambda a, b: c + (x * math.cos(2 * math.pi * a) + y * math.sin(2 * math.pi * a)) * r * (1.0001 - b) + n * d * (1 - (1 - b) ** 2), N, 3, 0.03, w)
    q = cast(BODY, 0, 0.72); disc(q + V(0, 0.01, 0), V(0, -1, -0.12).normalized(), 0.21, S_B, {'spine': 0.6, 'hips': 0.4}, 0.07)
    for s in (1, -1):
        a = 0.5 * s; q = cast(BODY, a, 1.08); n = V(math.sin(a), -math.cos(a), 0.15).normalized(); disc(q, n, 0.115, S_B, CB)
        ends = [V(s * 0.12, -0.36, 1.3), q + n * 0.05 + V(0, 0, 0.09)]
        low = [q + n * 0.05 - V(0, 0, 0.09), cast(BODY, a * 0.8, 0.9) + V(0, -0.02, 0), cast(BODY, a * 0.45, 0.85) + V(0, -0.03, 0)]
        for path in (ends, low):
            for p0, p1 in zip(path, path[1:]):
                m = max(2, round((p1 - p0).length / 0.05))
                for i in range(m): ball(pl, S_E, p0.lerp(p1, (i + 0.5) / m), (0.03, 0.02, 0.034) if i % 2 else (0.018, 0.03, 0.034), CB, rings=3, sides=5)
    pl.build()
    # the helm: a red dome, horns from its sides, the ogre's own horn (or the helm's spike) between
    hd = OB('Head'); he = P('Helm'); H.head_cap(he, S_A, hd, (0, -0.28, 1.45), 80, 112, HB, off=0.03, na=18, nt=5)
    B.horn(he, (0, 2), [(0, -0.36, 1.6), (0, -0.38, 1.78), (0, -0.33, 1.98)], 0.075, HB, sides=7); he.build(smooth=True)
    hn = P('Horn_L'); ball(hn, S_E, (0.2, -0.28, 1.54), (0.06, 0.07, 0.07), HB, rings=4, sides=7); B.horn(hn, (0, 2), [(0.2, -0.28, 1.55), (0.34, -0.29, 1.58), (0.41, -0.3, 1.7), (0.36, -0.31, 1.84)], 0.06, HB, sides=6); both(hn)
    a = AT['lowerarm.l']; pa = P('BossPauldron_L'); B.pauldron(pa, S_A, (0.42, AT['upperarm.l'].y, 1.08), 0.27, 30, 74, {'upperarm.l': 1.0}, flare=0.02); B.pauldron(pa, S_B, (0.33, AT['upperarm.l'].y, 1.12), 0.28, 10, 62, UA); both(pa)
    ff = P('FurCuff'); ax = lambda x, k, r: V(x, a.y + math.cos(k * 2 * math.pi) * r, a.z + math.sin(k * 2 * math.pi) * r)   # (fur on his left wrist)
    for x, r in ((0.6, 0.18), (0.72, 0.175)): B.tufts(ff, S_C, lambda k, x=x, r=r: (ax(x, k, r), V(1, math.cos(k * 2 * math.pi) * 0.45, math.sin(k * 2 * math.pi) * 0.45), V(0, -math.sin(k * 2 * math.pi), math.cos(k * 2 * math.pi))), 11, 0.15, 0.14, {'lowerarm.l': 1.0})
    ff.build()
    ga = P('Gauntlet'); GB = {'lowerarm.r': 1.0}; B.cuff(ga, S_G, (-0.88, a.y, a.z), (-0.46, a.y, a.z), 0.19, 0.27, GB, sides=12, bulge=0.02)
    for x in (-0.56, -0.72):
        for t in (30, 90, 150, -30, 210):
            d = V(0, math.cos(math.radians(t)), math.sin(math.radians(t))); q = V(x, a.y, a.z) + d * 0.22; B.horn(ga, (0, 2), [q, q + d * 0.12 + V(0.03, 0, 0), q + d * 0.22 + V(0.09, 0, 0)], 0.055, GB, sides=5)
    ga.build()
    we, *_ = sword('r', S_D, 0.2, 1.4, 0.32, S_E, (1, 4), prof=(0.8, 0.86, 0.94, 1.0, 0.0), t=0.09, g=0.22, butt=-0.28); we.build()

if FORM == 'taragamon':
    RED_D, RED, RED_L = rgb(84, 6, 10), rgb(196, 24, 28), rgb(250, 110, 90); IV_D, IV, IV_L = rgb(150, 118, 78), rgb(238, 216, 172), rgb(255, 250, 230)
    shift([(0, 0), (0, 5), (1, 0), (1, 1)], rgb(26, 30, 42), rgb(132, 142, 160), war=None)
    for sw in ((0, 6), (1, 2), (1, 3), (2, 4)): recolour(*sw, RED_D, RED * 1.05, 0.05)
    recolour(1, 4, IV_D, IV_L); recolour(0, 3, IV_D, IV_L); recolour(0, 1, RED_D * 0.7, RED)
    S_PLATE, S_BLADE, S_CORE, S_DARK, S_IV = (3, 0), (3, 2), (3, 3), (3, 4), (1, 4)
    B.rimmed(S_PLATE, RED_D, RED, IV_D, IV, w=0.13, light=RED_L); B.rimmed(S_DARK, rgb(36, 22, 18), rgb(106, 74, 58), IV_D, IV, w=0.13)
    paint(S_BLADE, lambda u, v: mix(mix(rgb(208, 200, 206), rgb(112, 100, 112), ss(0.02, 0.3, np.minimum(u, 1 - u))), rgb(70, 60, 70), 1 - ss(0.0, 0.5, v)) * blot(0.05))
    paint(S_CORE, lambda u, v: mix(rgb(150, 6, 10), rgb(255, 70, 50), 0.5 + 0.5 * np.sin(v * 60 + np.sin(u * 20) * 2)))
    finish(); lamp('felguard_glow', (1.0, 0.75, 0.2), 1.0)
    sh = AT['upperarm.l']
    # the mask: a scarlet plate over his face, an ivory chevron at the brow and a ridge down it
    fa = P('Mask'); hd = [OB('Head'), OB('Face')]
    B.shell(fa, S_PLATE, lambda a, b: (lambda t, z: cast(hd, t, z, (0, 0.02)) * 1.0 + V(math.sin(t), -math.cos(t), 0) * 0.025)(math.radians(-58 + 116 * a), 1.3 + 0.165 * b), 8, 3, 0.02, HB)
    for s in (1, -1): blade_geo(fa, S_IV, (0, -0.26, 1.54), V(s * 0.75, 0.35, 0.65), V(-0.6 * s, 0, 0.8), 0.24, 0.07, t=0.04, bones=HB)
    blade_geo(fa, S_IV, (0, -0.25, 1.5), V(0, 0.12, 1), V(1, 0, 0), 0.2, 0.07, t=0.05, bones=HB); fa.build()
    pa = P('Slab_R')   # (his right shoulder: great dark lames, a horn standing off them)
    fl = lambda fn: (lambda a, b: V(-fn(1 - a, b).x, fn(1 - a, b).y, fn(1 - a, b).z)); UR = {'upperarm.r': 0.75, 'chest': 0.25}
    for c, r, t, sp in (((0.42, 0, 1.25), 0.24, 34, 74), ((0.33, 0, 1.31), 0.27, 16, 74), ((0.25, 0, 1.36), 0.25, -4, 64)): B.shell(pa, S_DARK, fl(B.lame(c, r, t, sp, flare=0.05)), 9, 3, 0.03, UR)
    B.horn(pa, S_IV, [(-0.38, 0, 1.52), (-0.44, 0.02, 1.7), (-0.4, 0.03, 1.92)], 0.055, UR); pa.build()
    cf = P('Cuff_L'); B.cuff(cf, S_PLATE, (0.8, 0, 1.26), (0.52, 0, 1.26), 0.12, 0.2, {'lowerarm.l': 1.0}); B.horn(cf, S_IV, [(0.58, 0, 1.42), (0.5, 0, 1.56), (0.4, 0, 1.6)], 0.045, {'lowerarm.l': 1.0}); both(cf)
    # the sword: a slab that widens to its cut-off end, its core alight
    we = P('BossBlade'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: S @ V(x, y, z)
    tube(we, S_DARK, [hl(0, -0.4, 0), hl(0, 0.24, 0)], [0.04, 0.04], WB, sides=6); ball(we, S_IV, hl(0, -0.42, 0), 0.06, WB, rings=4, sides=6)
    B.blade(we, S_BLADE, S, [(0.2, 0.2, -0.2), (0.3, 0.17, -0.17), (1.1, 0.2, -0.22), (1.36, 0.24, -0.32), (1.62, 0.1, -0.44), (1.64, -0.1, -0.44)], WB, T=0.035)
    for x in (0.03, -0.03): we.add([hl(x * 1.35, y, z) for y, z in ((0.36, -0.08), (0.36, 0.1), (1.2, 0.11), (1.2, -0.1))], [(0, 1, 2, 3) if x > 0 else (3, 2, 1, 0)], [[swatch_uv(S_CORE, a, b) for a, b in (((0, 0), (1, 0), (1, 1), (0, 1)) if x > 0 else ((0, 1), (1, 1), (1, 0), (0, 0)))]], WB)
    for y in (0.45, 0.65, 0.85, 1.05): blade_geo(we, S_BLADE, hl(0, y, 0.15), hl(0, 0.5, 1) - hl(0, 0, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.13, 0.13, t=0.05, bones=WB, profile=(1.0, 0.8, 0.5, 0.25, 0.0))
    we.build()

if FORM == 'helculer':
    RED_D, RED = rgb(112, 6, 4), rgb(226, 30, 18); BR_D, BR = rgb(28, 16, 10), rgb(88, 58, 38)
    recolour(0, 0, rgb(120, 128, 126), rgb(246, 248, 242)); recolour(3, 1, rgb(30, 22, 14), rgb(104, 82, 56), 0.05); recolour(2, 7, rgb(12, 10, 12), rgb(56, 50, 56))
    recolour(1, 0, BR_D, BR, 0.05); recolour(0, 4, RED_D, RED, 0.04); recolour(2, 3, rgb(20, 14, 12), rgb(60, 46, 38)); recolour(1, 7, BR_D, BR); recolour(0, 3, GOLD_D, GOLD_L); recolour(0, 5, BR_D, BR); recolour(2, 2, BR_D, BR)
    S_ROBE, S_CUFF, S_BELT, S_ROD, S_GEM, S_TRIM = (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6)
    def gown(u, v):
        x = np.abs(u - 0.5); w = 0.11 + 0.1 * (1 - v); c = mix(BR_D, BR, ss(0.0, 0.9, v)) * blot(0.06) * (0.88 + 0.12 * np.cos(u * 2 * np.pi * 9))
        c = mix(c, mix(RED_D, RED, 0.45 + 0.55 * v) * blot(0.05), (x < w) * 1.0); g = np.clip((np.abs(x - w) < 0.012) * 1.0 + (np.abs(v - 0.17) < 0.012) + (np.abs(v - 0.03) < 0.02) + (np.abs(v - 0.1 - 0.03 * np.sin(u * 150)) < 0.012) * (x > w), 0, 1)
        return mix(c, GOLD * np.ones_like(c), g)
    paint(S_ROBE, gown); B.rimmed(S_CUFF, RED_D, RED, GOLD_D, GOLD, w=0.2, sides=False); B.rimmed(S_BELT, BR_D, BR, GOLD_D, GOLD, w=0.2, sides=False)
    paint(S_ROD, two(BR_D, rgb(120, 88, 60))); paint(S_TRIM, metal(GOLD_D, GOLD, GOLD_L)); paint(S_GEM, metal(rgb(130, 6, 6), rgb(250, 40, 30), rgb(255, 200, 180))); finish()
    lamp('plaguebrewer_glow', (1.0, 0.72, 0.1), 1.2)
    for s in ('Left', 'Right'): B.reswatch(OB(f'Arm{s}'), lambda c, n, sw: (0, 4) if sw == (1, 0) else None)   # (scarlet sleeves)
    robe(S_ROBE, 0.03, 0.66, 0.26, 0.2); a = AT['lowerarm.l']; cf = P('Cuff_L'); B.cuff(cf, S_CUFF, (0.79, a.y, a.z), (0.56, a.y, a.z), 0.1, 0.17, {'lowerarm.l': 1.0}); both(cf)
    bl = P('Girdle'); B.cuff(bl, S_BELT, (0, -0.02, 0.61), (0, -0.03, 0.75), 0.285, 0.27, {'hips': 0.8, 'spine': 0.2}, sides=16, n=2, up=(0, -1, 0)); bl.build()
    we = P('Rod'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z)
    tube(we, S_ROD, [hl(0, y, 0) for y in (-0.45, -0.1, 0.3, 0.72)], [0.03, 0.036, 0.034, 0.045], WB, sides=6)
    for y in (-0.45, 0.2, 0.68): tube(we, S_TRIM, [hl(0, y, 0), hl(0, y + 0.07, 0)], [0.052, 0.052], WB, sides=6)
    ball(we, S_GEM, hl(0, 0.85, 0), 0.095, WB, rings=5, sides=8)
    for x, z in ((1, 0), (-1, 0), (0, 1), (0, -1)): B.horn(we, S_TRIM, [hl(x * 0.04, 0.72, z * 0.04), hl(x * 0.14, 0.84, z * 0.14), hl(x * 0.07, 1.02, z * 0.07)], 0.03, WB, sides=5)
    we.build()

if FORM == 'thalnus':
    PW_D, PW, PW_L = rgb(34, 38, 50), rgb(136, 144, 162), rgb(236, 240, 250); MG_D, MG = rgb(58, 10, 34), rgb(164, 42, 96)
    for sw in ((0, 0), (0, 1), (1, 1)): recolour(*sw, rgb(24, 22, 26), rgb(134, 128, 126))
    S_PLATE, S_CUFF, S_RAG, S_STAFF, S_GEM, S_TRIM = (3, 0), (3, 3), (3, 4), (3, 5), (3, 6), (2, 7)
    curl = lambda u, v: ((np.abs(np.sin(u * 13 + np.sin(v * 11) * 1.6) * np.sin(v * 9 + np.cos(u * 9))) < 0.13) * (v > 0.16) * (v < 0.84) * (u > 0.14) * (u < 0.86)) * 0.75   # (chasing on the plate)
    B.rimmed(S_PLATE, PW_D, PW, rgb(70, 76, 92), rgb(206, 212, 226), w=0.1, light=PW_L, mark=curl); B.rimmed(S_CUFF, PW_D, PW, rgb(70, 76, 92), rgb(206, 212, 226), w=0.14, sides=False, mark=curl)
    paint(S_RAG, lambda u, v: mix(MG_D, MG, ss(0.0, 0.8, v)) * blot(0.12)); paint(S_STAFF, two(rgb(24, 18, 26), rgb(92, 76, 92))); paint(S_TRIM, metal(PW_D, PW, PW_L)); finish()
    lamp('skeleton_glow', (0.45, 0.95, 1.0), 1.4); green = K.glow('thalnus_glow', (0.1, 0.9, 0.3), 0.9)
    sh = AT['upperarm.l']; pa = P('BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.42, 0, 1.64), 0.2, 38, 72, {'upperarm.l': 1.0}, flare=0.03); B.pauldron(pa, S_PLATE, (0.31, 0, 1.69), 0.26, 16, 74, UA, flare=0.06); B.pauldron(pa, S_PLATE, (0.22, 0, 1.74), 0.25, -10, 60, CB, flare=0.13)
    B.horn(pa, S_TRIM, [(0.36, 0, 1.93), (0.5, 0, 2.0), (0.66, 0, 2.02)], 0.05, UA); both(pa)
    cf = P('Bracer_L'); B.cuff(cf, S_CUFF, (0.97, 0, 1.66), (0.68, 0, 1.66), 0.07, 0.15, {'lowerarm.l': 1.0}); ball(cf, S_TRIM, (1.05, 0, 1.68), (0.1, 0.085, 0.06), {'hand.l': 1.0}, rings=4, sides=7); both(cf)
    bt = P('Boot_L'); B.cuff(bt, S_CUFF, (0.13, 0.02, 0.1), (0.13, 0.0, 0.46), 0.085, 0.15, {'lowerleg.l': 1.0}, up=(0, -1, 0)); ball(bt, S_TRIM, (0.13, -0.1, 0.07), (0.1, 0.19, 0.085), {'foot.l': 0.6, 'toes.l': 0.4}, rings=5, sides=8); both(bt)
    be = P('BeltPlate'); B.cuff(be, S_CUFF, (0, 0, 1.0), (0, 0, 1.2), 0.25, 0.19, {'hips': 1.0}, sides=16, n=2, up=(0, -1, 0))
    B.shell(be, S_PLATE, lambda a, b: V((a - 0.5) * 0.42 * (0.3 + 0.7 * b), -0.27 + abs(a - 0.5) * 0.18, 0.82 + 0.38 * b), 6, 3, 0.03, {'hips': 1.0}); be.build()
    rg = P('Rags')   # (a torn hood behind the skull, rags off the breastbone, and long tatters from the belt)
    for t in np.linspace(-115, 115, 9):
        r = math.radians(t); d = V(math.sin(r), math.cos(r), 0); blade_geo(rg, S_RAG, V(0, 0.0, 1.72) + d * 0.2, d * 0.35 + V(0, 0.05, 1), V(math.cos(r), -math.sin(r), 0), 0.58 - 0.0012 * abs(t), 0.2, t=0.04, bones=HB, bend=-d * 0.16, profile=(1.0, 1.0, 0.95, 0.6, 0.0))
    for x, y, L, w in ((0.0, -0.27, 0.86, 0.26), (0.13, -0.22, 0.66, 0.17), (-0.13, -0.22, 0.72, 0.17), (0.0, 0.22, 0.9, 0.34), (0.17, 0.12, 0.78, 0.2), (-0.17, 0.12, 0.7, 0.2)): blade_geo(rg, S_RAG, (x, y, 1.02), V(x * 0.4, -0.04 if y < 0 else 0.14, -1), V(1, 0, 0) if abs(y) > 0.2 else V(0.4, 1, 0), L, w, t=0.03, bones={'hips': 1.0}, profile=(1.0, 1.0, 0.95, 0.7, 0.0))
    for x in (-0.13, -0.045, 0.045, 0.13): blade_geo(rg, S_RAG, (x, -0.2, 1.64), V(x * 0.2, -0.05, -1), V(1, 0, 0), 0.26 + 0.6 * abs(x), 0.1, t=0.03, bones=CB, profile=(1.0, 1.0, 0.8, 0.5, 0.0))
    rg.build()
    we = P('BossStaff'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z); tube(we, S_STAFF, [hl(0, y, 0) for y in (-0.85, -0.3, 0.3, 0.95)], [0.032, 0.036, 0.034, 0.045], WB, sides=6)
    for x, z in ((1, 0), (-1, 0), (0, 1), (0, -1)): B.horn(we, S_TRIM, [hl(x * 0.04, 0.9, z * 0.04), hl(x * 0.15, 1.02, z * 0.15), hl(x * 0.1, 1.2, z * 0.1)], 0.035, WB, sides=5)
    we.build(); ge = Part('Skeleton_Crystal', green); tube(ge, (3, 6), [hl(0, 0.92, 0), hl(0, 1.06, 0), hl(0, 1.38, 0)], [0.03, 0.1, 0.0], WB, sides=6); ge.build()

if FORM == 'ukorz':
    RED_D, RED, RED_L = rgb(84, 10, 8), rgb(196, 40, 30), rgb(240, 130, 104); BK_D, BK = rgb(12, 12, 20), rgb(58, 58, 80)
    for sw in ((0, 5), (1, 0), (1, 1), (2, 3), (2, 4), (2, 7), (3, 0)): recolour(*sw, rgb(74, 58, 48), rgb(212, 184, 156), 0.04)
    ys, xs = K.rect(0, 0); s_ = K.px[ys, xs, :3].copy(); t = np.clip(s_ @ np.array([0.3, 0.59, 0.11], dtype=np.float32) * 1.5, 0, 1)[..., None]; keep = (s_[..., 0] > s_[..., 2])[..., None]
    K.px[ys, xs, :3] = np.where(keep, s_, rgb(74, 58, 48) * (1 - t) + rgb(220, 194, 166) * t)
    S_PLATE, S_CUFF, S_LEG, S_BLUE, S_ROSE, S_STEEL = (3, 1), (3, 2), (3, 4), (3, 5), (3, 6), (3, 7)
    B.rimmed(S_PLATE, rgb(92, 34, 26), rgb(188, 96, 80), rgb(76, 80, 88), rgb(190, 196, 206), w=0.12); B.rimmed(S_CUFF, RED_D, RED, rgb(60, 48, 30), rgb(140, 124, 84), w=0.15, light=RED_L, sides=False)
    paint(S_LEG, lambda u, v: mix(mix(BK_D, BK, ss(0.0, 0.9, v)), RED * np.ones((1, 1, 3)), (np.abs(((v * 2.4 + 0.16 * np.sin(u * 12)) % 1) - 0.5) < 0.05) * 1.0) * blot(0.05))
    recolour(1, 7, BK_D, BK, 0.05); recolour(0, 6, RED_D, RED); recolour(0, 7, RED_D, RED * 0.9); recolour(1, 2, RED_D, RED); paint(S_BLUE, lambda u, v: mix(rgb(16, 62, 74), rgb(84, 158, 160), v) * (1 - 0.4 * (np.abs(u - 0.5) < 0.04)))
    paint(S_ROSE, lambda u, v: mix(rgb(96, 44, 30), rgb(208, 134, 92), ss(0.0, 0.9, v)) * blot(0.1)); paint(S_STEEL, metal(STEEL_D, STEEL, STEEL_L)); finish(); sh = AT['upperarm.l']
    pa = P('BossPauldron_L'); f1, f2 = B.lame((0.47, sh.y, 1.05), 0.22, 34, 74, 0.03), B.lame((0.35, sh.y, 1.1), 0.29, 14, 76, 0.05)
    B.shell(pa, S_PLATE, f1, 8, 3, 0.03, {'upperarm.l': 1.0}); B.shell(pa, S_PLATE, f2, 9, 3, 0.03, UA)
    for a, b in ((0.25, 0.4), (0.5, 0.35), (0.75, 0.4), (0.5, 0.75)): q = f2(a, b); d = (q - V(0.33, sh.y, 1.05)).normalized(); B.horn(pa, S_STEEL, [q - d * 0.02, q + d * 0.09, q + d * 0.17 + V(0, 0, 0.05)], 0.045, UA, sides=5)
    both(pa); a = AT['lowerarm.l']; cf = P('Bracer_L'); B.cuff(cf, S_CUFF, (0.96, a.y, a.z), (0.56, a.y, a.z), 0.12, 0.21, {'lowerarm.l': 1.0}, bulge=-0.02); both(cf)
    for s in ('Left', 'Right'): B.reswatch(OB(f'Leg{s}'), lambda c, n, sw: S_LEG if sw in ((1, 7), (1, 1)) else None)
    be = P('Belt'); B.cuff(be, S_CUFF, (0, 0.0, 0.5), (0, -0.01, 0.64), 0.27, 0.25, {'hips': 1.0}, sides=16, n=2, up=(0, -1, 0)); B.shell(be, S_PLATE, lambda a, b: V((a - 0.5) * 0.3 * (0.4 + 0.6 * b), -0.29 + abs(a - 0.5) * 0.1, 0.3 + 0.3 * b), 4, 3, 0.03, {'hips': 1.0}); be.build()
    we = P('BossClub'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z); D = hl(0, 1, 0) - hl(0, 0, 0); X, Z = hl(1, 0, 0) - hl(0, 0, 0), hl(0, 0, 1) - hl(0, 0, 0)
    tube(we, S_STEEL, [hl(0, y, 0) for y in (-0.5, 0.1, 0.8, 1.2)], [0.036, 0.04, 0.045, 0.07], WB, sides=6)
    for y in (0.3, 0.7, 1.0): tube(we, S_CUFF, [hl(0, y, 0), hl(0, y + 0.12, 0)], [0.056, 0.066], WB, sides=6)
    for k in range(8):   # (feathers fanned below a ringed head)
        t = k * math.pi / 4; o = X * math.cos(t) + Z * math.sin(t); blade_geo(we, S_BLUE if k % 2 else (0, 2), hl(0, 1.1, 0) + o * 0.05, o + D * -0.35, o.cross(D), 0.36, 0.14, t=0.03, bones=WB, profile=(0.5, 1.0, 0.95, 0.6, 0.0))
    ball(we, S_ROSE, hl(0, 1.34, 0), (0.17, 0.17, 0.17), WB, rings=6, sides=10)
    for k in range(6): t = k * math.pi / 3; o = X * math.cos(t) + Z * math.sin(t); B.horn(we, S_STEEL, [hl(0, 1.34, 0) + o * 0.13, hl(0, 1.37, 0) + o * 0.22, hl(0, 1.44, 0) + o * 0.29], 0.04, WB, sides=5)
    we.build()

if FORM == 'charlgah':
    BR_D, BR = rgb(34, 18, 14), rgb(120, 72, 54); PL = rgb(222, 206, 186)
    for sw in ((0, 0), (0, 1), (0, 7), (1, 0), (1, 1), (1, 3), (2, 5), (2, 7)): recolour(*sw, rgb(110, 66, 54), rgb(238, 190, 164), 0.04)
    for sw in ((0, 5), (3, 0)): recolour(*sw, rgb(20, 14, 16), rgb(122, 104, 94))
    for sw in ((1, 4), (1, 5), (1, 7), (1, 2)): recolour(*sw, BR_D, BR, 0.05)
    recolour(0, 6, BR_D, BR); recolour(2, 6, rgb(60, 44, 34), rgb(150, 124, 96))
    S_SKIRT, S_CUFF, S_TOP, S_LOCK, S_RING, S_APR = (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7)
    knot = lambda u, v: np.clip((np.abs(np.sin(u * 2 * np.pi * 3 + np.sin(v * 13) * 1.3)) < 0.16) * 1.0 + (np.abs(np.sin(v * 14 + np.cos(u * 2 * np.pi * 3) * 1.2)) < 0.14), 0, 1) * (v > 0.3) * (v < 0.78)
    paint(S_SKIRT, lambda u, v: mix(BR_D, BR, ss(0.0, 0.9, v)) * blot(0.08) * (0.85 + 0.15 * np.cos(u * 2 * np.pi * 11))); paint(S_APR, lambda u, v: mix(mix(rgb(64, 34, 24), rgb(158, 98, 70), v), PL * np.ones((1, 1, 3)), knot(u, v)) * blot(0.05))
    B.rimmed(S_CUFF, BR_D, BR, rgb(90, 60, 40), PL, w=0.12, sides=False); paint(S_TOP, two(rgb(48, 24, 18), rgb(142, 80, 56), 0.08)); paint(S_LOCK, two(rgb(18, 12, 14), rgb(74, 58, 54))); paint(S_RING, two(rgb(16, 48, 44), rgb(84, 160, 140))); finish()
    gl = K.glow('charlgah_glow', (0.55, 1.0, 0.85), 0.8)
    ch = P('Halter'); BOD = [OB('Torso'), OB('Body')]
    B.shell(ch, S_TOP, lambda a, b: (lambda t, z: cast(BOD, t, z, (0, -0.1)) + V(math.sin(t), -math.cos(t), 0) * 0.02)(math.radians(-85 + 170 * a), 0.97 + 0.16 * b), 12, 3, 0.03, CB); ch.build()
    robe(S_SKIRT, 0.03, 0.64, 0.4, 0.15, y=-0.03); robe(S_APR, 0.26, 0.66, 0.425, 0.09, y=-0.035, n=10, name='Apron', arc=150)
    a = AT['lowerarm.l']; cf = P('Cuff_L'); B.cuff(cf, S_CUFF, (0.78, a.y, a.z), (0.52, a.y, a.z), 0.15, 0.2, {'lowerarm.l': 1.0}); both(cf)
    lk = P('Forelocks')   # (dark locks over her brow and down past her cheeks)
    for x, y, z, dx, dy, L, w in ((0.0, -0.42, 1.56, 0.15, -0.75, 0.3, 0.12), (0.09, -0.4, 1.56, 0.45, -0.55, 0.36, 0.13), (-0.09, -0.4, 1.56, -0.45, -0.55, 0.36, 0.13), (0.2, -0.28, 1.52, 0.35, -0.3, 0.46, 0.14), (-0.2, -0.28, 1.52, -0.35, -0.3, 0.46, 0.14)): blade_geo(lk, S_LOCK, (x, y, z), V(dx, dy, -0.75), V(1, 0.2 * (1 if x < 0 else -1), 0), L, w, t=0.06, bones=HB, bend=V(0, 0, -0.12))
    lk.build()
    we = P('Glass'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z); c = hl(0, 0.3, 0); D, Z, X = hl(0, 1, 0) - hl(0, 0, 0), hl(0, 0, 1) - hl(0, 0, 0), hl(1, 0, 0) - hl(0, 0, 0)
    tube(we, S_LOCK, [hl(0, -0.16, 0), hl(0, 0.08, 0)], [0.036, 0.04], WB, sides=6); q = lambda t, r: c + (D * math.cos(t) + Z * math.sin(t)) * r
    tube(we, S_RING, [q(k * math.pi / 6, 0.2) for k in range(13)], [0.05] * 13, WB, sides=6)
    for k in range(8): t = k * math.pi / 4; B.horn(we, (0, 4), [q(t, 0.23), q(t, 0.31), q(t + 0.12, 0.39)], 0.042, WB, sides=5)
    we.build(); ge = Part('Quilboar_Lens', gl); ball(ge, S_RING, c, 0.17, WB, rings=5, sides=10); ge.build(smooth=True)

if FORM == 'thaurisson':
    RED_D, RED, RED_L = rgb(92, 10, 8), rgb(202, 34, 24), rgb(250, 120, 90); BK_D, BK = rgb(14, 12, 14), rgb(60, 54, 58)
    recolour(0, 0, rgb(26, 24, 26), rgb(112, 104, 104), 0.04); recolour(0, 1, rgb(8, 8, 10), rgb(46, 42, 46)); recolour(2, 4, rgb(8, 8, 10), rgb(58, 52, 56)); recolour(2, 5, rgb(8, 8, 10), rgb(72, 64, 68))
    recolour(1, 0, RED_D, RED, 0.05); recolour(1, 1, BK_D, BK, 0.05); recolour(0, 6, BK_D, BK); recolour(0, 7, RED_D, RED); recolour(1, 2, GOLD_D, GOLD); recolour(2, 7, rgb(20, 18, 20), rgb(92, 84, 84)); recolour(2, 3, BK_D, BK); recolour(0, 4, GOLD_D, GOLD)
    S_ROBE, S_PAD, S_CUFF, S_GOLD, S_GEM, S_TRIM = (3, 2), (3, 3), (3, 4), (3, 6), (3, 7), (1, 5)
    def gown(u, v):
        x = np.abs(u - 0.5); w1, w2 = 0.08 + 0.05 * (1 - v), 0.17 + 0.05 * (1 - v); c = mix(RED_D, RED, 0.3 + 0.7 * v) * blot(0.05) * (0.88 + 0.12 * np.cos(u * 2 * np.pi * 8))
        c = mix(c, mix(BK_D, BK, v), (x < w2) * 1.0); vine = (np.abs(np.sin(v * 26 + np.sin(u * 60))) < 0.25) * (x < w2 - 0.02) * (x > w1 + 0.02); c = mix(c, mix(rgb(176, 128, 30), rgb(255, 222, 96), v), (x < w1) * 1.0)
        return mix(c, GOLD * np.ones_like(c), np.clip((np.abs(x - w1) < 0.012) * 1.0 + (np.abs(x - w2) < 0.012) + (v < 0.07) + vine * 0.8, 0, 1))
    paint(S_ROBE, gown); B.rimmed(S_PAD, RED_D, RED, GOLD_D, GOLD, w=0.14, light=RED_L); B.rimmed(S_CUFF, BK_D, BK, GOLD_D, GOLD, w=0.2, sides=False)
    paint(S_GOLD, lambda u, v: mix(mix(GOLD_D, GOLD, ss(0.0, 0.8, v)), GOLD_L * np.ones((1, 1, 3)), ((np.abs(np.abs(u - 0.5) + np.abs(v - 0.5) - 0.28) < 0.035) | (np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) < 0.07)) * 0.85)); paint(S_GEM, metal(rgb(140, 4, 8), rgb(250, 30, 34), rgb(255, 190, 180))); finish()
    lamp('dwarf_glow', (1.0, 0.7, 0.15), 1.2); sh = AT['upperarm.l']; hd = [OB('Head')]
    robe(S_ROBE, 0.02, 0.5, 0.43, 0.13, n=24, sq=0.92)
    be = P('BossBelt'); B.cuff(be, S_CUFF, (0, 0, 0.43), (0, 0, 0.54), 0.46, 0.45, {'hips': 0.8, 'spine': 0.2}, sides=18, n=2, up=(0, -1, 0)); be.build()
    ci = P('Circlet'); B.shell(ci, S_CUFF if False else S_TRIM, lambda a, b: (lambda t: cast(hd, t, 1.44 + 0.11 * b) + V(math.sin(t), -math.cos(t), 0) * 0.03)(2 * math.pi * a), 18, 2, 0.03, HB); q = cast(hd, 0, 1.5); ball(ci, S_TRIM, q + V(0, -0.03, 0.02), (0.1, 0.05, 0.1), HB, rings=4, sides=8); ball(ci, S_GEM, q + V(0, -0.07, 0.02), (0.07, 0.05, 0.07), HB, rings=5, sides=8); ci.build()
    pa = P('BossPauldron_L'); B.pauldron(pa, S_PAD, (0.46, 0, 0.94), 0.25, 30, 70, {'upperarm.l': 1.0}, flare=0.1); B.pauldron(pa, S_PAD, (0.35, 0, 1.0), 0.29, 10, 68, UA, flare=0.16)
    B.shell(pa, S_PAD, lambda a, b: V(0.3 + 0.1 * b, -0.2 + 0.4 * a, 1.1 + 0.32 * b - 0.1 * abs(a - 0.5)), 4, 3, 0.04, CB); both(pa)   # (and a stiff upright flange inside it)
    cf = P('Cuff_L'); B.cuff(cf, S_CUFF, (0.82, 0, 0.96), (0.56, 0, 0.96), 0.24, 0.16, {'lowerarm.l': 1.0}); both(cf)
    we = P('BossHammer'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z); tube(we, S_TRIM, [hl(0, -0.3, 0), hl(0, 0.6, 0)], [0.036, 0.04], WB, sides=6); ball(we, S_GEM, hl(0, -0.33, 0), 0.055, WB, rings=4, sides=6)
    x, y0, y1, z = 0.15, 0.5, 0.86, 0.3; C = [hl(i * x, y, k * z) for i in (-1, 1) for y in (y0, y1) for k in (-1, 1)]; Q = [(0, 1, 3, 2), (6, 7, 5, 4), (4, 5, 1, 0), (2, 3, 7, 6), (0, 2, 6, 4), (5, 7, 3, 1)]
    for f in Q: we.add([C[i] for i in f], [(0, 1, 2, 3)], [[swatch_uv(S_GOLD, a, b) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]], WB)
    we.build()

if FORM == 'tortheldrim':
    TL_D, TL = rgb(8, 30, 30), rgb(48, 98, 88); OR_D, OR, OR_L = rgb(112, 56, 18), rgb(220, 136, 56), rgb(255, 206, 130)
    recolour(0, 0, rgb(62, 56, 92), rgb(166, 158, 200)); recolour(2, 2, rgb(62, 56, 92), rgb(166, 158, 200)); recolour(0, 1, rgb(128, 128, 156), rgb(242, 244, 252))
    fl = lambda u, v: mix(mix(TL_D, TL, ss(0.0, 0.9, v)), mix(OR_D, OR, v), (np.abs(np.sin(v * 15 + np.sin(u * 9) * 1.4)) < 0.3) * 1.0) * blot(0.05)
    for sw in ((1, 0), (1, 1)): recolour(*sw, TL_D, TL, 0.05)
    recolour(0, 5, rgb(20, 40, 38), rgb(80, 120, 104)); recolour(0, 6, OR_D, OR); recolour(2, 5, rgb(62, 56, 92), rgb(166, 158, 200)); recolour(1, 7, OR_D, OR, 0.05); recolour(2, 3, TL_D, TL, 0.05); recolour(0, 3, OR_D, OR_L)
    S_PLATE, S_CUFF, S_BLADE, S_GUARD, S_RIB = (3, 0), (3, 1), (3, 2), (3, 3), (3, 4); B.rimmed(S_PLATE, TL_D, TL, OR_D, OR, w=0.17, light=OR_L); B.rimmed(S_CUFF, TL_D, TL, OR_D, OR, w=0.24, sides=False)
    paint(S_BLADE, leaf(rgb(120, 126, 146), rgb(210, 216, 230), rgb(255, 255, 255))); paint(S_GUARD, two(rgb(20, 44, 40), rgb(108, 150, 130)))
    # the jerkin: teal, ribbed in flames of orange either side of the breastbone
    paint(S_RIB, lambda u, v: mix(mix(TL_D, TL, 0.2 + 0.8 * v), mix(OR_D, OR, 0.3 + 0.7 * v), np.clip((np.abs(((v * 5 - np.abs(u - 0.5) * 2.2) % 1) - 0.5) < 0.2 * ss(0.55, 0.1, np.abs(u - 0.5))) * 1.0 + (np.abs(u - 0.5) < 0.035), 0, 1)) * blot(0.04)); finish()
    lamp('nightelf_glow', (1.0, 0.82, 0.25), 1.2); BOD = [OB('Body')]
    ji = P('Jerkin'); B.shell(ji, S_RIB, lambda a, b: (lambda t, z: cast(BOD, t, z) + V(math.sin(t), -math.cos(t), 0) * 0.03)(math.radians(-88 + 176 * a), 0.72 + 0.44 * b), 12, 5, 0.025, lambda a, b: CB if b > 0.6 else {'chest': 0.4, 'spine': 0.6}); ji.build(smooth=True)
    pa = P('BossPauldron_L'); B.pauldron(pa, S_PLATE, (0.42, 0, 1.08), 0.2, 34, 72, {'upperarm.l': 1.0}, flare=0.06); B.pauldron(pa, S_PLATE, (0.33, 0, 1.12), 0.24, 14, 70, UA, flare=0.1)
    B.shell(pa, S_PLATE, lambda a, b: V(0.26 + 0.09 * b, (a - 0.5) * 0.3 * (1 - 0.75 * b), 1.2 + 0.36 * b), 4, 3, 0.035, CB); both(pa)
    cf = P('Cuff_L'); B.cuff(cf, S_CUFF, (0.79, 0, 1.11), (0.5, 0, 1.11), 0.095, 0.19, {'lowerarm.l': 1.0}); both(cf); boots(S_CUFF, 0.36, 0.115, 0.19); skirt(S_PLATE, ((12, 62, 0.4), (66, 118, 0.42), (122, 174, 0.4)), 0.64, 0.27, 0.08)
    be = P('BossBelt'); B.cuff(be, S_CUFF, (0, 0, 0.6), (0, 0, 0.72), 0.29, 0.27, {'hips': 0.8, 'spine': 0.2}, sides=16, n=2, up=(0, -1, 0)); ball(be, S_GUARD, (0, -0.29, 0.66), (0.09, 0.04, 0.06), {'hips': 1.0}, rings=4, sides=8); be.build()
    hr = P('Locks_L')
    for x, y, z, L, w in ((0.3, -0.26, 1.66, 0.66, 0.17), (0.36, -0.1, 1.66, 0.64, 0.24)): blade_geo(hr, (0, 1), (x, y, z), V(0.02, -0.08, -1), V(-y, x, 0), L, w, t=0.07, bones=HB, bend=V(-0.08, 0, 0), profile=(0.8, 1.0, 0.95, 0.6, 0.0))
    both(hr)
    for s in 'rl': we, *_ = sword(s, S_BLADE, 0.16, 0.86, 0.17, S_GUARD, S_GUARD, prof=(0.7, 0.95, 1.0, 0.8, 0.0), g=0.14); we.name = f'{KIN}_BossBlade_{s}x'; we.build()

def chain(part, sw, pts, bones, k=1.0):
    """Links strung along a path, every other one turned on its side."""
    pts = [V(*p) for p in pts]; n = 0
    for p0, p1 in zip(pts, pts[1:]):
        m = max(1, round((p1 - p0).length / (0.055 * k)))
        for i in range(m):
            f = (0.034, 0.034, 0.018) if n % 2 else (0.018, 0.022, 0.036); ball(part, sw, p0.lerp(p1, (i + 0.5) / m), tuple(x * k for x in f), bones, rings=3, sides=5); n += 1

if FORM in ('araj', 'amnennar'):
    COLD = FORM == 'amnennar'
    VI_D, VI, PALE = (rgb(30, 18, 78), rgb(92, 66, 176), rgb(176, 190, 236)) if COLD else (rgb(46, 8, 62), rgb(126, 40, 146), rgb(186, 160, 206))
    BD, BL = (rgb(96, 110, 134), rgb(226, 238, 250)) if COLD else (rgb(120, 104, 78), rgb(242, 234, 206))
    for sw in ((0, 0), (0, 1), (1, 1)): recolour(*sw, BD, BL)
    S_GOLD, S_VEIL, S_ROBE, S_TAIL, S_HORN, S_CHAIN, S_GEM, S_TRIM = (3, 0), (3, 1), (3, 3), (3, 4), (3, 5), (3, 6), (2, 7), (2, 6)
    B.rimmed(S_GOLD, GOLD_D, GOLD, rgb(80, 48, 16), GOLD_L, w=0.1, light=GOLD_L); paint(S_TRIM, metal(GOLD_D, GOLD, GOLD_L)); paint(S_CHAIN, metal(rgb(50, 54, 62), rgb(136, 144, 156), rgb(236, 240, 248)))
    paint(S_HORN, lambda u, v: mix(rgb(96, 70, 34), rgb(232, 206, 140), ss(0.0, 0.9, v)) * (1 - 0.35 * (np.abs(((v * 9) % 1) - 0.5) < 0.16)))
    # (the crown's tall back: a violet veil in a frame of ribbed gold)
    paint(S_VEIL, lambda u, v: mix(mix(VI_D, VI, v) * (0.8 + 0.2 * np.cos((u - 0.5) * 40)), mix(GOLD_D, GOLD, 0.4 + 0.6 * v) * (1 - 0.35 * (np.abs(((v * 12) % 1) - 0.5) < 0.18)), (np.minimum(u, 1 - u) < 0.2) * 1.0))
    paint(S_ROBE, lambda u, v: mix(VI_D, VI, ss(0.0, 0.9, v)) * blot(0.08) * (0.8 + 0.2 * np.cos(u * 2 * np.pi * 9)))
    paint(S_TAIL, lambda u, v: mix(mix(mix(PALE * 0.8, PALE, v), mix(VI_D, VI, 0.8), ss(0.35, 0.75, v)) * blot(0.12), mix(GOLD_D, GOLD_L, ss(0.0, 0.16, v)), (v < 0.17) * 1.0) * (1 - 0.5 * ((np.minimum(u, 1 - u) < 0.05) * (v > 0.17))))
    paint(S_GEM, lambda u, v: mix(mix(rgb(8, 60, 96), rgb(40, 150, 200), v), rgb(210, 250, 255) * np.ones((1, 1, 3)), (np.abs(u - 0.3) < 0.09) * 0.8)); finish()
    lamp('skeleton_glow', (0.35, 0.8, 1.0) if COLD else (0.4, 1.0, 0.85), 1.6); gl = K.glow(f'{FORM}_glow', (0.45, 0.8, 1.0) if COLD else (0.45, 1.0, 0.8), 0.8)
    for s in 'LR': B.cull(OB(f'Limbs_{s}'), lambda c, sw: c.z < 1.25); B.swell(OB(f'Limbs_{s}'), lambda c, sw: abs(c.x) > 0.97, (1.0 if s == 'L' else -1.0, 0, 1.66), 1.75)
    HIP = {'hips': 1.0}; ro = P('LichRobe')
    B.shell(ro, S_ROBE, lambda a, b: V(math.sin(2 * math.pi * a) * (0.2 + 0.05 * (1 - b)), 0.02 - math.cos(2 * math.pi * a) * (0.17 + 0.05 * (1 - b)), 0.42 + 0.72 * b), 14, 3, 0.02, HIP)
    for ang, w, L in ((0, 0.24, 0.62), (72, 0.2, 0.6), (-72, 0.2, 0.6), (144, 0.19, 0.55), (-144, 0.19, 0.55)):   # (the tails, spreading over the ground)
        t = math.radians(ang); o, x = V(math.sin(t), -math.cos(t), 0), V(math.cos(t), math.sin(t), 0)
        def fn(a, b, o=o, x=x, w=w, L=L):
            q = 1 - b; r = 0.17 + (L - 0.05) * q ** 1.9 + 0.07 * q * (1 - abs(a - 0.5) * 2) * (b < 0.01); return V(0, 0.02, 0) + o * r + x * (a - 0.5) * (w * (1 + 0.75 * q)) + V(0, 0, 0.55 * (1 - q) ** 1.25 + 0.04)
        B.shell(ro, S_TAIL, fn, 4, 6, 0.03, lambda a, b, k=0.35 * (ang != 0), s='l' if ang > 0 else 'r': {'hips': 1 - k * (1 - b), f'upperleg.{s}': k * (1 - b)} if k else HIP)
        g = fn(0.5, 0.3) + V(0, 0, 0.035) + o * 0.02; ball(ro, S_TRIM, g, (0.085, 0.085, 0.05), HIP, rings=2, sides=4); ball(ro, S_GEM, g + V(0, 0, 0.022) + o * 0.012, (0.062, 0.062, 0.06), HIP, rings=2, sides=4)
    ro.build()
    be = P('LichBelt'); B.cuff(be, S_TRIM, (0, 0.02, 1.08), (0, 0.02, 1.22), 0.2, 0.25, HIP, sides=14, n=2, up=(0, -1, 0)); ball(be, S_GEM, (0, -0.24, 1.17), (0.05, 0.035, 0.08), HIP, rings=4, sides=6); be.build()
    bh = P('BeltHorn_L'); B.horn(bh, S_TRIM, [(0.05, -0.24, 1.2), (0.2, -0.22, 1.24), (0.33, -0.14, 1.36)], 0.055, HIP); both(bh)
    # the crown: a brow band and cheek guards, spikes, and the veil standing behind
    cr = P('Crown'); hd = [OB('Skull')]; at = lambda t, z, off=0.02: cast(hd, t, z) + V(math.sin(t), -math.cos(t), 0) * off
    B.shell(cr, S_TRIM, lambda a, b: at(2 * math.pi * a, 2.02 + 0.09 * b, 0.022 + 0.02 * b), 16, 1, 0.025, HB)
    ball(cr, S_GEM, at(0, 2.07, 0.05), (0.03, 0.025, 0.05), HB, rings=4, sides=6)
    for t, L in ((0, 0.26), (0.55, 0.2), (-0.55, 0.2), (1.1, 0.24), (-1.1, 0.24)): q = at(t, 2.1, 0.03); o = V(math.sin(t), -math.cos(t), 0); B.horn(cr, S_HORN, [q, q + o * 0.03 + V(0, 0, L * 0.5), q + V(0, 0, L)], 0.036, HB, sides=5)
    B.shell(cr, S_VEIL, lambda a, b: V((a - 0.5) * 2 * (0.13 + 0.17 * math.sin(math.pi * min(1, b * 0.62 + 0.18))) * (1 - max(0, b - 0.55) / 0.45 * 0.97), 0.17 + 0.05 * math.cos(math.pi * (a - 0.5)) - 0.03 * b, 1.78 + 0.92 * b - 0.0 * abs(a - 0.5)), 6, 7, 0.035, HB); cr.build()
    ck = P('Cheek_L'); blade_geo(ck, S_TRIM, (0.155, -0.08, 2.08), V(0.0, -0.12, -1), V(0, 1, 0), 0.32, 0.12, t=0.04, bones=HB, profile=(1.0, 1.0, 0.8, 0.6, 0.0)); both(ck)
    co = P('Cowl'); B.shell(co, S_ROBE, lambda a, b: (lambda t: V(math.sin(t) * (0.13 + 0.1 * (1 - b)), 0.0 - math.cos(t) * (0.12 + 0.11 * (1 - b)), 1.6 + 0.19 * b - 0.1 * (1 - b) * math.cos(t)))(math.radians(-110 + 220 * a)), 8, 2, 0.025, {'chest': 0.6, 'head': 0.4}); co.build()
    pa = P('BossPauldron_L'); B.pauldron(pa, S_GOLD, (0.4, 0, 1.62), 0.19, 36, 74, {'upperarm.l': 1.0}, flare=0.02); B.pauldron(pa, S_GOLD, (0.29, 0, 1.66), 0.22, 12, 76, UA, flare=0.05)
    B.horn(pa, S_HORN, [(0.36, -0.02, 1.84), (0.52, -0.03, 1.98), (0.52, -0.02, 2.2), (0.42, 0.0, 2.38)], 0.07, UA, sides=7); B.horn(pa, S_HORN, [(0.45, 0.08, 1.8), (0.62, 0.1, 1.88), (0.68, 0.1, 2.06)], 0.05, UA); both(pa)
    cf = P('Sleeve_L'); B.cuff(cf, S_TRIM, (0.93, 0, 1.66), (0.84, 0, 1.66), 0.075, 0.085, {'lowerarm.l': 1.0}, n=1); blade_geo(cf, S_TAIL, (0.86, 0, 1.62), V(0.35, 0, -1), V(0, 1, 0), 0.01, 0.01, bones={'lowerarm.l': 1.0})
    B.shell(cf, S_TAIL, lambda a, b: V(0.88 + 0.26 * (1 - b), (a - 0.5) * (0.13 + 0.15 * (1 - b)), 1.61 - 0.42 * (1 - b) - 0.06 * (1 - abs(a - 0.5) * 2) * (b < 0.01)), 3, 4, 0.025, {'lowerarm.l': 1.0}); both(cf)
    ch = P('Chains'); mid = V(0, -0.27, 1.3)
    for s in (1, -1): chain(ch, S_CHAIN, [(s * 0.34, -0.12, 1.86), (s * 0.16, -0.24, 1.6), mid, (-s * 0.16, -0.2, 1.17)], CB)
    chain(ch, S_CHAIN, [(math.sin(t) * 0.33, 0.02 - math.cos(t) * 0.31, 0.72 + 0.06 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], HIP, 1.15); ball(ch, S_GOLD, mid, (0.06, 0.03, 0.07), CB, rings=3, sides=6); ch.build()
    ge = Part('Skeleton_Soul', gl); ball(ge, (3, 6), (0, 0.02, 1.5), (0.11, 0.08, 0.13), CB, rings=5, sides=8); ge.build(smooth=True)

if KIN == 'Dreadlord':
    KZ = FORM in ('kazzek', 'kazrogal'); SK_D, SK = (rgb(92, 60, 22), rgb(226, 178, 92)) if FORM == 'kazrogal' else (rgb(96, 34, 20), rgb(224, 128, 78)) if KZ else (rgb(110, 22, 10), rgb(236, 92, 44))
    for sw in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 7), (3, 0), (0, 3), (1, 2)): recolour(*sw, SK_D, SK, 0.04)
    paint((1, 0), two(SK_D * 1.2, SK * 0.96)); recolour(0, 4, SK_D, SK * 0.8); recolour(0, 5, SK_D * 0.8, SK * 0.85, 0.06); recolour(0, 7, rgb(12, 10, 12), rgb(52, 46, 52)); recolour(1, 4, rgb(14, 14, 20), rgb(92, 92, 108))
    paint((2, 2), lambda u, v: mix(rgb(44, 8, 14), rgb(158, 44, 42), ss(0.1, 0.9, u)) * blot(0.08) if KZ else mix(rgb(30, 14, 74), rgb(104, 62, 178), ss(0.1, 0.9, u)) * blot(0.08))
    recolour(2, 4, rgb(112, 48, 22), rgb(236, 158, 88)); recolour(1, 5, rgb(20, 18, 22), rgb(120, 116, 122)); recolour(1, 3, rgb(18, 16, 20), rgb(96, 92, 104)); recolour(2, 0, SK_D, SK, 0.04); recolour(2, 1, SK_D, SK)
    S_PLATE, S_CUFF, S_BLK, S_BEARD, S_TIE, S_HORN, S_TUSK, S_GEM = (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 1), (2, 6)
    swirl = lambda u, v: ((np.abs(np.sin(u * 11 + np.sin(v * 9) * 1.8) * np.sin(v * 8 + np.cos(u * 8) * 1.2)) < 0.2) * (v > 0.17) * (v < 0.83) * (u > 0.15) * (u < 0.85)) * 0.95
    M_D, M = (rgb(120, 112, 108), rgb(236, 228, 214)) if KZ else (rgb(120, 84, 20), rgb(236, 206, 96)); G_D, G = (rgb(44, 26, 22), rgb(104, 66, 52)) if KZ else (rgb(22, 14, 10), rgb(72, 48, 30))
    B.rimmed(S_PLATE, G_D, G, M_D, M, w=0.12, mark=swirl); B.rimmed(S_CUFF, G_D, G, M_D, M, w=0.17, sides=False, mark=swirl)
    paint(S_BLK, two(rgb(10, 8, 10), rgb(58, 50, 54))); paint(S_BEARD, two(rgb(120, 62, 22), rgb(236, 172, 84)) if KZ else two(rgb(12, 10, 12), rgb(74, 62, 62))); paint(S_TIE, two(rgb(12, 10, 12), rgb(60, 52, 58)) if KZ else metal(GOLD_D, GOLD, GOLD_L))
    paint(S_HORN, lambda u, v: mix(rgb(26, 24, 32), rgb(98, 100, 122) if KZ else rgb(104, 88, 80), 1 - ss(0.0, 0.8, v)) * (1 - 0.3 * (np.abs(((v * 9) % 1) - 0.5) < 0.14)) + rgb(150, 140, 110)[None, None] * ss(0.75, 1.0, v) * 0.6)
    paint(S_TUSK, two(BONE_D, BONE_L)); paint(S_GEM, metal(rgb(6, 96, 20), rgb(70, 230, 90), rgb(220, 255, 220))); finish(); lamp('dreadlord_glow', (1.0, 0.7, 0.15) if KZ else (0.45, 1.0, 0.25), 1.2)
    # brawn: arms, legs, chest and wings swollen about their own bones
    def grow(ob, f):
        mw = ob.matrix_world; mi = mw.inverted()
        for v in ob.data.vertices: v.co = mi @ f(mw @ v.co)
        ob.data.update()
    for s, n in ((1, 'Left'), (-1, 'Right')):
        def arm(p): k = 1.62 - 0.12 * float(ss(0.45, 0.75, abs(p.x))) if abs(p.x) > 0.3 else 1.35; return V(p.x, p.y * k, 1.28 + (p.z - 1.28) * k)
        grow(OB(f'Arm{n}'), arm)
        def leg(p, s=s): k = 1.0 + 0.45 * float(ss(0.12, 0.45, p.z)); return V(s * 0.2 + (p.x - s * 0.17) * k, p.y * k, p.z)
        grow(OB(f'Leg_{"LR"[s < 0]}'), leg)
    grow(OB('Body'), lambda p: V(p.x * (1.02 + 0.36 * float(ss(0.8, 1.15, p.z))), p.y * (1.0 + 0.2 * float(ss(0.8, 1.15, p.z))), p.z))
    grow(OB('Wings'), lambda p: V(p.x * 1.12, p.y, 1.2 + (p.z - 1.2) * 1.15)); grow(OB('Head'), lambda p: V(p.x * 0.92, p.y * 1.0 - 0.05, 1.36 + (p.z - 1.36) * 0.86))
    mu = P('Brawn_L'); ball(mu, (1, 0), (0.17, -0.26, 1.2), (0.17, 0.11, 0.13), CB, rings=6, sides=10); ball(mu, (1, 1), (0.36, 0, 1.33), (0.19, 0.2, 0.18), UA, rings=6, sides=10); ball(mu, (1, 0), (0.17, 0.0, 1.42), (0.18, 0.15, 0.12), CB, rings=5, sides=8)
    for z, w in ((1.0, 0.1), (0.88, 0.095), (0.77, 0.09)): ball(mu, (1, 0), (0.08, -0.27 + 0.02 * (z < 0.8), z), (w * 0.85, 0.06, 0.055), {'spine': 1.0}, rings=4, sides=8)
    mu.build(smooth=True); mu.build(mirror=True, smooth=True)
    fi = P('Fist_L'); ball(fi, (1, 1), (0.98, 0, 1.28), (0.17, 0.17, 0.16), {'hand.l': 1.0}, rings=6, sides=9)
    for y in (-0.1, 0.0, 0.1): ball(fi, (1, 1), (1.12, y, 1.24), (0.07, 0.052, 0.09), {'hand.l': 1.0}, rings=4, sides=6)
    both(fi)
    hf = P('Hoof_L'); B.cuff(hf, S_BLK, (0.2, -0.07, 0.0), (0.2, -0.03, 0.17), 0.19, 0.125, {'foot.l': 1.0}, sides=10, n=2, up=(0, -1, 0)); ball(hf, S_BLK, (0.2, -0.1, 0.05), (0.17, 0.2, 0.08), {'foot.l': 1.0}, rings=4, sides=10); both(hf)
    for s in 'LR': B.cull(OB(f'Leg_{s}'), lambda c, sw: sw in ((1, 3), (1, 4)))
    # the face: a heavy brow and jaw, tusks, a mane down the back of the skull, horns from the temples, the beards
    hd = [OB('Head')]; at = lambda t, z, off=0.0: cast(hd, t, z, (0, -0.05)) + V(math.sin(t), -math.cos(t), 0) * off
    fa = P('Brute'); ball(fa, (0, 0), at(0, 1.68, -0.02), (0.17, 0.07, 0.05), HB, rings=5, sides=10); ball(fa, (0, 0), at(0, 1.45, -0.02), (0.15, 0.11, 0.09), HB, rings=5, sides=10); ball(fa, (0, 0), at(0, 1.57, 0.0), (0.055, 0.06, 0.055), HB, rings=4, sides=8)
    for s in (1, -1): B.horn(fa, S_TUSK, [at(s * 0.3, 1.47, 0.04), at(s * 0.32, 1.55, 0.09), at(s * 0.3, 1.63, 0.08)], 0.028, HB, sides=5)
    for i, (y, z, dy, L) in enumerate(((-0.24, 1.82, -0.35, 0.26), (-0.12, 1.88, -0.05, 0.3), (0.0, 1.88, 0.3, 0.32), (0.1, 1.82, 0.7, 0.32), (0.16, 1.72, 1.2, 0.32))): blade_geo(fa, S_BLK, (0, y, z), V(0, dy, 1), V(0, 1, -dy), L, 0.17, t=0.07, bones=HB)
    fa.build(smooth=False)
    hn = P('BossHorn_L'); pts = [(0.17, -0.1, 1.72), (0.36, -0.14, 1.7), (0.46, -0.24, 1.58), (0.46, -0.38, 1.52), (0.4, -0.46, 1.6)] if KZ else [(0.17, -0.08, 1.72), (0.36, -0.12, 1.68), (0.5, -0.2, 1.76), (0.54, -0.22, 1.96), (0.48, -0.2, 2.14)]
    B.horn(hn, S_HORN, pts, 0.09, HB, sides=7); both(hn)
    bd = P('Beard_L')
    for pts, r in (([(0.07, -0.36, 1.42), (0.1, -0.46, 1.26), (0.13, -0.48, 1.05), (0.16, -0.45, 0.8)], 0.045), ([(0.17, -0.28, 1.45), (0.24, -0.4, 1.3), (0.28, -0.44, 1.12), (0.31, -0.42, 0.93)], 0.038)) if KZ else (([(0.05, -0.36, 1.4), (0.08, -0.45, 1.26), (0.06, -0.47, 1.08), (0.1, -0.45, 0.94)], 0.06), ([(0.15, -0.3, 1.44), (0.21, -0.4, 1.32), (0.22, -0.43, 1.18)], 0.04)):
        B.horn(bd, S_BEARD, pts, r, {'head': 0.6, 'chest': 0.4}); q0, q1 = V(*pts[1]), V(*pts[2])
        for f in (0.1, 0.9): c = q0.lerp(q1, f); d = (q1 - q0).normalized(); tube(bd, S_TIE, [c - d * 0.03, c + d * 0.03], [r * 1.12, r * 1.05], {'head': 0.6, 'chest': 0.4}, sides=6)
    both(bd)
    pa = P('BossPauldron_L')
    if KZ:
        for c, r, t, sp in (((0.56, 0, 1.25), 0.23, 42, 62), ((0.45, 0, 1.3), 0.26, 28, 66), ((0.32, 0, 1.36), 0.28, 8, 66)): B.pauldron(pa, S_PLATE, c, r, t, sp, {'upperarm.l': 1.0} if c[0] > 0.4 else UA, flare=0.04)
    else:
        B.pauldron(pa, S_PLATE, (0.52, 0, 1.26), 0.26, 40, 66, {'upperarm.l': 1.0}, flare=0.04); B.shell(pa, S_PLATE, lambda a, b: V(0.34 + 0.34 * b - 0.02 * abs(a - 0.5), (a - 0.5) * (0.62 - 0.1 * b), 1.68 - 0.36 * b ** 1.3 - 0.35 * abs(a - 0.5) ** 2), 6, 4, 0.06, UA)
        for y in (-0.2, 0.2): B.horn(pa, S_TUSK, [(0.42, y, 1.64), (0.5, y * 1.2, 1.8), (0.46, y * 1.3, 1.98)], 0.05, UA)
    both(pa)
    cf = P('Bracer_L'); B.cuff(cf, S_CUFF, (0.88, 0, 1.28), (0.58, 0, 1.28), 0.17, 0.24, {'lowerarm.l': 1.0}, sides=12); both(cf)
    be = P('BossBelt'); B.cuff(be, S_CUFF, (0, 0, 0.62), (0, 0, 0.76), 0.33, 0.33, {'hips': 1.0}, sides=16, n=2, up=(0, -1, 0))
    for sg in (-1, 1): B.shell(be, S_BLK if KZ else S_PLATE, lambda a, b, sg=sg: V((a - 0.5) * (0.12 + 0.24 * b), sg * (0.33 + 0.02 * (1 - b)), 0.3 + 0.38 * b), 4, 3, 0.03, {'hips': 1.0})
    if not KZ: ball(be, S_TIE, (0, -0.35, 0.69), (0.15, 0.05, 0.13), {'hips': 1.0}, rings=5, sides=10); ball(be, S_GEM, (0, -0.39, 0.69), (0.085, 0.05, 0.085), {'hips': 1.0}, rings=5, sides=8)
    be.build()
    if FORM == 'kazrogal':      # the great sword: a broad black blade, steel at its edges, a run of coals down the middle, a barbed head
        paint(S_GEM, metal(rgb(196, 40, 8), rgb(255, 150, 30), rgb(255, 232, 120))); recolour(*S_TIE, rgb(60, 62, 74), rgb(206, 212, 226)); finish()
        we = P('BossSword'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: S @ V(x, y, z); D, X = hl(0, 1, 0) - hl(0, 0, 0), hl(1, 0, 0) - hl(0, 0, 0)
        tube(we, S_BLK, [hl(0, y, 0) for y in (-0.3, 0, 0.24)], [0.04, 0.036, 0.04], WB, sides=7); ball(we, S_TIE, hl(0, -0.33, 0), (0.06, 0.06, 0.06), WB, rings=4, sides=7); tube(we, S_TIE, [hl(x, 0.26, 0) for x in (-0.24, 0, 0.24)], [0.03, 0.06, 0.03], WB, sides=6)
        for q in (-1, 1): blade_geo(we, S_TIE, hl(0.14 * q, 0.26, 0), D, X, 1.7, 0.18, t=0.05, bones=WB)
        blade_geo(we, S_BLK, hl(0, 0.24, 0), D, X, 1.95, 0.4, t=0.09, bones=WB); blade_geo(we, S_TIE, hl(0, 1.7, 0), D, X, 0.7, 0.62, t=0.07, bones=WB)
        for i in range(4): ball(we, S_GEM, hl(0, 0.5 + 0.34 * i, 0), (0.09, 0.07, 0.14), WB, rings=4, sides=7)
        we.build()
    if not KZ:
        lg = P('Greave_L'); B.shell(lg, S_PLATE, lambda a, b: (lambda t: V(0.2 + math.sin(t) * 0.19, -0.03 - math.cos(t) * 0.24 - 0.05 * math.sin(math.pi * b), 0.32 + 0.3 * b + 0.08 * math.cos(t) * b))(math.radians(-85 + 170 * a)), 6, 3, 0.035, {'upperleg.l': 0.6, 'lowerleg.l': 0.4}); both(lg)

if FORM == 'thermaplugg':
    OR_D, OR, OR_L = rgb(110, 40, 12), rgb(232, 124, 44), rgb(255, 206, 130); RED_D, RED, RED_L = rgb(86, 14, 12), rgb(196, 52, 38), rgb(250, 150, 120); ST_D, ST, ST_L = rgb(62, 60, 74), rgb(168, 164, 182), rgb(240, 240, 250)
    plate = lambda d, m, l: lambda u, v: mix(mix(d, m, ss(0.0, 0.85, v)), l * np.ones((1, 1, 3)), np.exp(-((u - 0.35) / 0.1) ** 2) * 0.35) * blot(0.05) * (1 - 0.5 * (np.minimum(np.minimum(u, 1 - u) * 1.0, np.minimum(v, 1 - v) * 1.6) < 0.05))
    paint((0, 0), plate(OR_D, OR, OR_L)); paint((0, 1), plate(ST_D, ST, ST_L)); paint((0, 2), plate(RED_D, RED, RED_L)); recolour(0, 3, ST_D, ST_L); recolour(1, 0, rgb(40, 38, 48), rgb(120, 118, 134)); recolour(1, 4, rgb(40, 38, 48), rgb(134, 132, 148)); recolour(1, 7, OR_D, OR); recolour(1, 5, RED_D, RED)
    recolour(0, 6, rgb(48, 78, 26), rgb(176, 206, 112), 0.04); recolour(0, 7, rgb(120, 118, 110), rgb(236, 232, 220))
    S_OR, S_RED, S_STEEL, S_DRUM, S_PORT, S_GOG = (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7)
    B.rimmed(S_OR, OR_D, OR, rgb(70, 24, 10), OR_L, w=0.09, light=OR_L); B.rimmed(S_RED, RED_D, RED, OR_D, OR, w=0.1, light=RED_L); paint(S_STEEL, metal(ST_D, ST, ST_L)); paint(S_GOG, two(rgb(24, 20, 20), rgb(104, 88, 76)))
    paint(S_DRUM, lambda u, v: mix(ST_D, ST, ss(0.0, 0.8, v)) * (0.8 + 0.2 * np.cos(u * 2 * np.pi * 10))); paint(S_PORT, metal(rgb(50, 60, 90), rgb(150, 170, 210), rgb(255, 255, 255))); finish()
    lamp('shredder_glow', (1.0, 0.82, 0.22), 0.8); gg = K.glow('thermaplugg_glow', (0.35, 1.0, 0.3), 1.0)
    B.cull(OB('Pilot_Head'), lambda c, sw: abs(c.x) > 0.115); B.cull(OB('Pilot'), lambda c, sw: c.z > 1.36 or abs(c.x) > 0.2); B.cull(OB('SawArm'), lambda c, sw: c.x < -0.8 or sw == (0, 3)); B.cull(OB('ClawArm'), lambda c, sw: c.x > 0.88 or sw == (0, 3))
    B.cull(OB('Cabin'), lambda c, sw: c.y < -0.3 and sw in ((0, 2), (0, 3), (0, 5), (1, 0), (1, 2), (1, 7)))
    for s in 'LR': B.cull(OB(f'Leg_{s}'), lambda c, sw: sw == (0, 3))
    # the hull: a steel bowl under an orange dome, a red band between, the porthole in the bowl
    hu = P('Hull'); ring = lambda r, z: (lambda a: V(math.sin(2 * math.pi * a) * r * 0.98, -math.cos(2 * math.pi * a) * r - 0.02, z))
    B.shell(hu, S_STEEL, lambda a, b: ring(0.24 + 0.26 * math.sin(math.pi / 2 * min(1, b * 1.15)), 0.4 + 0.5 * b)(a), 16, 4, 0.03, CB); B.cuff(hu, S_RED, (0, -0.02, 0.88), (0, -0.02, 1.0), 0.52, 0.47, CB, sides=16, n=2, up=(0, -1, 0))
    B.shell(hu, S_OR, lambda a, b: ring(0.48 - 0.26 * b ** 1.6, 0.98 + 0.27 * b)(a), 16, 3, 0.03, CB)
    for r, y, sw in ((0.19, -0.49, S_OR), (0.13, -0.53, S_STEEL), (0.095, -0.56, S_PORT)): tube(hu, sw, [(0, y + 0.08, 0.7), (0, y, 0.7)], [r, r * 0.92], CB, sides=8)
    for t in (-0.7, 0.7): q = V(math.sin(t) * 0.5, -math.cos(t) * 0.5, 0.94); ball(hu, S_STEEL, q, 0.04, CB, rings=3, sides=6)
    B.shell(hu, S_RED, lambda a, b: V((a - 0.5) * (0.34 - 0.12 * b), -0.5 + 0.12 * b + 0.12 * abs(a - 0.5), 0.86 + 0.24 * b), 4, 2, 0.04, CB)
    for z in (1.16, 1.22, 1.28): tube(hu, (1, 0), [(-0.1, -0.41 + (z - 1.16) * 0.5, z), (0.1, -0.41 + (z - 1.16) * 0.5, z)], [0.016, 0.016], CB, sides=5)
    hu.build()
    pd = P('BossPod_L'); ball(pd, S_RED, (0.5, 0, 1.17), (0.21, 0.27, 0.23), UA, rings=6, sides=10); B.pauldron(pd, S_RED, (0.47, 0, 1.2), 0.27, 18, 66, UA, flare=0.03)
    B.shell(pd, S_OR, lambda a, b: V(0.36 + 0.22 * b, (a - 0.5) * 0.3 * (1 - 0.92 * b), 1.36 + 0.44 * b), 3, 3, 0.05, UA)
    tube(pd, S_STEEL, [(0.27, -0.12, 1.36), (0.27, -0.31, 1.34)], [0.09, 0.11], CB, sides=8); tube(pd, S_STEEL, [(0.27, -0.2, 1.42), (0.28, -0.18, 1.6)], [0.05, 0.0], CB, sides=4); both(pd)
    lm = Part('Shredder_Lamp_L', bpy.data.materials['shredder_glow']); ball(lm, (3, 6), (0.27, -0.31, 1.34), (0.08, 0.045, 0.08), CB, rings=4, sides=8); both(lm)
    # his face: goggles alight in green
    go = P('Goggles'); gb = {'chest': 1.0}; gl = Part('Shredder_Goggle', gg)
    for s in (1, -1): tube(go, S_GOG, [(s * 0.048, -0.1, 1.435), (s * 0.05, -0.185, 1.43)], [0.05, 0.052], gb, sides=8); ball(gl, S_GOG, (s * 0.05, -0.185, 1.43), (0.04, 0.022, 0.04), gb, rings=4, sides=8)
    go.build(); gl.build()
    # his fists: a steel drum, and two pistons on a block
    dr = P('Drum'); W = {'lowerarm.r': 0.5, 'hand.r': 0.5}; tube(dr, S_OR, [(-0.72, 0, 1.11), (-0.86, 0, 1.11)], [0.15, 0.2], W, sides=10); tube(dr, S_DRUM, [(-0.84, 0, 1.11), (-1.3, 0, 1.11)], [0.27, 0.27], W, sides=12); tube(dr, S_STEEL, [(-1.28, 0, 1.11), (-1.34, 0, 1.11)], [0.21, 0.19], W, sides=12); dr.build()
    pi = P('Pistons'); W = {'lowerarm.l': 0.5, 'hand.l': 0.5}; tube(pi, S_DRUM, [(0.86, -0.27, 1.11), (0.86, 0.27, 1.11)], [0.13, 0.13], W, sides=10); tube(pi, S_RED, [(0.86, -0.33, 1.11), (0.86, 0.33, 1.11)], [0.07, 0.07], W, sides=8)
    for y in (-0.15, 0.15): tube(pi, S_STEEL, [(0.9, y, 1.11), (1.24, y, 1.11)], [0.07, 0.07], W, sides=8); tube(pi, S_OR, [(1.0, y, 1.11), (1.07, y, 1.11)], [0.09, 0.11], W, sides=4); tube(pi, S_OR, [(1.2, y, 1.11), (1.28, y, 1.11), (1.42, y, 1.11)], [0.08, 0.125, 0.0], W, sides=4)
    pi.build()
    ft = P('BossFoot_L'); FB = {'foot.l': 1.0}; B.cuff(ft, S_DRUM, (0.18, -0.12, 0.0), (0.18, -0.12, 0.15), 0.23, 0.22, FB, sides=10, n=1, up=(0, -1, 0)); ball(ft, S_OR, (0.18, -0.1, 0.15), (0.25, 0.27, 0.13), FB, rings=4, sides=8); both(ft)

if FORM == 'hexx':
    GR_D, GR = rgb(26, 66, 40), rgb(122, 200, 118); RED_D, RED = rgb(70, 8, 12), rgb(172, 34, 36); VI_D, VI = rgb(34, 10, 30), rgb(112, 46, 92); BK_D, BK = rgb(12, 10, 16), rgb(56, 48, 66)
    for sw in ((0, 0), (2, 2), (2, 5)): recolour(*sw, GR_D, GR)
    recolour(0, 1, BK_D, BK); recolour(2, 3, GR_D, GR); recolour(1, 7, GR_D, GR); recolour(1, 0, BK_D, BK, 0.05); recolour(1, 1, GR_D, GR, 0.04); recolour(0, 5, BK_D, BK); recolour(0, 6, BONE_D, BONE_L); recolour(0, 3, RED_D, RED)
    S_SKIRT, S_CUFF, S_BOD, S_HOOD, S_WOOD, S_RAG = (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5)
    jag = lambda u, v, n, z, h: v > z + h * np.abs(((u * n) % 1) - 0.5) * 2
    paint(S_SKIRT, lambda u, v: mix(mix(VI_D, VI, ss(0.0, 0.9, v)) * (0.82 + 0.18 * np.cos(u * 2 * np.pi * 10)), mix(RED_D, RED, v), jag(u, v, 8, 0.74, 0.16) * 1.0) * blot(0.06) * (1 - 0.5 * (v < 0.1)))
    paint(S_BOD, lambda u, v: mix(mix(BK_D, BK, v), mix(RED_D, RED, 0.4 + 0.6 * v), np.clip((np.abs(np.abs(u - 0.5) - 0.1 - 0.12 * v) < 0.035) * 1.0 + (np.abs(u - 0.5) > 0.36), 0, 1)) * blot(0.05)); B.rimmed(S_CUFF, RED_D, RED, BK_D, BK, w=0.16, sides=False)
    paint(S_HOOD, two(BK_D, rgb(66, 62, 84))); paint(S_WOOD, two(rgb(40, 26, 18), rgb(128, 92, 60))); paint(S_RAG, lambda u, v: mix(RED_D, RED, v) * (1 - 0.4 * (np.abs(u - 0.5) < 0.05))); finish()
    lamp('nightelf_glow', (1.0, 0.85, 0.3), 1.0); BOD = [OB('Body')]; hd = OB('Head')
    B.cull(hd, lambda c, sw: sw == (0, 1) and c.z < 1.3); B.reswatch(OB('Body'), lambda c, n, sw: (0, 5) if sw == (0, 6) else None)
    ho = P('Hood'); H.head_cap(ho, S_HOOD, hd, (0, 0, 1.52), 62, 128, HB, off=0.045, na=20, nt=6); ho.build(smooth=True)
    cl = P('Cowl'); B.shell(cl, S_HOOD, lambda a, b: (lambda t: V(math.sin(t) * (0.31 - 0.03 * b), 0.0 - math.cos(t) * (0.27 - 0.02 * b), 1.09 + 0.2 * b))(2 * math.pi * a), 16, 2, 0.03, {'chest': 0.8, 'head': 0.2}); cl.build()
    bo = P('Bodice'); B.shell(bo, S_BOD, lambda a, b: (lambda t, z: cast(BOD, t, z) + V(math.sin(t), -math.cos(t), 0) * 0.025)(math.radians(-180 + 360 * a), 0.62 + 0.48 * b), 18, 5, 0.02, lambda a, b: CB if b > 0.6 else {'chest': 0.3, 'spine': 0.7}); bo.build(smooth=True)
    robe(S_SKIRT, 0.1, 0.66, 0.28, 0.14); bracers(S_CUFF, 0.8, 0.52, 0.09, 0.17)
    be = P('BossBelt'); B.cuff(be, S_CUFF, (0, 0, 0.62), (0, 0, 0.72), 0.3, 0.28, {'hips': 0.8, 'spine': 0.2}, sides=16, n=2, up=(0, -1, 0)); ball(be, (0, 3), (0, -0.3, 0.67), (0.07, 0.04, 0.07), {'hips': 1.0}, rings=4, sides=7); be.build()
    tk = P('Tusk_L'); q = cast([hd], 0.32, 1.36, (0, 0)); B.horn(tk, (0, 6), [q, q + V(0.02, -0.05, 0.03), q + V(0.02, -0.05, 0.11)], 0.024, HB, sides=5); both(tk)
    we = P('Fetish'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z); tube(we, S_WOOD, [hl(0, y, 0) for y in (-0.6, -0.1, 0.4, 0.95)], [0.026, 0.032, 0.03, 0.038], WB, sides=6)
    B.horn(we, S_WOOD, [hl(0, 0.9, 0), hl(0, 1.12, 0.06), hl(0, 1.26, 0.2), hl(0, 1.2, 0.34)], 0.045, WB); ball(we, (0, 6), hl(0, 1.0, 0.18), (0.085, 0.085, 0.1), WB, rings=5, sides=8)
    for x in (-0.045, 0.045): ball(we, S_HOOD, hl(x * 1.2, 0.99, 0.26), 0.032, WB, rings=3, sides=5)
    for k, z in enumerate((-0.05, 0.0, 0.05)): blade_geo(we, S_RAG if k % 2 else S_HOOD, hl(0, 0.86, z), hl(0, -1, z * 6) - hl(0, 0, 0), hl(0, 0, 1) - hl(0, 0, 0), 0.32, 0.1, t=0.03, bones=WB, profile=(0.6, 1.0, 0.95, 0.6, 0.0))
    we.build()

if FORM == 'archaedus':
    ST1, ST2, ST3 = rgb(62, 64, 58), rgb(176, 176, 160), rgb(224, 222, 206); CO_D, CO = rgb(34, 38, 36), rgb(98, 104, 94)
    for sw in ((0, 0), (1, 0), (0, 4), (2, 7), (1, 7)): recolour(*sw, ST1, ST2, 0.08)
    recolour(3, 1, CO_D, CO, 0.08); recolour(2, 3, ST1, ST3, 0.08); recolour(0, 3, ST1, ST3); recolour(0, 5, CO_D, CO); recolour(2, 2, CO_D, CO)
    S_COAT, S_PLATE, S_CUFF, S_BIND, S_BEARD, S_HEAD, S_WOOD = (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1)
    wave = lambda u, v: (np.abs(np.sin(u * 26) * np.sin(v * 17)) < 0.13)
    paint(S_COAT, lambda u, v: mix(mix(CO_D, CO, ss(0.0, 0.9, v)) * (0.85 + 0.15 * np.cos(u * 2 * np.pi * 9)), ST2 * (1 - 0.45 * (np.abs(((v * 14) % 1) - 0.5) < 0.17)), (np.minimum(u, 1 - u) < 0.13) * 1.0) * blot(0.08))
    knotw = lambda u, v: ((np.abs(np.abs(u - 0.5) - 0.12 - 0.1 * np.sin(v * 9)) < 0.045) | (np.abs(v - 0.5) < 0.05)) * (v > 0.2) * (v < 0.8) * (np.abs(u - 0.5) < 0.32) * 0.8
    B.rimmed(S_PLATE, ST1, ST2, rgb(80, 82, 74), ST3, w=0.12, mark=knotw); B.rimmed(S_CUFF, CO_D, CO, ST1, ST3, w=0.16, sides=False, mark=lambda u, v: wave(u, v) * (v > 0.2) * (v < 0.8) * 0.7)
    paint(S_BIND, lambda u, v: mix(ST1, ST2, 0.4 + 0.6 * v) * (1 - 0.6 * (np.abs(((v * 3 + np.abs(((u * 2) % 1) - 0.5) * 2) % 1) - 0.5) < 0.1)) * blot(0.06)); paint(S_BEARD, two(rgb(96, 98, 92), rgb(214, 214, 204), 0.08))
    paint(S_HEAD, lambda u, v: mix(ST1, ST3, ss(0.0, 0.9, v)) * blot(0.14) * (1 - 0.5 * (np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v) * 1.4) < 0.05))); paint(S_WOOD, two(rgb(40, 40, 40), rgb(124, 122, 112))); finish()
    lamp('plaguebrewer_glow', (0.45, 0.95, 1.0), 1.4); a = AT['lowerarm.l']; sh = AT['upperarm.l']; BOD = [OB('Body')]
    def grow(ob, f):
        mw = ob.matrix_world; mi = mw.inverted()
        for v in ob.data.vertices: v.co = mi @ f(mw @ v.co)
        ob.data.update()
    for s in ('Left', 'Right'): grow(OB(f'Arm{s}'), lambda p: V(p.x, a.y + (p.y - a.y) * 1.3, a.z + (p.z - a.z) * 1.3) if abs(p.x) > 0.25 else p)
    grow(OB('Body'), lambda p: V(p.x * 1.18, p.y * 1.08, p.z))
    for n, k in (('Head', 0.8), ('Hood', 0.8)): grow(OB(n), lambda p, k=k: V(p.x * k, -0.16 + (p.y + 0.16) * k, 1.14 + (p.z - 1.14) * k))   # (a small head on a great body)
    grow(OB('Hood'), lambda p: V(p.x * (1 - 0.32 * float(ss(1.45, 1.8, p.z))), p.y - 0.1 * float(ss(1.45, 1.8, p.z)) * (p.y < 0), p.z + 0.05 * float(ss(1.6, 1.8, p.z)) * (abs(p.x) < 0.12)))
    # the coat: open down the front, patterned at its edges, to the knee
    co = P('Coat_L')
    def skin(a_, b): t = math.radians(20 + 160 * a_); r = 0.3 + 0.17 * (1 - b) ** 1.2; return V(math.sin(t) * r * 1.06, -0.03 - 0.02 * b - math.cos(t) * r, 0.24 + 0.84 * b)
    B.shell(co, S_COAT, skin, 9, 6, 0.03, lambda a_, b: CB if b > 0.8 else {'spine': 1.0} if b > 0.5 else {'hips': 0.45 + 0.5 * b, 'upperleg.l': 0.55 - 0.5 * b}, ur=(0.0, 1.0)); both(co)
    mu = P('Chest_L'); ball(mu, (1, 0), (0.12, -0.27, 0.99), (0.13, 0.07, 0.09), CB, rings=5, sides=8); both(mu)
    be = P('BossBelt'); B.cuff(be, S_CUFF, (0, -0.01, 0.58), (0, -0.02, 0.69), 0.33, 0.33, {'hips': 0.7, 'spine': 0.3}, sides=16, n=2, up=(0, -1, 0)); ball(be, S_PLATE, (0, -0.35, 0.63), (0.1, 0.04, 0.09), {'hips': 1.0}, rings=4, sides=8); B.shell(be, S_COAT, lambda u, v: V((u - 0.5) * 0.24, -0.32 - 0.05 * (1 - v), 0.24 + 0.36 * v), 3, 3, 0.03, {'hips': 1.0}); be.build()
    pa = P('BossPauldron_L'); B.pauldron(pa, S_PLATE, (0.44, sh.y, 1.07), 0.23, 34, 72, {'upperarm.l': 1.0}, flare=0.03); B.pauldron(pa, S_PLATE, (0.34, sh.y, 1.12), 0.27, 12, 72, UA, flare=0.05); both(pa)
    bracers(S_CUFF, 0.8, 0.52, 0.14, 0.19)
    bt = P('Bind_L'); B.cuff(bt, S_BIND, (0.18, -0.01, 0.07), (0.18, -0.01, 0.34), 0.14, 0.175, {'lowerleg.l': 1.0}, sides=10, up=(0, -1, 0)); B.shell(bt, S_PLATE, lambda u, v: (lambda t: V(0.18 + math.sin(t) * 0.2, -0.02 - math.cos(t) * 0.21 - 0.03 * math.sin(math.pi * v), 0.3 + 0.2 * v))(math.radians(-70 + 140 * u)), 5, 3, 0.04, {'upperleg.l': 0.4, 'lowerleg.l': 0.6}); both(bt)
    bd = P('Beard')
    for x, L, w in ((0.0, 0.36, 0.15), (0.09, 0.3, 0.13), (-0.09, 0.3, 0.13), (0.17, 0.2, 0.11), (-0.17, 0.2, 0.11)): blade_geo(bd, S_BEARD, (x, -0.53 + abs(x) * 0.7, 1.29 + abs(x) * 0.2), V(-x * 0.3, -0.15, -1), V(1, x * 2, 0), L, w, t=0.07, bones=HB, profile=(0.9, 1.0, 0.85, 0.5, 0.0))
    bd.build()
    we = P('Maul'); WB = {'hand.r': 1.0}; hl = lambda x, y, z: SLOT['r'] @ V(x, y, z); tube(we, S_WOOD, [hl(0, y, 0) for y in (-0.45, 0.2, 0.9)], [0.045, 0.05, 0.05], WB, sides=8); tube(we, S_CUFF, [hl(0, 0.62, 0), hl(0, 0.76, 0)], [0.075, 0.09], WB, sides=8)
    X = [(-0.36, 0.17), (-0.3, 0.23), (-0.18, 0.2), (0.18, 0.2), (0.3, 0.23), (0.36, 0.17)]; tube(we, S_HEAD, [hl(0, 0.98, z) for z, r in X], [r for z, r in X], WB, sides=8)
    for z in (-0.37, 0.37): ball(we, S_HEAD, hl(0, 0.98, z), (0.12, 0.12, 0.12), WB, rings=4, sides=8)
    B.horn(we, S_PLATE, [hl(0, 1.15, 0), hl(0, 1.28, 0), hl(0, 1.36, 0)], 0.1, WB, sides=4); we.build()

if FORM == 'theradris':
    shift(SKIN, rgb(96, 100, 92), rgb(236, 234, 216))
    for sw in SKIN:   # (cracks between the stones of her)
        ys, xs = K.rect(*sw); u = np.linspace(0, 1, K.SW)[None, :, None]; v = np.linspace(0, 1, K.SH)[:, None, None]
        if sw != (0, 0): K.px[ys, xs, :3] *= 1 - 0.38 * (np.abs(np.sin(u * 7 + np.sin(v * 13) * 1.5) * np.sin(v * 10 + np.sin(u * 8) * 1.3)) < 0.035)
    BR_D, BR = rgb(60, 32, 14), rgb(176, 112, 58); YL_D, YL = rgb(112, 84, 20), rgb(234, 208, 92)
    paint(S_A, lambda u, v: mix(BR_D, BR, ss(0.0, 0.9, v)) * (0.72 + 0.28 * np.cos(u * 2 * np.pi * 7)) * blot(0.05)); paint(S_B, lambda u, v: mix(YL_D, YL, ss(0.0, 0.9, v)) * (0.78 + 0.22 * np.cos(u * 2 * np.pi * 3)) * blot(0.08)); B.rimmed(S_C, BR_D, BR * 0.9, GOLD_D, GOLD_L, w=0.26, light=GOLD_L, sides=False)
    paint(S_D, metal(rgb(12, 26, 26), rgb(48, 88, 84), rgb(210, 240, 234))); paint(S_E, lambda u, v: mix(rgb(70, 38, 18), rgb(190, 124, 70), ss(0.0, 0.9, v)) * blot(0.12) * (1 - 0.5 * (np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) < 0.06))); paint(S_F, two(rgb(150, 160, 160), rgb(244, 248, 240)))
    recolour(2, 4, BR_D, BR); recolour(1, 3, BR_D, BR); recolour(1, 6, BR_D, BR); recolour(0, 4, rgb(8, 70, 40), rgb(120, 255, 170)); finish(); lamp('ogre_glow', (0.35, 1.0, 0.55), 1.2); hd = OB('Head')
    B.cull(hd, lambda c, sw: sw in ((2, 1), (2, 2)) and c.z > 1.55)   # (no horn)
    # her hair: a fan of brown crystal standing from brow to nape
    hr = P('Crest')
    for i, t in enumerate(np.linspace(-66, 66, 9)):
        r = math.radians(t); blade_geo(hr, S_A, (math.sin(r) * 0.17, -0.27, 1.5 + math.cos(r) * 0.1), V(math.sin(r) * 0.9, 0.12, math.cos(r) + 0.25), V(math.cos(r), 0, -math.sin(r)), 0.5 - 0.0022 * abs(t), 0.16, t=0.17, bones=HB, profile=(0.9, 1.0, 0.95, 0.6, 0.0))
    tube(hr, S_E, [(-0.2, -0.36, 1.52), (0, -0.42, 1.57), (0.2, -0.36, 1.52)], [0.04, 0.05, 0.04], HB, sides=6); hr.build()
    ha = P('Halter_L'); q = cast(BODY, 0.5, 1.06); ball(ha, S_A, q + V(0.0, 0.05, 0.0), (0.17, 0.13, 0.14), CB, rings=6, sides=10); tube(ha, S_A, [q + V(0.02, 0.0, 0.1), (0.24, -0.3, 1.27), (0.27, -0.1, 1.36)], [0.04, 0.035, 0.03], CB, sides=6); both(ha)
    sm = P('Stone'); q = cast(BODY, 0, 1.02); ball(sm, S_C, q + V(0, -0.02, 0), (0.1, 0.05, 0.1), CB, rings=5, sides=10); ball(sm, S_D, q + V(0, -0.055, 0), (0.07, 0.05, 0.07), CB, rings=5, sides=8)
    for x in (-0.05, 0.0, 0.05): blade_geo(sm, S_A, q + V(x, -0.02, -0.07), V(x, -0.1, -1), V(1, 0, 0), 0.2 - abs(x), 0.07, t=0.03, bones=CB)
    sm.build()
    sk = P('Fringe'); N_ = 26
    for i in range(N_):
        t = 2 * math.pi * i / N_; o = V(math.sin(t), -math.cos(t), 0); q = cast(BODY, t, 0.6); s = 'l' if o.x > 0 else 'r'; k = 0.35 * min(1, abs(o.x) * 2); blade_geo(sk, S_B, q + o * 0.03, o * 0.22 + V(0, 0, -1), V(math.cos(t), math.sin(t), 0), 0.3 if i % 2 else 0.25, 0.13, t=0.05, bones={'hips': 1 - k, f'upperleg.{s}': k}, profile=(0.95, 1.0, 1.0, 0.8, 0.4))
    tube(sk, S_A, [cast(BODY, 2 * math.pi * i / 16, 0.61) + V(math.sin(2 * math.pi * i / 16), -math.cos(2 * math.pi * i / 16), 0) * 0.03 for i in range(17)], [0.035] * 17, {'hips': 1.0}, sides=6); sk.build()
    a = AT['lowerarm.l']; bracers(S_C, 0.8, 0.6, 0.18, 0.22, 0.01)
    # the second pair of arms, raised from behind the shoulders, their hands standing clear of them
    ar = P('Arm2_L'); W2 = {'chest': 0.8, 'upperarm.l': 0.2}; tube(ar, (1, 1), [(0.2, 0.08, 1.24), (0.44, 0.1, 1.42), (0.62, 0.02, 1.6), (0.74, -0.1, 1.74)], [0.15, 0.14, 0.115, 0.09], W2, sides=9)
    h2 = V(0.86, -0.22, 1.9); B.cuff(ar, S_C, (0.84, -0.19, 1.86), (0.74, -0.09, 1.74), 0.13, 0.17, W2, sides=9); ball(ar, (1, 1), h2, (0.12, 0.12, 0.13), W2, rings=5, sides=8)
    for dx, dy, dz in ((0.1, 0.02, 0.14), (0.04, -0.06, 0.17), (-0.05, -0.08, 0.15), (0.12, -0.12, 0.0)): B.horn(ar, (1, 1), [h2 + V(dx, dy, dz) * 0.4, h2 + V(dx, dy, dz) * 1.1, h2 + V(dx, dy - 0.05, dz) * 1.6], 0.055, W2, sides=6)
    both(ar)
    ft = P('Block_L'); c = V(0.17, -0.09, 0.09); C = [c + V(x * 0.17, y * 0.2, z * 0.1) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)): ft.add([C[i] for i in f], [(0, 1, 2, 3)], [[swatch_uv(S_E, x, y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]], {'foot.l': 1.0})
    both(ft)

if FORM == 'rivendere':
    PL_D, PL, PL_L = rgb(38, 34, 54), rgb(126, 118, 152), rgb(222, 216, 240); BL_D, BL = rgb(14, 16, 40), rgb(58, 62, 116); HR_D, HR = rgb(22, 24, 34), rgb(78, 82, 100)
    for sw in ((3, 2), (3, 3), (3, 5)): recolour(*sw, HR_D, HR, 0.05)
    recolour(2, 5, rgb(8, 16, 22), rgb(36, 62, 74)); recolour(3, 4, rgb(8, 16, 22), rgb(44, 70, 80)); recolour(3, 6, rgb(80, 82, 92), rgb(206, 208, 216)); recolour(2, 4, PL_D, PL); recolour(3, 7, PL_D, PL)
    shift([(0, 0), (0, 5)], rgb(90, 92, 106), rgb(212, 214, 222)); recolour(0, 1, rgb(140, 142, 156), rgb(248, 250, 255))
    for sw in ((1, 0), (1, 1), (0, 6), (0, 7)): recolour(*sw, BL_D, BL, 0.05)
    recolour(1, 2, PL_D, PL); recolour(1, 7, BL_D, BL); recolour(2, 7, rgb(20, 20, 30), rgb(70, 70, 92)); recolour(0, 3, STEEL_D, STEEL_L)
    S_PLATE, S_CUFF, S_BONE, S_BLADE, S_CLOTH, S_HAIR, S_GEM, S_DARK = (1, 5), (1, 6), (2, 6), (2, 2), (1, 3), (2, 1), (2, 3), (1, 4)
    B.rimmed(S_PLATE, PL_D, PL, rgb(30, 26, 40), PL_L * 0.92, w=0.1, light=PL_L); B.rimmed(S_CUFF, PL_D, PL, rgb(30, 26, 40), PL_L * 0.92, w=0.15, sides=False)
    paint(S_BONE, lambda u, v: mix(rgb(122, 112, 104), rgb(244, 236, 220), ss(0.0, 0.8, v)) * (1 - 0.3 * (np.abs(((v * 8) % 1) - 0.5) < 0.13))); paint(S_BLADE, lambda u, v: mix(leaf(rgb(60, 66, 90), rgb(168, 176, 204), rgb(250, 252, 255))(u, v), rgb(230, 40, 50) * np.ones((1, 1, 3)), ((np.abs(u - 0.5) < 0.05) * (np.abs(((v * 7) % 1) - 0.5) < 0.25)) * 0.8))
    paint(S_CLOTH, lambda u, v: mix(mix(BL_D, BL, ss(0.0, 0.9, v)) * (0.8 + 0.2 * np.cos(u * 2 * np.pi * 8)), PL_L * 0.8 * np.ones((1, 1, 3)), (v < 0.07) * 1.0) * blot(0.05)); paint(S_HAIR, two(rgb(146, 148, 162), rgb(250, 252, 255), 0.04)); paint(S_GEM, metal(rgb(6, 60, 66), rgb(50, 180, 176), rgb(214, 255, 250))); paint(S_DARK, two(rgb(10, 10, 16), rgb(58, 56, 76))); finish()
    fire = K.glow('rivendere_glow', (0.5, 0.75, 1.0), 1.0); BOD = [OB('Body')]; hd = [OB('Head')]; HP = {'hips': 1.0}
    bones_of = lambda ob, p: (lambda o, v: {o.vertex_groups[g.group].name: g.weight for g in v.groups})(ob, min(ob.data.vertices, key=lambda v: (ob.matrix_world @ v.co - p).length)); BA = OB('Barrel'); near = lambda q: bones_of(BA, q)
    # the horse: a neck and mane before the saddle, a bare skull with two long horns, eyes alight
    nk = P('Neck'); tube(nk, (3, 3), [(0, -0.1, 1.1), (0, -0.42, 1.32), (0, -0.66, 1.62), (0, -0.82, 1.92)], [0.3, 0.25, 0.18, 0.13], HP, sides=10, squash=(0.85, 1.1))
    for i in range(8): t = i / 7; blade_geo(nk, (2, 5), V(0, -0.3, 1.5).lerp(V(0, -0.74, 2.06), t), V(0.75 * (1 if i % 2 else -1), 0.5, -0.35 + 0.3 * t), V(0, 0.5, 1), 0.36, 0.17, t=0.05, bones=HP, bend=V(0, 0, -0.18))
    nk.build(smooth=True)
    sk = P('HorseSkull'); tube(sk, S_BONE, [(0, -0.72, 2.03), (0, -0.88, 2.05), (0, -1.06, 1.88), (0, -1.22, 1.66), (0, -1.28, 1.56)], [0.1, 0.165, 0.13, 0.09, 0.06], HP, sides=8, v0=0.75, v1=1.0, squash=(0.92, 1.0)); tube(sk, S_BONE, [(0, -0.84, 1.88), (0, -1.0, 1.72), (0, -1.17, 1.53)], [0.09, 0.07, 0.045], HP, sides=6, v0=0.4, v1=0.8)
    for s in (1, -1):
        ball(sk, S_DARK, (s * 0.115, -0.95, 1.99), (0.05, 0.065, 0.06), HP, rings=4, sides=7); ball(sk, S_DARK, (s * 0.04, -1.235, 1.665), (0.022, 0.03, 0.035), HP, rings=3, sides=5)
        B.horn(sk, S_BONE, [(s * 0.08, -0.86, 2.15), (s * 0.15, -0.8, 2.42), (s * 0.24, -0.68, 2.68), (s * 0.27, -0.74, 2.96)], 0.075, HP, sides=7)
    sk.build(); ey = Part('Centaur_HorseEyes', fire)
    for s in (1, -1): ball(ey, (3, 6), (s * 0.135, -0.965, 1.99), (0.028, 0.035, 0.032), HP, rings=3, sides=6)
    ey.build()
    # the barding: a breastplate with a teal stone, a skirt of blue cloth down the flanks, plates over it, horned skulls at the shoulders
    br = P('Barding'); B.shell(br, S_PLATE, lambda a, b: (lambda t: V(math.sin(t) * 0.42, -0.1 - math.cos(t) * (0.42 + 0.06 * b), 0.78 + 0.56 * b + 0.12 * abs(a - 0.5)))(math.radians(-88 + 176 * a)), 10, 4, 0.035, HP); ball(br, S_CUFF, (0, -0.56, 1.14), (0.1, 0.05, 0.13), HP, rings=4, sides=8); ball(br, S_GEM, (0, -0.6, 1.14), (0.06, 0.04, 0.085), HP, rings=4, sides=8); br.build()
    fl = P('Flank_L')
    B.shell(fl, S_CLOTH, lambda a, b: V((0.2 + 0.2 * math.sin(math.pi / 2 * min(1, (1 - b) * 2.4))) + 0.1 * (1 - b), 0.0 + 1.42 * a, 1.47 - 0.98 * (1 - b) ** 1.15 - 0.03 * math.sin(a * 25) * (1 - b)), 12, 6, 0.025, lambda a, b: near(V(0.3, 1.42 * a, 1.1)))
    for y0, y1, z0 in ((0.0, 0.42, 0.78), (0.5, 0.92, 0.86), (0.98, 1.4, 0.8)): B.shell(fl, S_PLATE, lambda a, b, y0=y0, y1=y1, z0=z0: V(0.3 + 0.16 * math.sin(math.pi / 2 * (1 - b)) + 0.05 * (1 - b), y0 + (y1 - y0) * a, z0 + (1.4 - z0) * b - 0.1 * (1 - abs(a - 0.5) * 2) * (1 - b)), 4, 4, 0.035, lambda a, b, y=(y0 + y1) / 2: near(V(0.3, y, 1.1)))
    q = V(0.5, -0.16, 1.1); ball(fl, S_BONE, q, (0.1, 0.12, 0.13), HP, rings=5, sides=8, v0=0.7); ball(fl, S_BONE, q + V(0.03, -0.05, -0.12), (0.06, 0.07, 0.07), HP, rings=4, sides=6, v0=0.7)
    for y in (-0.07, 0.03): ball(fl, S_DARK, q + V(0.085, y - 0.02, 0.0), (0.025, 0.032, 0.035), HP, rings=3, sides=5)
    for s in (1, -1): B.horn(fl, S_BONE, [q + V(0, s * 0.09, 0.07), q + V(0.05, s * 0.2, 0.13), q + V(0.05, s * 0.22, 0.28)], 0.04, HP, sides=5)
    # the rider's leg, down the near side
    tube(fl, S_DARK, [(0.14, -0.05, 1.42), (0.4, -0.14, 1.42), (0.53, -0.1, 1.2)], [0.13, 0.13, 0.11], HP, sides=8); B.cuff(fl, S_CUFF, (0.57, -0.1, 0.92), (0.54, -0.1, 1.24), 0.11, 0.16, HP, sides=9, up=(0, -1, 0)); ball(fl, S_PLATE, (0.58, -0.18, 0.88), (0.09, 0.17, 0.08), HP, rings=4, sides=8); both(fl)
    # hooves alight
    hf = Part('Centaur_Hooffire_L', fire)
    for y in (-0.06, 1.12):
        w = bones_of(OB('LegF_L' if y < 0.5 else 'LegH_L'), V(0.2, y, 0.05))
        for t in range(6): r = t * math.pi / 3; o = V(math.cos(r), math.sin(r), 0); blade_geo(hf, (3, 6), V(0.21, y, 0.1) + o * 0.15, o * 0.7 + V(0, 0.35, 1), V(-o.y, o.x, 0), 0.24 if t % 2 else 0.17, 0.11, t=0.04, bones=w)
    hf.build(); hf.build(mirror=True)
    # the rider: plate, skull-faced shoulders, long white hair, a mask, a cape
    bp = P('Breastplate'); B.shell(bp, S_PLATE, lambda a, b: (lambda t: cast(BOD, t, 1.5 + 0.55 * b) + V(math.sin(t), -math.cos(t), 0) * 0.03)(math.radians(-85 + 170 * a)), 10, 5, 0.025, lambda a, b: CB if b > 0.55 else {'chest': 0.4, 'spine': 0.6}); bp.build()
    pa = P('BossPauldron_L'); B.pauldron(pa, S_PLATE, (0.45, 0, 1.93), 0.18, 40, 70, {'upperarm.l': 1.0}, flare=0.03); B.pauldron(pa, S_PLATE, (0.34, 0, 1.98), 0.24, 16, 74, UA, flare=0.07); ball(pa, S_BONE, (0.42, -0.06, 2.2), (0.09, 0.1, 0.085), UA, rings=5, sides=8, v0=0.7)
    for y in (-0.03, -0.12): ball(pa, S_DARK, (0.49, y, 2.21), (0.025, 0.026, 0.028), UA, rings=3, sides=5)
    both(pa); bracers(S_CUFF, 0.76, 0.5, 0.1, 0.16)
    B.swell(OB('Head'), lambda c, sw: True, (0, 0, 2.1), 0.84)
    B.reswatch(OB('Head'), lambda c, n, sw: S_DARK if sw in ((0, 0), (0, 1)) and c.z < 2.31 and c.y < 0.05 else None); TREE.clear()
    hr = P('Hair'); H.head_cap(hr, S_HAIR, hd[0], (0, 0, 2.4), 44, 112, HB, off=0.035, na=18, nt=5)
    for t in np.linspace(-120, 120, 9): r = math.radians(t); d = V(math.sin(r), math.cos(r), 0); blade_geo(hr, S_HAIR, V(0, 0.02, 2.36) + d * 0.27, d * 0.25 + V(0, 0.1, -1), V(math.cos(r), -math.sin(r), 0), 0.52 - 0.001 * abs(t), 0.2, t=0.06, bones=HB, profile=(0.9, 1.0, 0.95, 0.6, 0.0))
    hr.build(smooth=True)
    ms = P('Mask'); B.shell(ms, S_DARK, lambda a, b: (lambda t, z: cast(hd, t, z) + V(math.sin(t), -math.cos(t), 0) * (0.02 + 0.05 * (1 - b)))(math.radians(-100 + 200 * a), 2.13 + 0.17 * b), 10, 3, 0.03, HB); ms.build()
    ca = P('Cape'); B.shell(ca, S_CLOTH, lambda a, b: V((a - 0.5) * (0.5 + 0.5 * (1 - b)), 0.24 + 0.62 * (1 - b) ** 0.9 - 0.12 * abs(a - 0.5), 1.44 + 0.64 * b + 0.05 * math.sin(a * 19) * (1 - b)), 8, 6, 0.025, lambda a, b: CB if b > 0.6 else {'chest': 0.5 + 0.5 * b, 'hips': 0.5 - 0.5 * b}); ca.build()
    we, WB, hl, D, W = sword('r', S_BLADE, 0.16, 1.25, 0.2, S_BONE, S_DARK, prof=(0.7, 1.0, 0.8, 0.95, 0.0), g=0.2, butt=-0.24); we.build()

K.export(KIN, OUT, FORM)
