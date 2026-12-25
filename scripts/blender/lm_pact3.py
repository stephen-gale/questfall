# What stands about in the Blood Pact's towns and in Orgrimar (docs/horde-towns.md): the stores, spits, hide racks and the like
# seen between the buildings in the pictures of Razor Hill, the Crossroads, Bloodhoof Village, Sen'jin and Vengeance Landing.
#
#   python scripts/blender/lm_pact3.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_pact2 import *

MEAT = P('#7a3a24', '#94492e', 0.8, 0.25, var='#64301e'); FISH = P('#6a8088', '#8aa0a6', 0.7, 0.2, var='#54686f'); CUT = P('#b08a58', '#c09a66', 0.9, 0.15)

def stores(name='lm_pt_stores', seed=820, c=RED_B, frame=BEAM_L):
    """Stores heaped under a hide pegged down over them: crates, a barrel, sacks and pots."""
    k = Pact(name, seed); k.crate(-0.6, 0.25, 0.85, 8); k.crate(0.3, 0.35, 0.7, -14)
    m = k.mark(); k.crate(0, 0, 0.6, 24); k.group(m, loc=(-0.5, 0.25, 0.85)); k.barrel(1.05, 0.15, 0.36); k.barrel(-1.35, -0.2, 0.33); k.pots([(0.75, -0.65, 0.3), (0.2, -0.75, 0.24)])
    [k.ball(0.33, (x, y, 0.24), scale=(1.1, 0.9, 0.85), paint=HIDE_L, sub=1) for x, y in ((-0.65, -0.65), (-1.05, -0.85))]
    N = 5; v = [((i / N - 0.5) * 2.0 - 0.15, y, z + 0.1 * math.sin(i * 2.1) - (0.14 * (i % 2) if y > 0.9 else 0)) for y, z in ((-0.4, 1.5), (0.5, 1.64), (0.95, 1.0), (1.1, 0.3)) for i in range(N + 1)]; f = [[j * 6 + i, j * 6 + i + 1, j * 6 + 7 + i, j * 6 + 6 + i] for j in range(3) for i in range(N)]
    k.mesh(v, f, c); k.mesh([(x, y, z - 0.05) for x, y, z in v], [q[::-1] for q in f], c); return k
def spit():
    """A boar turning over a fire on two forked posts."""
    k = Pact('lm_pt_spit', 821); [k.rock(0.2, (math.cos(a) * 0.72, math.sin(a) * 0.55, 0), paint=BOULDER, sink=0.1) for a in (math.tau * i / 9 for i in range(9))]
    [k.tube([(math.cos(a) * 0.5, math.sin(a) * 0.4, 0.05), (-math.cos(a) * 0.1, 0, 0.42)], 0.07, BEAM, n=5) for a in (0.3, 1.5, 2.8, 4.1, 5.3)]; k.cyl(0.32, 0.0, 0.75, (0, 0, 0.1), n=7, paint=FIRE); k.cyl(0.18, 0.0, 0.55, (0.05, -0.12, 0.1), n=6, paint=FIRE_Y)
    for s in (-1, 1): k.tube([(s * 1.15, 0, 0), (s * 1.1, 0, 1.3)], 0.09, BEAM_L, n=5); [k.tube([(s * 1.1, 0, 1.2), (s * 1.1, q * 0.2, 1.6)], 0.06, BEAM_L, n=4) for q in (-1, 1)]
    k.tube([(-1.45, 0, 1.36), (1.45, 0, 1.36)], 0.05, IRON, n=5); k.ball(0.4, (-0.05, 0, 1.34), scale=(1.45, 0.85, 0.9), paint=MEAT, sub=2); k.ball(0.25, (0.6, 0, 1.36), scale=(1.2, 0.9, 0.95), paint=MEAT, sub=2); [k.tube([(x, y, 1.25), (x + 0.12, y * 1.3, 0.95)], [0.1, 0.05], MEAT, n=5) for x in (-0.42, 0.28) for y in (-0.22, 0.22)]; return k
def tanrack(name='lm_pt_tanrack', seed=822, c=HIDE):
    """A beast's hide laced out to dry in a frame of poles."""
    k = Pact(name, seed); [k.tube([(s * 1.05, 0, 0), (s * 0.95, 0.12, 2.25)], 0.085, BEAM_L, n=5) for s in (-1, 1)]; [k.tube([(-1.25, y, z), (1.25, y, z)], 0.075, BEAM_L, n=5) for y, z in ((0.02, 0.4), (0.11, 2.05))]
    o = [(-0.35, 0.62), (0, 0.5), (0.35, 0.62), (0.72, 0.55), (0.56, 0.95), (0.6, 1.4), (0.8, 1.85), (0.4, 1.72), (0, 1.92), (-0.4, 1.72), (-0.8, 1.85), (-0.6, 1.4), (-0.56, 0.95), (-0.72, 0.55)]; k.prism(o, 0.0, 0.07, c); k.prism([(x * 0.6, 1.2 + (z - 1.2) * 0.62) for x, z in o], -0.03, 0.0, HIDE_L)
    for (x, z), (u, w) in zip((o[3], o[6], o[10], o[13], o[1], o[8]), ((1.0, 0.45), (0.95, 2.0), (-0.95, 2.0), (-1.0, 0.45), (0, 0.4), (0, 2.05))): k.tube([(x, 0.03, z), (u, 0.06, w)], 0.025, LASH, n=4)
    return k
