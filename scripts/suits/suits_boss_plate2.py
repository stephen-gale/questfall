# The bosses' own plate, sheets 105 to 110. (Where WoW gives several of its pieces one model in other colours, one drawing here does them all.)
from bosskit import *

def tall_boots(m, top, hi, toe_, e, sole='leather:2c1c18'):
    """WoW's great plate boots: a broad band at the knee, a point down the shin, a bent plate over the foot."""
    with bt(m, None, top, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 48), sole):
        I('-66,37 66,37', 2.4, D(top, 1.45)); Z('~-14,38 14,38 10,72 -10,72', 1.6, 6); X('boot', 47, 52, D(m, 0.7), t=5, b=2); pl('~-6,68! 6,68! 10,90 0,104! -10,90', hi, e, 7, 3); P2('~8,76! 14,66 20,76! 24,98 12,108!', D(m, 0.9), t=5, b=3); X('boot', 100, 105, D(m, 0.7), t=5, b=2); P('~-44,124! -20,112 20,112 44,124! 48,140 0,132 -48,140', D(m, 0.95), t=5, b=4); I('~-46,138 0,131 46,138', 2, e); toe(toe_, 140, 4)
def core_boots(m, e, sole):
    """Laced over with bright piping, a ring on the shin (Core Forged, Peacekeeper)."""
    with bt(m, None, e, y=(46, 55), sole=sole):
        I('-66,48 66,48', 2, D(e, 1.4)); P('~-24,54! 24,54! 12,64 0,70! -12,64', e, t=5, b=3); ring(4, 80, 6, D(e, 1.2), 3); [P(f'~{x-6},{y} {x},{y-6} {x+6},{y} {x},{y+6}', D(e, 1.2), t=5, b=2) for x, y in ((-20, 78), (30, 84))]; [ln(q, 3, e) for q in ('~0,94 14,104 34,112 60,110', '~0,122 14,112 34,122 50,140')]; l1('~-8,96 0,92 8,96', 3, D(e, 1.2)); toe(D(e, 0.9), 138, 6)
def talon_pads(m, lip, trim, claw):
    """A winged plate with three talons over the arm."""
    with pd(m, trim, 1, 3, D(m, 0.72), long=0.32, wide=0.34):
        P('~-51,-8 0,-13 51,-8! 51,6! 0,1 -51,6!', lip, t=9, b=3); I('~-50,5 0,0 50,5', 2.4, D(trim, 1.2)); [S(q, 7, 0.45, 0.4) for q in ('~-40,24 0,16 40,24', '~-38,42 0,36 38,42')]; [O2(38, y, 3, D(trim, 1.25)) for y in (14, 44)]
    for z in (0.10, 0.0, -0.10): horn(f'0.40,1.30,{z} 0.52,1.26,{z*1.5} 0.66,1.10,{z*1.9}', [0.045, 0.04, 0.003], claw, slot='shoulders', on='upperarm.l')
def notched(palm, plate, e, web=None):
    """Gauntlets with a cuff flared to a notch, a lit plate in it and ribs over the wrist (Righteous Champion, Annihilation)."""
    with gl(palm, None, D(palm, 0.9), 'black:100a0a', GCUFF, y=60):
        rim('hand', 59, 66, e, 7); pl('~8,68! 66,68! 60,90 37,98! 14,90', plate, D(e, 0.8), 6, 4); [I(q, 3, D(plate, 0.3)) for q in ('~14,72 26,78 22,88', '~60,72 48,78 52,88')]; Z('~28,70 46,70 42,88 32,88', 1.5, 4); [rim('hand', y, y + 6, e, 5 + i * 0.4) for i, y in enumerate((97, 103, 109))]; P('~10,118 37,114 64,118! 60,132 37,138 14,132', D(palm, 1.25), t=5, b=4, dome=True); [P(f'~{x-6},142 {x},139 {x+6},142 {x+5},151 {x-5},151', D(e, 1.2), t=4, b=2) for x in (2, 25, 48)]
def blessed(m, e, net, pin):
    """Curling plates over a net of cord (Divine Blessings, Renewed Hope)."""
    with gl(m, None, m, 'black:100c10', GDRUM, y=60):
        rim('hand', 59, 67, e, 7); P('~2,70! 72,70! 62,86 37,92 12,86', 'steel:2c2830', t=4, b=2, pat=('mail', 9, 'black')); [ln(q, 3.4, e) for q in ('~4,76 16,92 37,97',)] if 0 else None; [l1(q, 3.6, e) for q in ('~0,70 14,92 37,98 60,92 74,70', '~-73,82 -40,96 0,98')]; [l1(q, 1.8, pin) for q in ('~6,86 20,100 37,103 54,100 68,86',)]; rim('hand', 101, 109, e, 7); P('~8,112 37,106 66,112! 62,128 37,136 12,128', D(m, 1.2), t=6, b=4, dome=True); l1('~14,124 37,130 60,124', 1.8, pin); X('hand', 140, 145, D(m, 0.8), t=4, b=2)

