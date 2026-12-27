# What each race's face is like (scripts/faces/faces.py), in the measurements of a human head: 0.74 across, its chin at 0, its
# eyes about 0.35 up. `base_m` and `base_f`, then the race's own over them, then the race's man's or woman's.
import numpy as np

LOOKS = {'all': [f'{r}_{s}' for r in ('human', 'dwarf', 'nightelf', 'gnome', 'draenei', 'deathless', 'bloodelf', 'highelf', 'orc', 'troll', 'tauren') for s in 'mf']}

LOOKS['base_m'] = dict(
    eye=(0.137, 0.335), open=(0.062, 0.026), low=0.75, tilt=0.06, ball=0.07, sit=0.022, iris=0.0245, crease=0.011, lash=1.25, lash_c='#1c1210',
    brow=0.036, brow_y=0.058, socket=0.03, cheek=0.024, hollow=0.008, chin=0.03, jaw=0.02, cleft=0.007,
    nose=0.92, nose_w=1.3, nose_y=0.198, hump=0.004, fold=0.0028, fold_ink=0.2, lines=0.45,
    mouth_y=0.112, mouth_w=0.102, lips=(0.010, 0.014), full=0.004, smile=0.007, lip_c='#b0705c', lip_ink=0.5, gloss=0.12,
    eyebrow=(0.04, 0.24, 0.0205, 0.022, -0.012), eyebrow_y=0.06, tuft=0.014,
    rosy=0.5, blush='#cf6446', weather=0.2, stubble=0.0, stubble_c='#2a2422', glow=False, light=0.24, depth=0.66,
)
LOOKS['base_f'] = dict(
    eye=(0.137, 0.335), open=(0.066, 0.034), low=0.72, tilt=0.13, ball=0.072, sit=0.018, iris=0.029, crease=0.011, lash=2.0, lash_c='#1a1012',
    brow=0.012, brow_y=0.075, socket=0.018, cheek=0.016, hollow=0.003, chin=0.016, jaw=0.0,
    nose=0.6, nose_w=0.92, nose_y=0.21, hump=-0.004, fold=0.0008, fold_ink=0.08, lines=0,
    mouth_y=0.122, mouth_w=0.086, lips=(0.0125, 0.017), full=0.006, smile=0.013, lip_c='#c25a50', lip_ink=0.75, gloss=0.4,
    eyebrow=(0.055, 0.222, 0.0115, 0.026, -0.002), eyebrow_y=0.076, tuft=0.006,
    rosy=0.6, blush='#e2735a', weather=0.0, shadow=0.4, shadow_c='#8a4a3c', glow=False, light=0.32, depth=0.32,
)
FAIR = ('#a8623f', '#efb690', '#ffdcbc')
LOOKS['human'] = dict(skin=FAIR, eye_c=('#7cc0e4', '#25587c'), hair=('#17100c', '#4a3426'))
LOOKS['human_m'] = dict(stubble=0.4)
LOOKS['human_f'] = dict(hair=('#8a6030', '#d9ae6c'), eye_c=('#8ed67c', '#2c6a3c'))
LOOKS['dwarf'] = dict(wide=1.08, skin=('#8e4a34', '#d99c7c', '#f8c8a8'), hair=('#5e2810', '#b8602c'), eye_c=('#8fb8c8', '#345868'), rosy=0.95, blush='#cc4c38')
LOOKS['dwarf_m'] = dict(nose_w=1.75, nose=1.12, brow=0.044, lines=0.9, weather=0.5, eyebrow=(0.03, 0.25, 0.028, 0.02, -0.012), tuft=0.024, open=(0.058, 0.023), cheek=0.03)
LOOKS['dwarf_f'] = dict(nose_w=1.12, nose=0.8, cheek=0.028, freckles=1.0)
LOOKS['nightelf'] = dict(skin=('#5a3f94', '#a98bd8', '#d6bff4'), hair=('#1c6c84', '#5cd0d0'), eye_c=('#b8d4ff', '#ffffff'), glow=True, blush='#9a4cb0', lip_c='#7a4a98', shadow=0.5, shadow_c='#4a2c86', tilt=0.2)
LOOKS['nightelf_m'] = dict(nose=0.95, nose_w=1.12, eyebrow=(0.04, 0.27, 0.017, 0.03, -0.016), jaw=0.022, cheek=0.03)
LOOKS['nightelf_f'] = dict(marks=lambda c, a, X, Y, ey, k: tattoo(c, a, Y, ey, k), nose_w=0.8)
LOOKS['deathless'] = dict(skin=('#5c5a72', '#b6b4c2', '#dcdae4'), hair=('#301e3a', '#6e4c7e'), eye_c=('#ffd24a', '#fff2b0'), glow=True, blush='#8a7a98', rosy=0.25, lip_c='#7c6c84', shadow=0.75, shadow_c='#54466a', hollow=0.018, cheek=0.03)
LOOKS['deathless_m'] = dict(lines=0.6, fold=0.004, fold_ink=0.28, nose_w=1.1)
LOOKS['deathless_f'] = dict(lip_c='#7a4c74', hollow=0.014)

