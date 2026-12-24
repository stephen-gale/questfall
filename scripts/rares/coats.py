#!/usr/bin/env python3
"""The rare elites' coats and list, from rares.txt (docs/rares.md): each its body's own atlas in the colours of its picture.

    node scripts/atlas.mjs <dir> bear tiger ...          (each body's atlas out of its GLB, as <dir>/<mob>.webp)
    python3 scripts/rares/coats.py <dir> [rare ...]      (paints public/models/r-<rare>.webp; all of them by default)
    python3 scripts/rares/coats.py list                  (writes src/engine/rareList.ts and the table in docs/rares.md)

A part is a set of texels of the body's atlas (PARTS: by hue in degrees, saturation and value; the first part that fits
has it), and takes the one colour given: that for its middling texels, its shading kept either side of it. `spots=` dapples the fur.
A number at a row's end (`x1.2`) draws it that much bigger than its kind.
"""
import re
import sys
from pathlib import Path
import numpy as np
from PIL import Image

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
    'abomination': {'guts': [p(340, 10, (.45, 1))], 'plague': [p(75, 160, (.45, 1))], 'skin': [p(235, 339, (0, .4), (.2, 1))]},
    'airelemental': {'band': [p(10, 50, (.25, 1))], 'wind': [p(170, 280)]},
    'banshee': {'blue': [p(180, 260, (.37, 1))], 'pale': [p(180, 280, (.05, .37))]},
    'basilisk': {'crystal': [p(168, 195, (.6, 1), (.45, 1))], 'belly': [p(20, 70, (.2, 1))], 'hide': [p(100, 200, (.1, 1))]},
    'bat': {'all': [p(v=(.03, 1))]},
    'bear': {'fur': [p(8, 45, (.42, 1))], 'pale': [p(15, 60, (0, .42), (.35, 1))]},
    'boar': {'bristle': [p(195, 260)], 'light': [p(0, 60, v=(.42, 1))], 'hide': [p(0, 60)]},
    'bogbeast': {'bark': [p(340, 20, (.4, 1))], 'body': [p(21, 180)]},
    'borer': {'dark': [p(v=(.02, .36))], 'all': [p()]},
    'brute': BRUTE, 'minion': BRUTE,
    'centaur': {'cloth': [p(338, 9, (.5, 1))], 'coat': [p(240, 345, (0, 1), (0, .62)), p(10, 24, (.2, .34), (0, .25)), p(s=(0, .1), v=(.3, 1))], 'skin': [p(14, 40, (.4, .75), (.3, 1))]},
    'crusader': {'red': [p(350, 16, (.55, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))], 'steel': [p(20, 60, (0, .25), (.5, 1))]},
    'inquisitor': {'red': [p(350, 25, (.55, 1))], 'gold': [p(33, 52, (.55, 1))], 'steel': [p(220, 260, (.04, .35), (.25, 1)), p(0, 30, (.02, .3), (.55, 1))]},
    'cryptfiend': {'stripe': [p(255, 325, (.5, 1), (.42, 1))], 'green': [p(55, 110, (.2, 1))], 'shell': [p(225, 335, (.2, 1))], 'pale': [p(230, 335, (0, .2), (.4, 1))]},
    'duskdoomsayer': {'robe': [p(280, 315, (.45, 1))], 'violet': [p(225, 255, (.2, .5)), p(335, 20, (.3, .7), (.05, .6))]},
    'duskzealot': {'cloth': [p(350, 20, (.6, 1))], 'gold': [p(21, 46, (.6, 1))]},
    'earthcaller': QUILBOAR, 'quilboar': QUILBOAR,
    'furbolg': {'trim': [p(150, 210, (.4, 1))], 'light': [p(26, 48, (.1, .7), (.5, 1))], 'fur': [p(8, 48, (.4, 1))]},
    'gargoyle': {'wing': [p(244, 280, (.15, 1))], 'body': [p(180, 243, (.1, 1))]},
    'ghoul': {'rag': [p(335, 16, (.45, 1))], 'leather': [p(16, 32, (.4, 1))], 'skin': [p(33, 200, (0, .35))]},
    'giant': {'moss': [p(60, 110, (.4, 1))], 'stone': [p(s=(0, .3), v=(.08, 1))]},
    'gnoll': {'cream': [p(28, 50, (.2, .45), (.6, 1))], 'fur': [p(18, 45, (.45, 1), (.12, 1))]},
    'gnollbrute': {'cloth': [p(345, 10, (.5, 1))], 'cream': [p(28, 50, (.2, .45), (.6, 1))], 'fur': [p(18, 45, (.45, 1), (.12, 1))]},
    'gnome': {'skin': [p(62, 130, (.4, 1))], 'hair': [p(14, 32, (.4, 1), (0, .33))], 'leather': [p(14, 32, (.4, 1))], 'cloth': [p(33, 72, (.15, .7))]},
    'goblin': {'skin': [p(65, 115, (.4, 1))], 'cloth': [p(36, 50, (.45, 1), (.7, 1))], 'leather': [p(18, 35, (.45, 1))]},
    'golemling': {'deep': [p(5, 21, (.8, 1))], 'fire': [p(22, 60, (.5, 1), (.55, 1))]},
    'gorilla': {'face': [p(s=(0, .2), v=(.25, 1))], 'fur': [p(180, 280)]},
    'harpy': {'hair': [p(325, 14, (.6, 1))], 'dark': [p(226, 265, (.4, 1))], 'skin': [p(200, 245, (.1, .5), (.45, 1))], 'wing': [p(165, 225, (.35, 1))]},
    'hippogryph': {'teal': [p(150, 200, (.3, 1))], 'body': [p(200, 250, (.2, 1))], 'brown': [p(15, 45, (.15, 1))]},
    'hyena': {'dark': [p(0, 60, v=(0, .32))], 'fur': [p(12, 45, (.3, 1))]},
    'imp': {'skin': [p(s=(0, .13), v=(.12, 1))], 'gear': [p(10, 36, (.3, 1))]},
    'infernal': {'fire': [p(60, 105, (.45, 1), (.4, 1))], 'rock': [p(60, 170, v=(.12, 1))]},
    'ironguard': {'steel': [p(0, 60, (0, .17), (.42, 1))], 'ember': [p(8, 33, (.7, 1), (.3, 1))], 'gold': [p(26, 46, (.48, 1))], 'plate': [p(60, 340, (0, .35)), p(20, 59, (0, .47))]},
    'firebinder': {'ember': [p(8, 33, (.7, 1), (.3, 1))], 'gold': [p(14, 52, (.35, 1))], 'plate': [p(200, 319, (0, .3))]},
    'kobold': {'cloth': [p(200, 248, (.3, 1))], 'pink': [p(335, 10, (.1, .55), (.3, 1))], 'ruff': [p(25, 47, (.15, .48), (.78, 1))], 'fur': [p(20, 40, (.38, .7), (.25, 1))]},
    'rockcaller': {'cloth': [p(66, 100, (.3, 1))], 'pink': [p(335, 10, (.1, .55), (.3, 1))], 'ruff': [p(25, 47, (.15, .48), (.78, 1))], 'fur': [p(20, 40, (.38, .7), (.25, 1))]},
    'lion': {'fur': [p(20, 45, (.42, 1))], 'pale': [p(15, 60, (0, .42), (.35, 1))]},
    'lioness': {'fur': [p(20, 45, (.42, 1))], 'pale': [p(15, 60, (0, .42), (.35, 1))]},
    'lostone': {'skin': [p(240, 290, (.15, 1))], 'leather': [p(15, 36, (.45, 1))]},
    'makrura': {'shell': [p(345, 16, (.7, 1))], 'tan': [p(17, 45, (.4, 1), (.3, 1))]},
    'jormungar': {'dark': [p(0, 45, (.35, 1))], 'all': [p(v=(.04, 1))]},
    'mammoth': {'wool': [p(10, 32, (.35, 1))], 'skin': [p(s=(0, .12), v=(.12, .6))]},
    'moonkin': {'fur': [p(15, 45, (.4, 1), (.3, 1))], 'dark': [p(v=(0, .34))], 'pale': [p(25, 60, (.05, .4), (.5, 1))]},
    'mosscannibal': {'skin': [p(62, 105, (.35, 1))], 'leather': [p(20, 30, (.35, .66))], 'cloth': [p(12, 30, (.6, 1))], 'robe': [p(31, 52, (.5, 1))]},
    'murloc': {'skin': [p(75, 190, (.3, 1))], 'fin': [p(340, 25, (.72, 1))]},
    'tideseer': {'skin': [p(165, 222, (.5, 1))], 'fin': [p(36, 56, (.7, 1))], 'hand': [p(85, 125, (.4, 1))]},
    'naga': NAGA,
    'nagacaster': {'hair': [p(275, 300, (.4, 1)), p(255, 274, (.6, 1))], 'hide': [p(125, 222, (.2, 1))]},
    'necromancer': {'robe': [p(25, 45, (.55, 1)), p(345, 10, (.6, 1))], 'pale': [p(46, 62, (.3, 1))]},
    'ogre': {'cloth': [p(214, 240, (.5, 1))], 'leather': [p(12, 27, (.45, 1), (0, .6))], 'skin': [p(28, 41, (.45, 1), (.25, 1))]},
    'ogremage': {'skin': [p(205, 235, (.4, 1))], 'cloth': [p(345, 10, (.5, 1))]},
    'ooze': {'goo': [p(74, 125, (.35, 1))], 'bone': [p(22, 73, (.15, .6), (.3, 1))]},
    'orc': {'skin': [p(110, 270, (0, .28))], 'cloth': [p(345, 13, (.5, 1))], 'leather': [p(14, 36, (.35, 1))]},
    'owl': {'all': [p(v=(.1, 1))]},
    'raptor': {'stripe': [p(165, 215, (.25, 1))], 'body': [p(260, 335, (.12, 1))]},
    'rhino': {'frost': [p(200, 260, (.1, 1))], 'wool': [p(0, 50)]},
    'rockelemental': {'gold': [p(15, 45, (.55, 1), (.4, 1))], 'grey': [p(200, 250)], 'rock': [p(15, 45, (.1, .55))]},
    'satyr': {'skin': [p(0, 14, (.71, 1), (.3, 1))], 'fur': [p(330, 360, (.25, 1)), p(0, 14, (.45, .71)), p(15, 30, (.45, .8))]},
    'satyrcaster': {'skin': [p(245, 268, (.4, 1))], 'fur': [p(269, 300, (.3, 1))]},
    'scalebane': SCALE, 'wyrmkin': SCALE,
    'scorpid': {'pale': [p(s=(0, .2), v=(.72, 1))], 'shell': [p(250, 345)]},
    'silithid': {'blue': [p(210, 245, (.4, 1))], 'light': [p(36, 55, (.3, 1), (.8, 1))], 'shell': [p(8, 35, (.4, 1))]},
    'silithidreaver': {'shell': [p(330, 352, (.2, 1), (.42, 1))], 'dark': [p(320, 355, (.4, 1))]},
    'silithidwasp': {'body': [p(135, 170, (.2, 1))], 'dark': [p(0, 30, v=(.05, 1))]},
    'skelmage': {'cloth': [p(330, 356, (.5, 1))], 'bone': [p(28, 48, (.25, .55), (.45, 1))]},
    'spider': {'mark': [p(335, 20, (.5, 1))], 'body': [p(200, 320, v=(.02, 1))]},
    'spiderlurker': SPIDER3,
    'strider': {'face': [p(340, 20, (.4, 1))], 'body': [p(60, 185, v=(.18, 1))], 'limb': [p(186, 260)]},
    'succubus': {'violet': [p(275, 300, (.3, 1))], 'teal': [p(165, 192, (.4, 1))], 'cloth': [p(240, 274, (.2, 1), (0, .45))], 'skin': [p(12, 28, (.3, .6), (.5, 1))]},
    'tauren': {'cloth': [p(350, 10, (.6, 1))], 'ochre': [p(30, 42, (.6, 1))], 'fur': [p(240, 290, (.08, 1))]},
    'tarbeast': {'moss': [p(140, 180, (.4, 1))], 'body': [p(195, 230, (.2, 1))]},
    'thunderlizard': {'crystal': [p(140, 189, (.3, 1))], 'hide': [p(190, 245, (.12, 1))]},
    'tiger': {'fur': [p(5, 45, (.3, 1), (.3, 1))], 'white': [p(20, 60, (0, .2), (.35, 1))]},
    'trogg': {'skin': [p(10, 30, (.45, 1), (.25, 1))], 'stone': [p(30, 45, (0, .1), (.5, .8))]},
    'turtle': {'hide': [p(195, 250, (.3, 1))], 'shell': [p(45, 85, (.35, 1))], 'rim': [p(s=(0, .34), v=(.3, 1))]},
    'valkyr': {'all': [p(v=(.04, 1))]},
    'vargul': {'leather': [p(5, 40, (.15, 1))], 'body': [p(230, 330)]},
    'vrykul': {'steel': [p(190, 240, (.02, .3))], 'leather': [p(8, 30, (.5, 1))]},
    'vrykulmaiden': {'leather': [p(8, 32, (.5, 1), (0, .7))]},
    'vulture': {'head': [p(350, 20, (.6, 1))], 'ruff': [p(20, 60, (.05, .4))], 'feather': [p(195, 280)]},
    'woodbandit': {'cloth': [p(345, 9, (.55, 1))], 'plate': [p(200, 240, (.02, .3), (.2, 1))], 'leather': [p(10, 40, (.45, 1))], 'dark': [p(45, 75, (.35, 1))]},
    'footpad': {'cloth': [p(18, 42, (.6, 1), (.5, 1))], 'plate': [p(215, 240, (.03, .3), (.58, 1))], 'dark': [p(205, 223, (.1, .5))], 'leather': [p(224, 250, (.1, .5))]},
    'wargolem': {'rune': [p(21, 60, (.55, 1), (.45, 1)), p(40, 62, (.2, 1), (.6, 1)), p(265, 339, (.2, 1), (.25, 1))], 'stone': [p(340, 20, v=(.08, 1))]},
    'waterelemental': {'water': [p(165, 225, (.15, 1))]},
    'wolf': {'light': [p(s=(0, .3), v=(.42, 1))], 'dark': [p(s=(0, .3), v=(.05, .42))]},
    'worg': {'pale': [p(25, 60, (0, .3), (.6, 1))], 'fur': [p(280, 350)]},
    'worgen': {'fur': [p(200, 250, (.15, 1))], 'cloth': [p(255, 300, (.35, 1), (0, .6))], 'leather': [p(28, 45, (.4, 1))]},
    'worgencaster': {'fur': [p(200, 235, (.12, 1))], 'cloth': [p(255, 300, (.35, 1), (0, .6))], 'leather': [p(28, 45, (.4, 1))]},
    'wyvern': {'wing': [p(350, 14, (.2, .5), (.35, 1))], 'mane': [p(0, 22, v=(.04, .35))], 'fur': [p(23, 42, (.3, 1))]},
    'yeti': {'horn': [p(22, 45, (.3, 1))], 'skin': [p(205, 235, (.33, 1))], 'fur': [p(s=(0, .33), v=(.12, 1))]},
    'zhevra': {'coat': [p(20, 60, (.05, .35), (.45, 1))], 'stripe': [p(v=(0, .55))]},
    'apparition': {'mist': [p(165, 215, (.1, 1), (.05, 1))]},
    'akumei': {'belly': [p(15, 45, (.3, 1), (.3, 1))], 'hide': [p(s=(0, .14), v=(.1, 1))]},
    'azrethok': {'wing': [p(245, 285, (.4, 1))], 'plate': [p(220, 300, (.05, .4)), p(180, 205, (.4, 1)), p(38, 50, (.5, 1))], 'skin': [p(0, 20, (.6, 1))]},
    'banditmage': {'dark': [p(345, 12, (.55, 1))], 'pale': [p(212, 235, (.15, .55))], 'gold': [p(28, 42, (.3, 1))], 'cloth': [p(300, 30, (0, .28), (.03, .55))]},
    'buccaneer': {'cloth': [p(345, 12, (.55, 1))], 'shirt': [p(205, 250, (0, .16), (.55, 1))], 'dark': [p(180, 215, (0, .2), (.1, .7))], 'leather': [p(216, 260, (0, .2), (.04, .54))]},
    'centaurbrute': {'cloth': [p(345, 9, (.55, 1))], 'coat': [p(320, 344, (.1, .6)), p(10, 24, (.2, .34), (0, .4)), p(s=(0, .1), v=(.2, 1))], 'skin': [p(10, 30, (.4, .75), (.3, 1))]},
    'centaurcaster': {'cloth': [p(205, 235, (.5, 1)), p(345, 12, (.55, 1))], 'coat': [p(320, 344, (.1, .6)), p(10, 24, (.2, .34), (0, .5)), p(s=(0, .1), v=(.2, 1))], 'skin': [p(10, 30, (.35, .75), (.3, 1))]},
    'chimaera': {'membrane': [p(23, 46, (.5, 1), (.55, 1))], 'dark': [p(200, 260)], 'fur': [p(340, 34, (.4, 1))]},
    'crab': {'shell': [p(200, 245, (.4, 1))], 'pale': [p(215, 275, (.1, .4), (.3, 1))]},
    'crocolisk': {'green': [p(88, 140, (.15, 1), (.25, 1))], 'belly': [p(38, 58, (.12, 1), (.42, 1))], 'hide': [p(30, 160, (.08, 1))]},
    'deathstalker': {'cloth': [p(270, 320, (.2, 1)), p(215, 245, (.18, .5), (.05, .62))], 'skin': [p(190, 212, (.1, .6), (.3, 1))], 'steel': [p(190, 230, (.02, .1), (.4, 1))]},
    'drake': {'wing': [p(16, 42, (.15, .6), (.45, 1))], 'dark': [p(340, 15, (.4, 1), (0, .2))], 'hide': [p(340, 40, (.35, 1))]},
    'faerie': {'wing': [p(325, 22, (.5, 1), (.45, 1))], 'edge': [p(230, 275, (.4, 1))], 'body': [p(130, 200, (.3, 1))]},
    'felguard': {'skin': [p(210, 240, (.4, 1))], 'cloth': [p(345, 12, (.55, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))], 'plate': [p(320, 350, (.1, .4), (0, .5)), p(s=(0, .09), v=(.12, .75))]},
    'gnollmystic': {'cloth': [p(200, 230, (.4, 1))], 'fur': [p(18, 45, (.45, 1), (.12, 1))]},
    'gnomestrider': {'gold': [p(20, 45, (.55, 1))], 'red': [p(345, 19, (.6, 1))], 'steel': [p(170, 260, (0, .4), (.15, 1)), p(s=(0, .06), v=(.3, 1))]},
    'harvestgolem': {'cloth': [p(50, 110, (.2, .75))], 'straw': [p(34, 49, (.5, 1), (.45, 1))], 'wood': [p(10, 33, (.45, 1))], 'steel': [p(s=(0, .15), v=(.12, 1)), p(195, 215, (.2, .6))]},
    'harvestwatcher': {'cloth': [p(335, 14, (.35, 1))], 'straw': [p(34, 49, (.5, 1), (.45, 1))], 'wood': [p(15, 33, (.45, 1))], 'steel': [p(s=(0, .15), v=(.12, 1)), p(195, 215, (.2, .6))]},
    'kodo': {'hide': [p(16, 40, (.3, 1))]},
    'nightelf': {'skin': [p(255, 272, (.35, .56), (.6, 1))], 'mail': [p(200, 240, (.05, .3), (.2, 1))], 'cloth': [p(250, 285, (.4, 1), (0, .65))]},
    'nightelfdruid': {'hair': [p(80, 130, (.4, 1))], 'skin': [p(245, 275, (.2, .6), (.6, 1))], 'robe': [p(18, 40, (.5, 1), (0, .6))]},
    'orccaster': {'robe': [p(295, 8, (.4, 1))], 'skin': [p(110, 265, (0, .25))]},
    'plaguebear': {'sore': [p(340, 12, (.35, 1))], 'fur': [p(270, 339, (.05, .4))]},
    'plaguebrewer': {'robe': [p(236, 315, (.25, 1))], 'skin': [p(60, 105, (.2, .6))]},
    'plaguehound': {'spine': [p(30, 70, (.02, .5), (.55, 1)), p(90, 160, (.25, 1))], 'hide': [p(s=(0, .2), v=(.1, .7))]},
    'rivendere': {'cloth': [p(215, 262, (.42, 1), (0, .6))], 'plate': [p(200, 280, (.02, .41), (.12, 1))]},
    'scarab': {'spot': [p(345, 15, (.8, 1), (.7, 1))], 'dark': [p(340, 20, (.4, 1), (.05, .7))], 'shell': [p(120, 230, (.1, 1))]},
    'serpent': {'frill': [p(3, 35, (.65, 1), (.2, 1))], 'belly': [p(28, 55, (.15, .64), (.25, 1))], 'hide': [p(140, 200, (.2, 1))]},
    'taurencaster': {'red': [p(0, 14, (.6, 1))], 'cloth': [p(90, 125, (.4, 1))], 'fur': [p(240, 290, (.08, 1))]},
    'threshadon': {'belly': [p(20, 48, (.25, .7), (.2, 1))], 'skin': [p(150, 200, (.3, 1))]},
    'treant': {'bark': [p(35, 60, (.3, 1))]},
    'treantcaster': {'leaf': [p(280, 330, (.35, 1)), p(90, 140, (.4, 1))], 'bark': [p(20, 45, (.25, .7))]},
    'trex': {'belly': [p(28, 50, (.12, .6), (.4, 1))], 'body': [p(8, 27, (.6, 1))]},
    'voidwalker': {'body': [p(225, 270, (.4, 1))]},
    'windserpent': {'scale': [p(78, 170, (.35, 1))], 'belly': [p(35, 77, (.3, 1), (.25, 1))]},
    'zombie': {'skin': [p(75, 200, (.08, 1))], 'cloth': [p(5, 26, (.4, 1))]},
    # Outland's kinds, and the bodies only a rare elite has.
    'ravager': {'dark': [p(330, 356), p(v=(.03, .2))], 'shell': [p(v=(.2, 1))]},
    'warpstalker': {'fin': [p(230, 262, (.38, 1))], 'hide': [p(180, 229, (.12, 1))]},
    'netherray': {'dark': [p(266, 335, (.08, 1), (.2, 1))], 'shell': [p(235, 265, (.1, 1)), p(v=(.02, .36))]},
    'dragonhawk': {'light': [p(170, 200, (.3, 1), (.55, 1))], 'wing': [p(200, 300, (.3, 1))], 'body': [p(300, 40, (.3, 1))]},
    'moth': {'wing': [p(195, 230, (.5, 1))], 'fur': [p(25, 62, (.1, 1), (.3, 1))]},
    'sporebat': {'glow': [p(5, 45, (.55, 1), (.6, 1))], 'hood': [p(150, 200, (.3, 1)), p(50, 110, (.3, 1))]},
    'helboar': {'dark': [p(270, 344)], 'hide': [p(345, 20, (.5, 1))]},
    'bloodelf': {'cloth': [p(345, 12, (.7, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))]},
    'bloodelfcaster': {'cloth': [p(345, 12, (.7, 1))], 'gold': [p(33, 50, (.45, 1), (.4, 1))]},
    'fox': {'light': [p(s=(0, .27), v=(.6, 1))], 'dark': [p(v=(.03, .36))], 'fur': [p(200, 250)]},
    'mastiff': {'fur': [p(8, 45, v=(.08, 1))]},
    'corehound': {'fire': [p(8, 62, (.6, 1), (.45, 1))], 'rock': [p(s=(0, .45), v=(.08, 1))]},
    'tarantula': {'dark': [p(v=(.02, .13)), p(230, 300)], 'fur': [p(345, 30, (.3, 1))]},
    'shalespider': {'gem': [p(35, 62, (.4, 1), (.85, 1))], 'warm': [p(15, 60, (.13, .75), (0, .85))], 'rock': [p()]},
    'bonespider': {'bone': [p(8, 45, v=(.05, 1))]},
    'silithidcolossus': {'violet': [p(235, 300)], 'teal': [p(170, 200)], 'blue': [p(200, 235)]},
    'beetle': {'spot': [p(5, 25, (.7, 1), (.9, 1))], 'plate': [p(190, 240, v=(.15, 1))], 'dark': [p(5, 40, (.3, .7), (.02, .3))], 'shell': [p(10, 45, (.3, 1))]},
    'skelraptor': {'bone': [p(210, 245)]},
    'icetroll': {'skin': [p(200, 222, (.4, 1))], 'cloth': [p(245, 295, (.2, 1)), p(223, 244, (.25, .72), (0, .65))]},
    'foresttrollhexer': {'skin': [p(62, 100, (.35, 1))], 'cloth': [p(195, 235, (.3, 1)), p(4, 22, (.5, 1))], 'leather': [p(22, 27, (.5, 1))], 'robe': [p(27, 50, (.15, .65), (0, .8))]},
    'foresttroll': {'skin': [p(85, 175, (.04, .5)), p(220, 234, (.3, 1))], 'cloth': [p(235, 310, (.03, .7))], 'leather': [p(5, 40, (.1, .5), (0, .62))]},
    'foresttrollaxe': {'skin': [p(61, 83, (.3, 1))], 'cloth': [p(220, 255, (.3, 1)), p(42, 60, (.5, 1)), p(84, 115, (.5, 1))], 'leather': [p(10, 30, (.4, 1))]},
    'trollhexer': {'skin': [p(180, 225, (.12, 1))], 'robe': [p(340, 3, (.55, 1))], 'cloth': [p(4, 16, (.65, 1))], 'leather': [p(17, 36, (.4, 1))]},
    'sandtroll': {'skin': [p(5, 42, (.12, .62))], 'cloth': [p(195, 310, (.08, .7), (0, .7))]},
    'sandtrollhexer': {'skin': [p(32, 66, (.05, .42))], 'cloth': [p(220, 261, (.35, 1))], 'robe': [p(262, 305, (.08, 1))], 'leather': [p(12, 31, (.4, 1))]},
    'eagle': {'beak': [p(28, 48, (.65, 1), (.45, 1))], 'feather': [p(20, 60, v=(.05, 1))]},
    'manawyrm': {'body': [p(190, 235, (.3, 1))]},
    'warboar': {'dark': [p(195, 260, (0, 1), (0, .3))], 'hide': [p(5, 40, (.35, 1))]},
    'felsteed': {'all': [p()]},
    'anubisath': {'gold': [p(33, 46, (.6, 1), (.15, 1))], 'body': [p(180, 220, v=(.03, .36))]},
    'eredar': {'violet': [p(250, 275, (.35, 1))], 'steel': [p(235, 249, (.05, .3))], 'skin': [p(350, 20, (.6, 1), (.08, 1))]},
    'rammachine': {'steel': [p(200, 215, (.15, 1))], 'tan': [p(25, 45, (.2, .55))]},
    'carvedone': {'pumpkin': [p(15, 45, (.6, 1))], 'vine': [p(50, 90, (.4, 1))]},
    'monkey': {'face': [p(20, 42, (.35, .7), (.4, 1))], 'fur': [p(35, 60, (.35, .7), (.05, .6))]},
    'clocksquirrel': {'gold': [p(30, 50, (.6, 1))], 'red': [p(350, 12, (.6, 1))], 'steel': [p(s=(0, .25), v=(.1, 1))]},
    'clockrabbit': {'shell': [p(60, 95, (.35, 1))], 'steel': [p(180, 225, (.02, .25))]},
}

