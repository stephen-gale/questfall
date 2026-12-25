# Northrend's sixteen dungeons, each after its own self in Wrath of the Lich King: Utgarde's two halves, the Nexus's two, the two of
# old Azjol-Nerub, the Drakkari's two, the Violet Hold, Ulduar's two halls, Stratholme as it was, the Argent Coliseum and
# Icecrown's three. Each has its floor, walls (or rock), columns and light, what its rooms are furnished with, and its set
# pieces. Rooms' names are in scripts/wow-maps/northrend/dungeons.txt. (Stratholme's houses are dg_town.py's.)
from dungeonkit import *
from dg_halls import reg, F, buttress, window, crenels, torch, feast
from dg_outland import ring, star, around, at, horn, cell

EGN = P('#4e4462', top='#86769e', smooth=True, blotch=0.35)
HGO = P('#743800', top='#a85c00', blotch=0.5, var='#8a4a00', freq=3, up=0.2); HGL = G('#d08c10', 0.3); SNB = P('#2e4250', top='#5c7486', soft=True, smooth=True)
def goldheap(k): [k.ball(1, (x, y, 0), scale=(a, b, h), paint=HGO, sub=2, jitter=0.06) for x, y, a, b, h in ((0, 0, 0.95, 0.75, 0.42), (0.7, 0.2, 0.5, 0.45, 0.24))]; [k.cyl(0.11, 0.11, 0.05, (math.cos(i * 2.4) * 0.27 * (i + 1) ** 0.5, math.sin(i * 2.4) * 0.22 * (i + 1) ** 0.5, 0.4 - i * 0.035), rot=(k.u(-40, 40), k.u(-40, 40), 0), n=7, paint=HGL) for i in range(10)]; k.urn(-0.75, 0.35, 0.55, HGL); k.ball(0.13, (0.2, -0.45, 0.3), paint=RED)
def snowbank(k): [k.ball(1, (x, y, -0.05), scale=(a, b, h), paint=SNB, sub=2) for x, y, a, b, h in ((0, 0, 1.0, 0.7, 0.26), (0.75, 0.25, 0.7, 0.5, 0.17), (-0.7, -0.15, 0.62, 0.45, 0.15), (0.1, -0.45, 0.6, 0.4, 0.12))]
SNOW = P('#7e92a8', top='#bccad8', soft=True, smooth=True, dark=0.75); ICE = P('#6aa6d0', top='#c8ecff', smooth=True, dark=0.55); ICEG = G('#8ad4ff', 0.5, '#5aa0d8'); FUR = P('#6a5442', top='#9a8266', soft=True, blotch=0.4)
def drum(k, x, y, r, h, p, skin=BONE, z=0): k.cyl(r, r * 0.8, h, (x, y, z), n=10, paint=p); k.cyl(r * 1.03, r * 1.03, 0.12, (x, y, z + h), n=10, paint=skin)
def slab(k, x, y, w, h, p, glow, rot=0, z=0, lean=0, marks=3):   # a standing stone, runes cut down its face
    def f(): k.box((w, 0.45, h), paint=p, taper=0.82, jitter=0.05); [k.dia(w * 0.34, 0, -0.27, h * (0.25 + 0.55 * i / max(1, marks - 1)), glow, 0.08) if i % 2 else (k.box((w * 0.42, 0.08, 0.09), (0, -0.27, h * (0.25 + 0.55 * i / max(1, marks - 1))), rot=(0, 35, 0), paint=glow), k.box((0.09, 0.08, w * 0.5), (0, -0.27, h * (0.25 + 0.55 * i / max(1, marks - 1)) - w * 0.2), paint=glow)) for i in range(marks)]
    m = k.mark(); f(); k.group(m, (x, y, z), (lean, 0, rot))
def carpet(k, w, d, p, t, x=0, y=0, z=0.02): k.box((w, d, 0.05), (x, y, z), paint=t); k.box((w * 0.84, d * 0.95, 0.06), (x, y, z), paint=p)
def ribs3(k, L, h, p, y=0, n=5, w=1.5): [k.tube([(s * 0.15, y - L / 2 + i * L / (n - 1), h), (s * w, y - L / 2 + i * L / (n - 1), h * 0.7), (s * w * 0.8, y - L / 2 + i * L / (n - 1), 0.1)], [0.14, 0.12, 0.03], p, n=5) for i in range(n) for s in (-1, 1)]

# ==== Utgarde: the vrykul's dark grey stone under carved timber, dragon heads on every beam, iron and forge light ====
UK = P('#4a4e54', top='#747a80', blotch=0.4, var='#3a3c42', freq=0.7); UKD = P('#2c2e34', top='#4a4e56', blotch=0.3); UKW = P('#5a3a22', top='#8a6038', blotch=0.35, var='#40281a'); UKI = P('#34343a', top='#666670', up=0.35); UKC = P('#23406a', top='#35609a', soft=True); UKR = P('#7a2018', top='#a83828', soft=True)
UP = P('#5c5a5e', top='#8a8a90', blotch=0.4, var='#44444c', freq=0.7); UPD = P('#36343c', top='#56545e', blotch=0.3); UPG = P('#8a6828', top='#d0a448', up=0.4)
def prow(k, x, y, h, rot, w=UKW, eye=FIRE2, s=1.0):   # a beam carved into a dragon: neck, jaws, a mane of points
    def f():
        k.tube([(0, 1.6 * s, h * 0.35), (0, 0.6 * s, h * 0.7), (0, -0.1 * s, h * 0.95), (0, -0.9 * s, h), (0, -1.9 * s, h * 0.92)], [0.42 * s, 0.4 * s, 0.38 * s, 0.42 * s, 0.16 * s], w, n=7); k.tube([(0, -0.7 * s, h - 0.28 * s), (0, -1.7 * s, h * 0.92 - 0.55 * s)], [0.24 * s, 0.08 * s], w, n=6)
        for q in (-1, 1): horn(k, [(q * 0.3 * s, -0.5 * s, h + 0.2 * s), (q * 0.55 * s, 0.1 * s, h + 0.75 * s), (q * 0.5 * s, 0.8 * s, h + 0.9 * s)], 0.16 * s, w); k.ball(0.09 * s, (q * 0.3 * s, -1.05 * s, h + 0.12 * s), paint=eye)
        for i in range(4): horn(k, [(0, (0.0 + 0.4 * i) * s, h * (0.98 - 0.1 * i)), (0, (0.6 + 0.4 * i) * s, h * (1.1 - 0.1 * i))], 0.16 * s, w)
    at(k, x, y, rot, f)
