# The bosses' own leather, sheets 100 to 105, each piece after WoW's model of it (suits_boss_plate.py says how they're set out).
from bosshide import *

with suit('leather100', 'rogue'):
    with helm(bulge=CAP(0.03, 12)):   # Geomancer Headdress: a kobold's: dark hide, teeth along the brow, pale quills behind
        cap('leather:423d3e', 'leather:b7b276', 104, 200, 12); [P(f'~{x-6},110! {x+6},110! {x},128!', 'bone:e3e5d8', t=7, b=2.5) for x in range(-150, 151, 25)]; O(0, 104, 9, 'gem:c8a020', set='leather:b7b276'); [I2(f'~{x},20 {x+30},60 {x+40},98', 3, 'leather:b7b276') for x in (20, 70, 150)]; [S2(q, 9) for q in ('~200,20 210,60 200,96', '~160,120 190,160 180,196')]
    [horn(f'{x},{1.98-abs(x)*0.3:.2f},-0.20 {x*1.6},{2.24-abs(x)*0.5:.2f},-0.26 {x*2.2},{2.44-abs(x):.2f},-0.34', [0.02, 0.05, 0.004], 'bone:e3e5d8' if i % 2 else 'leather:b7b276', both=False, flat=0.35, sides=5) for i, x in enumerate((-0.18, -0.09, 0, 0.09, 0.18))]
    with pd('leather:3b2b2a', 'leather:6e672a', 2, 4): pl('~-20,8! 0,2 20,8! 16,34 0,48! -16,34', 'leather:84a21c', 'leather:6e672a', 8, 4); [I(f'{x},{y} {x*0.6},{y+16}', 2, 'leather:4c5c10') for x, y in ((-10, 12), (0, 10), (10, 12))]; [O2(x, 40, 2.6, 'gold:9c8c34') for x in (34,)]   # Incarnadine Scarlet Spaulders
    BH, BS = 'leather:2a2114', 'leather:84745d'
    with ch(BH, BS, BH, 'leather:1c160e'):   # Blackrock Harness: broad straps over dark hide
        [S2(q, 9) for q in ('~10,96 40,90 80,98', '~20,112 50,108 80,114', '~30,60 60,54 84,40')]; [P(q, BS, t=6, b=3) for q in ('-74,8 -58,0 62,92 48,106', '74,8 58,0 -62,92 -48,106')]; [stitch(q, 'leather:bdaf99') for q in ('-70,10 50,102', '-60,4 60,94', '70,10 -50,102', '60,4 -60,94')]; X('torso', 96, 108, BS, t=6, b=3); ring(0, 52, 12, 'steel:bdaf99', 4); [buckle(s * 30, 102, 7, 6) for s in (1, -1)]; [O2(x, y, 2.6, 'steel:bdaf99') for x, y in ((40, 26), (24, 38), (30, 76))]
    sl(BH, BS, 40); co(BS, 'leather:bdaf99')
    with br('leather:6c3410', 'leather:8c5020', y=(66, 109), w=6):   # Emissary Cuffs: battlements stitched in gold
        X('fore', 86, 99, 'leather:c06c1c', t=4, b=2); [P(f'{x-5},84 {x+5},84 {x+5},91 {x-5},91', 'gold:e0a030', t=6, b=1.5) for x in range(-66, 73, 20)]; I('-73,92 73,92', 2, 'gold:e0a030'); I('-73,97 73,97', 1.6, 'leather:4c2008')
    with gloves(flare=GCUFF): X('hand', 56, 132, 'leather:101c20', t=3, b=3); [X('hand', y, y + 5, 'leather:28484c', t=6, b=2.5) for y in (57, 84, 104, 126)]; [O(x, y, 2.4, 'gold:c87c2c') for y in (68, 77, 91, 98) for x in range(-66, 73, 12)]; [S(q, 6) for q in ('~8,112 37,118 64,112',)]   # Ebon Vise
    with wb('cloth:14684a', 'cloth:0c4430', w=5):   # Moss Cinch
        [(P2(f'~{x-11},130! {x},113! {x+11},130!', 'copper:c0602c', t=5, b=2), P2(f'~{x-6},128! {x},119! {x+6},128!', 'cloth:2c9c60', t=6, b=1.5)) for x in (36, 62, 88, 114, 140, 166, 190)]; O(0, 121, 16, 'crystal:1c9c54', ry=17, set='cloth:0c4430'); [ln(q, 1.8, 'crystal:60e090') for q in ('~-8,130 -9,116 0,110 9,116 8,130', '~-3,132 -3,122 0,118 3,122 3,132')]
    trews('leather:5c4a2c', 'cloth:2c6470', 'cloth:34707c', 'leather:44281a')   # Smelting Pants
    with bt('leather:a38a6a', 'leather:bd8a5d', 'leather:633825', LOW, (62, 74)): lace(0, 78, 106, 10, 'leather:633825', 5); [lame(y, 'leather:8c7454', 4, 8, 5) for y in (114, 124)]; toe('leather:633825', 135, 4)   # Chasm Walkers

