# The bosses' own leather, sheets 106 to 111.
from bosshide import *

with suit('leather106', 'rogue'):
    hood('leather:3c2838', 'cloth:1c4444', 'cloth:2c6c60')   # Grimgrin Faceguard: a horned hood, a long violet mask, tusks at the jaw, green eyes
    with helm(off=0.034, bulge=lambda x, y: 0.05 * np.exp(-(x / 34) ** 2 - ((y - 190) / 44) ** 2)):
        P('~-108,100! 0,92 108,100! 112,190 90,226! -90,226! -112,190', 'black:0a0c0a', t=1, b=1); [P(f'~{s*12},152! {s*44},138 {s*76},134! {s*66},154 {s*30},162!', 'glow:3cf05c', t=4, b=1) for s in (1, -1)]; P('~-40,166! 0,150 40,166! 60,200 44,254! 0,270 -44,254! -60,200', 'leather:4c2c4c', t=6, b=4, dome=True); [I(f'~{x},176 {x*1.2},214 {x},258', 2, 'leather:241424') for x in (-24, -8, 8, 24)]; P('~-44,158! 0,142 44,158! 40,172! 0,166 -40,172!', 'copper:8c4430', t=9, b=4); [P(f'~{s*46},238! {s*62},236! {s*66},212!', 'bone:e0d0b0', t=9, b=2.5) for s in (1, -1)]; [P(f'~{s*30},252! {s*42},248! {s*40},228!', 'bone:e0d0b0', t=9, b=2.5) for s in (1, -1)]; P('~-14,20! 14,20! 12,96! 0,108! -12,96!', 'leather:54303c', t=7, b=4)
    horn('0.34,1.66,0.06 0.52,1.62,0.06 0.68,1.72,0.06 0.72,1.96,0.06', [0.085, 0.08, 0.06, 0.004], 'bone:c8a888'); horn('0.32,1.67,0.06 0.45,1.63,0.06', [0.11, 0.10], 'leather:4c2820')
    drums('leather:4c3c34', 'cloth:243468', 'leather:8c7868')   # Spaulders of the Monstrosity
    SJ, SG = 'leather:4a2b10', 'gold:b07c1c'
    with ch(SJ, SG, SJ, 'leather:34200c'):   # Stonebough Jerkin: leaves of amber laid like bark
        [P2(f'~{x-9},{y}! {x+9},{y}! {x+7},{y+14} {x},{y+22}! {x-7},{y+14}', 'leather:7c5018' if (i + j) % 2 else 'leather:8c5c1c', t=8 - j * 0.7, b=3) for j, y in enumerate((14, 30, 46)) for i, x in enumerate((14, 34, 54, 74))]; P('-6,8 6,8 6,124 -6,124', 'leather:341c08', t=5, b=2); lace(0, 14, 118, 9, 'leather:aa6a22', 8); X('torso', 74, 84, 'leather:aa6a22', t=6, b=3); [O(x, 79, 3, SG) for x in range(-90, 100, 18) if x]; [S2(q, 9) for q in ('~16,92 40,96 80,90', '~16,108 40,112 74,106')]; I2('~14,124 40,118 70,122', 2.4, SG)
    sl(SJ, SG); co('leather:7c5018', SG)
    with br('leather:10201a', 'leather:1c2c20', w=5): tribal('fore', 86, 'gold:9c9034')   # Swarm Bindings
    with gl('cloth:4c6c14', None, 'leather:7c4420', 'leather:1c2c08', [(58, 0.02), (82, 0.10), (86, 0.10), (88, 0.006), (170, 0)], y=58): X('hand', 56, 66, 'cloth:4c6c14', t=5, b=3); X('hand', 80, 88, 'cloth:4c6c14', t=6, b=3); [O(x, 73, 2.8, 'steel:c0b8a8') for x in range(-60, 73, 26)]; I('-73,68 73,68', 1.8, 'leather:4c2410'); [I(f'-73,{y} 73,{y}', 1.8, 'leather:2c1408') for y in (93, 100)]; X('hand', 88, 106, 'leather:6c3818', t=2, b=2)   # Bile-Covered Gauntlets
    with wb('leather:1c1c1a', 'steel:4c4c44', w=3): [ln(q, 3.4, 'steel:a8a89c') for s in (1, -1) for a in (0, 62, 124) for q in (f'~{s*(a+16)},112 {s*(a+30)},120 {s*(a+20)},132', f'~{s*(a+28)},130 {s*(a+44)},124 {s*(a+58)},112', f'~{s*(a+44)},124 {s*(a+58)},130')]; pl('0,108 13,121 0,136 -13,121', 'steel:6c6c60', 'steel:c8c8b8', 9, 3); P('0,114 7,121 0,130 -7,121', 'glow:f0c030', t=11, b=1.5)   # Blistered Belt of Decay
    SB, SB2, SB3 = 'leather:572228', 'leather:a67360', 'cloth:2ca9b0'
    with hp(SB, SB2, band=SB2): [P2(f'~{x-7},{y}! {x+7},{y}! {x+3},{y+18} {x},{y+26}!', SB3 if i % 2 else 'leather:7c3438', t=5 + i % 2, b=2) for i, (x, y) in enumerate(((36, 130), (54, 128), (72, 128), (90, 128)))]; [I2(f'{x},132 {x},150', 1.4, 'cloth:a0e0e0') for x in (54, 90)]   # Soulfeather Breeches
    with lg(SB, SB2): [P(f'~{x-7},-4! {x+7},-4! {x+3},20 {x},30!', m, t=5, b=2) for x, m in ((-20, SB3), (4, 'leather:7c3438'), (28, SB3))]; knee(SB2, 'leather:d0a088', 56); [S(q, 7) for q in ('~-24,36 4,42 32,34',)]; X('leg', 72, 78, SB2, t=4, b=2)
    with bt('leather:2d2226', 'leather:aca44f', 'leather:855c4c', CUFF): [X('boot', y, y + 6, 'leather:855c4c', t=4, b=2.5) for y in (70, 86)]; [P(f'{x-6},{y-1} {x+6},{y-1} {x+6},{y+7} {x-6},{y+7}', 'gold:aca44f', t=7, b=2) for x in (0,) for y in (70, 86)]; toe('leather:855c4c', 134, 4); stitch('~-40,128 0,120 40,128', 'leather:aca44f')   # Fask's Preserved Boots