def shield(k, x, y, z, r, p, rim, boss=IRON): k.cyl(r, r, 0.12, (x, y, z), rot=(90, 0, 0), n=14, paint=rim); k.cyl(r * 0.84, r * 0.84, 0.16, (x, y, z), rot=(90, 0, 0), n=14, paint=p); k.ball(r * 0.25, (x, y - 0.12, z), paint=boss)
def vrykul(code, st, d, metal, cloth, second, fa, fb, fc):
    beams = lambda k: ([k.box((0.36, 0.4, 3.6), (s * 1.8, -0.4, 0), paint=UKW) for s in (-1, 1)], k.box((4.0, 0.4, 0.34), (0, -0.42, 2.7), paint=UKW), [horn(k, [(s * 1.8, -0.5, 3.4), (s * 1.7, -0.95, 3.9), (s * 1.9, -0.85, 4.6)], 0.17, UKW) for s in (-1, 1)])
    reg(code, wall_a=lambda k: (k.wall(st, d, 3.3), beams(k), k.box((3.2, 0.12, 0.4), (0, -0.4, 1.3), paint=d)), wall_b=lambda k: (k.wall(st, d, 3.3), beams(k), shield(k, 0, -0.5, 1.75, 0.62, cloth, metal), [k.box((0.1, 0.06, 2.3), (0, -0.44, 0.65), rot=(0, s * 42, 0), paint=STEEL) for s in (-1, 1)]),
        wall_c=lambda k: (k.wall(st, d, 3.3), beams(k), k.banner(0, -0.6, 2.7, 1.3, second, pole=UKW, mark=metal, torn=True)), low=lambda k: (k.low(st, d, 0.7), [k.cyl(0.14, 0.02, 0.7, (x, 0, 0.8), n=5, paint=UKW) for x in (-1.2, 0, 1.2)]),
        col=lambda k: (k.box((1.3, 1.3, 0.6), paint=d), k.cyl(0.5, 0.42, 3.8, (0, 0, 0.5), n=8, paint=UKW, rings=3), [k.cyl(0.55, 0.55, 0.22, (0, 0, z), n=8, paint=metal) for z in (1.2, 2.9)], k.box((1.3, 1.3, 0.4), (0, 0, 4.2), paint=UKW), [horn(k, [(s * 0.5, 0, 4.3), (s * 1.1, 0, 4.7), (s * 1.1, 0, 5.4)], 0.2, UKW) for s in (-1, 1)]),
        torch=lambda k: ([k.tube([(math.cos(a) * 0.42, math.sin(a) * 0.42, 0), (0, 0, 0.9)], 0.06, metal, n=5) for a in (0.5, 2.6, 4.7)], k.cyl(0.18, 0.46, 0.34, (0, 0, 0.85), n=8, paint=metal), k.lamp(0, 0, 6, '#ff9a40')),
        rack=lambda k: k.rack(0, 0, UKW), barrels=lambda k: (k.barrel(0, 0), k.barrel(0.9, 0.2), k.barrel(0.45, 0.1, z=1.0, s=0.9)), furs=lambda k: (k.box((1.9, 1.3, 0.14), paint=FUR, jitter=0.14), k.box((1.3, 0.9, 0.14), (0.3, 0.3, 0.12), rot=(0, 0, 25), paint=P('#4a4440', top='#6e665e', soft=True), jitter=0.12)),
        bones=lambda k: k.bones(7, 0.9, h=0.35), feast=feast(UKW, second), fire=lambda k: (k.brazier(0, 0, metal, legs=False), [k.rock(0.25, (x, y, 0), paint=d) for x, y, r in around(8, 0.8)]))
vrykul('utk', UK, UKD, UKI, UKR, UKC, '#54585e', '#3c4046', '#6a2018'); vrykul('utp', UP, UPD, UPG, UKC, UKR, '#64646a', '#46464e', '#23406a')
reg('utk', cage=lambda k: k.cage(0, 0, 2.0, 1.8, 2.0, UKI, open_=True), anvil=lambda k: (k.cyl(0.4, 0.34, 0.55, n=8, paint=UKW), k.box((1.0, 0.4, 0.34), (0, 0, 0.55), paint=UKI), k.cyl(0.2, 0.02, 0.6, (0.5, 0, 0.72), rot=(0, 90, 0), n=6, paint=UKI))); reg('utp', gold=lambda k: goldheap(k), snow=lambda k: snowbank(k))
@model
def utk_prow(k):   # the gatehouse: two dragons over the way in
    k.arch(0, 1.6, 4.4, 3.6, UK, UKD, 1.0); prow(k, -3.2, 1.6, 5.4, 0, s=1.3); prow(k, 3.2, 1.6, 5.4, 0, s=1.3)
    for s in (-1, 1): k.box((1.7, 1.9, 3.0), (s * 3.2, 2.2, 0), paint=UKD, taper=0.85); shield(k, s * 3.2, 1.1, 1.7, 0.6, UKR, UKI); k.brazier(s * 3.9, -0.8, UKI)
@model
def utk_furnace(k):   # the great forge of the Dragonflayers: a dragon's head whose mouth is the fire
    k.box((5.6, 3.0, 3.6), (0, 2.0, 0), paint=UKD, taper=0.85); k.box((2.8, 0.6, 1.9), (0, 0.5, 0.5), paint=LAVA); k.box((3.4, 0.9, 0.5), (0, 0.3, 0), paint=UKI); k.box((3.4, 1.6, 0.8), (0, 0.1, 2.5), paint=UKI, taper=0.8); [k.cyl(0.17, 0.0, 0.9, (-1.2 + i * 0.6, -0.3, 2.5), rot=(180, 0, 0), n=5, paint=BONE) for i in range(5)]; [k.ball(0.22, (s * 0.9, -0.55, 3.1), paint=FIRE2) for s in (-1, 1)]
    [horn(k, [(s * 1.4, 0.8, 3.2), (s * 2.7, 1.2, 4.2), (s * 2.6, 1.6, 5.8)], 0.42, UKI) for s in (-1, 1)]; k.cyl(1.0, 0.7, 2.4, (0, 2.4, 3.5), n=8, paint=UKD); k.lamp(0, -1, 11, '#ff7a30')
    for s in (-1, 1): k.box((1.2, 0.5, 0.45), (s * 3.2, -1.6, 0.7), paint=UKI); k.cyl(0.45, 0.4, 0.7, (s * 3.2, -1.6, 0), n=8, paint=UKW); k.rack(s * 4.4, 1.0, UKW, rot=-90 * s); k.crate(s * 4.2, -2.4, 0.8)
    k.box((1.2, 3.2, 0.3), (0, -2.0, 0), paint=UKD); k.box((0.8, 3.0, 0.1), (0, -2.0, 0.28), paint=LAVA)
@model
def utk_pens(k):   # proto-drakes' stalls, chains and a drake's skull over them
    for x in (-3.6, 0, 3.6): k.cage(x, 1.8, 3.1, 3.2, 2.8, UKI, open_=x == 0); k.box((2.4, 2.4, 0.08), (x, 1.8, 0), paint=STRAW); prow(k, x, 0.2, 3.4, 0, s=0.55)
    k.chain((0, 0.6, 2.7), (0.8, -1.6, 0.1)); k.bones(9, 1.2, 0.6, -1.9, 0.4); k.ribs(-3.0, -1.6, 2.2, 1.1, rot=70); k.box((1.8, 0.9, 0.45), (3.4, -1.7, 0), paint=UKW); k.ball(0.35, (3.4, -1.7, 0.5), scale=(1.8, 1, 0.6), paint=MEAT); k.brazier(-5.6, -0.6, UKI)
@model
def utk_frosttomb(k):   # Keleseth's hall: his seat, and those he left standing in the ice
    k.dais(6, 4, 0.8, 0, 1.6, UKD, 2); k.throne(0, 2.2, UKW, UKI, UKC, 1.2, 3.6, z=0.8); [prow(k, s * 2.0, 3.0, 4.2, 0, s=0.7, eye=ICEG) for s in (-1, 1)]
    for x, y, r in ((-3.6, -0.6, 10), (3.8, -0.2, -15), (2.2, -2.6, 25)): k.crystal(x, y, 3.0, 0.9, ICE, rot=r); k.cluster(x, y, 0.7, ICE, 5, ICEG); k.box((0.5, 0.4, 1.7), (x, y - 0.5, 0.3), paint=UKD, taper=0.7)
    k.lamp(0, 0, 9, '#90c8ff')
