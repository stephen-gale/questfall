#!/usr/bin/env python3
"""The rare elites' coats and list, from rares.txt (docs/rares.md): each its body's own atlas in the colours of its picture.

    node scripts/atlas.mjs <dir> bear tiger ...          (each body's atlas out of its GLB, as <dir>/<mob>.webp;
                                                          `tiger@` as well where on it each speck lies, for patterns.py)
    python3 scripts/rares/coats.py <dir> [rare ...]      (paints public/models/r-<rare>.webp; all of them by default)
    python3 scripts/rares/coats.py list                  (writes src/engine/rareList.ts and the table in docs/rares.md)

A part is a set of texels of the body's atlas (PARTS: by hue in degrees, saturation and value; the first part that fits
has it), and takes the one colour given: that for its middling texels, its shading kept either side of it. `spots=` dapples the fur.
A number at a row's end (`x1.2`) draws it that much bigger than its kind. A coat of `-`: it's drawn in its body's own
colours (one built for it alone, or a kind already WoW's own look), so nothing is painted.
"""
import json
import re
import sys
from pathlib import Path
import numpy as np
from PIL import Image

from patterns import PATTERNS, patterned

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / 'public' / 'models'


def p(h0=0, h1=360, s=(0, 1), v=(0, 1)):
    return (h0, h1, s, v)