with suit('leather101', 'rogue'):
    mask('leather:38361c', 'leather:a39a3f', lambda: [P2(q, 'cloth:6c1410', t=5, b=1) for q in ('~10,190! 22,186 30,196! 24,214 20,232! 14,212', '~50,180! 62,178 60,206!')] + [I2(f'{x},200 {x},214', 2, 'steel:54565f') for x in (3, 40, 74)])   # Blooddrenched Mask
    flaps('leather:2c1838', 'leather:54386c', 'silver:a8a0b8')   # Revelosh's Spaulders
    FB, FG, FO, FSC = 'leather:4c2c1c', 'cloth:1c8c1c', 'copper:b06820', dict(pat=('scales', 8))
    with ch(FB, FO, 'cloth:1c7c1c', 'leather:3c2418'):   # Fungus Shroud Armor: a green shawl pinned with a blue stone, brown hide, a row of scales
        [S2(q, 9) for q in ('~6,66 40,74 78,62', '~20,40 26,56 20,70')]; [O2(x, 58, 2.6, 'copper:8c5c3c') for x in (24, 32, 60, 68)]; P('~-60,88! 0,82 60,88! 56,96! 46,106! 38,98! 28,110! 18,100! 8,112! 0,102! -8,112! -18,100! -28,110! -38,98! -46,106! -56,96!', 'steel:8c9078', t=6, b=2, **FSC); I('~-60,87 0,81 60,87', 2.4, 'leather:2c1810'); P2('~64,80! 104,66! 104,78! 66,94!', FO, t=6, b=2.5); P2('~0,34! 30,26 50,40 88,50! 104,30! 100,-4! 0,-4!', FG, t=8, b=5); [S2(q, 8, 0.45, 0.45) for q in ('~6,20 30,14 60,-2', '~20,28 50,24 84,6', '~50,38 74,34 96,20')]; P2('~200,-4! 90,-4! 90,46! 150,56 200,60!', FG, t=8, b=5); O(0, 26, 9, 'gem:5c8cd8', set='copper:d08028', ry=11)
    with sleeves(): X('arm', -4, 24, FG, t=3, b=3); zig(24, 8, FG, 9, -73, 73, 8, t=4); X('arm', 22, 36, 'steel:98a088', t=1.5, b=1, **FSC); rim('arm', 36, 44, FO); zig(44, 10, 'steel:889078', 12, -73, 73, 4, t=2, pat=('scales', 7))
    with collar(lean=0.16, root=8): P('~-200,-14! 0,-6 200,-14! 200,14! -200,14!', FG, t=5, b=4); I('~-200,-11 0,-3 200,-11', 2, 'cloth:54c040')
    with br('cloth:1c3c20', 'cloth:283060', y=(76, 109)): [O(x, 92, 3.4, 'silver') for x in (37, 5, -27, -59, 68)]   # Bracers of the Eclipse
    with gl('leather:3c1a20', None, 'leather:4a2028', 'leather:1c0c10', GTUBE, y=60):   # Dog Training Gloves
        X('hand', 58, 70, 'cloth:4c443c', t=6, b=3, pat=('fur', 6)); zig(70, 9, 'cloth:4c443c', 24, -73, 73, 6, t=5, pat=('fur', 5)); X('hand', 97, 108, 'cloth:443c34', t=6, b=3, pat=('fur', 5)); zig(108, 6, 'cloth:443c34', 24, -73, 73, 5, t=5, pat=('fur', 5)); lace(0, 88, 95, 72, 'cloth:c8c0b0', 1, 0.1) if 0 else [(I(f'{x-3},87 {x+3},94', 1.7, 'cloth:c8c0b0'), I(f'{x+3},87 {x-3},94', 1.7, 'cloth:c8c0b0')) for x in range(-66, 73, 11)]; X('hand', 84, 86, 'leather:1c0c10', t=4, b=1)
    with wb('leather:34303c', 'leather:5c5c24', w=6): pl('~-30,113! -12,107 0,110! 12,107 30,113! 24,128 0,140! -24,128', 'steel:848088', 'steel:b8b4bc', 9, 4); pl('~-12,114! 0,118 12,114! 8,128 0,134! -8,128', 'steel:a09ca4', 'steel:d0ccd4', 11, 3); [I2(f'~{x},114 {x+20},124 {x+40},116', 2, 'leather:4c4458') for x in (40, 90, 140)]   # Mugger's Belt
    FS, FT = 'leather:1f3056', 'steel:c6cace'
    with hp(FS, FT, band='leather:483c39'): [ln(q, 2.4, FT) for q in ('~24,130 40,150 40,176', '~84,130 76,152 82,178')]; cod('leather:483c39', FT, 128, 160, 14)   # Leggings of Freedom and Sorrow
    with lg(FS, 'leather:483c39'): [ln(q, 2.4, FT) for q in ('~10,-4 24,20 12,42', '~44,-4 38,22 44,44')]; pl('~-22,44! 0,40 22,44! 22,62 0,74! -22,62', 'leather:483c39', FT, 6, 4); O(0, 56, 4.4, 'crystal:c6d8f0', ry=6, set='steel:6c7078')
    with bt('leather:392233', 'leather:664c33', 'leather:664c33', LOW, (60, 72)): [P(f'~{x-4},76! {x+4},76! {x*0.6},98!', 'glow:a11da1', t=5, b=1.5) for x in (-14, 0, 14)]; toe('leather:664c33', 132, 5); [P(f'~{x-5},142! {x+5},142! {x},156!', 'bone:c8b8a0', t=7, b=2) for x in (-22, 0, 22)]   # Boots of the Predator

