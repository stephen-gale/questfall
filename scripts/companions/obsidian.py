"""The Obsidian Hatchling's coat for the raptor hatchlings' body: how much of each of a coat's seven colours lies at each dot is worked out from the seven coats there are (scripts/blender/babies.py, COATS), and its own colours put in their place.
    python3 -I scripts/companions/obsidian.py"""
import ast, re
from pathlib import Path
import numpy as np
from PIL import Image
root = Path(__file__).resolve().parents[2]; src = (root / 'scripts/blender/babies.py').read_text()
i = src.index("COATS = {'razormaw'") + 8; coats = ast.literal_eval(re.sub(r'\bc\(', '(', src[i:src.index('}', i) + 1])); names = list(coats)
lin = lambda c: np.where((c := np.asarray(c, float) / 255) <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srgb = lambda c: 255 * np.where((c := np.clip(c, 0, 1)) <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
pic = np.stack([lin(np.asarray(Image.open(root / f'public/models/pet-{n}.webp').convert('RGB'))) for n in names]); H, W = pic.shape[1:3]
A = np.concatenate([np.concatenate([lin(coats[n]).T, np.eye(3)], 1) for n in names]); Y = pic.transpose(0, 3, 1, 2).reshape(3 * len(names), -1)
w = np.linalg.solve(A.T @ A + .004 * np.eye(10), A.T @ Y)
own = [(54, 38, 32), (28, 20, 24), (156, 138, 80), (190, 172, 112), (34, 84, 86), (246, 226, 40), (130, 24, 36)]
out = np.concatenate([lin(own).T, np.eye(3)], 1) @ w
Image.fromarray(np.uint8(srgb(out.T.reshape(H, W, 3)).round())).save(root / 'public/models/pet-obsidian.webp', quality=88, method=6)