QUILBOAR = {'fur': [p(280, 350, (.06, .8))], 'cloth': [p(340, 9, (.6, 1))], 'skin': [p(10, 33, (.28, .5), (.5, 1))], 'kilt': [p(10, 33, (.5, 1), (.25, 1))], 'quill': [p(34, 46, (.18, .5), (.4, 1)), p(175, 200, (.1, .5), (.4, 1))]}
SPIDER3 = {'green': [p(60, 130, (.3, 1))], 'dark': [p(230, 330, (.1, 1))], 'pale': [p(20, 59, (.05, 1))]}
NAGA = {'hide': [p(150, 215, (.3, 1)), p(60, 149, (.1, 1))], 'fin': [p(12, 42, (.72, 1)), p(330, 360, (.4, 1))], 'belly': [p(43, 58, (.4, 1))]}
SCALE = {'hide': [p(47, 160, (.3, 1))], 'armour': [p(20, 46, (.3, 1))], 'plate': [p(335, 14, (.35, 1))]}
BRUTE = {'cloth': [p(340, 9, (.5, 1)), p(195, 260, (.25, 1))], 'leather': [p(18, 32, (.5, 1), (0, .45))], 'bone': [p(28, 48, (.25, .55), (.45, 1))], 'plate': [p(180, 250, (.03, .3), (.2, 1)), p(s=(0, .06), v=(.2, 1))]}
# Each body's parts, by the model it's drawn with (a tint's own source: the canyon wolf is the wolf's).
PARTS = {
    'gnoll': {'cloth': [p(52, 90, (.3, 1))], 'cream': [p(13, 52, (.08, .44), (.3, 1))], 'fur': [p(13, 50, (.44, 1), (.24, 1))]},
    'gnollbrute': {'trousers': [p(200, 260, (.21, 1))], 'cloth': [p(200, 260, (.01, .2), (.15, 1))], 'cream': [p(13, 52, (.08, .44), (.3, 1))], 'fur': [p(13, 50, (.44, 1), (.24, 1))]},
    'gnollmystic': {'cloth': [p(60, 125, (.3, 1))], 'fur': [p(13, 50, (.44, 1), (.24, 1))]},
    'kobold': {'cloth': [p(2, 17, (.6, 1), (.2, .76))], 'pink': [p(335, 14, (.2, .59), (.4, 1))], 'ruff': [p(25, 47, (.15, .48), (.66, 1))], 'fur': [p(18, 45, (.55, 1), (.3, 1))]},
    'rockcaller': {'cloth': [p(205, 235, (.5, 1))], 'pink': [p(335, 14, (.2, .59), (.4, 1))], 'ruff': [p(8, 22, (.45, .8), (.1, .62))], 'fur': [p(18, 45, (.55, 1), (.3, 1))]},
    'furbolg': {'trim': [p(170, 215, (.3, 1))], 'light': [p(20, 50, (.1, .56), (.5, 1))], 'fur': [p(12, 50, (.3, 1), (.12, 1))]},
    'trogg': {'cloth': [p(8, 19, (.68, 1), (.2, .8))], 'stone': [p(0, 50, (0, .14), (.35, 1))], 'skin': [p(8, 36, (.3, .68), (.2, 1))]},
    'tauren': {'cloth': [p(100, 175, (.1, 1))], 'ochre': [p(12, 45, (.25, 1), (.3, 1))], 'fur': [p(220, 290, (.05, 1), (0, .75))]},
    'taurencaster': {'red': [p(350, 12, (.7, 1))], 'cloth': [p(285, 349, (.45, 1))], 'fur': [p(220, 284, (.05, 1), (0, .75))]},
    'quilboar': {'quill': [p(222, 250, (.18, .6))], 'cloth': [p(340, 14, (.2, .8), (0, .5))], 'kilt': [p(50, 80, (.19, 1))], 'skin': [p(330, 14, (.2, .5), (.5, 1))], 'fur': [p(251, 49, (0, .19))]},
    'earthcaller': {'gold': [p(33, 50, (.6, 1), (.4, 1))], 'fur': [p(255, 300, (.1, .5))], 'quill': [p(314, 344, (.12, .6))], 'skin': [p(345, 20, (.24, .5), (.42, 1))], 'kilt': [p(50, 80, (.19, 1), (.25, 1))], 'cloth': [p(301, 90, (0, .5), (0, .66))]},
    'ogre': {'cloth': [p(222, 240, (.5, 1))], 'leather': [p(12, 29, (.45, 1), (0, .72))], 'skin': [p(25, 41, (.3, 1), (.2, 1))]},
    'rareogre': {'gold': [p(28, 58, (.7, 1), (.12, .74))], 'helm': [p(346, 14, (.6, 1), (.1, 1))], 'face': [p(12, 27, (.3, .66), (.34, 1))], 'skin': [p(20, 41, (.42, .9), (.18, 1))], 'fur': [p(28, 60, (.1, .42), (.1, .82))], 'dark': [p(226, 300, (.05, 1), (.05, .5)), p(301, 360, (.03, .3), (.05, .5))], 'steel': [p(190, 225, (.1, 1), (.1, 1))]},
    'rareogrelord': {'trim': [p(346, 14, (.6, 1), (.1, 1))], 'face': [p(6, 27, (.3, .6), (.34, 1))], 'cloth': [p(224, 262, (.12, 1))], 'plate': [p(195, 223, (.08, 1))], 'skin': [p(20, 41, (.42, 1), (.18, 1))], 'bone': [p(28, 60, (.1, .42), (.1, .82))]},
    'raregoblinminer': {'skin': [p(65, 115, (.4, 1))], 'cloth': [p(36, 49, (.45, 1), (.7, 1))], 'leather': [p(18, 35, (.45, 1))]},
    'raregoblincaptain': {'skin': [p(65, 115, (.4, 1))], 'cloth': [p(36, 50, (.45, 1), (.7, 1))], 'leather': [p(18, 35, (.45, 1))]},
    'rareogresage': {'skin': [p(200, 235, (.3, 1))], 'cloth': [p(350, 14, (.5, 1))], 'paint': [p(16, 34, (.5, 1), (.3, 1))], 'bone': [p(24, 60, (0, .34), (.25, 1))]},
    'rareyetiram': {'horn': [p(22, 45, (.3, 1))], 'skin': [p(205, 235, (.33, 1))], 'fur': [p(s=(0, .33), v=(.12, 1))]},
    'rarevrykulqueen': {'cloth': [p(335, 355, (.2, .6))], 'hair': [p(350, 12, (.65, 1), (.2, 1))], 'skin': [p(12, 32, (.2, .5), (.5, 1))], 'leather': [p(8, 26, (.42, 1), (0, .7))]},
    'ogremage': {'skin': [p(205, 235, (.3, 1))], 'cloth': [p(350, 14, (.5, 1))]},
    'moonkin': {'dark': [p(5, 28, (.3, .62), (0, .5))], 'fur': [p(20, 45, (.55, 1), (.2, 1))], 'pale': [p(20, 60, (.04, .5), (.4, 1))]},
    'murloc': {'skin': [p(60, 190, (.2, 1))], 'fin': [p(350, 18, (.55, 1))]},
    'tideseer': {'skin': [p(175, 295, (.25, 1))], 'fin': [p(38, 56, (.55, 1))], 'hand': [p(80, 118, (.4, 1))]},
    'abomination': {'guts': [p(340, 10, (.45, 1))], 'plague': [p(75, 160, (.45, 1))], 'skin': [p(235, 339, (0, .4), (.2, 1))]},
    'arcaneelemental': {'light': [p(200, 360, (0, .5), (.55, 1))], 'body': [p(200, 300, (.2, 1))]},
    'airelemental': {'band': [p(10, 50, (.25, 1))], 'wind': [p(170, 280)]},
    'banshee': {'gown': [p(225, 330, (0, .45), (.3, 1))], 'blue': [p(120, 165, (.3, 1))], 'pale': [p(225, 325, (.02, .45))]},
    'basilisk': {'crystal': [p(168, 195, (.6, 1), (.45, 1))], 'belly': [p(20, 70, (.2, 1))], 'hide': [p(100, 200, (.1, 1))]},
    'bat': {'all': [p(v=(.03, 1))]},
    'bear': {'fur': [p(8, 45, (.42, 1))], 'pale': [p(15, 60, (0, .42), (.35, 1))]},
    'boar': {'bristle': [p(190, 265)], 'light': [p(0, 60, (.3, .5), (.55, 1))], 'hide': [p(0, 60, (.5, 1)), p(0, 60, (.3, .5), (0, .55))]},
    'bogbeast': {'bark': [p(340, 20, (.4, 1))], 'body': [p(21, 180)]},
    'borer': {'dark': [p(v=(.02, .36))], 'all': [p()]},
    'brute': BRUTE, 'minion': BRUTE,
    'centaur': {'cloth': [p(0, 13, (.6, 1))], 'coat': [p(335, 13, (.12, .5), (0, .75))], 'skin': [p(13, 30, (.3, .68), (.3, 1))]},
    'crusader': {'red': [p(350, 16, (.55, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))], 'steel': [p(20, 60, (0, .25), (.5, 1))], 'hair': [p(17, 32, (.45, .85), (.05, .62))], 'skin': [p(16, 34, (.25, .45), (.55, 1))]},
    'bandit': {'hair': [p(17, 31, (.5, .75), (.26, .45))], 'cloth': [p(38, 60, (.3, 1))], 'leather': [p(15, 37, (.45, 1), (0, .52))]},
    'wretched': {'trousers': [p(205, 230, (.45, 1))], 'dark': [p(268, 352, (.08, .35), (0, .42))]},
    'goblincaster': {'cloth': [p(12, 31, (.7, 1))], 'leather': [p(12, 44, (.35, .7), (0, .56))], 'skin': [p(70, 110, (.4, 1))]},
    'thalnus': {'plate': [p(195, 246, (.05, .5))], 'cloth': [p(325, 356, (.5, 1))], 'bone': [p(8, 45, (.05, .4))]},
    'doane': {'hair': [p(17, 32, (.7, 1), (.35, 1))], 'skin': [p(14, 34, (.25, .5), (.6, 1))], 'trim': [p(245, 262, (.25, .5), (.4, 1)), p(10, 45, (.6, 1), (.3, 1))], 'robe': [p(0, 16, (.6, 1)), p(17, 45, (.5, 1), (0, .45)), p(230, 275, (.1, 1), (0, .39))]},
    'silverlaine': {'waistcoat': [p(5, 18, (.6, 1), (.2, .6))], 'trim': [p(126, 140, (.45, 1))], 'breeches': [p(255, 275, (.25, .6))]},
    'celebras': {'skin': [p(110, 165, (.25, 1))], 'leaf': [p(66, 109, (.3, 1))], 'coat': [p(15, 65, (.25, 1), (0, .65))]},
    'scarletpeasant': {'trousers': [p(230, 262, (.3, 1), (0, .3)), p(160, 190, (0, .4), (0, .5))]},
    'scarletminer': {'strap': [p(42, 60, (.5, 1), (.4, 1))], 'skin': [p(14, 34, (.25, .5), (.6, 1))], 'hair': [p(8, 32, (.7, 1), (.3, 1))], 'trousers': [p(205, 225, (.3, 1))]},
    'argent': {'hair': [p(14, 32, (.65, 1), (.3, 1))], 'plate': [p(200, 260, (0, .35), (.3, 1))]},
    'gundwarf': {'coat': [p(30, 46, (.5, 1), (0, .6))]},
    'shadowmage': {'robe': [p(250, 282, (.45, 1))], 'trim': [p(283, 300, (.4, 1))]},
    'pactwarlock': {'robe': [p(350, 18, (.7, 1), (0, .45))], 'trim': [p(19, 45, (.7, 1), (.45, 1))], 'dark': [p(0, 45, (.3, .69), (0, .4))]},
    'durnholde': {'hair': [p(14, 32, (.5, .8), (.25, .7))], 'cloth': [p(195, 245, (.35, 1))], 'steel': [p(195, 250, (0, .34), (.3, 1))]},
    # Outland's.
    'vrykulmaiden': {'hair': [p(28, 45, (.5, 1), (.45, 1))], 'skin': [p(15, 45, (.25, .5), (.5, 1))], 'leather': [p(8, 32, (.5, 1), (0, .7))]},
    'vrykulseer': {'hair': [p(s=(0, .15), v=(.3, 1))], 'skin': [p(15, 28, (.25, .5), (.45, 1))], 'robe': [p(29, 46, (.25, .75), (.4, 1))], 'leather': [p(5, 40, (.4, 1), (0, .5))]},
    'irondwarf': {'leather': [p(8, 45, (.3, 1))], 'grey': [p(200, 330, (0, .3))]}, 'ironrunner': {'grey': [p(200, 330, (0, .3))], 'beard': [p(20, 32, (.7, 1), (.25, 1))], 'leather': [p(8, 45, (.3, .7))]},
    'drakkari': {'hair': [p(228, 247, (.5, 1), (.3, 1))], 'cloth': [p(25, 50, (.3, 1))]}, 'kelthuzadd': {'robe': [p(218, 245, (.5, 1))]},
    'crusher': {'shell': [p(165, 285, (.15, 1))], 'pale': [p(10, 50, (.15, 1))]},
    'magnataur': {'fur': [p(205, 250, (.1, 1))], 'cloth': [p(5, 42, (.5, 1))], 'skin': [p(5, 45, (.1, .5), (.4, 1))]},
    'nerubian': {'shell': [p(340, 45, (.3, 1), (.25, 1))], 'dark': [p(320, 20, (.1, .35))], 'green': [p(150, 220, (.25, 1))]},
    'protodrake': {'hide': [p(185, 225, (.5, 1))], 'bone': [p(185, 225, (.1, .5))]},
    'deathknight': {'hair': [p(262, 292, (.2, 1), (.1, 1))], 'plate': [p(0, 45, (.3, 1))]},
    'talonwing': {'hide': [p(340, 22, (.5, 1))]}, 'stormrevenant': {'plate': [p(195, 240, (.1, 1))]},
    'mechagnome': {'metal': [p(15, 70, (.1, .6))]}, 'snobold': {'skin': [p(280, 345, (.1, .6))], 'cloth': [p(55, 90, (.2, 1))]},
    'seal': {'mane': [p(150, 200, (.2, 1))], 'skin': [p(10, 45, (.1, .5))]}, 'pterrordax': {'hide': [p(16, 50, (.2, 1))], 'crest': [p(0, 15, (.5, 1))]},
    'wolvar': {'fur': [p(5, 45, (.3, 1))]}, 'cultadherent': {'robe': [p(222, 275, (.2, 1))]}, 'anubarak': {'shell': [p(130, 185, (.25, 1))], 'pale': [p(35, 60, (.25, .7))]},
    'felorc': {'skin': [p(350, 22, (.65, 1))], 'leather': [p(20, 45, (.3, .75), (0, .5))], 'plate': [p(s=(0, .3), v=(.2, 1))]},
    'felorccaster': {'skin': [p(350, 22, (.65, 1))], 'robe': [p(262, 300, (.45, 1))], 'plate': [p(s=(0, .3), v=(.2, 1))]},
    'arakkoa': {'feather': [p(130, 178, (.25, 1))]}, 'arakkoamage': {'robe': [p(228, 275, (.3, 1), (0, .6))]},
    'moarg': {'skin': [p(18, 65, (.1, .6), (.45, 1))], 'metal': [p(195, 265, (.12, 1))]},
    'terrorfiend': {'wing': [p(114, 130, (.5, 1))], 'hide': [p(85, 113, (.4, 1)), p(131, 170, (.4, 1))], 'armour': [p(20, 55, (.3, .7), (.3, 1))]},
    'doomguard': {'skin': [p(218, 243, (.5, 1))], 'wing': [p(244, 272, (.3, 1))]},
    'shivarra': {'skin': [p(215, 245, (.5, 1))], 'armour': [p(345, 42, (.45, 1), (.12, 1))]},
    'bogstrok': {'shell': [p(240, 290, (.3, 1))], 'body': [p(170, 225, (.3, 1))]},
    'akumei': {'belly': [p(15, 40, (.35, 1), (.5, 1))], 'hide': [p(s=(0, .2), v=(.2, .85))]},
    'frostwyrm': {'wing': [p(195, 230, (.3, .5))], 'bone': [p(25, 185, (0, .3), (.2, 1))]},
    'windroc': {'feather': [p(8, 32, (.35, 1), (.12, 1))], 'beak': [p(33, 48, (.65, 1), (.5, 1))]},
    'talbuk': {'mane': [p(s=(0, .1), v=(.55, 1))], 'coat': [p(222, 285, (.1, 1), (.28, 1))]},
    'clefthoof': {'light': [p(10, 45, (.1, .3), (.3, 1))], 'fur': [p(5, 45, (.3, 1))]},
    'elekk': {'hide': [p(205, 250, (.1, 1))]},
    'broken': {'skin': [p(244, 262, (.15, 1), (.3, 1))], 'cloth': [p(5, 45, (.3, 1), (0, .5))]},
    'brokenseer': {'skin': [p(244, 262, (.15, 1), (.3, 1))], 'robe': [p(15, 45, (.3, 1), (.2, 1))], 'plate': [p(220, 243, (.1, .3))]},
    'ethereal': {'glow': [p(256, 272, (.3, 1), (.55, 1))], 'sash': [p(278, 300, (.4, 1))], 'wraps': [p(205, 240, (.3, 1), (0, .5))]},
    'etherealcaster': {'glow': [p(198, 222, (.3, 1), (.6, 1))], 'robe': [p(295, 335, (0, .5), (0, .5))], 'wraps': [p(340, 12, (.6, 1), (0, .5))]},
    'netherdrake': {'hide': [p(160, 232, (.3, 1))], 'belly': [p(236, 275, (.3, 1))]},
    'drakonidcaster': {'hide': [p(0, 20, (.65, 1)), p(340, 359, (.65, 1))], 'gold': [p(24, 40, (.45, 1), (.35, 1))]},
    'arcaneguard': {'metal': [p(12, 40, (.3, 1))], 'stone': [p(235, 280, (.1, 1), (0, .9))]},
    'colossus': {'crystal': [p(150, 185, (.45, 1), (.2, 1))], 'rock': [p(215, 265, (0, .5), (0, .5))]},
    'rockflayer': {'crest': [p(210, 262, (.38, 1), (.4, 1))], 'hide': [p(210, 270, (.08, .3))], 'light': [p(5, 45, (.1, .3), (.4, 1))]},
    'demonhunter': {'trousers': [p(255, 300)], 'hair': [p(40, 58, (.4, 1), (.7, 1)), p(30, 39, (.5, 1), (.75, 1))], 'skin': [p(5, 38, (.2, .5), (.4, 1))]},
    'sailback': {'sail': [p(0, 22, (.5, 1))], 'hide': [p(40, 85, (.3, 1))]},
    'hobgoblin': {'plate': [p(210, 245, (0, .4)), p(s=(0, .08), v=(.4, 1))], 'cloth': [p(352, 8, (.7, 1), (.3, 1))], 'leather': [p(15, 35, (.4, 1), (0, .45)), p(345, 14, (.4, 1), (0, .28))]},
    'grub': {'body': [p(25, 60, (.5, 1))]}, 'seagiant': {'skin': [p(172, 200, (.4, 1))]}, 'shredder': {'steel': [p(200, 250, (0, .3))]}, 'dreadlord': {'wing': [p(280, 300, (.4, 1))], 'armour': [p(158, 186, (.35, 1))]},
    'troll': {'crest': [p(350, 8, (.6, 1), (.3, .62))], 'skin': [p(195, 222, (.25, 1))], 'leather': [p(12, 45, (.3, .75), (0, .75))]},
    'guarddwarf': {'hood': [p(100, 130, (.25, 1))], 'beard': [p(14, 34, (.72, 1), (.4, 1))], 'skin': [p(14, 34, (.3, .5), (.55, 1))], 'coat': [p(14, 46, (.5, 1), (0, .5))]},
    'diretroll': {'skin': [p(120, 185, (0, .3), (.6, 1)), p(s=(0, .08), v=(.7, 1))], 'belt': [p(345, 12, (.6, 1))]},
    'julianne': {'bodice': [p(256, 275, (.3, .6), (.22, 1))], 'skirt': [p(228, 262, (.3, 1))], 'sash': [p(316, 334, (.4, 1))], 'hair': [p(270, 335, (0, .5), (0, .32))]},
    'inquisitor': {'red': [p(350, 25, (.55, 1))], 'gold': [p(33, 52, (.55, 1))], 'steel': [p(220, 260, (.04, .35), (.25, 1)), p(0, 30, (.02, .3), (.55, 1))]},
    'cryptfiend': {'stripe': [p(255, 325, (.5, 1), (.42, 1))], 'green': [p(55, 110, (.2, 1))], 'shell': [p(225, 335, (.2, 1))], 'pale': [p(230, 335, (0, .2), (.4, 1))]},
    'duskdoomsayer': {'robe': [p(280, 315, (.45, 1))], 'violet': [p(225, 255, (.2, .5)), p(335, 20, (.3, .7), (.05, .6))]},
    'duskzealot': {'cloth': [p(350, 20, (.6, 1))], 'gold': [p(21, 46, (.6, 1))]},
    
    
    'gargoyle': {'wing': [p(244, 280, (.15, 1))], 'body': [p(180, 243, (.1, 1))]},
    'ghoul': {'rag': [p(335, 16, (.45, 1))], 'leather': [p(16, 32, (.4, 1))], 'skin': [p(33, 200, (0, .35))]},
    'giant': {'moss': [p(60, 110, (.4, 1))], 'stone': [p(s=(0, .3), v=(.08, 1))]},
    
    
    'gnome': {'skin': [p(62, 130, (.4, 1))], 'hair': [p(14, 32, (.4, 1), (0, .33))], 'leather': [p(14, 32, (.4, 1))], 'cloth': [p(33, 72, (.15, .7))]},
    'goblin': {'skin': [p(65, 115, (.4, 1))], 'cloth': [p(36, 50, (.45, 1), (.7, 1))], 'leather': [p(18, 35, (.45, 1))]},
    'golemling': {'deep': [p(5, 21, (.8, 1))], 'fire': [p(22, 60, (.5, 1), (.55, 1))]},
    'gorilla': {'face': [p(s=(0, .2), v=(.25, 1))], 'fur': [p(180, 280)]},
    'harpy': {'hair': [p(238, 264, (.25, 1), (.3, 1))], 'dark': [p(210, 237, (.4, 1), (0, .62))], 'skin': [p(200, 234, (.04, .39), (.25, 1))], 'wing': [p(238, 264, (.25, 1), (0, .3))]},
    'hippogryph': {'teal': [p(150, 200, (.3, 1))], 'body': [p(200, 250, (.2, 1))], 'brown': [p(15, 45, (.15, 1))]},
    'hyena': {'dark': [p(0, 60, v=(0, .32))], 'fur': [p(12, 45, (.3, 1))]},
    'imp': {'skin': [p(s=(0, .13), v=(.12, 1))], 'gear': [p(10, 36, (.3, 1))]},
    'infernal': {'fire': [p(60, 105, (.45, 1), (.4, 1))], 'rock': [p(60, 170, v=(.12, 1))]},
    'ironguard': {'skin': [p(0, 16, (0, .2)), p(290, 360, (0, .2))], 'steel': [p(0, 60, (0, .17), (.42, 1))], 'ember': [p(8, 33, (.7, 1), (.3, 1))], 'gold': [p(26, 46, (.48, 1))], 'plate': [p(60, 340, (0, .35)), p(20, 59, (0, .47))]},
    'firebinder': {'ember': [p(8, 33, (.7, 1), (.3, 1))], 'gold': [p(14, 52, (.35, 1))], 'plate': [p(200, 319, (0, .3))]},
    
    
    'lion': {'fur': [p(20, 45, (.42, 1))], 'pale': [p(15, 60, (0, .42), (.35, 1))]},
    'lioness': {'fur': [p(20, 45, (.42, 1))], 'pale': [p(15, 60, (0, .42), (.35, 1))]},
    'lostone': {'skin': [p(33, 60, (.08, .62))], 'leather': [p(8, 33, (.4, 1))]},
    'makrura': {'shell': [p(345, 16, (.7, 1))], 'tan': [p(17, 45, (.4, 1), (.3, 1))]},
    'jormungar': {'dark': [p(0, 45, (.35, 1))], 'all': [p(v=(.04, 1))]},
    'mammoth': {'wool': [p(10, 32, (.35, 1))], 'skin': [p(s=(0, .12), v=(.12, .6))]},
    
    'mosscannibal': {'skin': [p(62, 105, (.35, 1))], 'leather': [p(20, 30, (.35, .66))], 'cloth': [p(12, 30, (.6, 1))], 'robe': [p(31, 52, (.5, 1))]},
    
    
    'naga': NAGA,
    'nagacaster': {'hair': [p(5, 54, (.55, 1), (.4, 1))], 'hide': [p(145, 207, (.25, 1))]},
    'necromancer': {'robe': [p(25, 45, (.55, 1)), p(345, 10, (.6, 1))], 'pale': [p(46, 62, (.3, 1))]},
    
    
    'ooze': {'goo': [p(74, 125, (.35, 1))], 'bone': [p(22, 73, (.15, .6), (.3, 1))]},
    'orc': {'skin': [p(110, 270, (0, .28))], 'cloth': [p(345, 13, (.5, 1))], 'leather': [p(14, 36, (.35, 1))]},
    'owl': {'all': [p(v=(.1, 1))]},
    'raptor': {'stripe': [p(165, 215, (.25, 1))], 'belly': [p(255, 335, (.06, .36), (.45, 1))], 'body': [p(260, 335, (.12, 1))]},
    'rhino': {'frost': [p(200, 260, (.1, 1))], 'wool': [p(0, 50)]},
    'rockelemental': {'gold': [p(15, 45, (.55, 1), (.4, 1))], 'grey': [p(200, 250)], 'rock': [p(15, 45, (.1, .55))]},
    'satyr': {'skin': [p(338, 9, (.45, 1))], 'fur': [p(14, 31, (.5, 1))]},
    'satyrcaster': {'skin': [p(240, 280, (.04, .43))], 'fur': [p(240, 280, (.46, 1))]},
    'scalebane': SCALE, 'wyrmkin': SCALE,
    'scorpid': {'pale': [p(s=(0, .2), v=(.72, 1))], 'shell': [p(250, 345)]},
    'silithid': {'blue': [p(210, 245, (.4, 1))], 'light': [p(36, 55, (.3, 1), (.8, 1))], 'shell': [p(8, 35, (.4, 1))]},
    'silithidreaver': {'shell': [p(28, 62, (.5, 1), (.3, 1))], 'dark': [p(335, 28), p(v=(0, .3))]},
    'silithidwasp': {'body': [p(135, 170, (.2, 1))], 'dark': [p(0, 30, v=(.05, 1))]},
    'skelmage': {'cloth': [p(330, 356, (.5, 1))], 'bone': [p(28, 48, (.25, .55), (.45, 1))]},
    'spider': {'mark': [p(335, 20, (.5, 1))], 'body': [p(200, 320, v=(.02, 1))]},
    'spiderlurker': SPIDER3,
    'strider': {'face': [p(340, 20, (.4, 1))], 'body': [p(60, 185, v=(.18, 1))], 'limb': [p(186, 260)]},
    'succubus': {'violet': [p(350, 22, (.3, 1))], 'teal': [p(24, 40, (.35, 1), (.4, 1))], 'cloth': [p(270, 340, (.1, .5), (0, .47))], 'skin': [p(300, 336, (.2, .75), (.47, 1))]},
    
    'tarbeast': {'moss': [p(140, 180, (.4, 1))], 'body': [p(195, 230, (.2, 1))]},
    'thunderlizard': {'crystal': [p(140, 189, (.3, 1))], 'hide': [p(190, 245, (.12, 1))]},
    'tiger': {'fur': [p(5, 45, (.3, 1), (.3, 1))], 'white': [p(20, 60, (0, .2), (.35, 1))]},
    
    'turtle': {'hide': [p(195, 250, (.3, 1))], 'shell': [p(45, 85, (.35, 1))], 'rim': [p(s=(0, .34), v=(.3, 1))]},
    'valkyr': {'all': [p(v=(.04, 1))]},
    'vargul': {'leather': [p(5, 40, (.15, 1))], 'body': [p(230, 330)]},
    'vrykul': {'hair': [p(14, 34, (.7, 1), (.2, 1))], 'skin': [p(15, 45, (.28, .5), (.45, 1))], 'steel': [p(190, 240, (.02, .3))], 'leather': [p(8, 30, (.5, 1))]},
    'vulture': {'head': [p(350, 20, (.6, 1))], 'ruff': [p(20, 60, (.05, .4))], 'feather': [p(195, 280)]},
    'woodbandit': {'hair': [p(8, 34, (.45, .78), (.28, .5))], 'cloth': [p(345, 9, (.55, 1))], 'plate': [p(200, 240, (.02, .3), (.2, 1))], 'leather': [p(10, 40, (.45, 1))], 'dark': [p(45, 75, (.35, 1))]},
    'footpad': {'cloth': [p(18, 42, (.6, 1), (.5, 1))], 'plate': [p(215, 240, (.03, .3), (.58, 1))], 'dark': [p(205, 223, (.1, .5))], 'leather': [p(224, 250, (.1, .5))]},
    'wargolem': {'rune': [p(21, 60, (.55, 1), (.45, 1)), p(40, 62, (.2, 1), (.6, 1)), p(265, 339, (.2, 1), (.25, 1))], 'stone': [p(340, 20, v=(.08, 1))]},
    'waterelemental': {'water': [p(165, 225, (.15, 1))]},
    'wolf': {'light': [p(s=(0, .42), v=(.42, 1))], 'dark': [p(s=(0, .42), v=(.05, .42))]},
    'worg': {'pale': [p(270, 350, (.05, .5), (.42, 1))], 'fur': [p(270, 350)]},
    'worgen': {'fur': [p(200, 268, (.05, 1))], 'cloth': [p(28, 54, (.5, 1), (.12, 1))], 'leather': [p(8, 28, (.3, 1), (.05, .6))]},
    'worgencaster': {'fur': [p(200, 235, (.12, 1))], 'cloth': [p(255, 300, (.35, 1), (0, .6))], 'leather': [p(28, 45, (.4, 1))]},
    'wyvern': {'wing': [p(350, 14, (.2, .5), (.35, 1))], 'mane': [p(0, 22, v=(.04, .35))], 'fur': [p(23, 42, (.3, 1))]},
    'yeti': {'horn': [p(22, 45, (.3, 1))], 'skin': [p(205, 235, (.33, 1))], 'fur': [p(s=(0, .33), v=(.12, 1))]},
    'zhevra': {'coat': [p(20, 60, (.05, .35), (.45, 1))], 'stripe': [p(v=(0, .55))]},
    'apparition': {'mist': [p(165, 215, (.1, 1), (.05, 1))]},
    'akumei': {'belly': [p(15, 45, (.3, 1), (.3, 1))], 'hide': [p(s=(0, .14), v=(.1, 1))]},
    'azrethok': {'wing': [p(345, 24, (.12, .55))], 'plate': [p(40, 66, (.25, 1))], 'skin': [p(8, 34, (.6, 1))]},
    'banditmage': {'dark': [p(345, 12, (.55, 1))], 'pale': [p(212, 235, (.15, .55))], 'gold': [p(28, 42, (.3, 1))], 'cloth': [p(300, 30, (0, .28), (.03, .55))]},
    'buccaneer': {'cloth': [p(345, 12, (.55, 1))], 'shirt': [p(205, 250, (0, .16), (.55, 1))], 'dark': [p(180, 215, (0, .2), (.1, .7))], 'leather': [p(216, 260, (0, .2), (.04, .54))]},
    'centaurbrute': {'cloth': [p(215, 245, (.4, 1))], 'coat': [p(335, 9, (.12, .5), (0, .75))], 'skin': [p(9, 28, (.1, .4), (.45, 1))]},
    'centaurcaster': {'cloth': [p(200, 226, (.45, 1))], 'coat': [p(335, 13, (.12, .5), (0, .75))], 'skin': [p(238, 280, (.08, .6))]},
    'chimaera': {'membrane': [p(23, 46, (.5, 1), (.55, 1))], 'dark': [p(200, 260)], 'fur': [p(340, 34, (.4, 1))]},
    'crab': {'shell': [p(20, 46, (.45, 1))], 'pale': [p(45, 110, (0, .45), (.3, 1)), p(145, 200, (.2, 1))]},
    'crocolisk': {'green': [p(88, 140, (.15, 1), (.25, 1))], 'belly': [p(38, 58, (.12, 1), (.42, 1))], 'hide': [p(30, 160, (.08, 1))]},
    'deathstalker': {'hair': [p(262, 285, (.25, .7), (.28, 1))], 'cloth': [p(270, 320, (.2, 1)), p(215, 245, (.18, .5), (.05, .62))], 'skin': [p(190, 212, (.1, .6), (.3, 1))], 'steel': [p(190, 230, (.02, .1), (.4, 1))]},
    'drake': {'wing': [p(16, 42, (.15, .6), (.45, 1))], 'dark': [p(340, 15, (.4, 1), (0, .2))], 'hide': [p(340, 40, (.35, 1))]},
    'faerie': {'wing': [p(325, 22, (.5, 1), (.45, 1))], 'edge': [p(230, 275, (.4, 1))], 'body': [p(130, 200, (.3, 1))]},
    'felguard': {'skin': [p(210, 245, (.4, 1))], 'cloth': [p(345, 12, (.5, 1))], 'gold': [p(300, 350, (.1, .5))], 'plate': [p(220, 290, (0, .3), (.12, 1))]},
    
    'gnomestrider': {'gold': [p(20, 45, (.55, 1))], 'red': [p(345, 19, (.6, 1))], 'steel': [p(170, 260, (0, .4), (.15, 1)), p(s=(0, .06), v=(.3, 1))]},
    'harvestgolem': {'cloth': [p(50, 110, (.2, .75))], 'straw': [p(34, 49, (.5, 1), (.45, 1))], 'wood': [p(10, 33, (.45, 1))], 'steel': [p(s=(0, .15), v=(.12, 1)), p(195, 215, (.2, .6))]},
    'harvestwatcher': {'cloth': [p(335, 14, (.35, 1))], 'straw': [p(34, 49, (.5, 1), (.45, 1))], 'wood': [p(15, 33, (.45, 1))], 'steel': [p(s=(0, .15), v=(.12, 1)), p(195, 215, (.2, .6))]},
    'kodo': {'hide': [p(16, 40, (.3, 1))]},
    'nightelf': {'face': [p(255, 284, (.28, .5), (.55, 1))], 'skin': [p(285, 318, (.2, .7), (.3, 1))], 'mail': [p(240, 290, (.02, .27), (.2, 1))], 'cloth': [p(248, 284, (.38, 1))]},
    'nightelfdruid': {'leaf': [p(80, 125, (.4, 1))], 'hair': [p(126, 162, (.4, 1))], 'skin': [p(268, 306, (.2, .75))], 'robe': [p(16, 38, (.4, 1))]},
    'orccaster': {'robe': [p(295, 8, (.4, 1))], 'skin': [p(110, 265, (0, .25))]},
    'plaguebear': {'sore': [p(340, 12, (.35, 1))], 'fur': [p(270, 339, (.05, .4))]},
    'plaguebrewer': {'robe': [p(236, 315, (.25, 1))], 'skin': [p(60, 105, (.2, .6))]},
    'plaguehound': {'paw': [p(62, 109, (.02, .45), (.3, 1))], 'spine': [p(20, 75, (.02, .6), (.15, 1))], 'hide': [p(110, 200, (.15, 1))]},
    'rivendere': {'cloth': [p(238, 276, (.3, 1), (.13, 1))], 'plate': [p(284, 344, (.1, .45))]},
    'scarab': {'spot': [p(345, 15, (.8, 1), (.7, 1))], 'dark': [p(340, 20, (.4, 1), (.05, .7))], 'shell': [p(120, 230, (.1, 1))]},
    'serpent': {'frill': [p(3, 35, (.65, 1), (.2, 1))], 'belly': [p(28, 55, (.15, .64), (.25, 1))], 'hide': [p(140, 200, (.2, 1))]},
    
    'threshadon': {'belly': [p(20, 48, (.25, .7), (.2, 1))], 'skin': [p(150, 200, (.3, 1))]},
    'treant': {'bark': [p(35, 60, (.3, 1))]},
    'treantcaster': {'leaf': [p(280, 330, (.35, 1)), p(90, 140, (.4, 1))], 'bark': [p(20, 45, (.25, .7))]},
    'trex': {'belly': [p(28, 50, (.12, .6), (.4, 1))], 'body': [p(8, 27, (.6, 1))]},
    'voidwalker': {'body': [p(225, 270, (.4, 1))]},
    'windserpent': {'scale': [p(78, 170, (.35, 1))], 'belly': [p(35, 77, (.3, 1), (.25, 1))]},
    'zombie': {'trousers': [p(26, 45, (.3, .5), (.1, .5))], 'skin': [p(75, 200, (.08, 1))], 'cloth': [p(5, 26, (.4, 1))]},
    # Outland's kinds, and the bodies only a rare elite has.
    'marshstrider': {'accent': [p(330, 50, (.2, 1))], 'body': [p(140, 250, (.05, 1))]},
    'bonyconstruct': {'rust': [p(8, 29, (.35, 1))], 'bone': [p(8, 60, (.02, 1), (.12, 1))]},
    'arakkoamage': {'robe': [p(225, 300, (.1, 1))], 'orange': [p(10, 48, (.45, 1))]},
    'arcaneguard': {'light': [p(270, 330, (.05, 1), (.9, 1))], 'body': [p(200, 300, (.05, 1))], 'tan': [p(5, 50, (.15, 1))]},
    'mechagnome': {'light': [p(80, 200, (.1, 1), (.85, 1))], 'copper': [p(8, 34, (.3, 1))], 'steel': [p(35, 210)]},
    'irongiant': {'rune': [p(180, 209, (.3, 1), (.6, 1))], 'plate': [p(200, 260)], 'stone': [p(5, 90)]},
    'fleshbeast': {'all': [p()]},
    'diretroll': {'skin': [p(120, 200, (.02, 1))], 'mark': [p(330, 20, (.4, 1))], 'metal': [p(205, 260, (.05, 1)), p(290, 329)]},
    'ravager': {'dark': [p(330, 356), p(v=(.03, .2))], 'shell': [p(v=(.2, 1))]},
    'warpstalker': {'fin': [p(230, 262, (.38, 1))], 'hide': [p(180, 229, (.12, 1))]},
    'netherray': {'dark': [p(266, 335, (.08, 1), (.2, 1))], 'shell': [p(235, 265, (.1, 1)), p(v=(.02, .36))]},
    'dragonhawk': {'light': [p(170, 200, (.3, 1), (.55, 1))], 'wing': [p(200, 300, (.3, 1))], 'body': [p(300, 40, (.3, 1))]},
    'moth': {'wing': [p(195, 230, (.5, 1))], 'fur': [p(25, 62, (.1, 1), (.3, 1))]},
    'sporebat': {'glow': [p(5, 45, (.55, 1), (.6, 1))], 'hood': [p(150, 200, (.3, 1)), p(50, 110, (.3, 1))]},
    'helboar': {'dark': [p(270, 344)], 'hide': [p(345, 20, (.5, 1))]},
    'bloodelf': {'cloth': [p(345, 12, (.7, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))], 'hair': [p(13, 32, (.65, 1), (.45, 1))]},
    'bloodelfcaster': {'cloth': [p(345, 12, (.7, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))], 'hair': [p(13, 32, (.65, 1), (.45, 1))]},
    'fox': {'light': [p(200, 250, (0, .36), (.6, 1))], 'dark': [p(200, 330, v=(.03, .36))], 'fur': [p(200, 250)]},
    'mastiff': {'fur': [p(8, 45, v=(.08, 1))]},
    'corehound': {'fire': [p(8, 62, (.6, 1), (.45, 1))], 'rock': [p(s=(0, .45), v=(.08, 1))]},
    'tarantula': {'dark': [p(v=(.02, .13)), p(230, 300)], 'fur': [p(345, 30, (.3, 1))]},
    'shalespider': {'gem': [p(35, 62, (.4, 1), (.85, 1))], 'warm': [p(15, 60, (.13, .75), (0, .85))], 'rock': [p()]},
    'bonespider': {'eye': [p(90, 150, (.4, 1), (.5, 1))], 'skin': [p(8, 21, (.5, 1), (.3, 1))], 'bone': [p(8, 45, v=(.05, 1))]},
    'silithidcolossus': {'teal': [p(35, 65)], 'violet': [p(335, 25)], 'blue': [p(215, 280)]},
    'beetle': {'eye': [p(5, 23, (.7, 1), (.9, 1))], 'spot': [p(24, 45, (.62, 1), (.55, 1))], 'plate': [p(190, 240, v=(.15, 1))], 'dark': [p(5, 40, (.3, .8), (.02, .28))], 'shell': [p(5, 45, (.3, 1))]},
    'icetroll': {'skin': [p(200, 222, (.4, 1))], 'cloth': [p(245, 295, (.2, 1)), p(223, 244, (.25, .72), (0, .65))]},
    'foresttrollhexer': {'skin': [p(62, 100, (.35, 1))], 'cloth': [p(195, 235, (.3, 1)), p(4, 22, (.5, 1))], 'leather': [p(22, 27, (.5, 1))], 'robe': [p(27, 50, (.15, .65), (0, .8))]},
    'foresttroll': {'crest': [p(170, 222, (0, .1), (.6, 1))], 'skin': [p(85, 175, (.04, .5)), p(220, 234, (.3, 1))], 'cloth': [p(235, 310, (.03, .7))], 'leather': [p(5, 40, (.1, .5), (0, .62))]},
    'foresttrollaxe': {'skin': [p(61, 83, (.3, 1))], 'cloth': [p(220, 255, (.3, 1)), p(42, 60, (.5, 1)), p(84, 115, (.5, 1))], 'leather': [p(10, 30, (.4, 1))], 'crest': [p(140, 172, (.3, 1))]},
    'trollhexer': {'skin': [p(180, 225, (.12, 1))], 'robe': [p(340, 3, (.55, 1))], 'cloth': [p(4, 16, (.65, 1))], 'leather': [p(17, 36, (.4, 1))]},
    'sandtroll': {'skin': [p(5, 42, (.12, .62))], 'cloth': [p(195, 310, (.08, .7), (0, .7))]},
    'sandtrollhexer': {'skin': [p(32, 66, (.05, .42))], 'cloth': [p(220, 261, (.35, 1))], 'robe': [p(262, 305, (.08, 1))], 'leather': [p(12, 31, (.4, 1))]},
    'eagle': {'beak': [p(28, 48, (.65, 1), (.45, 1))], 'feather': [p(20, 60, v=(.05, 1))]},
    'manawyrm': {'body': [p(190, 235, (.3, 1))]},
    'warboar': {'rune': [p(170, 189, (.55, 1), (.4, 1))], 'dark': [p(222, 270)], 'steel': [p(190, 221, (.12, 1))], 'belly': [p(12, 39, (.08, .34), (.45, 1))], 'hide': [p(350, 40, (.3, 1), (.1, 1))]},
    'felsteed': {'all': [p()]},
    'anubisath': {'gold': [p(28, 50, (.55, 1), (.15, 1))], 'body': [p(205, 250, v=(.03, .5))]},
    'eredar': {'violet': [p(250, 275, (.35, 1))], 'steel': [p(235, 249, (.05, .3))], 'skin': [p(350, 20, (.6, 1), (.08, 1))]},
    'rammachine': {'steel': [p(200, 215, (.15, 1))], 'tan': [p(25, 45, (.2, .55))]},
    'carvedone': {'pumpkin': [p(15, 45, (.6, .9))], 'vine': [p(50, 90, (.4, 1))]},
    'monkey': {'fur': [p(48, 64, (.35, .7), (.05, .6))]},
    'rarehyena': {'fur': [p(310, 352, (.45, 1), (.2, 1))]},
    'clocksquirrel': {'gold': [p(30, 50, (.6, 1))], 'red': [p(350, 12, (.6, 1))], 'steel': [p(s=(0, .25), v=(.1, 1))]},
    'clockrabbit': {'shell': [p(55, 100, (.3, 1))], 'steel': [p(180, 230, (.02, .6))]},
}