with suit('leather107', 'rogue'):
    with helm(bulge=CAP(0.035, 20)):   # Cover of Ursol the Wise: a green dome with a light in it, copper brows, cheek guards to two points, the chin bare
        X('head', -4, 112, 'steel:2c5c30', t=2, b=3); [S2(q, 9) for q in ('~40,20 60,60 60,100', '~120,20 130,60 120,100', '~200,20 210,60 200,100')]; P2('~200,100! 304,100! 304,220! 190,210 120,220! 110,100!', 'leather:4c1c20', t=2, b=3); X('head', 100, 114, 'copper:7c3c28', t=6, b=3); P('~-30,104! 0,24 30,104! 0,122', 'copper:7c3c28', t=7, b=3); P('~-20,98! 0,40 20,98! 0,108', 'glow:70d820', t=8, b=2)
        P2('~0,116! 40,112 100,110! 104,150! 60,134 20,150! 0,142!', 'copper:8c4430', t=8, b=4); [P(f'~{s*16},156! {s*44},140 {s*78},142! {s*60},158 {s*30},164!', 'glow:90f020', t=3, b=1) for s in (1, -1)]; P2('~0,158! 30,168 84,154! 108,140! 116,190 96,240 70,284! 60,230 40,200! 0,186!', 'copper:7c3428', t=6, b=5); I2('~0,160 30,170 84,156', 2.4, 'copper:c08060'); I2('~70,282 60,230 40,202 0,188', 3, 'copper:b06c50'); P2('~78,176! 104,166! 104,200 82,240!', 'leather:541820', t=8, b=4)
    horn('0,2.06,0.16 0,2.20,0.14 0,2.34,0.06', [0.06, 0.045, 0.003], 'copper:8c4430', both=False)
    drums('leather:44302c', 'cloth:642430', 'leather:7c6458')   # Spaulders of Resumed Battle
    BV, BR = 'leather:2e2f2e', 'cloth:932f22'
    with ch(BV, 'steel:aea6a0', BV, 'leather:1c1d1c'):   # Bloodsea Brigand's Vest: open over red cloth, a bandolier across
        P('~-34,-4! 34,-4! 22,60 26,126! -26,126! -22,60', BR, t=1.5, b=2); [S(q, 8) for q in ('~-14,20 0,60 -10,110', '~14,14 6,50 12,112')]; [I2(q, 2.4, 'steel:aea6a0') for q in ('~34,0 22,60 26,124',)]; [O2(31 - abs(y - 60) * 0.02, y, 3, 'gold:c8a050') for y in (24, 48, 72, 96)]; P('-76,20 -62,10 74,86 62,98', 'leather:5c3820', t=8, b=3); [P(f'{x-6},{y-4} {x+4},{y-10} {x+10},{y+6} {x},{y+12}', 'leather:7c5030', t=10, b=2.5) for x, y in ((-46, 30), (-22, 43), (2, 57), (26, 70), (48, 83))]; P2('~48,102! 74,98! 72,122! 48,124!', 'leather:3c3d3c', t=5, b=3)
    sl(BV, 'steel:aea6a0'); co(BR, 'steel:aea6a0')
    with br('leather:14181a', 'leather:2c2c28', w=5): tribal('fore', 84, 'copper:a88454'); [P(f'~{x-8},101! {x+8},101! {x+2},92!', 'glow:a84010', t=3, b=1) for x in (37, -10, -56)]   # Cuffs of Dark Shadows
    with gl('leather:7c4c20', None, 'leather:4c2c18', 'leather:2c1808', GCUFF, y=58): rim('hand', 57, 63, 'leather:7c4c30', 6); [(X('hand', y, y + 8, 'bone:b8a088', t=4, b=2), [P(f'{x-5},{y+8} {x},{y} {x+5},{y+8}', 'leather:4c2414', t=5, b=1) for x in range(-66, 73, 14)]) for y in (68, 96)]; I('-73,86 73,86', 3, 'leather:241408'); [S(q, 6) for q in ('~10,114 37,120 64,114',)]   # Gloves of Ebru
    with wb('cloth:301444', 'copper:8c5c2c', w=5): [l1(f'~{s*22},130 {s*34},114 {s*52},118 {s*62},132 {s*78},114', 3.4, 'gold:b8843c') for s in (1, -1)]; [l1(f'~{s*88},130 {s*100},114 {s*118},118 {s*128},132 {s*144},114 {s*170},128', 3.4, 'gold:b8843c') for s in (1, -1)]; pl('0,104 15,113 10,138 0,142 -10,138 -15,113', 'copper:9c6c34', 'gold:e0b468', 9, 3); P('0,111 7,117 0,133 -7,117', 'crystal:f0c878', t=11, b=2)   # Girdle of Lenience
    WL, WN, WE = 'leather:143c48', 'leather:241c4c', 'steel:6c7484'
    with hp(WL, WE, band='leather:1c2430', se=WN): P2('~28,126! 104,124! 104,178! 60,178!', WN, t=4, b=3, pat=('drake', 13, 16)); I2('~28,128 60,176', 3, WE); I2('104,126 104,176', 3, WE)   # Warpscale Leggings
    with lg(WL): P('~12,-6! 50,-6! 52,34! 20,30!', WN, t=5, b=3, pat=('drake', 13, 16)); I('~12,-4 20,30 52,34', 3, WE); [ln(q, 3.4, 'leather:7c4c20') for q in ('~-34,18 -10,26 18,20', '~-34,30 -10,36 20,30')]; pl('~-16,60! 6,54 26,60! 24,88! -14,88!', 'leather:241c28', WE, 6, 4, 2.4); I('4,60 4,86', 2, WE)
    swirlboots('leather:94645c', 'leather:1c2018', 'leather:24143c', 'leather:5c3828')   # Boots of the Follower