@model
def utk_banquet(k):
    k.table(0, 0, 8.4, 1.8, UKW, h=1.0); [k.bench(0, s * 1.6, 7.6, UKW) for s in (-1, 1)]; k.box((8.2, 0.7, 0.03), (0, 0, 1.0), paint=UKR)
    for i in range(6): x = -3.4 + i * 1.36; k.cyl(0.26, 0.28, 0.05, (x, 0.4 - 0.8 * (i % 2), 1.03), n=8, paint=UKI); horn(k, [(x + 0.4, 0.3, 1.1), (x + 0.6, 0.3, 1.3), (x + 0.9, 0.3, 1.35)], 0.11, BONE)
    k.ball(0.55, (0, 0, 1.25), scale=(1.6, 1, 0.8), paint=MEAT); [k.barrel(-4.9, -0.8 + i * 0.95, side=True, rot=90) for i in range(3)]; k.barrel(-4.9, 0.1, side=True, rot=90, z=0.85); k.brazier(4.9, 1.8, UKI); k.brazier(4.9, -1.8, UKI)
@model
def utk_throne(k):   # Skarvald and Dalronn's: a high seat, a war drum, hung shields
    k.dais(8, 5, 1.0, 0, 1.4, UKD, 3); k.throne(0, 2.0, UKW, UKI, UKR, 1.4, 4.2, z=1.0); [prow(k, s * 2.6, 2.8, 5.0, 14 * s, s=1.0) for s in (-1, 1)]; [k.brazier(s * 3.2, 0.2, UKI, z=0.35) for s in (-1, 1)]; carpet(k, 2.0, 4.4, UKR, UKC, 0, -2.6)
    [drum(k, s * 4.8, -1.4, 0.8, 1.2, UKW) for s in (-1, 1)]; [(k.box((0.25, 0.25, 3.4), (s * 4.6, 2.6, 0), paint=UKW), shield(k, s * 4.6, 2.4, 2.6, 0.7, UKC, UKI)) for s in (-1, 1)]
@model
def utk_dragongate(k):   # where Ingvar stands: a stone dragon's skull over an altar of blood, open to the sky
    k.dais(9, 9, 0.5, p=UKD, n=2, round_=12); ring(k, 3.2, 0.53, 0.12, G('#ff5a30', 0.5)); [slab(k, x, y, 1.3, 3.8, UK, G('#ff6a30', 0.6), rot=r + 90) for x, y, r in around(6, 5.0, 0.0) if y > -3]
    k.box((3.4, 1.4, 1.1), (0, 1.8, 0.5), paint=UK); k.box((2.6, 0.9, 0.06), (0, 1.8, 1.6), paint=RED); k.skull(0, 3.4, 1.7, 3.4, horns=True); [horn(k, [(s * 1.6, 3.4, 0.4), (s * 3.2, 3.2, 2.8), (s * 2.8, 2.6, 5.2)], 0.5, UKW, 7) for s in (-1, 1)]; k.lamp(0, 0, 10, '#ff8050')
@model
def utp_ruin(k):   # Svala's court, thrown down by the frost
    for x, y, h, b in ((-3.6, 1.6, 2.4, True), (3.6, 1.8, 4.2, False), (-3.4, -2.0, 1.2, True)): k.col(x, y, h, 0.6, UP, UPD, broken=b)
    k.fallen(-0.4, -1.4, 4.2, 0.55, UP, 24); k.rubble(12, 2.0, 4.2, UPD); slab(k, 0, 2.4, 2.0, 4.6, UP, ICEG, lean=-6, marks=4); k.cluster(1.6, 2.6, 1.0, ICE, 6, ICEG); k.rock(1.2, (-1.8, 2.6, 0), paint=SNOW, scale=(1.5, 1, 0.4)); k.lamp(0, 1, 8, '#90c8ff')
@model
def utp_altar(k):   # the ritual of Svala Sorrowgrave: a block under hanging swords
    k.dais(8, 6, 0.6, p=UPD, n=2); k.box((3.2, 1.5, 0.9), (0, 0.6, 0.6), paint=UP); k.box((3.4, 1.7, 0.16), (0, 0.6, 1.5), paint=UPG); k.box((1.6, 0.7, 0.03), (0.2, 0.6, 1.66), paint=RED); k.arch(0, 2.4, 4.2, 4.2, UP, UPD, 0.8)
    for x in (-1.0, 0, 1.0): k.box((0.26, 0.09, 1.9), (x, 1.3, 2.7 + abs(x) * 0.3), paint=STEEL, taper=1.6); k.box((0.8, 0.14, 0.14), (x, 1.3, 4.5 + abs(x) * 0.3), paint=UPG)
    [k.brazier(s * 3.2, -1.4, UPG, fire=ICEG, fire2=FROST, colour='#90c8ff', z=0.3) for s in (-1, 1)]; k.lamp(0, 0, 8, '#a0c0ff')
@model
def utp_trophies(k):   # Gortok's: beasts' heads and what he keeps under glass
    k.box((9.0, 0.7, 4.2), (0, 2.8, 0), paint=UPD)
    for i, x in enumerate((-3.2, 0, 3.2)): k.box((1.5, 0.2, 1.7), (x, 2.3, 2.0), paint=UKW); k.skull(x, 1.8, 2.2, 1.9, horns=True, p=(FUR, BONE, FUR)[i])
    for x, f in ((-3.4, 0), (3.4, 1)): k.dais(2.4, 2.0, 0.7, x, -0.6, UP); k.tube([(x, 0.0, 0.7), (x, -0.2, 1.8), (x, -0.8, 2.6)], [0.75, 0.7, 0.35], FUR, n=8); k.ball(0.45, (x, -1.1, 2.7), paint=FUR); [horn(k, [(x + s * 0.3, -1.1, 2.9), (x + s * 0.9, -1.0, 3.2), (x + s * 0.9, -1.4, 3.7)], 0.13, BONE) for s in (-1, 1)]
    k.box((3.4, 2.4, 0.1), (0, -0.8, 0), paint=FUR, jitter=0.1); k.rack(0, 1.4, UKW)
@model
def utp_ballista(k):   # Skadi's run: harpoon launchers trained on the sky
    for x in (-3.4, 3.4):
        k.box((1.8, 1.8, 0.7), (x, 0.6, 0), paint=UPD); k.box((0.5, 0.5, 1.2), (x, 0.6, 0.6), paint=UKW); m = k.mark(); k.box((0.4, 3.4, 0.35), paint=UKW); k.tube([(-1.8, 0.4, 0.2), (-1.1, -0.9, 0.2), (0, -1.4, 0.2), (1.1, -0.9, 0.2), (1.8, 0.4, 0.2)], [0.08, 0.16, 0.2, 0.16, 0.08], UPG, n=5); k.tube([(-1.8, 0.4, 0.25), (0, 1.3, 0.35), (1.8, 0.4, 0.25)], 0.04, ROPE, n=4); k.cyl(0.08, 0.08, 3.6, (0, 1.2, 0.45), rot=(90, 0, 0), n=6, paint=UKW); k.cyl(0.26, 0.0, 0.9, (0, -2.4, 0.45), rot=(90, 0, 0), n=4, paint=STEEL); k.group(m, (x, 0.6, 1.8), (-24, 0, 0))
    [k.box((0.14, 0.14, 2.8), (-0.6 + i * 0.4, 1.6, 0), rot=(-8, 0, 0), paint=UKW) for i in range(4)]; [k.cyl(0.16, 0.0, 0.5, (-0.6 + i * 0.4, 1.22, 2.7), n=4, paint=STEEL) for i in range(4)]; k.crate(0, -0.8); k.banner(-5.4, 1.0, 4.2, 1.4, UKC, pole=UKW, mark=UPG, torn=True)