# (A tint with markings of its own, which its parts are picked from: its atlas goes in <dir> under its kind's name.)
OWN = {'plaguebear'}


def slug(name):
    return re.sub('[^a-z0-9]', '', name.lower())


def rows():
    """(zone, camp's kind, its own kind, our name, WoW's name, how it looks, {part: colour}, ghost, model if not its kind's, size, his own spot) for every rare."""
    zone, out = '', []
    for line in (HERE / 'rares.txt').read_text().splitlines():
        if line.startswith('['):
            zone = line.strip('[] ')
        elif line and not line.startswith('#'):
            kind, name, wow, look, coat, *more = [c.strip() for c in line.split('|')]
            kind, _, model = kind.partition('=')
            of, _, body = kind.partition('>')
            size = next((c[1:] for c in coat.split() if re.fullmatch(r'x[\d.]+', c)), '')
            at = next((c[1:] for c in coat.split() if re.fullmatch(r'@[\d.]+,[\d.]+', c)), '')
            out.append((zone, of, body or of, name, wow, look, None if coat.split()[:1] == ['-'] else dict(c.split('=') for c in coat.split() if '=' in c), more == ['ghost'], model, size, at))
    return out


def sources():
    """The model each kind's atlas comes from: its own, or that of the one it's a tint of (models.ts TINTS)."""
    text = (ROOT / 'src' / 'ui' / 'models.ts').read_text()
    return dict(re.findall(r"(\w+): \{ from: '(\w+)', tex:", text))