with suit('leather102', 'rogue'):
    spartan('steel:343844', 'steel:6c7484')   # Cover of Silence
    winged('leather:241c30', 'copper:a8643c', 'copper:b8703c')   # Wyrmtongue Shoulders
    FR, FD, FK = 'cloth:8c2c10', 'cloth:6c1c0c', 'leather:b87c4c'
    with ch(FR, FK, FR, FD):   # Flamestrider Robes: sleeveless, laced and studded, over a gilt panel edged in fur
        [P(f'~-56,{y}! 0,{y+3} 56,{y}! 54,{y+5}! 0,{y+8} -54,{y+5}!', 'leather:4c2414', t=5, b=2) for y in (40, 62, 84, 104)]; [O(x, y + 5, 2.6, 'gold:d8b070') for y in (40, 62, 84, 104) for x in (-44, -22, 22, 44)]; lace(0, 14, 116, 7, FK, 10); I2('9,8 9,122', 2, FK); [S2(q, 8) for q in ('~20,20 26,60 20,100', '~38,20 46,60 38,110', '~60,30 70,70 62,116')]; P2('~52,-4! 74,-4! 86,40! 76,44! 60,20', 'leather:a8683c', t=6, b=3)
    with robe(wide=0.085):
        X('skirt', -4, 134, FR, t=2); folds('skirt', (66, 80, 96, 112, 130, 150, 170, 188), 2, 124, 8, 0.42, 0.45) if 'folds' in globals() else [S2(f'~{x},4 {x+5},60 {x},124', 9, 0.42, 0.45) for x in (66, 82, 100, 118, 138, 158, 178)]; P('~-8,-4! 8,-4! 40,30 58,80 62,134! -62,134! -58,80 -40,30', 'leather:2c2018', t=3, b=2); I2('~8,-4 42,30 60,80 64,134', 4, FK); pl('~-16,34! 0,26 16,34! 30,70 34,96! 0,112 -34,96! -30,70', 'gold:5c5028', 'gold:c0ac70', 6, 5); [ln(q, 2.4, 'gold:c0ac70') for q in ('~0,40 -14,64 0,86 14,64 0,40', '~-24,92 -8,84 0,98', '~24,92 8,84 0,98')]; zig(112, 14, 'cloth:3c3430', 40, h=12, t=5, pat=('fur', 7)); X('skirt', 128, 134, 'bone:a89878', t=6, b=2.5)
        X('skirt', -4, 8, 'leather:4c2414', t=6, b=3); [O(x, 2, 4.5, 'gold:d8b070', set='leather:2c140c') for x in range(-176, 200, 44)]
    with br('leather:5c2018', 'leather:7c3020', w=7): [P(q, 'leather:8c3c24', t=5, b=2.5) for q in ('~22,74! 52,74! 50,98! 24,98!', '~-30,74! 0,74! -4,98! -26,98!')]; [I(q, 1.8, 'bone:c0a888', closed=True) for q in ('~22,74! 52,74! 50,98! 24,98!', '~-30,74! 0,74! -4,98! -26,98!')]; [O(x, y, 2.4, 'steel:c0b0a0') for x in (11, 63, -44) for y in (68, 105)]   # Wristguards of Stability
    with gl('leather:14161c', None, 'steel:4c4c5c', 'black:06060a', GTUBE, y=70): rim('hand', 69, 76, 'steel:74748c', 7); rim('hand', 96, 103, 'steel:74748c', 7); [O(x, 86, 2.6, 'silver') for x in range(-60, 73, 26)]; [ln(f'~{x},108 {x+2},124 {x},136', 2.4, 'steel:5c6070') for x in (13, 37, 60)]; [P(f'~{x-6},138! {x+6},138! {x+4},150! {x-4},150!', 'steel:3c404c', t=5, b=3) for x in (2, 25, 48)]   # Bonefingers
    with wb('leather:2c2220', 'leather:443430', w=4): [(O(s * x, 121, r, 'crystal:c0c0e0', set='silver', ry=r * 1.5)) for x, r in ((0, 7), (24, 4.4), (46, 3.6), (76, 3.2), (106, 3.2), (138, 3.2), (170, 3.2)) for s in ((1, -1) if x else (1,))]; ring(0, 121, 10, 'silver', 2.4, 14)   # Taut Dragonhide Belt
    GH, GN = 'leather:2b1f19', 'glow:33b01d'
    with hp(GH, 'leather:544026', band='leather:544026'): [ln(q, 2, GN) for q in ('~20,132 44,146 40,172', '~40,146 62,140 80,150')]; cod('leather:544026', GN, 130, 164, 14)   # Ghostwoven Legguards
    with lg(GH, 'leather:544026'): [ln(q, 2, GN) for q in ('~-4,0 10,20 0,40', '~10,20 28,16 40,28', '~6,30 -14,36')]; knee('leather:544026', GN, 57); [I(f'~-30,{y} 0,{y+4} 30,{y}', 2, 'leather:544026') for y in (74, 80)]
    with boots(flare=[(46, 0.02), (90, 0.004), (150, 0)]):   # Sandstalker Ankleguards: teeth in rows on black hide; the foot bare in WoW, a plain shoe here
        X('boot', 44, 104, 'leather:14141c', t=3, b=3); zig(44, -6, 'cloth:2c3444', 16, -66, 66, 5, t=4); [(P(f'~{x-4.5},{y}! {x+4.5},{y}! {x},{y+15}!', 'bone:e8dcc4', t=6, b=2), I(f'{x+5.5},{y} {x+5.5},{y+15}', 1.6, 'copper:b05c20')) for y in (54, 74) for x in range(-60, 67, 12)]; I('-66,72 66,72', 2, 'leather:4c2c1c'); zig(96, 8, 'cloth:3c4454', 16, -66, 66, 5, t=4); X('boot', 102, 156, 'leather:3a2820', t=1.5, b=2); toe('leather:483028', 136, 3)