@model
def utp_hoard(k):
    for x, y, r, h in ((0, 1.6, 2.2, 0.7), (-2.8, 0.4, 1.5, 0.5), (2.9, 0.6, 1.7, 0.55)): k.ball(r, (x, y, 0), scale=(1.2, 1, h), paint=GOLD, sub=2)
    k.chest(-1.0, -1.4, open_=True, rot=12); k.chest(1.6, -1.6, rot=-20); k.urn(3.9, -1.0, 0.9, UPG); k.urn(-4.0, -1.2, 0.8, GOLD); shield(k, 0.6, 0.0, 1.1, 0.7, UKR, UPG); k.box((0.14, 0.08, 2.0), (-0.9, 0.6, 1.0), rot=(0, 24, 0), paint=STEEL)
    [k.ball(0.17, (x, y, z), paint=G(c, 0.4)) for x, y, z, c in ((-0.4, 0.0, 1.25, '#ff4040'), (1.4, 0.4, 1.25, '#40c0ff'), (2.6, -0.5, 0.75, '#40ff80'), (-2.7, -0.6, 0.6, '#c060ff'))]; k.lamp(0, -1, 7, '#ffd070')
@model
def utp_ravens(k):   # the Raven's Watch: a perch tree of iron and black birds
    k.dais(4, 4, 0.5, p=UPD, round_=8); k.tube([(0, 0, 0.4), (0.1, 0, 3.0), (-0.1, 0, 5.4)], [0.3, 0.2, 0.08], UKI, n=6)
    for i in range(6):
        a = i * 1.05; z = 2.2 + i * 0.5; x, y = math.cos(a) * 1.6, math.sin(a) * 1.6; k.tube([(0, 0, z - 0.3), (x, y, z)], [0.1, 0.05], UKI, n=5); B_ = P('#16161e', top='#3a3c4e'); k.ball(0.26, (x, y, z + 0.26), scale=(1, 1.5, 0.9), paint=B_); k.ball(0.15, (x, y - 0.34, z + 0.48), paint=B_); k.cyl(0.07, 0.0, 0.22, (x, y - 0.48, z + 0.46), rot=(90, 0, 0), n=4, paint=UPG); k.cyl(0.14, 0.05, 0.6, (x, y + 0.3, z + 0.2), rot=(-105, 0, 0), n=4, paint=B_)
    [slab(k, s * 3.2, 0.6, 1.2, 3.0, UP, ICEG, rot=-12 * s) for s in (-1, 1)]; k.bones(4, 0.6, 1.6, -2, 0.2)
@model
def utp_ships(k):   # Ymiron's seat between the burial boats of four kings
    k.dais(6.4, 4.6, 1.0, 0, 2.0, UPD, 3); k.throne(0, 2.8, UPG, UPD, UKC, 1.4, 4.4, z=1.0); [horn(k, [(s * 1.4, 3.4, 1), (s * 3.0, 3.2, 3.2), (s * 2.6, 2.8, 5.8)], 0.42, UKW, 7) for s in (-1, 1)]; carpet(k, 1.8, 4.6, UKC, UPG, 0, -2.4)
    for s in (-1, 1):
        for y in (1.4, -2.4):
            def boat(): k.tube([(0, -2.0, 1.7), (0, -1.5, 0.5), (0, 0, 0.3), (0, 1.5, 0.5), (0, 2.0, 1.7)], [0.1, 0.42, 0.6, 0.42, 0.1], UKW, n=7); k.box((0.9, 2.4, 0.1), (0, 0, 0.75), paint=FUR); k.box((0.42, 1.7, 0.34), (0, 0, 0.8), paint=UPG); shield(k, 0, -0.1, 1.3, 0.36, UKR, UPG)
            at(k, s * 4.6, y, 0, boat)
        k.brazier(s * 3.0, -4.2, UPG)

# ==== The Nexus: a cave of blue ice grown over with crystal, the blue flight's silver and violet laid down in it ====
NX = P('#4a78a8', top='#a8d8f4', blotch=0.4, var='#345a90', freq=0.6); NXD = P('#24446c', top='#4a7aa8', blotch=0.35); NXS = P('#5a6284', top='#a2acd0', up=0.4); NXG = P('#8a7440', top='#d8bc70', up=0.4); NXV = G('#b060ff', 0.55, '#7a40c0'); NXB = G('#5ab8ff', 0.6, '#3a80d0'); NXP = G('#ff70e0', 0.5, '#b050b0')
def orb(k, x, y, z, r, p, rings=2, m=None): k.ball(r, (x, y, z), paint=p, sub=2); [k.tube([(x + math.cos(i / 16 * 6.2832) * r * (1.5 + 0.35 * j), y + math.sin(i / 16 * 6.2832) * r * (1.5 + 0.35 * j) * math.cos(0.6 - j * 1.5), z + math.sin(i / 16 * 6.2832) * r * (1.5 + 0.35 * j) * math.sin(0.6 - j * 1.5)) for i in range(17)], r * 0.09, m or NXG, n=4) for j in range(rings)]
reg('nex', rock_a=lambda k: (k.heap(NX, 2.4, 3.2), k.crystal(0.4, -1.4, 2.2, 0.5, ICE, 12, 20)), rock_b=lambda k: (k.heap(NX, 2.3, 2.6, 6), k.cluster(0.8, -1.8, 1.0, ICE, 5, NXB), k.rock(1.3, (0, 0, 1.8), paint=SNOW, scale=(1.3, 1.2, 0.5))), rock_c=lambda k: (k.heap(NXD, 2.4, 3.0), k.cluster(-0.6, -1.9, 0.9, NXV, 4)),
    floor=lambda k: k.floor('plain', F('#5c86ac', 0.2)), torch=lambda k: (k.box((0.6, 0.6, 0.4), paint=NXS), k.crystal(0, 0, 1.5, 0.28, NXB, z=0.3), k.lamp(0, 0, 6, '#80c0ff')), shards=lambda k: k.cluster(0, 0, 0.9, ICE, 5, NXB), drift=lambda k: snowbank(k), books=lambda k: (k.shelf(0, 0, 1.8, 2.0, NXS)), sprouts=lambda k: [k.crystal(x, y, h, 0.13, NXP, l, r) for x, y, h, l, r in ((0, 0, 1.1, 0, 0), (0.4, 0.2, 0.8, 18, 40), (-0.4, 0.1, 0.7, 20, 200), (0.1, -0.4, 0.6, 24, 280))], pedestal=lambda k: (k.cyl(0.5, 0.36, 1.1, n=8, paint=NXS), orb(k, 0, 0, 1.6, 0.28, NXV)))
@model
def nex_stasis(k):   # soldiers of the Horde and the Alliance, frozen as they fought
    k.dais(9, 9, 0.2, p=NXS, round_=14); ring(k, 4.0, 0.24, 0.12, NXB)
    for i, (x, y, r) in enumerate(around(6, 2.9, 0.3)): c = (UKR, UKC)[i % 2]; k.crystal(x, y, 3.2, 0.85, ICE, 3, i * 50); k.box((0.62, 0.4, 0.9), (x * 1.24, y * 1.24, 1.0), rot=(0, 0, r + 90), paint=c); k.ball(0.24, (x * 1.24, y * 1.24, 2.15), paint=STEEL); k.box((0.45, 0.36, 0.9), (x * 1.24, y * 1.24, 0.2), rot=(0, 0, r + 90), paint=IRON)
    orb(k, 0, 0, 2.4, 0.6, NXB); k.lamp(0, 0, 9, '#80c8ff')