def hsv(rgb):
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = np.where(mx > mn, mx - mn, 1)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return np.where(mx > mn, h, 0), np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0), mx / 255


# Parts told from what they lie among only when a coat names them.
ASKED = {('nightelf', 'face'), ('deathstalker', 'hair'), ('gnollbrute', 'trousers'), ('raptor', 'belly'), ('bandit', 'hair'), ('woodbandit', 'hair'), ('banshee', 'gown'), ('scarletminer', 'skin'), ('scarletminer', 'hair'), ('bloodelfcaster', 'hair'), ('vrykul', 'hair'), ('vrykul', 'skin'), ('vrykulmaiden', 'hair'), ('vrykulmaiden', 'skin')}


def coat(src, body, colours, name=''):
    im = Image.open(src)
    a = np.asarray(im.convert('RGBA')).astype(float)
    h, s, v = hsv(a[..., :3])
    done = np.zeros(h.shape, bool)
    for part, sets in PARTS.get(body, {}).items():
        m = np.zeros(h.shape, bool)
        for h0, h1, (s0, s1), (v0, v1) in sets:
            m |= ((h >= h0) & (h <= h1) if h0 <= h1 else (h >= h0) | (h <= h1)) & (s >= s0) & (s <= s1) & (v >= v0) & (v <= v1)
        if body == 'ironguard' and part == 'skin':      # (his face, not leather of the same brown: his complexion's told by it, faces.ts)
            j = json.loads((Path(src).parent / 'ironguard.place.json').read_text())
            n = j['w'] * j['h']
            m &= np.frombuffer((Path(src).parent / 'ironguard.place.bin').read_bytes()[n * 24:], np.int16).reshape(j['h'], j['w']) == j['names'].index('head')
        if (body, part) in ASKED and part not in colours:      # (else it's part of the hide, the leathers, the gown)
            continue
        m &= ~done
        done |= m
        if part not in colours or not m.any():
            continue
        mid = np.array([int(colours[part][i:i + 2], 16) for i in (0, 2, 4)], float)
        level = v[m]
        # (A pale coat a shade darker than its picture, or it's burnt out in daylight.)
        if mid.max() > 165:
            mid *= (165 + (mid.max() - 165) * .45) / mid.max()
        t = np.clip(level / max(np.quantile(level, .65), .05) / 2, 0, 1)[:, None]
        light = np.minimum(mid * 1.7 + 8, 255)
        a[..., :3][m] = np.where(t < .5, mid * (.12 + .88 * t * 2), mid + (light - mid) * (t * 2 - 1))
    if 'spots' in colours:
        a = dappled(a, PARTS[body]['fur'], h, s, v, colours['spots'])
    if name in PATTERNS:
        a[..., :3] = patterned(a[..., :3], (h, s, v), name, Path(src).parent)
    return Image.fromarray(a.round().clip(0, 255).astype('uint8')).convert('RGB' if im.mode == 'RGB' else 'RGBA')