with suit('leather103', 'rogue'):
    spartan('leather:44282a', 'copper:80605c')   # Helm of the Vast Legions
    with pads(start=26, end=-70, long=0.36, wide=0.42):   # Fireguard Shoulders: two burning leaves, one over the other
        for y, m in ((44, 'leather:a42c10'), (0, 'leather:b83414')): pl(f'~-48,{y}! 0,{y-6} 48,{y}! 50,{y+30}! 24,{y+42} 0,{y+48}! -24,{y+42} -50,{y+30}!', m, 'steel:a08884', 6, 7, 5, dome=True); [P(f'~{x-7},{y+8}! {x+5},{y+6}! {x+8},{y+24} {x},{y+36}! {x-4},{y+22}', 'glow:e0480c', t=8, b=2) for x in (-24, 2, 26)]
    blade('-0.13,1.28 0.13,1.28 0.08,1.44 0.02,1.52 -0.06,1.42', 'steel:a08884', slot='shoulders', on='upperarm.l', both=True, x=0.20, thick=0.02)
    SR, SE_ = 'leather:a42410', 'leather:7c5044'
    with ch('leather:3c1a14', SE_, 'leather:5c1c10', 'leather:3c1a14'):   # Thick Silithid Chestguard: red shell in bone-brown edges
        pl('~-72,18! -30,24 0,14 30,24 72,18! 74,44 44,66 0,74! -44,66 -74,44', SR, SE_, 7, 8, 4, dome=True); [P(q, 'glow:d03c10', t=9, b=2) for q in ('~-40,30! 40,30! 26,38 10,34 -8,40 -26,34!',)]; [pl(f'~-{w},{y}! 0,{y+6} {w},{y}! {w-6},{y+18}! 0,{y+22} -{w-6},{y+18}!', SR, SE_, 6 - i * 0.3, 5, 3) for i, (y, w) in enumerate(((74, 40), (92, 34), (108, 30)))]; plates(['~44,70! 76,56! 78,88! 48,92!', '~44,96! 78,94! 72,122! 40,122!'], 'leather:7c2414', SE_, 5, 5, 2.4); I('~-50,8 -20,18 0,8 20,18 50,8', 3.4, SE_)
    with sleeves(): X('arm', -4, 44, 'leather:4a2018', t=2); pl('~0,-2! 37,-8 74,-2! 70,20 37,34! 4,20', SR, SE_, 6, 7, 3.4, dome=True); rim('arm', 40, 48, 'leather:2c1814')
    co('leather:4a2018', SE_)
    with bracers(off=0.02, flare=[(60, 0.02), (90, 0.006), (112, 0)]):   # Scaled Bracers of the Gorger: a shell buckled on
        [X('fore', y, y + 7, 'leather:3c2418', t=4, b=2.5) for y in (72, 85, 98)]; [buckle(-20, y + 3.5, 6, 5) for y in (72, 85, 98)]; [pl(f'~8,{y}! 37,{y-6} 66,{y}! 60,{y+17}! 37,{y+22} 14,{y+17}!', 'bone:a89c8c', 'copper:7c5440', 7 - i * 0.5, 5, 2.6) for i, y in ((2, 92), (1, 78), (0, 64))]
    with gl('leather:4c2414', None, 'leather:54281a', 'leather:241008', GCUFF, y=60):   # Gloves of Restoration
        X('hand', 60, 78, 'cloth:4c8c14', t=5, b=3); [I(f'-73,{y} 73,{y}', 2.4, 'gold:c89c20') for y in (62, 78)]; [P(f'~{x-6},69 {x},60 {x+6},69 {x},79', 'silver:d0d0d8', t=8, b=2.5) for x in (37, -36)]; [ln(q, 2, 'copper:b8641c') for q in ('~10,86 37,94 64,86', '~10,96 37,104 64,96', '~14,112 37,118 60,112')]
    with wb('leather:2d2328', 'leather:90a563', w=4):   # Belt of Slithering Serpents
        for q in ('~{0},121 {1},112 {2},121 {3},130 {4},121',): [ln('~' + ' '.join(f'{-200+i*12},{121+(8 if i%2 else -8)*s}' for i in range(34)), 4, m) for s, m in ((1, 'leather:207893'), (-1, 'leather:90a563'))]
        pl('~-14,110! 0,104 14,110! 16,122 6,136! -6,136! -16,122', 'leather:207893', 'leather:90a563', 9, 4); [O(s * 6, 117, 2.4, 'glow:f0d020') for s in (1, -1)]; [P(f'~{s*4-2},130! {s*4+2},130! {s*4},138!', 'bone:e8e0c8', t=11, b=1) for s in (1, -1)]
    CS, CG = 'leather:10241c', 'leather:1c4c34'
    with hp('leather:14141a', None, band='leather:1c241c', se=CS): P2('~18,130! 104,128! 104,178! 40,178!', CG, t=4, b=3); [O2(x, y, 2.4, 'gold:c8a44c') for x in range(36, 100, 12) for y in (148, 158, 168)]; [P2(f'~{x-4},116! {x+4},116! {x},130!', 'gold:c8984c', t=9, b=2) for x in (40, 90)]   # Crypt Stalker Leggings
    with lg(CS, None, 66): X('leg', 0, 34, CG, t=3, b=2); [O(x, y, 2.4, 'gold:c8a44c') for y in (8, 17, 26) for x in range(-60, 66, 12) if abs(x - 6) > 9]; P('0,-2 12,-2 12,36 0,36', 'silver:a8b0ac', t=7, b=3); I('6,2 6,32', 3, 'black:101814'); zig(38, 14, 'cloth:1c5c40', 20, -66, 66, 8, t=5, pat=('fur', 6)); X('leg', 58, 67, 'leather:0c1814', t=4, b=3)
    with bt('leather:3c2018', None, None, TALL, (30, 34), 'leather:241410'):   # Pads of the Dread Wolf: slate feathers, blue stones, a violet clawed toe
        X('boot', 32, 56, 'cloth:4c4a5c', t=5, b=3, pat=('fur', 9)); zig(56, 9, 'cloth:3c3a4c', 16, -66, 66, 6, t=5, pat=('fur', 6)); X('boot', 66, 98, 'cloth:7c1c1c', t=3, b=2); [O(x, 66, 3.6, 'crystal:a0c0f0', ry=5, set='steel:4c5064') for x in range(-55, 60, 22)]; [O(x, 84, 5, 'crystal:90b4e8', ry=8, set='steel:4c5064') for x in (-44, 0, 44)]; I('~-66,76 -20,72 0,78 20,72 66,76', 2, 'leather:301014'); X('boot', 97, 104, 'cloth:4c4a5c', t=6, b=2, pat=('fur', 4)); toe('cloth:5c4c94', 130, 5); [P(f'~{x-5},142! {x+5},142! {x},156!', 'bone:c8c8d8', t=7, b=2) for x in (-24, 0, 24)]

