# The first epic sets' looks (WoW's Tier 0.5): each class's Tier 0 atlas (in its hero's GLB) repainted in the colours of
# its Tier 0.5 set, as WoW did. `python3 scripts/tier05.py` writes public/models/coats/<class>.webp; gearLook.ts puts them on.
# Run it again if plate.py, leather.py or cloth.py repaint a Tier 0 set.
import io, json, os, struct
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# A family of the old colours (hue from-to in degrees, least and most saturation) and the colour it becomes, first match
# wins; `at`: swatches (row, column) that go to a colour whole; None leaves it be.
SETS = {
    # Battlegear of Heroism: blue steel in bright gold.
    'knight': ('knight', 'plate_5', [((30, 60, 0.45, 1), 0xe09030), ((80, 170, 0.3, 1), 0x2c50a8), ((190, 260, 0, 1), 0x3c66c4), ((30, 80, 0, 0.45), None), ((0, 30, 0.2, 1), 0x4a2c1c), ((0, 360, 0, 0.3), 0x3c66c4)],
               {(1, 0): None, (1, 1): None, (1, 6): 0x80c0ff}),
    # Soulforge: pale silver over plum cloth.
    'paladin': ('knight', 'plate_6', [((330, 15, 0.45, 1), 0x7c3064), ((20, 75, 0.12, 1), 0xb4aab8)],
                {(1, 0): None, (1, 1): None, (0, 3): 0x5a4038, (1, 6): 0xe8b8ff}),
    # Darkmantle: midnight blue, lit cyan.
    'rogue': ('rogue', 'leather_5', [((70, 150, 0.3, 1), 0x40c8f0), ((210, 300, 0, 1), 0x20507f)],
              {(1, 0): None, (1, 2): 0xa8d8f0, (0, 1): 0x183a60, (0, 2): 0x142c4a, (2, 3): 0x142c4a, (3, 3): 0x183a60, (0, 6): 0x86a8c8, (1, 3): 0x4878a8, (2, 4): 0x4878a8, (3, 2): 0x86a8c8}),
    # Beastmaster: blood red over brown hide, tan fur, white tusks.
    'archer': ('rogue', 'leather_6', [((70, 150, 0.25, 1), 0x6a3c22), ((20, 65, 0.4, 1), 0xa03020)],
               {(0, 1): 0x6a4028, (0, 4): 0xc09a68, (0, 6): None, (1, 3): None, (2, 0): 0x6a4028, (2, 2): 0x6a4028, (2, 4): 0xb88848, (2, 7): 0x6a4028, (3, 0): 0xb08c5c, (3, 1): 0x6a4028, (3, 2): None, (3, 3): 0x6a4028, (3, 5): 0xffa040, (3, 6): 0xb08c5c, (3, 7): 0xb08c5c}),
    # Feralheart: forest green and violet, gold edges, blue feathers.
    'druid': ('rogue', 'leather_7', [((160, 200, 0.3, 1), 0x3c78e0), ((240, 300, 0.2, 1), 0x2c7440)],
              {(0, 2): 0x4a2c78, (0, 4): 0x4a2c78, (2, 3): 0x4a2c78, (3, 0): 0x4a2c78, (3, 1): 0x4a2c78, (3, 6): 0x4a2c78, (3, 7): 0x4a2c78}),
    # Sorcerer's: violet and mauve, silver-pink edges.
    'mage': ('mage', 'cloth_5', [((340, 20, 0.5, 1), 0x84478e), ((250, 300, 0.3, 1), 0x443484), ((30, 60, 0.45, 1), 0xd8b8d0), ((15, 40, 0.3, 1), 0x4c3450)],
             {(0, 3): 0x3a2858, (2, 5): 0x4c3450, (2, 6): 0x4c3450, (3, 1): 0x4c3450}),
    # Virtuous: yellow and gold over pale rose.
    'priest': ('mage', 'cloth_6', [((30, 65, 0.35, 1), 0xd8a030), ((200, 260, 0.3, 1), 0xe0bc3c), ((200, 260, 0, 0.3), 0xe0c8b4)],
               {(0, 0): 0xe0bc3c, (0, 1): 0xc89c34, (2, 1): 0xe0bc3c, (1, 6): 0xe0bc3c, (0, 4): 0xe0c8b4, (0, 6): 0xe0c8b4, (1, 4): 0xe0c8b4, (2, 2): 0xe0c8b4, (2, 3): 0xe0c8b4, (3, 4): 0xe0c8b4, (2, 5): 0x6e4a2c, (2, 6): 0x6e4a2c, (3, 1): 0x6e4a2c, (0, 3): 0x8a6428, (1, 1): 0xc89c34, (3, 0): 0xc89c34, (3, 7): 0xc89c34, (3, 2): 0xe8c860, (0, 5): 0xe8c860}),
    # Deathmist: sea green and slate, bone edges.
    'warlock': ('mage', 'cloth_7', [((300, 345, 0.3, 1), 0x3c8c94), ((250, 300, 0.2, 1), 0x2c6474), ((345, 15, 0.5, 1), 0x60f0d0), ((30, 60, 0.45, 1), 0xd8c890)],
                {(2, 5): 0x4a4438, (2, 6): 0x4a4438, (3, 1): 0x4a4438, (0, 3): 0x1c3c48, (0, 6): 0x1c3c48, (2, 2): 0x24505c, (3, 4): 0x24505c, (3, 0): 0x24505c, (3, 7): 0x24505c}),
    # The Five Thunders: brick red and orange, dark bronze.
    'shaman': ('mage', 'cloth_8', [((205, 218, 0.3, 0.68), 0xc87830), ((190, 240, 0.3, 1), 0x983420), ((25, 60, 0.5, 1), 0xa87848)],
               {(0, 0): 0x983420, (0, 1): 0x842c1c, (0, 3): 0x6c2418, (1, 6): 0x983420, (2, 5): 0x5c2c20, (2, 6): 0x5c2c20, (3, 1): 0x5c2c20, (0, 4): 0xc87830, (2, 3): 0xc87830, (0, 6): 0x5c2c20, (2, 2): 0x5c2c20, (3, 4): 0x5c2c20, (3, 5): 0x80d0ff}),
}


