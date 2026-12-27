# What each race's face is like (scripts/faces/faces.py), in the measurements of a human head: 0.74 across, its chin at 0, its
# eyes about 0.35 up. `base_m` and `base_f`, then the race's own over them, then the race's man's or woman's.
import numpy as np

LOOKS = {'all': [f'{r}_{s}' for r in ('human', 'dwarf', 'nightelf', 'gnome', 'draenei', 'deathless', 'bloodelf', 'highelf') for s in 'mf']}

LOOKS['base_m'] = dict(
    eye=(0.137, 0.335), open=(0.062, 0.026), low=0.75, tilt=0.06, ball=0.07, sit=0.022, iris=0.0245, crease=0.011, lash=1.25, lash_c='#1c1210',
    brow=0.036, brow_y=0.058, socket=0.03, cheek=0.024, hollow=0.008, chin=0.03, jaw=0.02, cleft=0.007,
    nose=0.92, nose_w=1.3, nose_y=0.198, hump=0.004, fold=0.0028, fold_ink=0.2, lines=0.45,
    mouth_y=0.112, mouth_w=0.086, lips=(0.016, 0.022), full=0.01, smile=-0.002, lip_c='#b0705c', lip_ink=0.75, gloss=0.3,
    eyebrow=(0.04, 0.24, 0.0205, 0.022, -0.012), eyebrow_y=0.06, tuft=0.014,
    rosy=0.5, blush='#cf6446', weather=0.2, stubble=0.0, stubble_c='#2a2422', glow=False, light=0.24, depth=0.66,
)
LOOKS['base_f'] = dict(
    eye=(0.137, 0.335), open=(0.066, 0.034), low=0.72, tilt=0.13, ball=0.072, sit=0.018, iris=0.029, crease=0.011, lash=2.0, lash_c='#1a1012',
    brow=0.012, brow_y=0.075, socket=0.018, cheek=0.016, hollow=0.003, chin=0.016, jaw=0.0,
    nose=0.6, nose_w=0.92, nose_y=0.21, hump=-0.004, fold=0.0008, fold_ink=0.08, lines=0,
    mouth_y=0.122, mouth_w=0.066, lips=(0.02, 0.026), full=0.014, smile=0.004, lip_c='#c25a50', lip_ink=0.95, gloss=0.8,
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


def tattoo(c, a, Y, ey, k):
    """The Night Elf women's markings: a leaf-shaped stroke down through each eye, dark violet."""
    ss, line = k['ss'], k['line']
    out = k['mix'](c, k['rgb']('#4c2478'), 0)
    for (x0, x1, y0, y1, w) in ((0.15, 0.215, ey + 0.115, ey - 0.14, 0.017), (0.215, 0.255, ey + 0.05, ey - 0.09, 0.011)):
        t = np.clip((y0 - Y) / (y0 - y1), 0, 1); mid = x0 + (x1 - x0) * t ** 1.6 * (t > 0); width = w * line(t, [(0, 0), (0.3, 1), (0.6, 0.8), (1, 0)])
        out = k['mix'](out, k['rgb']('#51287f') * 1.0, ss(1.1, 0.8, abs(a - mid) / (width + 1e-5)) * (t > 0) * (t < 1) * 0.72 * (1 - k['open']))
    return out
