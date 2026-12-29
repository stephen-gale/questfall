# What each race's face is like (scripts/faces/faces.py), in the measurements of a human head: 0.74 across, its chin at 0, its
# eyes about 0.35 up. `base_m` and `base_f`, then the race's own over them, then the race's man's or woman's.
import numpy as np

LOOKS = {'all': [f'{r}_{s}' for r in ('human', 'dwarf', 'nightelf', 'gnome', 'draenei', 'deathless', 'bloodelf', 'highelf', 'orc', 'troll', 'tauren') for s in 'mf']}

LOOKS['base_m'] = dict(
    eye=(0.137, 0.382), open=(0.059, 0.0208), low=0.75, tilt=0.06, ball=0.13, sit=0.004, iris=0.0245, crease=0.011, lash=1.25, lash_c='#1c1210',
    brow=0.036, brow_y=0.058, socket=0.034, cheek=0.024, hollow=0.008, chin=0.03, jaw=0.02, cleft=0.007,
    nose=0.92, nose_w=1.25, nose_y=0.242, hump=0.004, fold=0.0028, fold_ink=0.2, lines=0.45,
    mouth_y=0.138, mouth_w=0.102, lips=(0.013, 0.019), full=0.006, smile=0.007, lip_c='#b8705a', lip_ink=0.75, gloss=0.12,
    eyebrow=(0.034, 0.245, 0.024, 0.02, -0.012), eyebrow_y=0.06, tuft=0.014,
    rosy=0.5, blush='#cf6446', weather=0.2, stubble=0.0, stubble_c='#2a2422', glow=False, light=0.24, depth=0.66, tip=1.2)
LOOKS['base_f'] = dict(
    eye=(0.137, 0.335), open=(0.068, 0.0264), low=0.8, tilt=0.13, ball=0.13, sit=0.004, iris=0.0305, crease=0.011, lash=2.7, lash_c='#1a1012',
    brow=0.012, brow_y=0.075, socket=0.013, cheek=0.015, hollow=0.0, chin=0.016, jaw=0.0,
    nose=0.6, nose_w=0.86, nose_y=0.21, hump=-0.004, fold=0.0008, fold_ink=0.08, lines=0,
    mouth_y=0.122, mouth_w=0.084, lips=(0.021, 0.026), full=0.011, smile=0.007, lip_c='#a8493c', lip_ink=0.95, gloss=0.5,
    eyebrow=(0.052, 0.225, 0.0125, 0.03, -0.002), eyebrow_y=0.076, tuft=0.006,
    rosy=0.6, blush='#e2735a', weather=0.0, shadow=0.6, shadow_c='#8c4634', glow=False, light=0.36, depth=0.2, flick=0.42, tip=1.18, sock_y=0.024)