def atlas(glb, name):
    d = open(f'{ROOT}/public/models/{glb}.glb', 'rb').read()
    n = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + n]); b = d[28 + n:]
    v = j['bufferViews'][next(i for i in j['images'] if i.get('name') == name)['bufferView']]; o = v.get('byteOffset', 0)
    return np.asarray(Image.open(io.BytesIO(b[o:o + v['byteLength']])).convert('RGB'), dtype=np.float32) / 255


def repaint(px, on, to):
    """The pixels `on` in colour `to`, each as much lighter or darker than their middle as they were (highlights towards white)."""
    if to is None or not on.any(): return
    c = np.array([(to >> s & 255) / 255 for s in (16, 8, 0)], dtype=np.float32); lum = px @ np.array([0.3, 0.55, 0.15], dtype=np.float32)
    k = (lum[on] / max(0.02, float(np.median(lum[on]))))[:, None]
    px[on] = np.clip(np.where(k <= 1, c * k, c + (1 - c) * np.minimum(1, (k - 1) * 0.45)), 0, 1)


os.makedirs(f'{ROOT}/public/models/coats', exist_ok=True)
for cls, (glb, name, families, at) in SETS.items():
    px = atlas(glb, name).copy(); H, W, _ = px.shape; h, w = H // 4, W // 8
    hi, lo = px.max(2), px.min(2); sat = np.where(hi > 0, (hi - lo) / np.maximum(hi, 1e-4), 0)
    hue = np.array(Image.fromarray((px * 255).astype(np.uint8)).convert('HSV'))[..., 0] * (360 / 256)
    for r in range(4):
        for c in range(8):
            box = (slice(r * h, (r + 1) * h), slice(c * w, (c + 1) * w)); part = px[box]; H0, S0 = hue[box], sat[box]
            if (r, c) in at: repaint(part, np.ones(part.shape[:2], bool), at[r, c]); continue
            left = part.max(2) > 0.13 # (black stays black)
            for (a, b, s0, s1), to in families:
                on = left & ((H0 >= a) & (H0 <= b) if a <= b else (H0 >= a) | (H0 <= b)) & (S0 >= s0) & (S0 <= s1)
                left &= ~on; repaint(part, on, to)
    Image.fromarray((px * 255).round().astype(np.uint8)).save(f'{ROOT}/public/models/coats/{cls}.webp', quality=86, method=6)