RB, RV = 'cloth:a01620', 'cloth:7c74a4'
with suit('plate105', 'knight'):
    with helm(bulge=CAP(0.03, 20)):   # Ruby Helm of the Just
        helmet('cloth:5a1420', RB, slit=9, e=11); P2('~0,146! 44,134 92,128! 90,104! 44,106 0,118!', RB, t=9, b=4); P2('~8,30! 20,34 26,70 14,108! 4,100!', RV, t=8, b=3); P2('~30,44! 46,48 52,84 36,106! 28,84', RB, t=7, b=4); pl('~-9,70! 0,58 9,70! 6,96 0,106! -6,96', RV, None, 11, 3); P2('~20,196! 60,184 84,176! 92,200 60,226 28,246!', RB, t=6, b=4); [I2(q, 3, RV) for q in ('~34,204 66,192 88,184', '~34,226 60,216 84,202')]; P2('~120,130! 170,120 200,122! 200,232! 150,232 120,200', RB, t=4, b=4)
    horn('0.0,2.10,0.18 0.0,2.32,0.10 0.0,2.46,0.03', [0.08, 0.05, 0.004], RB, both=False)
    horn('0.40,1.66,0.0 0.56,1.86,-0.02 0.60,2.14,-0.02 0.50,2.42,0.0', [0.10, 0.12, 0.10, 0.02], RB, flat=0.45, sides=6); horn('0.42,1.80,0.05 0.52,2.06,0.05 0.46,2.40,0.03', [0.05, 0.055, 0.012], RV, flat=0.5, sides=5)
    with pd('cloth:98140e', 'leather:a06a30', 1, 4.4, long=0.34, wide=0.38, start=10, end=-56):   # Mantle of the Desert Crusade
        P('~-51,-6 0,-11 51,-6! 51,6! 0,1 -51,6!', 'leather:a8743a', t=9, b=3); S('~-40,26 0,18 40,26', 7, 0.35, 0.35); zig(0, 0.1, 'cloth:98140e', 3) if 0 else None
    blade('-0.14,1.24 0.12,1.24 0.09,1.36 0.02,1.52 -0.05,1.50 -0.12,1.36', 'leather:a06a30', slot='shoulders', on='upperarm.l', both=True, x=0.22)
    GR, OC = 'leather:26523a', 'leather:a07020'
    with ch(GR, OC, GR, D(GR, 0.8)):   # Silithid Carapace Chestguard: green shell, ochre ribs
        plates(['~6,24! 34,18 68,24! 80,42 64,60 30,62 8,48!'], 'leather:3c7452', None, 6, 6, dome=True); [ln(q, 5, OC) for q in ('~5,20 6,58 0,72', '~6,22 40,14 84,24 90,50 70,64 28,66 5,54', '~84,4 98,30 94,66 78,88')]; [ln(f'~3,{y-4} 24,{y+2} 44,{y-4} 74,{y+4}', 4.4, OC) for y in (78, 92, 106)]; l1('0,60 0,118', 7, OC); [P(f'~-8,{y} 0,{y-7} 8,{y} 0,{y+7}', 'leather:c89438', t=8, b=3) for y in (74, 88, 102)]
    with sleeves():
        X('arm', -4, 60, GR, t=2); P('~12,2! 37,-4 62,2! 60,30 37,46! 14,30', 'leather:34684a', t=5, b=5, dome=True); [l1(q, 4, OC) for q in ('~10,2 12,30 37,48 62,30 64,2', '~-73,24 -30,30 8,34', '~20,18 37,24 54,18')]; rim('arm', 50, 58, OC)
    co(GR, OC)
    with br('steel:342f36', 'steel:b8b8b8'):   # Bracers of Lost Sentiments: a sorrowing face in silver
        pl('~18,72! 56,72! 58,88 37,102! 16,88', 'steel:4a444c', 'bone:c3ab8a', 6, 4); [I(f'~{37+s*13},84 {37+s*7},81 {37+s*3},85', 2.4, 'steel:d8d8d8') for s in (1, -1)]; I('~29,95 37,91 45,95', 2.2, 'steel:d8d8d8'); [I(f'{x},74 {x},99', 1.8, 'bone:c3ab8a') for x in (-60, -46, -32, -18, -4)]; [O(x, 86, 2.4, 'silver') for x in (-53, -25)]
    notched('cloth:641018', 'gold:c4580c', 'steel:6c6064')   # Gauntlets of the Righteous Champion
    with wb('leather:4a2422', 'copper:c26850'):   # Girdle of the Soulflayer: Hakkar's feathered serpent
        [P(f'~{x-6},113! {x+6},113! {x},130!', 'leather:7c3a2c' if i % 2 else 'leather:1e7c9c', t=5, b=3) for i, x in enumerate(range(-190, 200, 13)) if abs(x) > 24]; pl('~-22,106! 0,100 22,106! 26,120 12,136 0,144! -12,136 -26,120', 'copper:b05c44', 'copper:e08c70', 9, 5); [gem(s_ * 9, 116, 4, 'glow:3cc8f0', 'leather:3a1814') for s_ in (1, -1)]; [P(f'{x-2},127 {x+2},127 {x},135', 'bone', t=10, b=1) for x in (-8, 0, 8)]; [P2(q, 'leather:2ea7c7', t=6, b=3) for q in ('~24,108! 40,104 34,114!', '~26,120! 44,120 32,128!')]
    MV, MR, MP = 'steel:3a2c46', 'cloth:8e222b', 'copper:d89888'
    with hp(MV, MP):   # Greaves of the Martyr
        cod(MR, MP, 130, 174, 22); l1('0,136 0,166', 2.4, MP); l1('~-10,146 0,142 10,146', 2.4, MP); tasset('steel:4c3a5c', MP); X('torso', 117, 127, MR, t=5, b=3); I('-200,126 200,126', 1.8, MP)
    with lg(MV, MP): pl('~-26,-2! 0,-6 42,0! 46,28 14,44! -24,30', 'steel:4c3a5c', MP, 5, 5); l1('~4,0 12,18 14,40', 2, MP); knee(MR, MP, 57, 1.15); l1('0,46 0,68', 2.2, MP); shin('steel:4c3a5c', MP, 72, 88)
    core_boots('gold:8c6428', 'steel:a8b4c4', 'steel:4a4c54')   # Peacekeeper Boots