@model
def nex_orrery(k):   # Telestra's: three circles for the three of her, fire, frost and arcane
    k.dais(6, 6, 0.4, p=NXS, n=2, round_=12); orb(k, 0, 0, 2.6, 0.75, NXV, 3); k.cyl(0.5, 0.3, 1.5, (0, 0, 0.4), n=8, paint=NXS)
    for (x, y, r), g, c in zip(around(3, 4.2, 1.57), (FIRE, NXB, NXV), ('#ff8a40', '#70c0ff', '#b070ff')): k.disc(1.3, (x, y, 0.04), paint=NXS, n=14); ring(k, 1.1, 0.08, 0.1, g, x, y); star(k, 0.95, 0.08, 0.05, g, 5, x, y); k.lamp(x, y, 5, c)
@model
def nex_books(k): [k.shelf(x, 2.4, 2.4, 3.6, NXS, rows=5) for x in (-3.7, -1.25, 1.25, 3.7)]; [k.shelf(s * 4.6, 0.3, 2.4, 2.8, NXS, rot=-90 * s) for s in (-1, 1)]; k.table(0, 0, 3.0, 1.4, NXS); k.box((0.9, 0.6, 0.08), (0, 0, 0.88), rot=(0, 0, 10), paint=PAPER); k.box((0.4, 0.5, 0.18), (-0.9, 0.1, 0.88), paint=UKR); orb(k, 1.0, 0, 1.35, 0.22, NXB); k.chair(0, -1.3, NXS, 180); [k.box((0.45, 0.6, 0.14), (x, y, 0), rot=(0, 0, x * 40), paint=c) for x, y, c in ((2.4, -1.4, UKC), (2.7, -1.1, UKR), (-2.6, -1.6, UKC))]; k.lamp(0, 0, 7, '#a0a8ff')
@model
def nex_rift(k):   # Anomalus's tear in the air, crystals drawn toward it
    k.ball(1.5, (0, 0.4, 3.0), scale=(0.75, 0.2, 1.7), paint=NXV, sub=2); k.ball(0.95, (0, 0.05, 3.0), scale=(0.6, 0.16, 1.6), paint=G('#ffd0ff', 0.7), sub=2); [k.crystal(x, y, h, 0.4, NXV if i % 2 else ICE, 22, r + 180) for i, ((x, y, r), h) in enumerate(zip(around(9, 3.6), (2.6, 1.8, 3.0, 2.0, 2.4, 1.6, 2.8, 1.9, 2.2)))]
    [k.rock(0.32, (math.cos(a) * 2.2, 0.4 + math.sin(a) * 0.5, 3 + math.sin(a * 2.1) * 1.9), paint=NXD) for a in (0.2, 1.1, 2.3, 3.3, 4.4, 5.5)]; k.lamp(0, 0, 10, '#c080ff')
@model
def nex_crystaltree(k):   # the Singing Grove: trees all of crystal
    for x, y, h, g in ((0, 0.6, 5.4, NXP), (-3.6, -0.6, 3.8, NXB), (3.4, -0.2, 4.2, NXB)):
        k.tube([(x, y, 0), (x + 0.2, y, h * 0.5), (x - 0.1, y, h * 0.8)], [0.45, 0.28, 0.14], ICE, n=6)
        for i in range(8): a = i * 2.4; z = h * (0.45 + 0.05 * i); q = h * 0.26 * (1.2 - i * 0.07); m = k.mark(); k.cyl(0.2, 0.0, q * 1.4, (0, 0, q * 0.4), n=5, paint=g); k.cyl(0.05, 0.2, q * 0.45, n=5, paint=g); k.group(m, (x, y, z), (0, 48 - i * 3, math.degrees(a)))
        k.lamp(x, y, 5, '#ffa0f0' if g is NXP else '#80c8ff')
    k.cluster(1.8, -2.4, 0.8, NXP, 5); k.cluster(-1.6, 2.2, 0.7, NXB, 5)
@model
def nex_spikes(k): [k.crystal(x, y, 1.6 + (i * 7 % 5) * 0.55, 0.42, (ICE, NXV, NXB)[i % 3], 14, r) for i, (x, y, r) in enumerate(around(11, 4.4))]; [k.crystal(x, y, 1.4 + i % 3 * 0.5, 0.3, NXB, 18, r) for i, (x, y, r) in enumerate(around(5, 1.4, 0.4))]; k.rock(1.5, (0, 0, 0), paint=NXD, scale=(1.2, 1, 0.6)); k.cluster(0, 0, 1.5, NXV, 7, ICE); k.lamp(0, 0, 9, '#a090ff')
@model
def nex_axis(k):   # Keristrasza's prison: a ring of three spheres' plinths about a great wall of ice
    k.dais(11, 11, 0.6, p=NXS, n=2, round_=18); ring(k, 4.3, 0.63, 0.16, NXB); ring(k, 3.4, 0.63, 0.08, NXV); star(k, 3.4, 0.63, 0.07, NXB, 6)
    for i, (x, y, r) in enumerate(around(3, 5.0, 1.57)): k.cyl(0.8, 0.5, 1.6, (x, y, 0.3), n=8, paint=NXD); orb(k, x, y, 2.7, 0.55, (FIRE2, NXB, NXV)[i])
    [k.crystal(x, y, 2.6 + i % 2, 0.55, ICE, 16, r) for i, (x, y, r) in enumerate(around(8, 5.9, 0.2))]; k.lamp(0, 0, 11, '#90c0ff')

# ==== the Oculus: rings of blue-white stone hung in the sky, gold-ribbed, humming ====
OC = P('#7484a8', top='#c0cce6', blotch=0.3, var='#5a6a94'); OCD = P('#3a4670', top='#6472a0', blotch=0.3); OCB = P('#22488c', top='#3a6cc0', soft=True)
def ofin(k, x, y, h, rot=0, p=OCD): at(k, x, y, rot, lambda: (horn(k, [(0, 0, 0), (0, 0.7, h * 0.4), (0, 0.5, h * 0.75), (0, -0.3, h)], 0.5, p, 5), k.dia(0.5, 0, -0.32, h * 0.32, NXB)))
reg('ocu', wall_a=lambda k: (k.wall(OC, OCD, 3.0), buttress(k, OCD, OCD, 3.4), k.box((3.0, 0.1, 0.14), (0, -0.4, 2.1), paint=NXG), k.dia(0.7, 0, -0.42, 1.3, NXB)), wall_b=lambda k: (k.wall(OC, OCD, 3.0), buttress(k, OCD, OCD, 3.4), k.banner(0, -0.6, 2.8, 1.3, OCB, pole=NXG, mark=NXG)), wall_c=lambda k: (k.wall(OC, OCD, 3.0), buttress(k, OCD, OCD, 3.4), window(k, NXG, G('#80b8ff', 0.4)), k.lamp(0, -1.2, 5, '#90b8ff')),
    low=lambda k: (k.low(OC, OCD, 0.6), k.box((4.0, 0.2, 0.1), (0, 0, 0.82), paint=NXG)), col=lambda k: (k.cyl(0.9, 0.7, 0.5, n=8, paint=OCD), k.cyl(0.42, 0.34, 3.6, (0, 0, 0.5), n=8, paint=OC), [k.cyl(0.5, 0.5, 0.16, (0, 0, z), n=8, paint=NXG) for z in (0.9, 3.6)], orb(k, 0, 0, 4.8, 0.36, NXB)), torch=lambda k: (k.cyl(0.4, 0.25, 0.9, n=8, paint=OCD), orb(k, 0, 0, 1.45, 0.26, NXB), k.lamp(0, 0, 6, '#80b0ff')),
    fin=lambda k: ofin(k, 0, 0, 3.0), rune=lambda k: (k.disc(1.2, (0, 0, 0.03), paint=OCD, n=14), ring(k, 1.0, 0.06, 0.07, NXB), star(k, 0.9, 0.06, 0.04, NXV, 6)), books=lambda k: k.shelf(0, 0, 1.8, 2.2, OCD), crystals=lambda k: k.cluster(0, 0, 0.9, NXV, 5, ICE))