# (A tint with markings of its own, which its parts are picked from: its atlas goes in <dir> under its kind's name.)
OWN = {'plaguebear'}


def slug(name):
    return re.sub('[^a-z]', '', name.lower())


def rows():
    """(zone, camp's kind, its own kind, our name, WoW's name, how it looks, {part: colour}, ghost, model if not its kind's, size) for every rare."""
    zone, out = '', []
    for line in (HERE / 'rares.txt').read_text().splitlines():
        if line.startswith('['):
            zone = line.strip('[] ')
        elif line and not line.startswith('#'):
            kind, name, wow, look, coat, *more = [c.strip() for c in line.split('|')]
            kind, _, model = kind.partition('=')
            of, _, body = kind.partition('>')
            size = next((c[1:] for c in coat.split() if re.fullmatch(r'x[\d.]+', c)), '')
            out.append((zone, of, body or of, name, wow, look, dict(c.split('=') for c in coat.split() if '=' in c), more == ['ghost'], model, size))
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


def coat(src, body, colours):
    im = Image.open(src)
    a = np.asarray(im.convert('RGBA')).astype(float)
    h, s, v = hsv(a[..., :3])
    done = np.zeros(h.shape, bool)
    for part, sets in PARTS[body].items():
        m = np.zeros(h.shape, bool)
        for h0, h1, (s0, s1), (v0, v1) in sets:
            m |= ((h >= h0) & (h <= h1) if h0 <= h1 else (h >= h0) | (h <= h1)) & (s >= s0) & (s <= s1) & (v >= v0) & (v <= v1)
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
    out += [f"| {zone} | {name} | {wow} | {of} | {model or body} | {look} |" for zone, of, body, name, wow, look, _coat, _ghost, model, _size in rows()]
    f.write_text(text[:text.index(mark)] + '\n'.join(out) + '\n')


def write_list():
    zones = {}
    for zone, of, body, name, _wow, _look, colours, ghost, model, size in rows():
        row = [f"of: '{of}'"] + ([f"as: '{body}'"] if body != of else []) + [f'name: {name!r}' if "'" not in name else f'name: "{name}"'] + (['ghost: true'] if ghost else []) + ([f"model: '{model}'"] if model else []) + ([f"mane: 0x{colours['mane']}"] if body == 'lion' and 'mane' in colours else []) + ([f'size: {size}'] if size else [])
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
        for _zone, _of, body, name, _wow, _look, colours, _ghost, model, _size in rows():
            if only and slug(name) not in only:
                continue
            base = model.removeprefix('rare') or (body if body in OWN else of.get(body, body))  # (a rare's own body keeps its kind's atlas)
            wrong = set(colours) - set(PARTS[base]) - {'mane', 'spots'}  # (a lion's mane has an atlas of its own: tinted in the game)
            assert not wrong, (name, base, wrong)
            coat(folder / f'{base}.webp', base, colours).save(OUT / f'r-{slug(name)}.webp', quality=72, method=6)