with suit('leather104', 'rogue'):
    hood('cloth:0c4c6c', 'cloth:0c3c54', 'glow:30c8f0', 'leather:1c4040', 'glow:ff3020')   # Cowl of the Guiltless
    flaps('leather:241a26', 'leather:4c3c48', None, 1)   # Taut Dragonhide Shoulderpads
    CSU, CT = 'leather:292929', 'steel:b0b1ae'
    with ch(CSU, 'steel:8d8d8c', CSU, 'leather:1c1c1c'):   # Chestpiece of Suspicion: grey plates on black, buckled at the side
        [pl(q, 'leather:3c3c3c', CT, 5, 5, 2.4) for q in ('~4,12! 40,8 74,16! 78,48 50,62 4,66!', '~-4,12! -40,8 -74,16! -78,48 -50,62 -4,66!')]; [pl(f'~-50,{y}! 0,{y+6} 50,{y}! 46,{y+16}! 0,{y+22} -46,{y+16}!', 'leather:343434', 'steel:8d8d8c', 5, 4) for y in (68, 86, 102)]; [O2(x, y, 2.6, CT) for x, y in ((16, 22), (62, 24), (60, 46), (40, 76), (38, 94))]; [buckle(s * 74, y, 6, 5) for s in (1, -1) for y in (76, 96)]; I('0,10 0,66', 3, 'black:101010')
    sl(CSU, 'steel:8d8d8c', 48); co('leather:3c3c3c', CT)
    with br('leather:3c5030', 'leather:74583c', w=6): zz('fore', 87, 5, 'leather:5c7c48', 18, 1.8); [O(x, 67, 2.4, 'steel:b0a890') for x in (10, 64, -30)]   # Beetle Scaled Wristguards
    with gl('leather:6c3810', None, 'leather:5c3414', 'leather:2c1406', GCUFF, y=58):   # Aged Core Leather Gloves
        rim('hand', 57, 64, 'leather:8c5424', 7); X('hand', 72, 86, 'leather:241408', t=4, b=2); zz('hand', 79, 4, 'gold:d8a02c', 14, 2.4); [ln(f'~-73,{y} 0,{y+3} 73,{y}', 2, 'copper:a8642c') for y in (91, 98)]; [ln(q, 2, 'copper:c88c50') for q in ('~20,112 37,106 54,112 37,124 20,112',)]
    with wb('leather:4c2414', 'leather:34180c', w=3): ribs3('leather:4c2414', 'crystal:30a098')   # Thick Qirajihide Belt
    SA, SAP, SAO = 'leather:4c281c', 'bone:9c9484', 'copper:b06030'
    with hp(SA, None, band='bone:8c8878'): plates(['~40,132! 74,128! 96,150! 80,176! 52,172!'], SAP, SAO, 6, 5, 2.4); I2('~18,130 30,150 26,176', 3, SAO)   # Salamander Scale Pants
    with lg(SA, 'copper:6c3c24'): [pl(f'~-20,{y}! 6,{y-5} 32,{y}! 30,{y+13}! 6,{y+18} -18,{y+13}!', SAP, SAO, 6, 5, 2.4) for y in (0, 17, 33)]; knee(SAP, SAO, 60, 0.95); pl('~-16,76! 0,72 16,76! 12,87 -12,87', SAP, SAO, 5, 4); [I(q, 2.4, SAO) for q in ('~-32,4 -26,24 -34,44', '~46,4 40,24 48,44')]
    with bt('leather:5c3010', None, None, WIDE, (34, 38), 'leather:34200c'):   # Boots of the Shadow Flame
        X('boot', 34, 64, 'leather:5c3814', t=4, b=4); [S(f'~-60,{y} 0,{y+3} 60,{y}', 7) for y in (42, 50, 57)]; X('boot', 61, 68, 'gold:b8901c', t=6, b=3); [P(f'~-24,{y}! 0,{y+8} 24,{y}! 22,{y+9}! 0,{y+16} -22,{y+9}!', 'leather:8c4414', t=5, b=3) for y in (72, 84, 96)]; [I(f'~-44,{y+7} 0,{y} 44,{y+7}', 3, 'leather:8c6c1c') for y in (116, 130)]; toe('leather:4c3c14', 138, 4)