SI, SR = 'steel:3c4450', 'cloth:7c2824'
with suit('plate106', 'knight'):
    with helm(bulge=CAP(0.03, 20)):   # Eternium Greathelm: an open face, a crest and a chin guard
        X('head', -4, 128, SI, t=2, b=2); P2('~66,128! 100,120! 304,110! 304,238! 200,238 110,240 40,262! 0,272! 0,232! 30,222 58,206! 66,176', SI, t=2, b=2); P2('~0,142! 50,130 96,124! 96,108! 50,112 0,124!', SR, t=8, b=3); P2('~64,132! 78,130! 78,180 62,212 24,238 0,248! 0,234! 22,224 52,204 64,176!', SR, t=7, b=3); P2('~84,140! 100,138! 96,200 60,234 40,242! 74,206 84,180!', 'steel:5c6672', t=6, b=3); P2('~0,240! 14,238 20,250 0,268!', 'steel:6c7884', t=9, b=3); [I2(q, 2.4, SR) for q in ('~40,20 90,60 130,110', '~120,130 150,170 140,226')]; P2('~120,60! 180,50 190,100 130,110!', 'steel:4c5562', t=5, b=4)
    blade('0.50,1.96 0.44,2.16 0.26,2.30 0.0,2.28 -0.24,2.12 -0.20,2.0 0.10,2.10 0.36,2.0', 'steel:6c7884', thick=0.03)
    with pd('steel:20283c', 'steel:3c5070', 2, 2.6, 'steel:1a2030', long=0.36, wide=0.40):   # Abomination Shoulderblades: hooked blades, a cold glow
        P('~-51,-8 0,-13 51,-8! 51,8! 0,3 -51,8!', 'steel:5c80a4', t=9, b=3); [l1(q, 2.6, 'glow:3c7cd8') for q in ('~-30,20 -12,28 0,22 14,30 32,20', '~-24,42 0,36 24,42')]; [O2(38, y, 3, 'steel:6c8cb4') for y in (16, 38)]
    horn('0.24,1.28,0.0 0.30,1.52,0.02 0.44,1.62,0.0 0.52,1.50,-0.02', [0.10, 0.09, 0.05, 0.004], 'steel:58789c', slot='shoulders', on='upperarm.l', flat=0.4, sides=6)
    for z in (0.11, -0.11): horn(f'0.46,1.26,{z} 0.58,1.16,{z*1.2} 0.60,0.98,{z*1.2}', [0.045, 0.04, 0.003], 'horn:4a3c44', slot='shoulders', on='upperarm.l')
    horn('0.44,1.36,0.0 0.56,1.40,0.0 0.64,1.44,0.0', [0.03, 0.02, 0.002], 'steel:3c4c68', slot='shoulders', on='upperarm.l')
    TK, TS_, TG = 'steel:2a313a', 'steel:949fa8', 'gold:a08b63'
    with ch(TK, TS_, 'steel:363f4a', 'steel:242a32'):   # Breastplate of Tormented Rage: a howling skull
        pl('~-64,2! 64,2! 84,30 72,60 44,72! -44,72! -72,60 -84,30', 'steel:3a444f', TS_, 5, 5); pl('~-30,14! 0,6 30,14! 36,38 24,58 20,86! 0,94 -20,86! -24,58 -36,38', TS_, 'steel:c8d0d8', 9, 6, dome=True); [P2(q, 'black:08080a', t=5, b=2) for q in ('~7,34! 22,28 26,40 12,46!', '~1,52! 6,58 2,60!')]; P('~-13,66! 0,62 13,66! 11,84 0,90 -11,84', 'black:08080a', t=5, b=2); [P(f'{x-2},64 {x+2},64 {x},72', 'bone', t=7, b=1) for x in (-8, -3, 3, 8)]; [ln(q, 3, TG) for q in ('~40,20 60,28 66,50', '~40,78 60,86 88,80')]; plates([f'~24,{y}! 70,{y-6}! 72,{y+8}! 20,{y+12}!' for y in (94, 108)], 'steel:3a444f', TG, 5, 3)
    sl(TK, TS_); co(TK, TG)
    with br('leather:2a282e', 'steel:3a3842', y=(62, 109), w=5):   # Bindings of the Hapless Prey
        P('~10,70! 64,70! 66,84 60,100! 14,100! 8,84', 'steel:36343e', t=5, b=4); pl('~30,72! 44,72! 42,86 37,96! 32,86', 'cloth:48286c', 'steel:5a5668', 7, 2); [S(f'-73,{y} 0,{y}', 4, 0.4, 0.3) for y in (78, 88, 98)]
    notched('steel:3c343c', 'cloth:5434a8', 'steel:6a5c64')   # Gauntlets of Annihilation
    with wb('leather:5c1c18', 'leather:7c4028', w=4):   # Belt of the Sand Reaver: twisting flames, a blue-green badge
        scroll('belt', 121, 8, 'gold:b06c24', 26, 2); P('~-25,104! 25,104! 26,121 25,138! -25,138! -26,121', 'steel:48686c', t=8, b=3); I('-22,107 22,107 22,135 -22,135', 2, 'steel:80a4a0', closed=True); [(l1(f'~{s*2},112 {s*14},110 {s*14},120 {s*6},121 {s*4},116', 2.4, 'copper:b05c38'), l1(f'~{s*3},122 {s*8},130 {s*3},133', 2.2, 'copper:b05c38')) for s in (1, -1)]
    CR, VI, PA = 'cloth:7c0e14', 'cloth:3c2c64', 'steel:b0a0c4'
    with hp(CR, 'cloth:b83028'):   # Ornate Leggings of the Venerated
        X('torso', 116, 128, 'cloth:981c1c', t=5, b=3); [l1(f'~-200,{y} -30,{y} 0,{y+8} 30,{y} 200,{y}', 1.8, 'cloth:c84c40') for y in (118, 124)]; pl('~-12,132! 12,132! 9,150 0,164! -9,150', PA, CR, 8, 4); P2('~18,130! 60,128! 40,150 14,178! 6,170!', CR, t=6, b=4); P2('~66,130! 110,128! 112,160! 60,170! 50,156', VI, t=4, b=5); Z2('~74,134 100,134 96,152 70,154', 1.6, 6); ln('~62,129 46,154 20,178', 2.4, 'cloth:c03830')
    with lg(VI, None, 82):
        P('~-66,-4! -34,-4! -18,20 -6,46! -40,48 -66,46!', CR, t=5, b=4); P('~-20,-4! 10,-4! 14,24 30,46! 8,50 -8,34', CR, t=6, b=4); Z('~22,2 46,2 44,28 28,30', 1.5, 6); [l1(q, 2.2, 'cloth:b83028') for q in ('~10,-4 16,26 34,48', '~-34,-2 -18,22 -4,46')]; pl('~-20,48! 0,42 20,48! 12,62 0,74! -12,62', PA, CR, 8, 5); Z('~-5,48 5,48 3,64 -3,64', 1.3, 3); zig(78, 6, CR, 12, -70, 70, 8, t=5)
    with bt('leather:6c4420', None, 'leather:8a4a22', DRUM, (38, 60), 'leather:2a1c14'):   # Slime Kickers
        X('boot', 58, 78, 'leather:5c3018', t=5, b=4); I('-66,59 66,59', 2, 'leather:b06c3c'); pl('~-22,80! 22,80! 18,106 0,110 -18,106', 'leather:a89464', 'leather:cfc090', 5, 4); [l1(q, 2, 'leather:5c3018') for q in ('~-14,90 0,94 14,90', '~-12,100 0,104 12,100')]; P('~-46,124! -20,112 20,112 46,124! 48,140 0,130 -48,140', 'leather:7c4420', t=6, b=4); toe('leather:94844c', 132, 5)