with suit('leather108', 'rogue'):
    hornedmask('leather:24505c', 'leather:1c2c38', 'steel:7c9098', 'bone:a8a0a4', 'cloth:94908c')   # Hood of the Furtive Assassin
    leaves('leather:2c1c60', 'cloth:5038a8', 'steel:7c7484')   # Mantle of the Dusk-Dweller
    GC, GG = 'leather:5e381d', 'gold:ac8647'
    with ch(GC, GG, GC, 'leather:442814'):   # Gnarled Chestpiece of the Ancients: roots knotted over bark
        P2('~6,8! 40,2 80,10! 84,50 54,64 6,70!', 'bark:6c4424', t=5, b=6, dome=True); [ln(q, 5, 'leather:8c6034') for q in ('~2,16 20,30 46,28 80,14', '~2,60 22,46 50,50 84,40', '~20,30 26,50 14,72 30,98 20,122', '~50,50 60,78 46,100 58,122', '~30,98 48,96')]; O(0, 40, 11, 'crystal:898279', set=GG); ring(0, 40, 6, GG, 2); [P2(f'~{x},{y}! {x+10},{y-4} {x+14},{y+5}! {x+4},{y+7}', 'cloth:5c7028', t=8, b=2) for x, y in ((30, 20), (62, 44), (36, 78), (58, 104))]; X('torso', 82, 88, GG, t=4, b=2)
    with sleeves(): X('arm', -4, 46, GC, t=2); [ln(q, 4, 'leather:8c6034') for q in ('~0,8 30,16 74,6', '~10,40 34,26 64,40')]; rim('arm', 38, 46, GG)
    co('leather:8c6034', GG)
    shellcuff('leather:14141a', 'leather:3c3474', 'steel:5c5c74')   # Bracers of Finesse
    with gl('leather:18181a', None, 'cloth:1c1c44', 'leather:0a0a0a', [(58, 0.02), (80, 0.09), (84, 0.09), (86, 0.004), (170, 0)], y=58): X('hand', 56, 63, 'steel:7c7c88', t=6, b=3); X('hand', 80, 87, 'steel:7c7c88', t=6, b=3); [P(f'~{x-3},63! {x+3},63! {x+1},80! {x-1},80!', 'steel:7c7c88', t=5, b=2) for x in range(-60, 73, 24)]; X('hand', 87, 130, 'leather:1c1c1e', t=2, b=2); [I(f'~-73,{y} 0,{y+3} 73,{y}', 2, 'leather:4c4c50') for y in (94, 104, 116, 126)]   # Master Thief's Gloves
    with wb('cloth:94949c', 'cloth:3c3c44', w=3): X('belt', 110, 132, 'cloth:a4a4ac', t=4, b=2, pat=('fur', 8)); O(0, 120, 19, 'gold:d8b018', ry=17, set='leather:2c1c10'); O(0, 117, 12, 'cloth:2c1c6c', ry=9); P('~-12,113! 0,108 12,113! 0,118!', 'gold:f0dc60', t=12, b=1.5)   # Moonrage Girdle
    ER, EE = 'leather:4c1c20', 'steel:8c8484'
    with hp(ER, EE, band='leather:5c2428'): [ln(q, 3, EE) for q in ('~0,132 24,128 40,142 60,132', '~20,150 44,156 50,176', '~70,136 90,150 76,170')]; P2('~52,140! 72,138! 78,164! 60,170!', 'leather:642c2c', t=5, b=3)   # Earthsoul Leggings
    with lg(ER): [ln(q, 3, EE) for q in ('~-30,2 0,14 30,0', '~-20,24 6,34 30,22 44,30')]; pl('~-18,34! 6,28 28,34! 26,52 4,60! -16,52', 'leather:642c2c', EE, 6, 4, 2.4); [pl(f'~-20,{y}! 4,{y-4} 26,{y}! 24,{y+9}! 4,{y+13} -18,{y+9}!', 'leather:5c2428', 'leather:8c4c48', 5, 3) for y in (62, 71, 80)]
    swirlboots('leather:6c6434', 'leather:14241c', 'leather:10301c', 'leather:2c2c18')   # Boots of Septic Wounds