with suit('leather105', 'rogue'):
    mask('leather:6a4336', 'bone:c5beb3', lambda: [P2(f'~{x},190! {x+11},188! {x+7},212!', 'bone:c5beb3', t=6, b=2) for x in (2, 18, 34)] + [P2('~50,172! 90,160! 84,178!', 'cloth:334a4b', t=5, b=1), I2('~0,186 24,188 52,182', 2.4, 'black:1c100c')])   # The Savager's Mask
    winged('leather:3c3014', 'gold:98803c', 'steel:8494a4')   # Animist's Spaulders
    FU, FE, FB_ = 'leather:2c2624', 'steel:645c5c', 'glow:38b0f0'
    with ch(FU, FE, FU, 'cloth:24244c'):   # Fungi-Stained Coverings: dark plates, blue lights, fur on the straps
        pl('~-44,26! 0,18 44,26! 40,50 0,72! -40,50', 'steel:504c50', FE, 7, 6, 3); P('~0,30 7,42 0,60 -7,42', FB_, t=11, b=2); [ln(q, 2.4, FE) for q in ('~-32,30 -14,44 0,68', '~32,30 14,44 0,68')]; P2('~26,-4! 52,-4! 58,30! 34,34!', 'leather:241c18', t=8, b=3); [O2(40, y, 2.4, 'steel:8c8484') for y in (6, 18)]; zig(-2, -5, 'cloth:1c1614', 6, 22, 60, 5, t=6, pat=('fur', 5)) if 0 else None; pl('~-52,74! 0,84 52,74! 50,92! 0,100 -50,92!', 'leather:342e44', None, 5, 4); [I2(q, 2.2, FE) for q in ('~10,80 30,84 50,76', '~46,58 60,72 76,70')]; pl('~-54,94! -20,90 0,98 20,90 54,94! 44,122! -44,122!', 'steel:504c50', FE, 7, 6, 3); O(0, 106, 6, FB_, ry=4, set='steel:8c8484'); plates(['~56,40! 84,30! 84,64! 60,70!', '~60,76! 84,70! 82,120! 56,120!'], 'leather:3a3230', FE, 5, 4)
    with sleeves(): X('arm', 36, 52, 'leather:2c2018', t=4, b=3); [I(f'~{x-6},44 {x},39 {x+6},44 {x},49 {x-6},44', 2, 'copper:7c6038') for x in range(-60, 73, 19)]; zig(36, -6, 'cloth:241c18', 16, -73, 73, 4, t=4, pat=('fur', 5)); zig(52, 6, 'cloth:241c18', 16, -73, 73, 4, t=4, pat=('fur', 5))
    with bracers(off=0.022, flare=[(56, 0.045), (80, 0.01), (112, 0)]):   # Qiraji Execution Bracers: blue shell
        X('fore', 74, 100, 'crystal:1450a8', t=3, b=3); pl('~4,60! 37,54 70,60! 72,80 60,100! 37,106! 14,100! 2,80', 'crystal:1c60c0', 'gold:c8a860', 7, 7, 3.4, dome=True); [ln(q, 2, 'crystal:60a8f0') for q in ('~20,66 37,84 30,100', '~54,66 44,80 46,98')]; I('~5,63 37,57 69,63', 3, 'cloth:7c58b8'); zig(100, 8, 'crystal:103c80', 11, -73, 73, 5, t=4)
    with gl('leather:4c5c34', None, 'leather:5c6c40', 'leather:24301a', GDRUM, y=59):   # Gauntlets of New Life
        [rim('hand', a, b, 'copper:a07438', 7) for a, b in ((58, 63), (74, 78), (90, 94))]; X('hand', 78, 90, 'leather:4c5c2c', t=4, b=1); scroll('hand', 84, 3.6, 'gold:a89848', 18, 1.8); rim('hand', 101, 106, 'copper:a07438', 5)
    with wb('cloth:142458', 'cloth:0c1838', w=3): ribs3('cloth:142458', 'gold:c08444')   # Belt of Never-Ending Agony
    AN, AG = 'leather:6c5420', 'steel:98a4a8'
    with hp(AN, AG, band=AG, se=AN): cod('leather:7c6428', AG, 128, 164, 16); [ln(q, 3, AG) for q in ('~22,132 44,150 40,178', '~96,130 74,146 82,178')]; P2('~52,146! 68,140 66,160 56,172!', 'leather:4c3c14', t=5, b=2)   # Animist's Leggings
    with lg(AN, AG): [ln(q, 3, AG) for q in ('~-30,0 -8,20 -24,44', '~44,-2 22,18 40,44', '~-8,20 6,34 22,18')]; P('~0,6! 12,2 16,14 6,26! -2,16', 'leather:3c3418', t=5, b=2); pl('~-20,48! 0,42 20,48! 14,64 0,70! -14,64', 'leather:7c6428', AG, 6, 4, 2.4); [ln(q, 3, AG) for q in ('~-26,60 -10,74 -20,88', '~26,60 10,74 20,88')]
    with bt('leather:6c5420', None, None, [(40, 0.02), (90, 0.006), (150, 0)], (40, 44), 'leather:3c3410'):   # Animist's Boots
        [rim('boot', a, b, AG, 6) for a, b in ((40, 47), (55, 60), (98, 103))]; [ln(q, 3, AG) for q in ('~-20,62 -4,72 -6,96', '~20,62 4,72 6,96')]; P2('~10,66! 24,64! 22,92! 12,94!', 'leather:44302c', t=4, b=2); [I2(f'{x},70 {x+5},86', 1.4, AG) for x in (36, 42)]; toe('leather:5c5414', 126, 4); [ln(q, 3, AG) for q in ('~-40,130 0,120 40,130',)]; P('~-14,130! 0,126 14,130! 0,142!', 'leather:44302c', t=6, b=2)