with suit('plate107', 'knight'):
    with helm(bulge=CAP(0.03, 20)):   # Crown of Forgotten Kings: a horned war helm, a brass mask, iron whiskers
        X('head', -4, 128, 'steel:4c4c54', t=2, b=2); P2('~76,128! 304,110! 304,236! 200,236 120,232 90,214!', 'steel:44444c', t=2, b=2); P2('~0,128! 50,120 100,116! 100,102! 50,104 0,110!', 'steel:6a6a72', t=6, b=3); [I2(q, 2.6, 'steel:7c7c86') for q in ('~40,-4 46,60 50,104', '~110,20 100,70 100,104')]; [O2(x, 110, 3, 'steel:8c8c96') for x in (20, 74)]
        P2('~0,124! 40,126 84,124! 92,150 78,172! 40,176 14,172 6,190! 0,190!', 'gold:8c7440', t=8, b=4); P2('~16,144! 40,138 68,142! 62,160 38,162 20,158!', 'black:0a0806', t=4, b=2); I2('~16,144 40,138 68,142 62,160 38,162 20,158', 1.8, 'gold:c4ac6c'); P2('~2,192! 40,184 84,178! 92,206 78,240 56,264! 48,230 26,206 4,204!', 'steel:5c5c66', t=8, b=4); [I2(q, 1.6, 'steel:94949e') for q in ('~10,196 44,196 64,226 64,250', '~40,188 70,196 78,228')]; P2('~84,168! 130,170 120,176 100,190!', 'steel:8c8c96', t=7, b=3)
    horn('0.0,2.08,0.14 0.0,2.24,0.10 0.0,2.36,0.08', [0.05, 0.03, 0.003], 'steel:8c8c96', both=False); horn('0.36,1.84,0.04 0.48,1.88,0.04', [0.15, 0.13], 'leather:4a3424', sides=8); horn('0.44,1.88,0.03 0.68,1.90,0.02 0.92,2.0,0.0 1.06,2.12,0.0', [0.09, 0.08, 0.05, 0.004], 'horn:b08c50', flat=0.75)
    with pd('leather:705040', 'steel:7c848e', 1, 4.6, 'steel:545c64', long=0.34, wide=0.38, start=14, end=-60):   # Pauldrons of Brute Force: hide in an iron frame, bolts and barbs
        P('~-51,-6 0,-11 51,-6! 51,6! 0,1 -51,6!', 'steel:8c96a0', t=9, b=3); [O(x, y, 5.6, 'steel:44464e', dome=True) if 0 else O(x, y, 5.6, 'steel:44464e') for x, y in ((-24, 20), (20, 24), (0, 44))]
    for q in ('0.22,1.34,0.10 0.28,1.46,0.12 0.36,1.52,0.10', '0.20,1.34,-0.06 0.26,1.46,-0.08 0.36,1.50,-0.08', '0.50,1.10,0.12 0.60,1.06,0.14 0.66,0.98,0.14', '0.50,1.10,-0.12 0.60,1.06,-0.14 0.66,0.98,-0.14'): horn(q, [0.04, 0.03, 0.003], 'steel:8c96a0', slot='shoulders', on='upperarm.l', flat=0.6, sides=5)
    HR, HV = 'cloth:a81c14', 'cloth:50407c'
    with ch(HV, HR, HV, 'cloth:641018'):   # Breastplate of Righteous Fury: violet steel in red straps, scales below
        X('torso', 72, 124, 'cloth:641018', t=2.5, b=2); [l1(q, 3.4, HR) for x in range(-160, 180, 40) for q in (f'{x-20},78 {x+20},122', f'{x+20},78 {x-20},122')]; [P(f'{x},{y-9} {x+7},{y} {x},{y+9} {x-7},{y}', 'steel:b4a8c8', t=6, b=3) for x, y in ((0, 82), (-22, 100), (22, 100), (0, 118), (-44, 82), (44, 82))]; plates(['~7,20! 40,14 76,20! 84,44 60,64 20,60 7,46!'], 'steel:9c90b8', None, 6, 7, dome=True); [ln(q, 6, HR) for q in ('~4,22 5,56 0,72', '~4,20 40,10 80,18 90,42 66,68 24,66 4,52')]; [ln(q, 2.2, 'gold:d85c18') for q in ('~8,26 40,16 74,22', '~70,60 30,60 8,48')]; P('~-10,64! 0,58 10,64! 7,82 0,92! -7,82', 'steel:c4bcd4', t=9, b=4); X('torso', 119, 127, HR, t=5, b=2)
    with sleeves():
        X('arm', -4, 50, HV, t=2, pat=('drake', 12, 18)); pl('~8,0! 37,-6 66,0! 64,26 37,38! 10,26', 'steel:8c80ac', HR, 6, 6, 4); rim('arm', 41, 50, HR); I('-73,46 73,46', 1.6, 'gold:d85c18')
    co(HR, 'gold:d85c18')
    with br('gold:8c7418', 'gold:a88c28', y=(66, 109), w=6):   # Bracers of Liberation: old gold gone green
        [l1(q, 2.4, 'gold:5c4c10') for q in ('~-73,80 -30,86 0,78 37,90 73,80', '~-73,96 -20,90 20,100 73,96')]; [P(f'~{x-6},{y} {x},{y-4} {x+6},{y+1} {x},{y+4}', 'leather:2c9c80', t=5, b=2) for x, y in ((8, 86), (37, 80), (54, 94), (-24, 92), (-52, 82), (22, 98))]
    with gl('cloth:74101a', None, 'cloth:98141c', 'cloth:200c28', GCUFF, y=58):   # Gauntlets of Vindication
        rim('hand', 57, 65, 'cloth:b82424', 8); [l1(q, 3, 'cloth:241434') for q in ('~16,68 24,80 20,94', '~58,68 50,80 54,94', '~30,72 37,84 44,72', '~28,96 37,86 46,96')]; [O(x, 82, 3, 'steel:a090c0') for x in (8, 66)]; rim('hand', 97, 106, 'cloth:a81c20', 7); pl('~12,108! 37,102 62,108! 58,124 37,134! 16,124', 'steel:9c8cbc', 'cloth:a81c20', 7, 5, 3); [P(f'~{x-7},140 {x},136 {x+7},140 {x+5},152 {x-5},152', 'cloth:a02028', t=5, b=3) for x in (2, 25, 48)]
    with wb('leather:2c241c', 'steel:9ca4a8', w=7):   # Girdle of Razuvious: steel teeth over a strap
        [P(f'~{x-9},113! {x+9},113! {x},121!', 'steel:9ca4a8', t=7, b=3) for x in range(-190, 200, 27)]; [O(x, 110.5, 2, 'steel:5c6468') for x in range(-190, 200, 27)]; pl('~-26,106! 26,106! 28,114 22,124! 11,117! 0,128! -11,117! -22,124! -28,114', 'steel:aab2b6', 'steel:dce4e8', 9, 4); pl('~-24,130! -11,124! 0,133! 11,124! 24,130! 22,138! -22,138!', 'steel:98a0a4', None, 8, 3)
    WG, WR = 'steel:33343a', 'cloth:6c201c'
    with hp(WG, 'steel:5a6068', band='steel:3c4850'):   # Wrynn Dynasty Greaves
        P('~-40,126! 40,126! 30,138 0,146 -30,138', WR, t=6, b=4); [l1(q, 2, 'cloth:a03c30') for q in ('~-28,130 0,138 28,130', '~-12,128 0,132 12,128')]; pl('~-20,142! 0,148 20,142! 12,160 0,172! -12,160', 'steel:2a2c32', 'steel:5a6068', 6, 3); tasset(WR, 'steel:4c5660')
    with lg(WG, 'steel:4c5660'):
        pl('~-24,0! 6,-4 40,0! 44,24 34,42! 14,34 -16,42! -28,22', WR, 'steel:4c5660', 5, 4, 3); pl('~-14,8! 6,4 28,8! 30,24 8,28 -14,24', 'cloth:541814', 'steel:3c444c', 6, 3); knee('steel:2a2c40', 'steel:5a6068', 57, 1.1); [l1(q, 3, WR) for q in ('~-26,46 0,40 26,46',)]; pl('~-22,74! 0,70 22,74! 18,88! -18,88!', WR, 'steel:4c5660', 5, 3, 2.4)
    tall_boots('steel:54707c', 'steel:7894a0', 'steel:d0dce0', 'steel:4c5c64', 'steel:88a0a8', 'steel:28343c')   # Boots of the Fallen Hero