@model
def ocu_rings(k):   # a set of standing hoops you could fly a drake through
    for y, r in ((-1.6, 2.6), (1.4, 3.3)): k.tube([(math.cos(i / 24 * 6.2832) * r, y, r + 0.3 + math.sin(i / 24 * 6.2832) * r) for i in range(25)], 0.28, OC, n=5); k.tube([(math.cos(i / 24 * 6.2832) * r * 0.88, y, r + 0.3 + math.sin(i / 24 * 6.2832) * r * 0.88) for i in range(25)], 0.08, NXB, n=4); k.box((2.4, 1.2, 0.7), (0, y, 0), paint=OCD); [k.dia(0.7, math.cos(a) * r, y - 0.3, r + 0.3 + math.sin(a) * r, NXG) for a in (0, 1.57, 3.14)]
    k.lamp(0, 0, 8, '#80b0ff')
@model
def ocu_cages(k):   # Drakos's cages, three drakes let out of them
    k.dais(10, 10, 0.4, p=OCD, n=2, round_=14); ring(k, 3.0, 0.43, 0.12, NXV)
    for x, y, r in around(3, 3.9, 1.57): m = k.mark(); [horn(k, [(c * 1.3, s * 1.3, 0), (c * 1.7, s * 1.7, 1.6), (c * 0.9, s * 0.9, 3.2), (0, 0, 3.8)], 0.16, NXG) for c, s, _ in around(7, 1)]; k.ball(0.35, (0, 0, 3.9), paint=NXB); k.group(m, (x, y, 0.3), (0, 0, r))
    k.lamp(0, 0, 9, '#b080ff')
def ocore(k, g, col):
    k.dais(6, 6, 0.6, p=OC, n=2, round_=12); [ofin(k, x, y, 4.6, r - 90) for x, y, r in around(4, 2.7, 0.785)]; k.cyl(0.9, 0.5, 1.4, (0, 0, 0.6), n=8, paint=NXG); orb(k, 0, 0, 3.4, 0.9, g, 3); k.lamp(0, 0, 9, col)
@model
def ocu_core(k): ocore(k, NXB, '#80b8ff'); [k.pipe([(x * 0.5, y * 0.5, 0.7), (x, y, 0.4), (x * 1.3, y * 1.3, 0.1)], 0.16, NXG, OCD) for x, y, _ in around(4, 3.6)]
@model
def ocu_orrery(k): k.dais(6, 6, 0.3, p=OCD, round_=14); [ring(k, r, 1.6 + i * 0.25, 0.09, NXG) for i, r in enumerate((1.4, 2.2, 3.0))]; k.cyl(0.4, 0.25, 1.6, (0, 0, 0.3), n=8, paint=OC); k.ball(0.7, (0, 0, 2.3), paint=FIRE2, sub=2); [k.ball(s, (math.cos(a) * r, math.sin(a) * r, 1.7 + i * 0.25), paint=p, sub=2) for i, (r, a, s, p) in enumerate(((1.4, 0.6, 0.24, NXV), (2.2, 2.7, 0.34, OCB), (3.0, 4.6, 0.42, NXB)))]; [k.box((0.2, 0.2, 1.8), (x, y, 0.3), paint=NXG) for x, y, _ in around(3, 3.0)]; k.lamp(0, 0, 8, '#ffe0a0')
@model
def ocu_lens(k):   # Urom's: a great eyeglass on a cradle, shelves about it
    k.dais(6.4, 6.4, 0.4, p=OC, n=2, round_=12); m = k.mark(); k.cyl(0.55, 0.9, 4.2, n=10, paint=OCB); [k.cyl(q, q, 0.25, (0, 0, z), n=10, paint=NXG) for z, q in ((0, 0.66), (2.0, 0.82), (4.0, 1.0))]; k.cyl(0.8, 0.8, 0.1, (0, 0, 4.22), n=10, paint=NXB); k.group(m, (0, 1.4, 1.6), (48, 0, 0)); [k.box((0.3, 0.5, 2.4), (s * 0.95, 0.2, 0.3), paint=NXG) for s in (-1, 1)]
    [k.shelf(s * 4.2, 0.6, 2.2, 2.8, OCD, rot=-90 * s) for s in (-1, 1)]; k.table(0, -2.4, 2.4, 1.0, OCD); k.box((0.9, 0.6, 0.06), (0, -2.4, 0.86), paint=PAPER); k.lamp(0, 0, 7, '#90b0ff')
@model
def ocu_eye(k):   # the Eye at the top, turning in its rings
    k.dais(12, 12, 0.9, p=OC, n=3, round_=18); ring(k, 5.0, 0.4, 0.14, NXB); [ofin(k, x, y, 6.2, r - 90) for x, y, r in around(6, 5.0, 0.52)]; ring(k, 3.6, 0.95, 0.12, NXG); star(k, 3.4, 0.95, 0.08, NXV, 6); k.lamp(0, 0, 12, '#90b8ff')

# ==== Azjol-Nerub: blue-black rock hung with web, the nerubians' gilded green-lit stone left in it ====
AZ = P('#34485c', top='#5e7a90', blotch=0.45, var='#2a3450', freq=0.6); AZD = P('#1c2836', top='#364a5c', blotch=0.35); AZG = P('#7a5e30', top='#c49a54', up=0.4, var='#46603c'); AZL = G('#40e0b0', 0.5, '#2a9080'); AZB = G('#50a0ff', 0.5, '#3a70c0')
AK = P('#3e5450', top='#6a8a80', blotch=0.4, var='#2e4048', freq=0.7); AKD = P('#22302e', top='#40544e', blotch=0.3)
def spire(k, x, y, h, p=AZD, g=AZL, m=AZG, rot=0, s=1.0):   # their obelisk: waisted, horned at the top, an eye-shaped light
    def f(): k.cyl(0.9 * s, 0.55 * s, h * 0.45, n=6, paint=p); k.cyl(0.55 * s, 0.8 * s, h * 0.3, (0, 0, h * 0.45), n=6, paint=p); k.cyl(0.8 * s, 0.1 * s, h * 0.25, (0, 0, h * 0.75), n=6, paint=p); k.cyl(0.66 * s, 0.66 * s, 0.16, (0, 0, h * 0.43), n=6, paint=m); k.dia(0.7 * s, 0, -0.72 * s, h * 0.62, g, 0.16); [horn(k, [(q * 0.5 * s, 0, h * 0.72), (q * 1.2 * s, 0, h * 0.84), (q * 0.9 * s, 0, h * 1.02)], 0.17 * s, m) for q in (-1, 1)]
    at(k, x, y, rot, f)