LOOKS['gnome'] = dict(size=1.25, skin=('#a85c4c', '#eeb8a0', '#ffdcc8'), hair=('#7c2456', '#e070aa'), eye_c=('#74c4a8', '#24604e'), rosy=1.0, blush='#e0584c', nose=1.25, nose_w=1.7, nose_y=0.205, brow=0.018,
                      open=(0.066, 0.035), iris=0.03, chin=0.026, cheek=0.03, jaw=0.0)
LOOKS['gnome_m'] = dict(hollow=-0.008, lines=0.5, eyebrow=(0.045, 0.235, 0.026, 0.032, -0.004), tuft=0.022, smile=0.012)
LOOKS['gnome_f'] = dict(nose=0.85, nose_w=1.25, freckles=1.0, eyebrow=(0.06, 0.21, 0.012, 0.03, 0.012), eyebrow_y=0.088, open=(0.07, 0.041), iris=0.034, tilt=0.05, smile=0.02, cheek=0.014, hollow=-0.012, mouth_w=0.094, lip_c='#d0605c', depth=0.26, light=0.4)
LOOKS['draenei'] = dict(skin=('#3f4f9c', '#8c9ee0', '#c2ccf8'), hair=('#1e1c36', '#5a5682'), eye_c=('#7cc8ff', '#f0faff'), glow=True, blush='#6a62c0', lip_c='#5c5ca4', shadow=0.45, shadow_c='#34408c', cheek=0.03)
LOOKS['draenei_m'] = dict(nose=0.66, nose_w=1.3, jaw=0.028, chin=0.034, brow=0.042, lines=0.35)
LOOKS['draenei_f'] = dict(nose_w=0.86, lip_c='#7a5cae', tilt=0.16)
LOOKS['bloodelf'] = dict(skin=('#a05c44', '#efbf9e', '#ffe0c4'), hair=('#94682a', '#f0cc74'), eye_c=('#6cf05c', '#e8ffd8'), glow=True, tilt=0.16)
LOOKS['bloodelf_m'] = dict(nose=0.86, nose_w=1.05, brow=0.028, lines=0, jaw=0.012, eyebrow=(0.045, 0.255, 0.0145, 0.028, -0.014), rosy=0.35, mouth_w=0.094)
LOOKS['bloodelf_f'] = dict(nose_w=0.8, nose=0.56, cheek=0.02, lip_c='#c04a48', open=(0.067, 0.033))
for k in ('', '_m', '_f'): LOOKS['highelf' + k] = dict(LOOKS['bloodelf' + k])   # (the Blood Elf with blue eyes)
LOOKS['highelf']['eye_c'] = ('#74b8ff', '#ecf6ff')

# Heads of their own (`own`: `rise` and `size` bring one into a human's measurements).
LOOKS['orc'] = dict(own=True, size=0.74, rise=-0.085, melt=7.0, skin=('#33521f', '#7fa84c', '#c2e07e'), hair=('#14100e', '#3c332c'), eye_c=('#ffb43c', '#a83c10'), white=('#8a7a50', '#f0dfa8'), blush='#8a6a34', rosy=0.3, lip_c='#4e5a30',
                    eye=(0.135, 0.485), nose_y=0.335, mouth_y=0.205, mouth_w=0.12, weather=0.6, lash_c='#10160a')
LOOKS['orc_m'] = dict(brow=0.085, brow_y=0.045, socket=0.045, cheek=0.045, nose=0.95, nose_w=2.35, hump=-0.012, chin=0.05, jaw=0.04, cleft=0.012, lines=1.4, fold=0.012, fold_ink=0.5, lips=(0.012, 0.02), full=0.009, mouth_w=0.15, smile=-0.006, open=(0.056, 0.021), tilt=0.28, eyebrow=(0.035, 0.24, 0.013, 0.02, -0.03), eyebrow_y=0.05, shadow=0.6, shadow_c='#1e3414', depth=0.95, light=0.12)
LOOKS['orc_f'] = dict(full=0.006, nose=0.72, nose_w=1.6, brow=0.04, brow_y=0.06, socket=0.026, cheek=0.034, lips=(0.013, 0.018), lip_c='#5c3f34', mouth_w=0.118, smile=0.008, tilt=0.26, open=(0.064, 0.029), fold=0.004, fold_ink=0.25, eyebrow=(0.045, 0.23, 0.012, 0.028, -0.02), shadow=0.6, shadow_c='#2a3c18', depth=0.6, light=0.18)
LOOKS['troll'] = dict(own=True, size=0.76, wide=0.82, rise=-0.05, melt=6.0, skin=('#245a7c', '#5aa4bc', '#a6e2ee'), hair=('#7c0e14', '#e23a30'), eye_c=('#ffc23c', '#a8480c'), white=('#8a7a50', '#f0dfa8'), blush='#4a78a8', rosy=0.4, lip_c='#3c6c94',
                      eye=(0.14, 0.52), nose_y=0.27, mouth_y=0.155, mouth_w=0.115, weather=0.5, lash_c='#0a1a26')
