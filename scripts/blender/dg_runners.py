"""The strip up the middle of the dungeons' great rooms, a cell of it at a time: carpets, inlays, trodden furs."""
from dungeonkit import *
from dg_halls import reg, F
for code, stone, cloth, edge in (
    ('hfr', '#5e463c', '#6a1a18', '#2e2628'), ('bfu', '#454052', '#3c1c44', '#5aa03a'), ('shh', '#64463a', '#6a1a18', '#38343a'), ('stv', '#48686c', '#2a4a60', '#a0704a'), ('mnt', '#4e7076', '#3a2a60', '#8a80a8'), ('auc', '#5a5472', '#2e2a50', '#8a80a8'),
    ('sth', '#54486e', '#2a2050', '#a06028'), ('shl', '#48665e', '#2e1c50', '#8a80a8'), ('mec', '#4c4890', '#6a3a9a', '#b0a8e0'), ('bot', '#4a4a80', '#2e5a3a', '#b0a8e0'), ('arc', '#3e3c78', '#6a2440', '#8a80c0'), ('mgt', '#b8a488', '#8a1e22', '#e0b450'),
    ('bfd', '#4a6a68', '#7c9a98', '#3a5a72')):
    reg(code, floor3=lambda k, s=stone, c=cloth, e=edge: k.floor('runner', F(s, 0.1), F(c, 0.12), F(e)))
# On flagstones (Steve, 2026-12-24: the real rooms' floors and carpets; docs/dungeon-rooms.md).
def on_flags(code, stone, joint, cloth, edge, kind='flags'): reg(code, floor3=lambda k: (k.floor(kind, F(stone), F(joint)), k.floor('strip', F(cloth, 0.12), F(edge))))
on_flags('sfk', '#625a58', '#3a3436', '#7e3410', '#c08a3a', 'cobbles'); on_flags('sml', '#96805f', '#463828', '#86181c', '#d09a34'); on_flags('sma', '#8c785a', '#403424', '#86181c', '#d09a34'); on_flags('smc', '#a08a68', '#4a3c2a', '#8c1a1e', '#d8a63a')
on_flags('dmw', '#868c84', '#465046', '#46285e', '#b89a4a'); on_flags('sch', '#545a50', '#23261f', '#5a2420', '#a8823c', 'slabs')
on_flags('stl', '#6e5844', '#3e2e22', '#6e2018', '#a07a34'); on_flags('std', '#4c4240', '#2a2222', '#2e1c30', '#7a6a4a')