def scarabseal(k, x, y, z, s, p, g, rot=(0, 0, 0)): m = k.mark(); k.ball(0.7, (0, 0, 0), scale=(0.9, 0.3, 1.1), paint=p); k.ball(0.4, (0, 0, 0.85), scale=(1, 0.35, 0.8), paint=p); k.dia(0.5, 0, -0.24, 0.1, g, 0.1); [k.tube([(q * 0.5, 0, 0.4 - i * 0.45), (q * 1.1, 0, 0.7 - i * 0.55), (q * 1.4, 0, 0.2 - i * 0.6)], [0.1, 0.08, 0.02], p, n=4) for q in (-1, 1) for i in range(3)]; k.group(m, (x, y, z), rot, s)
def nestball(k, x, y, r, z=0): k.ball(r, (x, y, z), scale=(1, 1, 0.8), paint=WEB, sub=2)
reg('azn', rock_a=lambda k: (k.heap(AZ, 2.4, 3.4), k.cyl(0.7, 0.05, 3.6, (0.5, 0.3, 0.6), n=7, paint=AZ, jitter=0.2, rings=3)), rock_b=lambda k: (k.heap(AZ, 2.3, 2.8, 6), k.web((-1.8, -1.9, 0.2), (1.8, -2.0, 0.3), (0, -1.0, 3.2), 5)), rock_c=lambda k: (k.heap(AZD, 2.4, 3.0), k.shroom(1.2, -2.0, 0.9, 0.4, AZB), k.shroom(0.7, -2.3, 0.5, 0.26, AZB)), floor=lambda k: k.floor('plain', F('#3c4e60', 0.2)),
    torch=lambda k: (spire(k, 0, 0, 1.7, s=0.42), k.lamp(0, 0, 6, '#60e8c0')), web=lambda k: (k.web((-1.6, 0, 0), (1.6, 0, 0), (0, 0.4, 2.6), 5), k.cocoon(0.4, 0.2, 1.3)), eggs=lambda k: k.eggs(5, 0.9, EGN), shrooms=lambda k: [k.shroom(x, y, h, r, AZB) for x, y, h, r in ((0, 0, 1.2, 0.5), (0.7, 0.3, 0.8, 0.34), (-0.5, 0.4, 0.6, 0.28))], stalag=lambda k: (k.cyl(0.7, 0.05, 2.4, n=7, paint=AZ, jitter=0.2, rings=3), k.cyl(0.4, 0.04, 1.3, (0.8, 0.3, 0), n=6, paint=AZ, jitter=0.2)), spire=lambda k: spire(k, 0, 0, 3.2, s=0.8))
@model
def azn_gate(k):   # the Gatewatcher's: two spires and a web spun between them
    spire(k, -3.6, 0.4, 6.0, s=1.3); spire(k, 3.6, 0.4, 6.0, s=1.3); k.box((8.0, 1.4, 0.4), (0, 0.4, 0), paint=AZD); k.web((-2.8, 0.4, 0.4), (2.8, 0.4, 0.4), (0, 0.4, 4.6), 7); scarabseal(k, 0, 0.3, 5.4, 1.1, AZG, AZL); k.tube([(-3.4, 0.4, 5.0), (0, 0.4, 6.4), (3.4, 0.4, 5.0)], [0.35, 0.3, 0.35], AZD, n=6); [k.cocoon(s * 2.0, -1.6, 1.6) for s in (-1, 1)]; k.lamp(0, -1, 9, '#60e8c0')
@model
def azn_pillars(k): [spire(k, x, y, h, rot=q, s=1.1) for x, y, h, q in ((-3.4, 1.6, 5.2, 10), (3.4, 1.6, 5.2, -10), (-3.6, -2.0, 3.2, 20))]; k.fallen(1.8, -1.8, 3.4, 0.6, AZD, 20, 6); k.rubble(8, 1.4, 3.6, AZD); k.dais(4, 3, 0.4, 0, 1.4, AZD, 1); scarabseal(k, 0, 1.4, 1.2, 0.9, AZG, AZL, (-20, 0, 0)); k.lamp(0, 0, 8, '#60e8c0')
@model
def azn_cocoons(k): [k.cocoon(x, y, h, 0, r, l) for x, y, h, r, l in ((-3.2, 0.6, 2.2, 0.55, 5), (-1.6, 1.6, 1.8, 0.48, -4), (0.4, 0.8, 2.6, 0.62, 0), (2.2, 1.8, 1.9, 0.5, 6), (3.4, 0.2, 2.2, 0.55, -6), (-0.6, -1.4, 1.6, 0.44, 8))]; k.web((-4.4, 2.4, 0), (4.4, 2.4, 0), (0, 2.8, 4.8), 8); k.web((-4.4, 2.4, 0), (-3.0, -2.0, 0), (-3.8, 1.2, 3.6), 5); k.bones(6, 0.9, 2, -1.8, 0.3); k.lamp(0, -0.5, 7, '#90b0ff')
@model
def azn_eggs(k): k.rock(2.4, (0, 0.6, 0), paint=AZD, scale=(1.5, 1.1, 0.35)); k.eggs(14, 3.0, WEB, 0, 0.2, (0.45, 0.85), spots=None); [spire(k, s * 4.4, 1.4, 3.6, s=0.9) for s in (-1, 1)]; k.web((-3.8, 2.6, 0.2), (3.8, 2.6, 0.2), (0, 2.8, 3.6), 7); k.lamp(0, 0, 8, '#80c0ff')
@model
def azn_greatweb(k):   # Hadronox's: a web you could lose a house in, and what's left of her meals
    P_ = around(8, 5.4, 0.39); [(k.rock(1.0, (x, y, 0), paint=AZ, scale=(1, 1, 1.7)), k.tube([(x, y, 2.0), (0, 0, 0.35)], [0.09, 0.06], WEB, n=4)) for x, y, _ in P_]
    for q, z in ((0.3, 0.65), (0.55, 1.1), (0.8, 1.6)): k.tube([(x * q, y * q, z) for x, y, _ in P_ + P_[:1]], 0.05, WEB, n=4)
    k.cocoon(2.2, 1.0, 1.6); k.cocoon(-2.0, 1.8, 1.8); k.cocoon(-1.2, -2.6, 1.4); k.bones(10, 1.4, 0.8, -1.2, 0.4); k.lamp(0, 0, 9, '#a0b8ff')
@model
def azn_gilded(k):   # the gate to the king's court
    k.box((9.0, 1.6, 0.6), (0, 0.8, 0), paint=AZD); [(k.box((2.0, 1.6, 5.4), (s * 3.4, 1.0, 0.4), paint=AZD, taper=0.75), k.box((1.4, 0.2, 3.6), (s * 3.3, 0.16, 1.0), paint=AZG), k.dia(0.9, s * 3.3, 0.0, 2.8, AZL, 0.14)) for s in (-1, 1)]; k.tube([(-3.4, 1.0, 5.6), (-1.6, 1.0, 6.8), (0, 1.0, 7.1), (1.6, 1.0, 6.8), (3.4, 1.0, 5.6)], [0.55, 0.45, 0.4, 0.45, 0.55], AZG, n=6); scarabseal(k, 0, 0.7, 6.0, 1.5, AZG, AZL); [horn(k, [(s * 4.0, 1.0, 5.4), (s * 5.4, 0.9, 6.4), (s * 5.0, 0.7, 8.2)], 0.42, AZG) for s in (-1, 1)]; k.lamp(0, -1, 10, '#60e8c0')
@model
def azn_throne(k):   # Anub'arak's: a great scarab laid in the floor, spires round, the wall's green light
    k.dais(10, 10, 0.5, p=AZD, n=2, round_=12); k.disc(3.8, (0, 0, 0.53), paint=F('#2c5a58'), n=20); scarabseal(k, 0, -0.2, 0.55, 2.1, AZG, AZL, (-90, 0, 0)); ring(k, 4.0, 0.56, 0.12, AZL); [spire(k, x, y, 6.4, s=1.25, rot=r + 90) for x, y, r in around(5, 5.4, 0.31)]; k.lamp(0, 0, 11, '#50f0b0')