with suit('plate108', 'knight'):
    BK, BV = 'steel:2e2a34', 'steel:46466c'
    with helm(bulge=CAP(0.04, 20)):   # Iron Riveted War Helm: an iron skull, red eyed, a gorget of dark plates
        X('head', -4, 200, BK, t=2, b=2); P2('~104,120! 304,120! 304,240! 200,240 110,236 100,190!', BK, t=2, b=2); P2('~0,40! 26,50 60,90 90,130! 60,128 24,136 0,150!', 'steel:44404c', t=6, b=5); [S2(q, 10, 0.5, 0.6) for q in ('~14,40 30,80 34,124', '~60,40 84,90 96,126', '~110,40 130,90 130,150', '~80,180 110,190 130,160')]; P2('~10,150! 34,140 66,140! 62,156 36,162 14,162!', 'black:060408', t=5, b=2); P2('~20,152! 40,146 56,148! 50,156 28,158!', 'glow:ff3c50', t=6, b=1); P2('~1,170! 8,184 3,190!', 'black:060408', t=4, b=1); P('~-40,204! 0,196 40,204! 34,216 0,212 -34,216', 'black:060408', t=5, b=1); [P(f'~{x-4},200! {x+4},200! {x},{222 if abs(x)<20 else 214}!', 'bone:6c6470', t=8, b=2) for x in (-32, -22, -12, -3, 6, 15, 25, 34)]
        P2('~12,250! 30,216 66,196 104,184! 112,206 104,260! 40,276! 16,272!', BV, t=9, b=4); I2('~14,248 32,218 68,199 104,187', 3, 'steel:8c84a0'); [I2(q, 1.8, 'steel:7c78a0') for q in ('~26,256 60,226 100,212', '~40,268 70,246 104,236')]; [O2(x, y, 3, 'steel:9c94b0') for x, y in ((40, 226), (84, 204), (24, 262))]
    horn('0.34,1.90,0.02 0.54,2.0,0.0 0.60,2.22,-0.02 0.50,2.46,0.0', [0.09, 0.08, 0.055, 0.004], 'horn:4a4450')
    with pd('leather:12463a', 'leather:7c5030', 2, 2.8, 'leather:0e382e', long=0.34, wide=0.36):   # Fanblade Pauldrons: great bone fans, jade and a skull
        P('~-50,-6 0,-11 50,-6! 50,6! 0,1 -50,6!', 'leather:7c5030', t=8, b=3); I('~-49,-4 0,-9 49,-4', 2, 'glow:48d878'); pl('~-26,14! 0,8 26,14! 28,38 0,52! -28,38', 'crystal:1c8c58', 'leather:7c5030', 7, 5); P('~-12,16! 0,12 12,16! 14,28 7,42! -7,42! -14,28', 'bone', t=11, b=5, dome=True); [O(x, 27, 3, 'glow:7cf070') for x in (-6, 6)]
    blade('-0.02,1.28 0.24,1.22 0.34,1.42 0.28,1.62 0.10,1.72 -0.10,1.72 -0.28,1.60 -0.34,1.40 -0.24,1.22', 'bone:d8c49c', slot='shoulders', on='upperarm.l', both=True, x=0.50, thick=0.03); blade('0.02,1.30 0.18,1.28 0.22,1.44 0.12,1.56 -0.06,1.58 -0.20,1.48 -0.22,1.32', 'leather:1c7c54', slot='shoulders', on='upperarm.l', both=True, x=0.49, thick=0.07)
    JA, JB = 'leather:1c6450', 'copper:7c4c34'
    with ch('leather:12382e', JB, 'leather:12463a', 'leather:0e2e26'):   # Jade-Skull Breastplate
        plates(['~6,12! 40,4 80,10! 96,36 76,56 34,54 14,44!'], JA, JB, 6, 7, 3.4, dome=True); P('~-18,14! 0,24 18,14! 16,32 0,46! -16,32', 'crystal:58b898', t=9, b=4); plates(['~34,62! 70,60! 72,86 50,92!', '~30,96! 70,94! 66,122! 34,122!'], JA, JB, 5, 4, 2.6); P('~-26,50! 0,42 26,50! 32,74 24,96 16,122! -16,122! -24,96 -32,74', JB, t=7, b=5); P('~-19,56! 0,50 19,56! 22,72 14,84 10,112! 0,118 -10,112! -14,84 -22,72', 'bone:c09c74', t=10, b=6, dome=True); [O2(9, 68, 5, 'glow:4c9cff', set='black') if 0 else gem(s * 9, 68, 4, 'glow:58a8ff', 'black') for s in (1, -1)]; P('-3,78 3,78 0,86', 'black', t=5, b=1); [I(f'{x},94 {x},112', 1.8, 'leather:4a2c1c') for x in (-7, -2, 3, 8)]; [l1(q, 2, 'glow:4c8cf0') for q in ('56,64 64,72 56,80', '-56,64 -64,72 -56,80', '50,100 58,108', '-50,100 -58,108')]
    with sleeves(): X('arm', -4, 50, JA, t=2); P('~4,-2! 37,-8 70,-2! 70,20 37,28 4,20', 'leather:2c7c62', t=6, b=6, dome=True); [rim('arm', y, y + 7, JB if i % 2 else JA, 5) for i, y in enumerate((24, 31, 38, 45))]
    co('leather:12463a', JB)
    with br('leather:241e14', 'leather:3a3018', y=(62, 109), w=6):   # Bone-Framed Bracers
        [l1(q, 1.6, 'gold:8c6c24') for q in ('~-73,78 -36,84 0,76 37,84 73,78', '~-73,94 -36,88 0,96 37,88 73,94')]; [P(f'{x},{y-5} {x+3},{y} {x},{y+5} {x-3},{y}', 'gold:b08c34', t=5, b=1.5) for x, y in ((37, 86), (0, 86), (-37, 86), (18, 98), (56, 76))]
    with gl('steel:5c4c58', None, 'steel:64545c', 'black:14101a', GDRUM, y=60):   # Gauntlets of Dissension
        rim('hand', 59, 67, 'gold:9c8c3c', 8); [O(x, 63, 2.4, 'gold:d8c878') for x in range(-60, 73, 20)]; P('~16,70! 58,70! 54,94! 20,94!', 'steel:78646e', t=5, b=3); P('37,72 45,82 37,92 29,82', 'gold:9c8c3c', t=7, b=2); P('37,76 41,82 37,88 33,82', 'steel:c4b8c0', t=8, b=1.5); [scroll('hand', 82, 4, 'steel:b8a8b0', 12, 1.3, lo, hi) for lo, hi in ((-72, 12),)]; rim('hand', 95, 106, 'gold:9c8c3c', 7); P('~10,114 37,108 64,114! 60,128 37,136 14,128', 'steel:78646e', t=6, b=4, dome=True); [P(f'~{x-6},144! {x},138 {x+6},144! {x},154!', 'gold:a8983c', t=5, b=2) for x in (2, 25, 48)]
    with wb('leather:1c243c', 'copper:7c4c30', w=6):   # Lion's Heart Girdle
        [I(f'{x},113 {x+4},130', 2, 'leather:384868') for x in range(-196, 200, 14) if abs(x) > 28]; P('~-24,106! -8,104 0,110 8,104 24,106! 26,116 18,128 8,140! -8,140! -18,128 -26,116', 'gold:a06c38', t=9, b=5, dome=True); [I2(q, 2, 'leather:4a2c14') for q in ('~4,116 12,112 18,116', '~3,126 8,132 4,136')]; P('~-4,116! 4,116! 3,128 -3,128', 'gold:c89458', t=11, b=2)
    ER, EB = 'steel:3a2c46', 'cloth:8e222b'
    with hp(ER, 'copper:d89888', band=EB):   # Legguards of Endless Rage
        cod('steel:4c3a5c', 'copper:d89888', 128, 176, 26); [P2(q, EB, t=8, b=3) for q in ('~3,134! 18,130 14,146 3,150!', '~3,154! 10,152 6,164!')]; P2('~32,130! 104,126! 104,150! 90,140! 76,156! 62,142! 48,160! 36,146!', EB, t=6, b=4); I2('104,150 90,140 76,156 62,142 48,160 36,146', 2, 'copper:d89888')
    with lg(ER, 'copper:d89888'): P('~-28,-2! 44,-2! 46,20! 34,12! 22,32! 8,16! -6,34! -18,16! -30,26!', EB, t=5, b=4); I('46,20 34,12 22,32 8,16 -6,34 -18,16 -30,26', 2, 'copper:d89888'); knee('steel:4c3a5c', 'copper:d89888', 57, 1.2); P('~-10,50! 0,46 10,50! 7,60 0,68! -7,60', EB, t=9, b=3); shin(EB, 'copper:d89888', 74, 88)
    with bt('leather:1c1814', None, 'leather:2e2620', [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 44), 'black:0a0806'):   # Plague-Impervious Boots: a dead man's glare
        Z('~-16,48 16,48 14,84 -14,84', 1.8, 6); P2('~3,60! 12,56 15,66 5,72!', 'black:040302', t=4, b=2); P2('~5,62 12,59 13,66 6,69', 'glow:f0c81c', t=6, b=1); P('-2,72 2,72 0,78', 'black:040302', t=3, b=1); [P(f'{x-2},82 {x+2},82 {x+1},{94-abs(x)//2} {x-1},{94-abs(x)//2}', 'glow:a89410', t=5, b=1) for x in (-9, -3, 3, 9)]; [S2(q, 5, 0.5, 0.5) for q in ('~20,50 26,76 18,96', '~40,50 44,80 40,98')]; X('boot', 99, 104, 'black:100c0a', t=5, b=2); toe('leather:221c18', 134, 4); I('~-44,146 0,138 44,146', 1.8, 'leather:4a3c30')