FAIR = ('#a8623f', '#efb690', '#ffdcbc')
LOOKS['human'] = dict(skin=FAIR, eye_c=('#7cc0e4', '#25587c'), hair=('#17100c', '#4a3426'))
LOOKS['human_m'] = dict(stubble=0.6)
LOOKS['human_f'] = dict(hair=('#8a6030', '#d9ae6c'), eye_c=('#8ed67c', '#2c6a3c'), brow_c=('#5a3820', '#8a5c34'), lip_c='#b04a3c')
LOOKS['dwarf'] = dict(wide=1.08, skin=('#8e4a34', '#d99c7c', '#f8c8a8'), hair=('#5e2810', '#b8602c'), eye_c=('#9cd45c', '#3c6420'), rosy=0.95, blush='#cc4c38')
LOOKS['dwarf_m'] = dict(nose_w=1.5, nose=1.05, brow=0.05, lines=1.2, weather=0.5, eyebrow=(0.026, 0.255, 0.033, 0.018, -0.014), tuft=0.024, open=(0.055, 0.0184), cheek=0.03, tip=1.45, bulb=0.07, bulge=1.4, round=1.7, nose_y=0.252)
LOOKS['dwarf_f'] = dict(nose_w=1.1, nose=0.72, cheek=0.028, freckles=1.0, tip=1.35, bulb=0.05, eye_c=('#a4dc58', '#3c6a20'), shadow=0.6, shadow_c='#6a3c4c', lip_c='#a04438', brow_c=('#4a2010', '#8a4626'), mouth_w=0.092, lips=(0.021, 0.027), open=(0.068, 0.0272))
LOOKS['nightelf'] = dict(skin=('#5a3f94', '#a98bd8', '#d6bff4'), hair=('#1c6c84', '#5cd0d0'), eye_c=('#8cbcf8', '#e4f2ff'), glow=True, blush='#9a4cb0', lip_c='#7a4a98', shadow=0.5, shadow_c='#4a2c86', tilt=0.2)
LOOKS['nightelf_m'] = dict(nose=1.0, nose_w=1.05, eyebrow=(0.034, 0.27, 0.021, 0.03, -0.016), jaw=0.022, cheek=0.03, eye_c=('#f08c00', '#ffd860'), tip=1.1, hump=0.008, fold=0.004, hollow=0.014)
LOOKS['nightelf_f'] = dict(marks=lambda c, a, X, Y, ey, k: tattoo(c, a, Y, ey, k), nose_w=0.8, lip_c='#40426c', lips=(0.021, 0.026), tip=1.1, eyebrow=(0.045, 0.27, 0.015, 0.034, -0.008), brow=0.016, cheek=0.016)
# The Undead (Steve 2026-12-29: "Try matching wow now"): a gaunt grey head with no brows on the men, a heavy ridge over sunk and shadowed eyes, a broad short nose, a long upper lip and a mouth turned down.
LOOKS['deathless'] = dict(skin=('#4d4a66', '#b6b4c2', '#e6e4ec'), hair=('#1e1620', '#40323c'), eye_c=('#f09600', '#ffd23c'), glow=True, blush='#7c6a98', rosy=0.3, lip_c='#7c6c84', shadow=0.9, shadow_c='#3c2e54', hollow=0.018, cheek=0.03, jawtone=[0.86, 0.9, 0.98])
LOOKS['deathless_m'] = dict(rot='man', brow=0.05, brow_y=0.048, socket=0.044, cheek=0.05, hollow=0.03, jaw=0.03, chin=0.036, cleft=0.0, eye=(0.133, 0.385), open=(0.054, 0.0168), tilt=0.27, crease=0.009, tuft=0.0, eyebrow=(0.034, 0.245, 0.0, 0.02, -0.02), nose=0.86, nose_w=1.55, nose_y=0.262, hump=-0.004, tip=1.25,
                            mouth_y=0.142, mouth_w=0.105, lips=(0.012, 0.016), smile=-0.016, full=0.005, lines=1.35, fold=0.008, fold_ink=0.5, depth=0.75, light=0.3, weather=0.3)
LOOKS['deathless_f'] = dict(rot='woman', lip_c='#4a3444', hollow=0.024, brow=0.02, brow_c=('#1c1420', '#3a2c3c'), cheek=0.03, socket=0.026, eyebrow=(0.045, 0.235, 0.009, 0.034, -0.012), tilt=0.2, smile=-0.004, nose_w=0.95, nose=0.64, depth=0.45, light=0.3, shadow=1.0, open=(0.066, 0.0246), jaw=0.01)
# What WoW calls their Features: `gape` how far the jaw has dropped, `tongue` in facialStyles.ts (it hangs clear of the face).
_M = dict(strapped=dict(straps=1), rotting=dict(sores='slits'), toothy=dict(gash='toothy'), cheeky=dict(gash='holes'), putrid=dict(sores='torn'))
FEATURES = {'deathless_m': {'rotkissed': dict(muzzle=1), 'bonejawed': dict(bone=1), 'jawsome': dict(bone=1, gape=0.12),
                            **{k + e: dict(v, **({'gape': 0.12 if e == 'slackjaw' else 0.075} if e else {})) for k, v in _M.items() for e in ('', 'slackjaw', 'drooler') if not (e == 'drooler' and k in ('toothy', 'cheeky'))}},
            'deathless_f': dict(stitched=dict(muzzle=1), strapped=dict(straps=1), rotting=dict(sores='slits'), bonejawed=dict(bone=1), toothy=dict(gash='toothy'), cheeky=dict(gash='holes'), putrid=dict(sores='torn'))}