with suit('leather109', 'rogue'):
    hornedmask('leather:8c4414', 'leather:54240c', 'gold:a07c34', 'bone:b8946c', 'cloth:988878')   # Mask of the Watcher
    thorns('leather:14343c', 'leather:0c2030')   # Mantle of the Unforgiven
    thornchest('leather:141a16', 'leather:341018', 'leather:1c7c48', 'steel:a8b4ac', 'crystal:1c8c44')   # Midnight Chestguard
    with br('cloth:1c1c40', 'steel:7c8494', y=(74, 109), w=9): [O(x, 92, 3.4, 'steel:a0a8b4') for x in range(-60, 73, 24)]   # Shackles of Quagmirran
    tongued('leather:3c1418', 'steel:848484', 'steel:c0b8b8', False)   # Mitts of the Treemender
    with wb('leather:6c3818', 'cloth:24481c', w=7): [P2(f'~{x-5},121 {x},115 {x+5},121 {x},127', 'steel:c0c4b8', t=6, b=2) for x in (50, 76, 102, 128, 154, 180)]; pl('~-28,108! -14,112 0,106 14,112 28,108! 24,122 30,136! 14,131 0,139 -14,131 -30,136! -24,122', 'copper:8c4420', 'copper:d08848', 9, 4); [ln(q, 2, 'copper:e0a060') for q in ('~-14,116 -8,128 0,116 8,128 14,116', '~-20,113 -18,122 -21,131', '~20,113 18,122 21,131')]   # Lurker's Grasp
    MI, MR, ME_ = 'leather:2c2834', 'leather:3c141c', 'steel:5c5868'
    with hp(MR, ME_, band='leather:443c4c', se=MI): plates(['~26,130! 104,126! 104,178! 56,178!'], MI, ME_, 5, 4); [ln(q, 2.2, ME_) for q in ('~40,136 70,144 100,136', '~50,150 74,156 100,150', '~58,164 78,170 100,164')]   # Leggings of Murderous Intent
    with lg(MR): pl('~6,-6! 50,-6! 52,38! 14,40!', MI, ME_, 5, 4); [I(f'~12,{y} 30,{y+4} 50,{y}', 2.2, ME_) for y in (6, 16, 26)]; knee('leather:3c3848', ME_, 54); pl('~-22,68! 2,64 24,68! 20,88! -18,88!', MI, ME_, 5, 4); [S(q, 5) for q in ('~-30,10 -20,20 -30,30',)]
    with bt('leather:241a14', None, None, WIDE, (34, 38), 'leather:0c2414'):   # Barkchip Boots
        X('boot', 34, 68, 'leather:26262a', t=4, b=4); [ln(q, 2.8, 'leather:54545a') for q in ('~8,44 26,40 34,50 26,58 18,52 24,48', '~-8,44 -26,40 -34,50 -26,58 -18,52 -24,48', '~44,42 56,50 46,60')]; zig(68, 8, 'leather:26262a', 14, -66, 66, 6, t=4); X('boot', 98, 104, 'leather:3c2c20', t=4, b=2); toe('cloth:14402c', 134, 4)