def dappled(a, sets, h, s, v, colour):
    """A cheetah's spots over the fur: one to a square of a loose grid, each a little out of place and round."""
    fur = np.zeros(h.shape, bool)
    for h0, h1, (s0, s1), (v0, v1) in sets:
        fur |= (h >= h0) & (h <= h1) & (s >= s0) & (s <= s1) & (v >= v0) & (v <= v1)
    step, rng = h.shape[0] / 26, np.random.default_rng(7)
    y, x = np.mgrid[:h.shape[0], :h.shape[1]]
    far = np.full(h.shape, 9.)
    for j in range(26):
        for i in range(26):
            cy, cx, r = (j + rng.uniform(.25, .75)) * step, (i + rng.uniform(.25, .75)) * step, step * rng.uniform(.24, .36)
            far = np.minimum(far, np.hypot(y - cy, x - cx) / r)
    ink = np.clip((1.15 - far) / .3, 0, 1)[..., None] * fur[..., None] * .9
    a[..., :3] = a[..., :3] * (1 - ink) + np.array([int(colour[i:i + 2], 16) for i in (0, 2, 4)]) * ink
    return a


def write_table():
    """The table in docs/rares.md: every rare, whose picture it was made from and how it looks."""
    f = ROOT / 'docs' / 'rares.md'
    text, mark = f.read_text(), '<!-- the table: made by scripts/rares/coats.py list -->'
    out = [mark, '', '| Zone | Rare | WoW\'s | In place of | Body | From its picture |', '|---|---|---|---|---|---|']
    out += [f"| {zone} | {name} | {wow} | {of} | {model or body} | {look} |" for zone, of, body, name, wow, look, _coat, _ghost, model, _size, _at in rows()]
    f.write_text(text[:text.index(mark)] + '\n'.join(out) + '\n')