def spears():
    """Spears and a round shield leaned on a rail."""
    k = Pact('lm_pt_spears', 823); [k.tube([(s * 1.0, 0.2, 0), (s * 1.0, 0.1, 1.15)], 0.08, BEAM, n=5) for s in (-1, 1)]; k.tube([(-1.2, 0.1, 1.1), (1.2, 0.1, 1.1)], 0.07, BEAM, n=5)
    for i, x in enumerate((-0.85, -0.5, -0.15, 0.75)): a = 0.12 * (i % 3 - 1); k.tube([(x, -0.32, 0), (x + a, 0.22, 2.2)], 0.04, BEAM_L, n=5); k.cyl(0.11, 0.0, 0.42, (x + a * 1.02, 0.23, 2.18), rot=(-13, 0, 0), n=4, paint=STEEL)
    k.cyl(0.46, 0.4, 0.1, (0.32, -0.16, 0.5), rot=(74, 0, 0), n=10, paint=BEAM_L); k.cyl(0.3, 0.26, 0.12, (0.32, -0.19, 0.51), rot=(74, 0, 0), n=10, paint=RED_B); k.cyl(0.1, 0.0, 0.3, (0.32, -0.24, 0.52), rot=(74, 0, 0), n=5, paint=STEEL); return k
def fishrack():
    """The trolls' catch drying: poles lashed crosswise, fish hung in rows, a basket under."""
    k = Pact('lm_pt_fishrack', 824)
    for s in (-1, 1): [k.tube([(s * 1.1, q * 0.55, 0), (s * 1.05, -q * 0.12, 2.0)], 0.07, BEAM_L, n=5) for q in (-1, 1)]
    for y, z in ((0, 1.72), (-0.3, 1.05), (0.3, 1.05)):
        k.tube([(-1.3, y, z), (1.3, y, z)], 0.05, BEAM_L, n=5)
        for i in range(5): x = -0.8 + 0.4 * i; k.ball(0.12, (x, y - 0.04, z - 0.32), scale=(0.55, 0.9, 2.2), paint=FISH, sub=1); k.prism([(x - 0.13, z - 0.72), (x + 0.13, z - 0.72), (x, z - 0.52)], y - 0.06, y, FISH)
    k.cyl(0.34, 0.42, 0.42, (1.0, -0.85, 0), n=9, paint=CUT); k.cyl(0.36, 0.36, 0.05, (1.0, -0.85, 0.36), n=9, paint=FISH); return k
def logpile():
    """Firewood stacked between stakes, a block and an axe in it."""
    k = Pact('lm_pt_logpile', 825)
    for r, n in enumerate((5, 4, 3)):
        for i in range(n): x = -0.62 + 0.31 * i + 0.155 * r; z = 0.16 + 0.27 * r; k.cyl(0.155, 0.155, 1.5, (x, 0.8, z), rot=(90, 0, 0), n=7, paint=BEAM); k.cyl(0.13, 0.13, 0.03, (x, -0.7, z), rot=(90, 0, 0), n=7, paint=CUT)
    [k.tube([(s * 0.86, y, 0), (s * 0.82, y, 1.0)], 0.06, BEAM_L, n=5) for s in (-1, 1) for y in (-0.4, 0.5)]
    k.cyl(0.32, 0.29, 0.5, (1.45, -0.25, 0), n=9, paint=BEAM); k.cyl(0.25, 0.25, 0.03, (1.45, -0.25, 0.5), n=9, paint=CUT); k.tube([(1.45, -0.3, 0.6), (1.85, -0.45, 1.25)], 0.04, BEAM_L, n=5); k.prism([(1.3, 0.52), (1.5, 0.55), (1.6, 0.72), (1.38, 0.8)], -0.36, -0.28, STEEL); return k
def bones():
    """A beast's skull and ribs, picked clean."""
    k = Pact('lm_pt_bones', 826); k.skull(-0.5, -0.2, 0.05, 0.42); [k.tube([(0.35 + 0.28 * i, s * 0.12, 0), (0.35 + 0.28 * i, s * 0.42, 0.45), (0.38 + 0.28 * i, s * 0.12, 0.85 - 0.08 * i)], [0.06, 0.05, 0.02], BONE, n=5) for i in range(4) for s in (-1, 1)]; k.tube([(0.2, 0, 0.06), (1.5, 0, 0.06)], 0.08, BONE, n=5); return k
def headstones():
    """The Deathless' ground: two leaning stones and an open grave, a spade in the heap."""
    k = Dead('lm_pt_headstones', 827); [k.box((0.6, 0.18, 0.95), (x, 0.5, 0), rot=(a, 0, b), paint=MARBLE.tones[1], taper=0.82) for x, a, b in ((-0.9, -7, 6), (0.55, 6, -5))]
    k.box((0.75, 1.4, 0.04), (0.55, -0.45, 0.01), paint=VOID); [k.ball(q, (x, y, 0.05), scale=(1, 1, 0.6), paint=P('#4e4030', '#62523e', 0.95, 0.3), sub=1) for x, y, q in ((-0.25, -0.7, 0.34), (-0.4, -0.25, 0.28), (-0.15, -1.05, 0.24))]; k.tube([(-0.4, -0.5, 0.1), (-0.65, -0.35, 1.2)], 0.035, GWOOD, n=5); return k

ALL = { 'stores': stores, 'hidestores': lambda: stores('lm_pt_hidestores', 828, BROWNHIDE), 'spit': spit, 'tanrack': tanrack, 'spears': spears, 'fishrack': fishrack, 'logpile': logpile, 'bones': bones, 'headstones': headstones }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