with suit('plate109', 'knight'):
    with helm(off=0.03, tight=True):   # Faceguard of the Eyeless Horror: a brow plate, a high iron gorget
        P2('~0,-4! 60,-4! 62,60 54,112! 28,124 0,130!', 'steel:98a0aa', t=5, b=4); I('0,0 0,128', 3, 'steel:d0d8e0'); [I2(q, 1.8, 'steel:5c6470') for q in ('20,10 22,122', '40,10 40,114', '2,50 60,46')]
        P2('~0,196! 44,190 90,172! 100,176! 104,270! 60,276! 0,276!', 'steel:3e3a40', t=7, b=4); P2('~0,190! 44,184 92,166! 98,178! 46,198 0,204!', 'steel:98a0aa', t=10, b=3); P2('~100,150! 304,150! 304,276! 104,276!', 'cloth:3c3868', t=5, b=4); P2('~96,146! 304,146! 304,158! 98,160!', 'steel:98a0aa', t=9, b=3); X('head', 262, 276, 'steel:8c94a0', t=10, b=3); I2('~64,192 68,264', 3, 'steel:8c94a0'); [O2(x, y, 3.4, 'steel:98a0aa') for x, y in ((50, 212), (50, 250), (12, 214), (12, 254))]
    horn('0.0,2.02,0.24 0.0,2.22,0.20 0.0,2.32,0.10', [0.11, 0.07, 0.01], 'steel:98a0aa', both=False, flat=0.5, sides=5)
    talon_pads('steel:34363e', 'steel:44464e', 'cloth:8c1c1c', 'bone:c0a090')   # Spaulders of Dementia
    SV, GD = 'steel:8c8c9c', 'gold:a88444'
    with ch(SV, 'steel:c0c0d0', SV, 'steel:747484'):   # Breastplate of the Lightbinder: silver, scrolled in gold
        plates(['~10,20! 44,12 80,20! 88,46 60,62 24,58!'], 'steel:a4a4b4', 'steel:d4d4e0', 6, 6); P('~-18,24! 0,16 18,24! 30,50 22,78 0,96! -22,78 -30,50', GD, t=7, b=4); [ln(q, 3.4, 'steel:d8d8e4') for q in ('~2,30 14,32 16,46 6,48 4,40', '~2,60 16,58 20,72 8,76', '~26,30 44,28 46,42 36,44', '~6,92 30,86 60,70 78,72')]; [ln(q, 3, GD) for q in ('~30,54 54,56 78,46', '~10,108 40,100 76,84 100,86')]; [l1(f'~-60,{y-4} -20,{y+6} 0,{y} 20,{y+6} 60,{y-4}', 4, c) for y, c in ((104, 'steel:c4c4d4'), (112, GD))]; X('torso', 118, 127, 'cloth:3c4c8c', t=5, b=2); I('-200,118 200,118', 2, 'steel:d8d8e4')
    with sleeves(): X('arm', -4, 56, SV, t=2); pl('~6,0! 37,-6 68,0! 66,24 37,34! 8,24', 'steel:a4a4b4', 'steel:d4d4e0', 6, 6); [rim('arm', y, y + 6, GD if i % 2 else 'steel:a4a4b4', 5) for i, y in enumerate((32, 39, 46))]
    with collar(lean=0.12, root=8): P('~-60,-16 0,-4 60,-16! 200,-18! 200,14! -200,14! -200,-18!', 'steel:a4a4b4', t=4, b=3); I('~-200,-15 -60,-13 0,-1 60,-13 200,-15', 2, 'cloth:3c4c8c')
    def panelled(m, e, pin):
        """A cuff in panels, a stud in a lozenge on each, fine chain between."""
        with br(m, e, y=(60, 109), w=8):
            [O(x, y, 2, D(e, 1.5)) for x in range(-60, 73, 20) for y in (63, 105)]; P('~18,69! 56,69! 53,98! 21,98!', D(m, 1.15), t=5, b=3); I('18,69 56,69 53,98 21,98', 2.4, e, closed=True); P('37,75 45,84 37,93 29,84', e, t=7, b=2); P('37,79 41,84 37,89 33,84', pin, t=8, b=1.5); scroll('fore', 84, 4, pin, 12, 1.3, -72, 14)
    panelled('leather:7c5c38', 'steel:2c5468', 'gold:d0a868')   # Amber Bands of the Aggressor
    blessed('cloth:58141c', 'cloth:8c2430', 0, 'steel:9c8c8c')   # Gauntlets of Divine Blessings
    with wb('steel:b8b0a8', 'copper:7c4c2c', w=6):   # Girdle of Valorous Deeds
        [l1(q, 4, 'copper:8c5a34') for q in ('~0,136 -10,122 -34,110 -60,108', '~0,136 10,122 34,110 60,108', '~-8,136 -22,126 -50,122 -76,134', '~8,136 22,126 50,122 76,134')]; [l1(q, 1.6, 'gold:c89c60') for q in ('~-3,134 -12,121 -34,109', '~3,134 12,121 34,109')]; [(l1(f'~{s*x},112 {s*(x+14)},122 {s*x},132', 3.4, 'copper:8c5a34')) for x in (84, 112, 140, 168) for s in (1, -1)]; P('~-5,110! 5,110! 3,126 0,136! -3,126', 'gold:b08850', t=9, b=3)
    DN, DB = 'cloth:1c2a4c', 'copper:6c5434'
    with hp(DN, 'steel:3c4c74', band='steel:4a4c58'):   # Leggings of Divine Retribution
        pl('~-22,126! 22,126! 14,142 0,152! -14,142', 'steel:4a4c58', DB, 7, 3); [ln(q, 3, DB) for q in ('~14,142 30,152 26,176', '~28,130 60,136 96,130')]; P2('~34,140! 96,136! 100,164 60,178! 34,172!', 'cloth:243660', t=5, b=4); ln('~40,146 66,152 94,144', 1.6, 'gold:a07c40')
    with lg(DN, 'steel:3a4058'): pl('~-26,-2! 8,-6 44,-2! 40,20 10,36! -20,22', 'cloth:243660', DB, 5, 5, 2.4); pl('~-22,50 -6,42 14,42 24,52 20,66 0,72 -20,64', 'copper:4c3c2c', DB, 8, 6, 3, dome=True); [l1(q, 2, 'gold:a07c40') for q in ('~-26,36 -10,40', '~30,34 44,28', '~-20,76 0,84 20,74')]; [I(f'{x},{y} {x+1},{y+6}', 1.8, 'gold:d0a040') for x, y in ((26, 76), (32, 74), (38, 72))]
    with bt('steel:5c5c6c', None, 'steel:74748a', [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 42), 'steel:26242e'):   # Boots of the Righteous Path
        [l1(f'~{-r},{40} {-r},{54+r*0.6:.0f} 0,{62+r*0.9:.0f} {r},{54+r*0.6:.0f} {r},{40}', 3, 'steel:9898ac' if i % 2 else 'steel:3e3e4c') for i, r in enumerate((26, 20, 14, 8))]; P('~-34,80! -16,86 0,92 16,86 34,80! 34,92! 16,98 0,104 -16,98 -34,92!', 'copper:7c5834', t=5, b=3); l1('~-36,79 -16,85 0,91 16,85 36,79', 2.6, 'steel:a4a4b8'); l1('~-34,94 0,106 34,94', 2.6, 'steel:a4a4b8'); toe('steel:4a4a58', 128, 5); I('~-46,138 0,131 46,138', 2, 'copper:7c5834')