def write_list():
    zones = {}
    for zone, of, body, name, _wow, _look, colours, ghost, model, size, at in rows():
        row = [f"of: '{of}'"] + ([f"as: '{body}'"] if body != of else []) + [f'name: {name!r}' if "'" not in name else f'name: "{name}"'] + (['ghost: true'] if ghost else []) + (['plain: true'] if colours is None else []) + ([f"model: '{model}'"] if model else []) + ([f"mane: 0x{colours['mane']}"] if body == 'lion' and 'mane' in (colours or {}) else []) + ([f'size: {size}'] if size else []) + ([f'at: [{at}]'] if at else [])
        zones.setdefault(zone, []).append('{ ' + ', '.join(row) + ' }')
    out = ["// Made by scripts/rares/coats.py from scripts/rares/rares.txt: change that and make it again.",
           "import type { ZoneRare } from './rares';", '', 'export const ZONE_RARES: Record<string, ZoneRare[]> = {']
    out += [f'  {z}: [\n' + ''.join(f'    {r},\n' for r in rs) + '  ],' for z, rs in zones.items()]
    (ROOT / 'src' / 'engine' / 'rareList.ts').write_text('\n'.join(out) + '\n};\n')


if __name__ == '__main__':
    names = [slug(r[3]) for r in rows()]
    assert len(set(names)) == len(names), [n for n in names if names.count(n) > 1]
    if sys.argv[1] == 'list':
        write_list()
        write_table()
    else:
        folder, only, of = Path(sys.argv[1]), sys.argv[2:], sources()
        for _zone, _of, body, name, _wow, _look, colours, _ghost, model, _size, _at in rows():
            if (only and slug(name) not in only) or colours is None:
                continue
            base = (model if model in PARTS else model.removeprefix('rare')) or (body if body in OWN else of.get(body, body))  # (a rare's own body keeps its kind's atlas)
            wrong = set(colours) - set(PARTS[base]) - {'mane', 'spots'}  # (a lion's mane has an atlas of its own: tinted in the game)
            assert not wrong, (name, base, wrong)
            coat(folder / f'{base}.webp', base, colours, slug(name)).save(OUT / f'r-{slug(name)}.webp', quality=72, method=6)