with suit('leather110', 'rogue'):
    watcherface('leather:4c4668', 'cloth:40384c', 'glow:f0c040')   # Guise of the Midgard Serpent
    with pads(at=(0.18, 1.28, 0), start=14, end=-30, long=0.38, wide=0.42):   # Lunar-Claw Pauldrons: bearskin, moons of amber, claws hanging
        P('~-50,0 0,-8 50,0! 52,84! -52,84!', 'leather:4c3418', t=5, b=6, pat=('fur', 9)); zig(82, 8, 'leather:3c2810', 7, -52, 52, 6, t=5, pat=('fur', 8)); O(18, 14, 15, 'gold:d8b020', set='leather:6c4c1c'); [I(q, 1.6, 'gold:8c6410') for q in ('8,8 28,20', '26,4 14,26')]; [O(x, y, 6, 'gold:c89c20', set='leather:6c4c1c') for x, y in ((14, 44), (-18, 30), (0, 66))]
    for x, z, y in ((0.30, 0.18, 1.18), (0.40, 0.19, 1.14), (0.52, 0.12, 1.12), (0.56, 0.0, 1.10), (0.52, -0.12, 1.12), (0.38, -0.18, 1.14)): horn(f'{x},{y},{z} {x+0.02},{y-0.10},{z*1.05} {x},{y-0.22},{z}', [0.04, 0.035, 0.003], 'bone:d0c8b8', slot='shoulders', on='upperarm.l')
    for z in (0.10, -0.08): horn(f'0.44,1.32,{z} 0.52,1.40,{z*1.1}', [0.045, 0.004], 'gold:c89c20', slot='shoulders', on='upperarm.l')
    thornchest('leather:141c34', 'leather:4c1c74', 'steel:4c549c', 'cloth:8c5cb8', 'copper:c86c24')   # Nether Shadow Tunic
    featherguard('leather:20222c', 'leather:4c3018', 'steel:4c5468')   # Forestheart Bracers
    tongued('leather:3c1c20', 'steel:747478', 'steel:b0a8a8', True)   # Liar's Tongue Gloves
    with wb('leather:b08868', None, (112, 133)): [(ln(f'~{s*2},132 {s*14},118 {s*40},113', 3.2, 'leather:6c3420'), ln(f'~{s*4},134 {s*24},124 {s*60},118', 3, 'leather:e0c0a0'), ln(f'~{s*30},132 {s*60},126 {s*96},114', 3, 'leather:7c4830'), ln(f'~{s*80},132 {s*110},124 {s*150},114', 3, 'leather:e0c0a0'), ln(f'~{s*130},132 {s*160},126 {s*196},116', 3, 'leather:7c4830')) for s in (1, -1)]; P('~-5,113! 0,118 5,113! 3,126 0,136! -3,126', 'cloth:3c7024', t=7, b=2)   # Cord of Nature's Sustenance
    SD, SM_ = 'leather:18162c', 'steel:7c8090'
    with hp(SD, SM_): X('torso', 116, 126, 'steel:5c7080', t=5, b=3); P('~-24,118! 24,118! 14,130 0,136! -14,130', 'glow:80e8f8', t=7, b=2); [ln(q, 4, SM_) for q in ('~10,138 30,134 60,130 96,132', '~14,150 40,150 60,176', '~66,140 80,156 78,178')]; [P2(f'~{x},132! {x+14},130! {x+6},150!', SM_, t=6, b=2) for x in (30, 58)]   # Shady Dealer's Pantaloons
    with lg(SD, None, 64): [ln(q, 4, SM_) for q in ('~-20,-2 4,18 -8,44', '~40,-4 20,22 30,50', '~-28,26 -14,40 -24,54')]; pl('~-14,42! 4,36 22,42! 16,58 4,64! -10,58', 'steel:4c5060', SM_, 6, 3); P('~34,8! 44,6! 42,22! 36,24!', 'glow:60d8f0', t=5, b=1); X('leg', 58, 65, 'steel:3c3c4c', t=5, b=3)
    wavecuffs('leather:14343c', 'leather:1c4c54', 'cloth:1470a0')   # Boots of the Unjust