LOOKS['gnome'] = dict(size=1.25, skin=('#a85c4c', '#eeb8a0', '#ffdcc8'), hair=('#7c2456', '#e070aa'), eye_c=('#74c4a8', '#24604e'), rosy=1.0, blush='#e0584c', nose=1.25, nose_w=1.7, nose_y=0.205, brow=0.018,
                      open=(0.063, 0.0280), iris=0.03, chin=0.026, cheek=0.03, jaw=0.0)
LOOKS['gnome_m'] = dict(hollow=-0.008, lines=0.5, eyebrow=(0.035, 0.245, 0.031, 0.03, -0.006), tuft=0.022, smile=0.012, nose=0.9, nose_w=1.35, tip=1.5, bulb=0.068, mouth_w=0.125, lips=(0.012, 0.019), iris=0.028, bulge=1.5, round=1.7, nose_y=0.268)
LOOKS['gnome_f'] = dict(nose=0.62, nose_w=1.0, freckles=1.0, eyebrow=(0.06, 0.21, 0.012, 0.03, 0.012), eyebrow_y=0.088, open=(0.076, 0.0336), iris=0.0395, tilt=0.05, smile=0.02, cheek=0.014, hollow=-0.012, mouth_w=0.094, lip_c='#a4503e', depth=0.26, light=0.4, tip=1.25, bulb=0.038, lash=3.0, brow_c=('#3a2018', '#6a4030'), lips=(0.019, 0.024))
LOOKS['draenei'] = dict(skin=('#3f4f9c', '#8c9ee0', '#b8c6fa'), hair=('#1e1c36', '#5a5682'), eye_c=('#14acec', '#74e4ff'), glow=True, blush='#6a62c0', lip_c='#5c5ca4', shadow=0.45, shadow_c='#34408c', cheek=0.03)
LOOKS['draenei_m'] = dict(roots=True, cast='knight', nose=0.66, nose_w=1.3, jaw=0.028, chin=0.034, brow=0.03, lines=0.35, brow_c=('#141a3a', '#2c3462'), fold=0.005, fold_ink=0.3, hollow=0.014, mouth_w=0.108, lip_c='#5a568e', light=0.42, depth=0.45, cheek=0.026)
LOOKS['draenei_f'] = dict(marks=lambda c, a, X, Y, ey, k: scale(c, a, Y, ey, k), nose_w=0.86, lip_c='#6c4f8c', tilt=0.16, brow_c=('#1c1e40', '#3a3c6c'), open=(0.074, 0.0272), lash=2.8, eyebrow=(0.05, 0.235, 0.0085, 0.034, -0.004), lips=(0.02, 0.025), cheek=0.013, socket=0.01)
LOOKS['bloodelf'] = dict(skin=('#a05c44', '#efbf9e', '#ffe0c4'), hair=('#94682a', '#f0cc74'), eye_c=('#10b42c', '#58f060'), glow=True, tilt=0.16)
LOOKS['bloodelf_m'] = dict(nose=0.92, nose_w=1.05, brow=0.028, lines=0, jaw=0.012, eyebrow=(0.045, 0.255, 0.0145, 0.028, -0.014), rosy=0.35, mouth_w=0.094, fold=0.0025, hollow=0.016, tip=1.12, lip_c='#a8604c', depth=0.5, light=0.3)
LOOKS['bloodelf_f'] = dict(nose_w=0.8, nose=0.6, cheek=0.013, lip_c='#a85444', open=(0.072, 0.0272), shadow=0.6, shadow_c='#6a4038', brow_c=('#94682a', '#d8b060'), lips=(0.019, 0.024), socket=0.01)
for k in ('', '_m', '_f'): LOOKS['highelf' + k] = dict(LOOKS['bloodelf' + k])   # (the Blood Elf with blue eyes)
LOOKS['highelf']['eye_c'] = ('#2c84f0', '#84ccff')