def dignity(m, s, e):
    """Two waves of steel round the wrist (Bracers of Dignity and its like)."""
    with br(m, None, y=(64, 109)): [l1(f'~-73,{y+4} -36,{y-3} 0,{y+3} 37,{y+9} 73,{y+4}', w, c) for y, w, c in ((66, 6, s), (76, 3, D(s, 1.3)), (86, 5, e), (97, 6, s), (103, 2.4, D(s, 1.3)))]
with suit('plate110', 'knight'):
    GG = 'gold:9c7428'
    with helm(bulge=CAP(0.03, 20)):   # Faceplate of the Silver Champion: gold wings, silver cheeks, a white light at the brow
        X('head', -4, 128, 'gold:8c6824', t=2, b=2); P2('~78,128! 304,110! 304,236! 200,236 120,232 84,222!', 'gold:7c5c20', t=2, b=2); P2('~0,146! 46,130 96,122! 96,104! 46,110 0,126!', 'steel:d0ccc0', t=9, b=3); P2('~58,134! 92,130! 90,196 70,240 56,262! 46,226 52,180!', 'steel:c8c4b8', t=7, b=4); I2('~60,136 54,180 48,226 56,258', 3, GG); P2('~0,140! 6,142 8,184 0,196!', 'steel:d0ccc0', t=9, b=2); [ln(q, 3, GG) for q in ('~4,20 24,60 22,106', '~50,20 66,60 60,104', '~110,30 120,80 104,120')]; pl('~-15,76 0,62 15,76 15,94 0,108 -15,94', 'glow:bff4ff', GG, 11, 3, 3.4)
    horn('0.38,1.52,0.06 0.52,1.74,0.04 0.54,2.02,0.02 0.38,2.28,0.02 0.18,2.46,0.04', [0.08, 0.10, 0.09, 0.06, 0.004], GG, flat=0.5, sides=6); horn('0.36,1.96,0.10 0.30,2.16,0.12 0.12,2.32,0.14', [0.05, 0.05, 0.004], 'gold:c09c48', flat=0.5, sides=5)
    with pd('leather:4a2c18', 'copper:8c5a30', 1, 3, 'leather:3a4c20', long=0.30, wide=0.36):   # Pauldrons of the Wardancer: green blades like leaves, burning at the root
        [P(f'~{x-7},4! {x},-8 {x+7},4! {x+3},40 {x},56! {x-3},40', 'leather:4a5c28', t=8, b=3) for x in (-38, -19, 0, 19, 38)]; [P(f'~{x-4},8! {x},-6 {x+4},8! {x},18!', 'gold:e8a828', t=10, b=2) for x in (-28, -10, 10, 28)]
    for i, (z, k) in enumerate(((0.16, 0.8), (0.08, 0.95), (0.0, 1.05), (-0.08, 0.95), (-0.16, 0.8))): horn(f'0.24,1.34,{z*0.7} {0.24+0.24*k:.2f},{1.36+0.06*k:.2f},{z} {0.24+0.42*k:.2f},{1.18+0.02*k:.2f},{z*1.2} {0.24+0.50*k:.2f},{1.0-0.10*k:.2f},{z*1.3}', [0.04, 0.075, 0.06, 0.004], 'leather:46602a' if i % 2 else 'leather:58702e', slot='shoulders', on='upperarm.l', flat=0.35, sides=5)
    for z in (0.06, -0.06): horn(f'0.22,1.34,{z} 0.26,1.46,{z} 0.30,1.54,{z*1.2}', [0.03, 0.03, 0.003], 'glow:f0901c', slot='shoulders', on='upperarm.l')
    HD_, HG = 'leather:3a1c14', 'gold:a88830'
    with ch('leather:4c1e12', HG, 'leather:641c10', 'leather:3a1c14'):   # Heartshatter Breastplate: a dragon's face, its teeth, an ember below
        P2('~0,16! 30,8 66,14! 84,36 74,58 50,66! 0,70!', 'cloth:a42410', t=7, b=7, dome=True); P2('~10,34! 30,24 58,26! 50,40 26,46!', 'gold:e0b848', t=9, b=3); P2('~14,36! 30,29 50,30! 42,38 26,42!', 'glow:f8d860', t=10, b=1); [ln(q, 2.4, 'leather:4a0e08') for q in ('~2,20 8,40 6,60', '~62,18 70,36 60,56', '~22,50 40,50 56,44')]; P('~-8,48! 0,44 8,48! 6,62 -6,62', 'cloth:7c140c', t=10, b=3); [P(f'~{x-5},66! {x+5},66! {x},{84-abs(x)*0.12:.0f}!', 'bone:c8a850', t=9, b=2) for x in (-56, -44, -32, -20, -8, 8, 20, 32, 44, 56)]; pl('~-26,88! 0,84 26,88! 24,114 0,122 -24,114', 'cloth:a83c0c', HG, 6, 5); Z('~-14,94 14,94 10,112 -10,112', 1.7, 6); P2('~40,90! 72,88! 78,120! 44,122!', HD_, t=5, b=4); I2('~40,90 72,88 78,120 44,122', 2.2, HG)
    with sleeves(): X('arm', -4, 44, 'leather:4c1e12', t=2); P('~4,-2! 37,-8 70,-2! 68,18 37,26 6,18', 'cloth:8c2010', t=6, b=6, dome=True); [P(f'~{x-7},24! {x+7},24! {x},44!', 'bone:c8a850', t=7, b=2) for x in range(-66, 73, 15)]; rim('arm', 20, 27, HG)
    co('leather:641c10', HG)
    dignity('steel:565668', 'steel:7c7c90', 'copper:8c5c30')   # Bracers of Dignity
    blessed('steel:50505c', 'steel:84849a', 0, 'copper:9c6c34')   # Gauntlets of Renewed Hope
    with wb('steel:64748c', 'steel:8494ac', w=5):   # Lurker's Girdle
        [S(f'-200,{y} 200,{y}', 3, 0.35, 0.4) for y in (117, 125)]; P(f'~-22,105! 22,105! 30,121 22,138! -22,138! -30,121', 'copper:94683c', t=8, b=3); P(f'~-14,109! 14,109! 21,121 14,133! -14,133! -21,121', 'crystal:c0ecff', t=10, b=4); [P(f'{s*46},112 {s*46+7},121 {s*46},130 {s*46-7},121', 'crystal:2c8ce0', t=8, b=3) for s in (1, -1)]
    JG, JH, JK = 'leather:75603c', 'leather:42311f', 'leather:b2a97c'
    with hp(JG, JK, band=JH):   # Jungle Striders: hides laced over bronze scale
        X('torso', 134, 178, 'bronze:75603c', t=3, b=2, pat=('scales', 14)); cod(JH, JK, 128, 178, 24); lace(0, 134, 164, 9, JK, 4); P2('~32,126! 104,126! 100,150 78,164! 60,150 36,160!', JH, t=5, b=4); stitch('~36,156 60,146 78,160', JK)
    with lg(JG, JK): X('leg', 20, 50, 'bronze:75603c', t=3, b=2, pat=('scales', 13)); P('~-66,-4! 66,-4! 66,18! 30,26 0,18 -30,26 -66,18!', JH, t=5, b=3); stitch('-60,14 -30,22 0,14 30,22 60,14', JK); knee('bronze:8c7448', JK, 57, 1.05); [rim('leg', y, y + 5, JH, 5) for y in (70, 78)]
    with bt('steel:78705f', 'gold:c4a86b', 'steel:908571', CUFF, (44, 56), 'steel:3a3a38'):   # Sunstrider Warboots: the phoenix on the shin
        pl('~-20,60! 0,56 20,60! 18,84 0,100! -18,84', 'steel:545452', 'gold:c4a86b', 6, 4); [l1(q, 2.4, 'gold:d8bc78') for q in ('~0,92 -4,78 -14,66', '~0,92 4,78 14,66', '~0,92 0,64')]; O(0, 66, 3.4, 'gem:b02c1c', set='gold:c4a86b'); lame(108, 'steel:545452', 5, 9); I('~-46,113 0,107 46,113', 1.8, 'gold:c4a86b'); toe('steel:908571', 128, 6); I('~-46,138 0,131 46,138', 2, 'gold:c4a86b')
