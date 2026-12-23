"""The strip up the middle of the dungeons' great rooms, a cell of it at a time: carpets, inlays, trodden furs."""
from dungeonkit import *
from dg_halls import reg, F
for code, stone, cloth, edge in (
    ('sfk', '#4e5560', '#4a2440', '#8a6a3a'), ('bfd', '#4a6a68', '#7c9a98', '#3a5a72'), ('sml', '#8e8270', '#7e2026', '#c89a40'), ('sma', '#7a6e60', '#7a2024', '#3a3434'),
    ('smc', '#b0a48e', '#8a1c22', '#d8a840'), ('uld', '#8a7a5e', '#6a5c44', '#c89a3c'), ('st', '#5e6c4e', '#3c4a34', '#9a8434'), ('brd', '#4a4444', '#5a2416', '#a8703a'),
    ('lbrs', '#4e443e', '#5a4028', '#8a7a5c'), ('ubrs', '#3e3844', '#6a1a16', '#26222c'), ('dmw', '#8a86a0', '#4a3a78', '#c8a850'), ('dmn', '#868070', '#5a3c26', '#3e2818'), ('sch', '#565a58', '#26304e', '#8a8672'), ('stk', '#5a5048', '#3c342e', '#6a5e50')):
    reg(code, floor3=lambda k, s=stone, c=cloth, e=edge: k.floor('runner', F(s, 0.1), F(c, 0.12), F(e)))