with suit('leather111', 'rogue'):
    watcherface('leather:4a4a60', 'cloth:262634', 'glow:20e848', 'glow:20e848')   # Garona's Guise
    thorns('leather:4c1c20', 'leather:341018')   # Forest Wind Shoulderpads
    TB, TG = 'leather:403c1c', 'bone:a6ac53'
    with ch(TB, TG, TB, 'leather:2c2a14'):   # Shadowtooth Trollskin Breastplate: warty hide, a necklace of tusks
        [O2(x, y, r, 'leather:565224') for x, y, r in ((30, 60, 4), (50, 74, 3), (66, 58, 4), (26, 90, 3), (44, 104, 4), (68, 92, 3), (74, 112, 3))]; P2('~50,-4! 66,-4! 74,40! 60,66 54,30', 'leather:7e7533', t=5, b=3); ln('~-60,6 -34,26 0,32 34,26 60,6', 4, 'leather:7c5c30'); [P(f'~{x-6},{y}! {x+6},{y}! {x+k},{y+h}!', TG, t=8, b=3) for x, y, h, k in ((0, 32, 34, 0), (-17, 30, 26, -2), (17, 30, 26, 2), (-34, 24, 22, -4), (34, 24, 22, 4), (-50, 14, 18, -5), (50, 14, 18, 5))]; X('torso', 82, 90, 'leather:7e7533', t=5, b=3); stitch('~-70,98 0,104 70,98', TG); [S2(q, 9) for q in ('~10,74 40,70 80,76', '~14,112 40,108 70,116')]
    sl(TB, 'leather:7e7533'); co('leather:7e7533', TG)
    featherguard('leather:1c2030', 'leather:5c4020', 'copper:8c7050')   # Eversong Cuffs
    with gl('leather:26262e', 'steel:a8a9ae', back='leather:34343e'): X('hand', 76, 88, 'bone:d4caaa', t=5, b=3); [P(f'~{x-5},86! {x-3},78 {x},72! {x+3},78 {x+5},86!', 'glow:f08020', t=7, b=1.5) for x in range(-60, 73, 19)]; [P(f'~{x-6},140! {x+6},140! {x},154!', 'bone:d4caaa', t=6, b=2.5) for x in (2, 25, 48)]   # Gloves of the Searing Grip
    with wb('leather:36424b', 'leather:919fa5'): [(I(f'{x-5},113 {x+5},130', 2.6, 'cloth:bbc1c1'), I(f'{x+5},113 {x-5},130', 2.6, 'cloth:bbc1c1')) for x in list(range(28, 196, 20)) + list(range(-188, -20, 20))]; pl('~-18,106! 18,106! 18,137! -18,137!', 'steel:919fa5', 'steel:d8dcdc', 8, 4); P('~-10,113! 10,113! 10,130! -10,130!', 'leather:1c2428', t=9, b=2); I('-14,121 8,121', 3, 'steel:bbc1c1')   # Gronn-Stitched Girdle
    KB, KC, KG = 'leather:3c2418', 'copper:7c4a34', 'cloth:1c4c2c'
    with kilt(wide=0.05):   # Kilt of Immortal Nature
        X('skirt', -4, 134, KB, t=2); folds_((60, 78, 96, 116, 138, 160, 182), 14, 110); P('~-26,2! 26,2! 34,60 40,112! -40,112! -34,60', KG, t=4, b=2); [(ln(f'~{s*2},{y+4} {s*18},{y} {s*32},{y+6} {s*44},{y-4}', 4.6, KC)) for y in (22, 36, 50, 64) for s in (1, -1)]; [ln(q, 4, KC) for q in ('~-18,80 0,72 18,80 14,96 0,104 -14,96 -18,80', '~-14,78 6,90 12,102', '~14,78 -6,90 -12,102')]; ln('~0,18 2,44 0,72', 4, KC); P2('~46,8! 62,8! 72,60 66,104! 50,96!', 'leather:4c2c1c', t=5, b=4); [P2(f'~{x},86! {x+8},84 {x+6},104 {x-2},108!', KG, t=6, b=2) for x in (54, 90)]
        P('~-200,108! -90,108 -40,112 0,122 40,112 90,108 200,108! 200,134! -200,134!', 'leather:54301f', t=6, b=3); [O(x, 121 + max(0, 8 - abs(x) * 0.15), 3.4, 'cloth:3c8048') for x in range(-190, 200, 20)]; X('skirt', -4, 10, 'leather:6c5c28', t=6, b=3); [P(f'{x-3},-3 {x+3},-3 {x+3},9 {x-3},9', 'cloth:28401c', t=8, b=1.5) for x in range(-190, 200, 16) if abs(x) > 14]; O(0, 3, 9, 'bone:e0b8a0', set='copper:7c3428')
    with bt('leather:4c2818', None, None, [(46, 0.024), (66, 0.012), (90, 0.002), (150, 0)], (46, 50), 'cloth:141c50'):   # Moonstrider Boots
        MG = 'gold:d8a428'; [rim('boot', a, b, MG, 5) for a, b in ((46, 51), (72, 77))]; [ln(q, 3, MG) for q in ('~-10,72 0,54 10,72', '~-6,58 0,68 6,58', '~14,56 28,66 44,54 60,64', '~-14,56 -28,66 -44,54 -60,64')]; P('~-48,108! 0,96 48,108! 44,126 20,122 0,134 -20,122 -44,126', 'copper:7c4a18', t=5, b=3); I('~-46,125 -20,121 0,133 20,121 46,125', 3, MG); toe('cloth:18246c', 136, 3)