# Heads of their own (`own`: `rise` and `size` bring one into a human's measurements).
LOOKS['orc'] = dict(own=True, size=0.74, rise=-0.085, melt=7.0, skin=('#33521f', '#7fae44', '#c6e47c'), hair=('#14100e', '#3c332c'), eye_c=('#ffb43c', '#a83c10'), white=('#8a7a50', '#f0dfa8'), blush='#8a6a34', rosy=0.3, lip_c='#4e5a30',
                    eye=(0.135, 0.485), nose_y=0.335, mouth_y=0.205, mouth_w=0.12, weather=0.6, lash_c='#10160a')
LOOKS['orc_m'] = dict(brow=0.085, brow_y=0.045, socket=0.045, cheek=0.034, nose=1.2, nose_w=1.35, hump=-0.004, chin=0.05, jaw=0.04, cleft=0.012, lines=1.4, fold=0.007, fold_ink=0.5, lips=(0.014, 0.03), full=0.009, mouth_w=0.16, smile=-0.002, open=(0.053, 0.0168), tilt=0.28, eyebrow=(0.035, 0.24, 0.006, 0.02, -0.03), eyebrow_y=0.05, shadow=0.6, shadow_c='#1e3414', depth=0.75, light=0.24, tip=1.75, eye_c=('#ff9a28', '#9c2c08'), eye=(0.135, 0.515), nose_y=0.396, bulb=0.062, bulge=1.35, round=1.6, lip_c='#66743c', mouth_y=0.248, brow_c=('#1e3014', '#33491f'))
LOOKS['orc_f'] = dict(melt=11.0, short=(0.25, 0.86), swell=((0.105, 0.31, 0.165, 0.115, 0.14), (0.17, 0.1, 0.185, 0.13, 0.33), (0.3, 0.0, 0.265, 0.17, 0.25)), full=0.006, nose=0.62, nose_w=1.35, brow=0.04, brow_y=0.06, socket=0.026, cheek=0.034, lips=(0.019, 0.025), lip_c='#4c3a2c', mouth_w=0.105, smile=0.008, tilt=0.26, open=(0.065, 0.0232), fold=0.004, fold_ink=0.25, eyebrow=(0.045, 0.23, 0.012, 0.028, -0.02), shadow=0.6, shadow_c='#2a3c18', depth=0.35, light=0.28, tip=1.6, eye_c=('#ff9a28', '#9c2c08'), lash=2.8, nose_y=0.36, bulb=0.04, iris=0.026, mouth_y=0.232, chin=0.0)
LOOKS['troll'] = dict(own=True, size=0.76, wide=0.82, rise=-0.05, melt=6.0, short=(0.52, 0.74), facing=(0.08, 0.32), calm=0.13, broad=1.3, skin=('#245a7c', '#5aa4bc', '#a6e2ee'), hair=('#7c0e14', '#e23a30'), eye_c=('#ffc23c', '#a8480c'), white=('#8a7a50', '#f0dfa8'), blush='#4a78a8', rosy=0.4, lip_c='#3c6c94',
                      eye=(0.14, 0.52), nose_y=0.335, mouth_y=0.25, mouth_w=0.115, weather=0.5, lash_c='#0a1a26')