LOOKS['troll_m'] = dict(brow=0.075, brow_y=0.05, socket=0.045, cheek=0.045, nose=2.0, nose_w=1.9, hump=0.03, chin=0.05, lines=1.2, fold=0.011, fold_ink=0.5, lips=(0.011, 0.017), full=0.007, smile=0.014, open=(0.062, 0.023), tilt=0.24, eyebrow=(0.045, 0.25, 0.012, 0.018, -0.026), eyebrow_y=0.05, hollow=0.02, shadow=0.6, shadow_c='#14405c', depth=0.95, light=0.12)
LOOKS['troll_f'] = dict(full=0.006, brow=0.036, brow_y=0.06, socket=0.026, nose=1.45, nose_w=1.3, hump=0.012, cheek=0.034, lips=(0.013, 0.017), mouth_w=0.11, smile=0.018, tilt=0.22, eyebrow=(0.05, 0.24, 0.011, 0.028, -0.016), shadow=0.6, shadow_c='#1c4a6c', fold=0.004, fold_ink=0.25, depth=0.6, light=0.18)
LOOKS['tauren'] = dict(own=True, size=0.93, rise=-0.14, melt=5.0, swell=((0.47, 0.03, 0.34, 0.25, 0.33),), facing=(0.12, 0.4), skin=('#4a2412', '#9a5830', '#d49a62'), hair=('#1c100a', '#4a3020'), eye_c=('#ffc83c', '#8a4a10'), white=('#6a5238', '#e8d8b0'),
                       blush='#a8583a', rosy=0.0, lip_c='#4c3636', fur='#c08a50', pad=(0.205, 0.118), pad_c='#352826', nose_y=0.255, mouth_y=0.085, mouth_w=0.15, eye=(0.188, 0.5), lash_c='#160c08', weather=0.4, stubble=0)
LOOKS['tauren_m'] = dict(brow=0.075, brow_y=0.05, socket=0.03, cheek=0.02, hollow=0.0, chin=0.02, jaw=0.0, cleft=0.0, lines=0.0, fold=0.0, fold_ink=0.0, lips=(0.012, 0.026), full=0.014, smile=0.012, open=(0.06, 0.025), tilt=0.22, eyebrow=(0.09, 0.31, 0.022, 0.03, -0.03), eyebrow_y=0.055, tuft=0.02, shadow=0.6, shadow_c='#2c140a', depth=0.8, light=0.15)
LOOKS['tauren_f'] = dict(brow=0.04, brow_y=0.06, socket=0.026, cheek=0.015, chin=0.02, lips=(0.012, 0.024), mouth_w=0.13, smile=0.014, pad=(0.18, 0.1), open=(0.066, 0.032), tilt=0.16, eyebrow=(0.09, 0.28, 0.014, 0.034, -0.012), eyebrow_y=0.07, shadow=0.6, shadow_c='#341a0c', depth=0.6, light=0.2)

def tattoo(c, a, Y, ey, k):
    """The Night Elf women's markings: a leaf-shaped stroke down through each eye, dark violet."""
    ss, line = k['ss'], k['line']
    out = k['mix'](c, k['rgb']('#4c2478'), 0)
    for (x0, x1, y0, y1, w) in ((0.15, 0.215, ey + 0.115, ey - 0.14, 0.017), (0.215, 0.255, ey + 0.05, ey - 0.09, 0.011)):
        t = np.clip((y0 - Y) / (y0 - y1), 0, 1); mid = x0 + (x1 - x0) * t ** 1.6 * (t > 0); width = w * line(t, [(0, 0), (0.3, 1), (0.6, 0.8), (1, 0)])
        out = k['mix'](out, k['rgb']('#51287f') * 1.0, ss(1.1, 0.8, abs(a - mid) / (width + 1e-5)) * (t > 0) * (t < 1) * 0.72 * (1 - k['open']))
    return out