# ---- Ahn'kahet: the old kingdom, green-grey, the twilight's violet come into it ----
AKW = lambda k: (k.wall(AK, AKD, 3.2), [k.cyl(0.5, 0.3, 3.4, (s * 1.8, -0.35, 0), n=6, paint=AKD) for s in (-1, 1)], k.box((3.0, 0.1, 0.5), (0, -0.4, 2.5), paint=AZG)); TW = P('#3a1e50', top='#5e3480', soft=True)
reg('ahk', wall_a=lambda k: (AKW(k), k.dia(0.6, 0, -0.42, 1.4, AZL)), wall_b=lambda k: (AKW(k), scarabseal(k, 0, -0.45, 1.3, 0.75, AZG, AZL)), wall_c=lambda k: (AKW(k), k.web((-1.8, -0.5, 3.1), (1.6, -0.5, 3.1), (-1.4, -1.0, 0.2), 6), k.cocoon(1.0, -0.9, 1.4)), low=lambda k: (k.low(AK, AKD, 0.7), k.box((3.4, 0.1, 0.16), (0, -0.33, 0.35), paint=AZG)), col=lambda k: spire(k, 0, 0, 5.0, AKD, AZL, s=0.85), torch=lambda k: (spire(k, 0, 0, 1.7, AKD, s=0.42), k.lamp(0, 0, 6, '#60e8c0')),
    eggs=lambda k: k.eggs(5, 0.9, EGN), web=lambda k: (k.web((-1.6, 0, 0), (1.6, 0, 0), (0, 0.4, 2.6), 5), k.cocoon(0.4, 0.2, 1.3)), shrooms=lambda k: [k.shroom(x, y, h, r, NXV) for x, y, h, r in ((0, 0, 1.3, 0.55), (0.7, 0.3, 0.8, 0.34), (-0.5, 0.4, 0.6, 0.28))], coffin=lambda k: k.tomb(0, 0, AK, AKD, s=0.8), twilight=lambda k: k.banner(0, 0, 3.0, 1.2, TW, pole=IRON, mark=NXV, torn=True), tentacle=lambda k: tent_(k, 0, 0, 2.2, 0.3), bones=lambda k: k.bones(7, 0.9, h=0.35))
OLD = P('#5a3e5e', top='#8a6a88', smooth=True, blotch=0.4, var='#3e4a56')
def tent_(k, x, y, h, r, lean=1, p=OLD): horn(k, [(x, y, -0.1), (x + 0.12 * h * lean, y, h * 0.35), (x - 0.1 * h * lean, y - 0.1 * h, h * 0.7), (x + 0.2 * h * lean, y - 0.2 * h, h)], r, p, 7)
@model
def ahk_kings(k): [(k.dais(1.8, 1.8, 0.9, x, 1.8, AKD), spire(k, x, 1.8, 4.6, AK, AZL, s=0.8), scarabseal(k, x, 1.0, 1.6, 0.55, AZG, AZL)) for x in (-3.6, 0, 3.6)]; [k.tomb(x, -1.4, AK, AKD, open_=x > 0, gem=AZL) for x in (-2.0, 2.0)]; [k.urn(s * 4.4, -1.6, 0.8, AZG) for s in (-1, 1)]; k.lamp(0, 0, 8, '#60e8c0')
@model
def ahk_nursery(k): k.eggs(16, 3.4, P('#8aa090', top='#d4e4c8', smooth=True), 0, 0, (0.4, 0.9)); k.rock(1.3, (0, 0.4, 0), paint=AKD, scale=(2, 1.4, 0.5)); k.web((-4.2, 2.4, 0), (4.2, 2.4, 0), (0, 2.8, 4.0), 7); [k.shroom(x, y, 1.2, 0.5, NXV) for x, y in ((-3.8, -1.8), (3.6, -2.0))]; k.lamp(0, 0, 7, '#90e0a0')
@model
def ahk_sarcophagi(k): [k.tomb(x, y, AK, AKD, rot=r, open_=o, gem=AZL) for x, y, r, o in ((-3.4, 1.0, 0, True), (0, 1.6, 0, False), (3.4, 1.0, 10, True), (-1.6, -2.0, 70, True))]; k.rubble(9, 1.2, 4.0, AKD); k.bones(8, 1.2, 1.6, -1.8, 0.4); k.pike(4.6, -1.2, 2.0); k.brazier(-4.6, -1.4, AZG, fire=AZL, fire2=GHOST, colour='#60e8c0')
@model
def ahk_orb(k):   # Prince Taldaram's: a sphere of blood held in a claw, on a round stand
    k.dais(7, 7, 1.0, p=AKD, n=3, round_=12); [horn(k, [(x, y, 0.9), (x * 1.6, y * 1.6, 2.4), (x * 0.9, y * 0.9, 4.0)], 0.32, AZG) for x, y, _ in around(5, 1.2)]; k.ball(1.05, (0, 0, 2.7), paint=G('#ff3040', 0.55), sub=2); ring(k, 2.6, 0.7, 0.1, G('#ff4050', 0.5)); [k.candles(s * 2.8, -1.4, 1.2, IRON, z=0.35) for s in (-1, 1)]; k.lamp(0, 0, 9, '#ff6070')
@model
def ahk_altar(k):   # Jedoga's: the twilight's altar in a ring of violet stones
    k.dais(8, 8, 0.6, p=AKD, n=2, round_=10); k.box((2.6, 1.3, 1.0), (0, 0.8, 0.6), paint=AK); k.box((2.0, 1.4, 0.05), (0, 0.8, 1.6), paint=TW); k.ball(0.35, (0, 0.8, 2.3), paint=NXV); [slab(k, x, y, 1.1, 3.2, AKD, NXV, rot=r + 90) for x, y, r in around(6, 4.4, 0.52)]; ring(k, 2.8, 0.63, 0.1, NXV); star(k, 2.7, 0.63, 0.06, NXV, 7); [k.banner(s * 2.4, 3.0, 4.0, 1.3, TW, pole=IRON, mark=NXV, torn=True) for s in (-1, 1)]; k.lamp(0, 0, 9, '#b070ff')
@model
def ahk_caps(k): [k.shroom(x, y, h, r, c) for x, y, h, r, c in ((0, 0.8, 4.6, 2.0, NXV), (-3.0, 0.0, 3.0, 1.3, AZB), (3.0, 0.4, 3.4, 1.4, P('#a04a22', top='#e08040', smooth=True, soft=True)), (1.6, -2.2, 1.4, 0.7, NXV), (-1.6, -2.0, 1.1, 0.55, AZB), (-4.2, -1.8, 0.8, 0.4, NXV))]; k.fern(2.8, -2.4, 0.9, AZL); k.fern(-2.8, 2.0, 1.0, AZL); k.lamp(0, -0.5, 9, '#b080ff')
@model
def ahk_whisper(k):   # Volazj's hall: an old god's eye in the floor, and its fingers
    k.dais(9, 9, 0.4, p=AKD, n=2, round_=14); k.ball(2.0, (0, 0.6, 0), scale=(1.3, 1, 0.75), paint=OLD, sub=2); k.ball(1.1, (0, -0.5, 0.9), scale=(1.2, 0.7, 0.8), paint=G('#ffb040', 0.55), sub=2); k.ball(0.45, (0, -1.15, 1.0), scale=(0.4, 0.5, 1.2), paint=BLACK)
    [tent_(k, x, y, 3.0 + i % 3 * 0.9, 0.42, 1 if x > 0 else -1) for i, (x, y, _) in enumerate(around(7, 4.0, 0.45))]; [k.ball(0.25, (x, y, 0.4), paint=G('#ff8040', 0.5)) for x, y, _ in around(5, 2.9, 1.0)]; k.lamp(0, 0, 10, '#c080ff')