LOOKS['troll_m'] = dict(swell=((0.125, 0.42, 0.225, 0.118, 0.16), (0.18, 0.2, 0.235, 0.135, 0.28)), brow=0.09, brow_y=0.05, socket=0.045, cheek=0.045, nose=1.82, nose_w=2.1, hump=0.03, chin=0.012, lines=1.2, fold=0.011, fold_ink=0.5, lips=(0.013, 0.024), full=0.007, smile=0.014, open=(0.059, 0.0184), tilt=0.24, eyebrow=(0.045, 0.25, 0.005, 0.018, -0.026), eyebrow_y=0.05, hollow=0.02, shadow=0.6, shadow_c='#14405c', depth=0.75, light=0.26, tip=1.35, lip_c='#3c5c9c', mouth_w=0.135, eye_c=('#ff8a28', '#8c2008'), bulb=0.075, brow_c=('#143a52', '#2c6480'))
LOOKS['troll_f'] = dict(chin=0.004, swell=((0.145, 0.385, 0.19, 0.108, 0.15), (0.205, 0.17, 0.2, 0.115, 0.28)), full=0.006, brow=0.036, brow_y=0.06, socket=0.026, nose=1.2, nose_w=1.3, hump=0.012, cheek=0.034, lips=(0.019, 0.025), mouth_w=0.11, smile=0.018, tilt=0.22, eyebrow=(0.05, 0.24, 0.009, 0.026, -0.016), shadow=0.6, shadow_c='#1c4a6c', fold=0.004, fold_ink=0.25, depth=0.35, light=0.3, tip=1.35, lip_c='#26383f', eye_c=('#ff8a1c', '#a02c04'), lash=2.8, moles=1.0, brow_c=('#142c3c', '#2c5468'), open=(0.063, 0.0240), iris=0.026, bulb=0.045)
LOOKS['tauren'] = dict(own=True, size=0.93, rise=-0.14, melt=5.0, swell=((0.47, 0.03, 0.34, 0.25, 0.33),), facing=(0.12, 0.4), skin=('#4a2412', '#9a5830', '#d49a62'), hair=('#1c100a', '#4a3020'), eye_c=('#8cd0e8', '#2c5c78'), white=('#6a5238', '#e8d8b0'),
                       blush='#a8583a', rosy=0.0, lip_c='#4c3636', fur='#c08a50', pad=(0.2, 0.09), pad_c='#5c4a46', nose_y=0.325, mouth_y=0.115, mouth_w=0.15, eye=(0.188, 0.5), lash_c='#160c08', weather=0.4, stubble=0)
LOOKS['tauren_m'] = dict(brow=0.075, brow_y=0.05, socket=0.03, cheek=0.02, hollow=0.0, chin=0.02, jaw=0.0, cleft=0.0, lines=0.0, fold=0.0, fold_ink=0.0, lips=(0.012, 0.026), full=0.014, smile=0.012, open=(0.057, 0.0200), tilt=0.22, eyebrow=(0.09, 0.31, 0.014, 0.03, -0.03), eyebrow_y=0.055, tuft=0.02, shadow=0.6, shadow_c='#2c140a', depth=0.5, light=0.25)
LOOKS['tauren_f'] = dict(short=(0.24, 0.72), mouth_y=0.168, swell=((0.47, 0.03, 0.34, 0.25, 0.33), (0.148, 0.33, 0.19, 0.115, 0.3)), brow=0.04, brow_y=0.06, socket=0.026, cheek=0.015, chin=0.0, lips=(0.012, 0.024), mouth_w=0.15, smile=0.014, pad=(0.18, 0.082), open=(0.067, 0.0272), tilt=0.16, eyebrow=(0.09, 0.28, 0.009, 0.034, -0.012), eyebrow_y=0.07, shadow=0.6, shadow_c='#341a0c', depth=0.3, light=0.3, brow_c=('#3c2012', '#6c4026'), iris=0.03)

def tattoo(c, a, Y, ey, k):
    """The Night Elf women's markings: a leaf-shaped stroke down through each eye, dark violet."""
    ss, line = k['ss'], k['line']
    out = k['mix'](c, k['rgb']('#4c2478'), 0)
    for (x0, x1, y0, y1, w) in ((0.15, 0.215, ey + 0.115, ey - 0.14, 0.017), (0.215, 0.255, ey + 0.05, ey - 0.09, 0.011)):
        t = np.clip((y0 - Y) / (y0 - y1), 0, 1); mid = x0 + (x1 - x0) * t ** 1.6 * (t > 0); width = w * line(t, [(0, 0), (0.3, 1), (0.6, 0.8), (1, 0)])
        out = k['mix'](out, k['rgb']('#51287f') * 1.0, ss(1.1, 0.8, abs(a - mid) / (width + 1e-5)) * (t > 0) * (t < 1) * 0.72 * (1 - k['open']))
    return out


def scale(c, a, Y, ey, k):
    """The Draenei women's: two small pale scales, one over the other, in the middle of the brow."""
    for y0, h in ((ey + 0.135, 0.026), (ey + 0.185, 0.02)):
        d = a / 0.017 + abs(Y - y0) / h; c = k['mix'](c, k['rgb']('#d6e0ff'), k['ss'](1.0, 0.75, d) * 0.55); c = k['mix'](c, k['rgb']('#5460a4'), k['ss'](0.18, 0.05, abs(d - 1.0)) * 0.5)
    return c
