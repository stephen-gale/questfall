"""Each wild zone's icon for the flight master's list (Steve, 2026-12-16: "give each zone an icon to help with
recognition"), painted the same way as the ability icons (ability_icons.py's kit): the zone's symbol from game-icons
(CC BY, credited; `zone_<kind>` in src/ui/gameIcons.ts, listed in scripts/icons.py) raised into a painted relief over a
dark backdrop glowing in the zone's colour, through the Kuwahara filter.

    python3.11 scripts/blender/zone_icons.py -- <unused> <out dir> [zone ...]

Writes <out dir>/<zone>.png at 512 px; the game takes them as 96 px webp in public/zones/ (system python3 with PIL):
    python3 -c "import glob,os;from PIL import Image;[Image.open(f).convert('RGB').resize((96,96),Image.LANCZOS).save('public/zones/'+os.path.basename(f)[:-4]+'.webp',quality=88) for f in glob.glob('<out dir>/*.png')]"
"""
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ability_icons import SKILL_GLYPHS, reset, backdrop, lights, glyph, solid, star, ring, rgb, OUT, ONLY

import json
SKILL_GLYPHS.update({f'zone_{k}': {'d': d} for k, d in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zone_glyphs.json'))).items()})  # (`glyph` looks there first)

# zone: (backdrop glow, backdrop dark, rim light, the symbol's colour, its glow, extras)
ZONE_ICONS = {
    'plains':      ('#e0b040', '#2e2004', '#fff0b0', '#f0c860', 0.15, None),  # Alderwood (Elwynn, Westfall): wheat
    'barrens':     ('#d8a050', '#2c1806', '#ffe0a0', '#7cc46a', 0.1, None),   # the Sunparched Reach: an oasis palm
    'haunted':     ('#5a6ab0', '#0a0c22', '#c0ccff', '#b8bcd0', 0.1, None),   # Duskpine (Silverpine, Duskwood): a wolf howling at the moon
    'canyons':     ('#d0603a', '#2c0c06', '#ffc0a0', '#e8a070', 0.05, None),  # Skyspire (Stonetalon, Thousand Needle): a harpy
    'moonwood':    ('#7a5ad8', '#140a30', '#d0c0ff', '#c8b8f0', 0.25, None),  # Mistvale (Ashenvale): an owl of the night woods
    'jungle':      ('#3aa84a', '#06240c', '#b0ffb0', '#f0902a', 0.05, None),  # Thornmaw (Stranglethorn): a tiger
    'swamp':       ('#8a7a3a', '#1a1606', '#e0e0a0', '#8ab84a', 0.05, None),  # the Weeping Fen: a frog
    'hinterlands': ('#4aa0a0', '#06201e', '#c0fff0', '#e8d8b0', 0.05, None),  # the Verdant Fells (Hinterlands): a gryphon
    'forest':      ('#5aa040', '#0a2008', '#d0ffb0', '#6aa83a', 0.05, None),  # the Highbough Wilds (Feralas): a great oak
    'desert':      ('#e09030', '#2e1404', '#ffd890', '#c88a3a', 0.05, None),  # the Sunscorch Expanse (Tanaris): a scorpid
    'cove':        ('#2a8ac8', '#04182c', '#b0e8ff', '#a8b8c8', 0.05, None),  # the Sorrowtide Coast (Azshara): an anchor
    'crater':      ('#e05a2a', '#2c0a04', '#ffb890', '#6a9a40', 0.05, None),  # Emberfern Crater (Un'Goro): a devilsaur
    'felwood':     ('#5ad03a', '#0a2006', '#c8ffa0', '#9af060', 0.9, None),   # the Jadeblight Weald (Felwood): a corrupted tree, fel-lit
    'peaks':       ('#e0401a', '#300604', '#ffa070', '#5a3430', 0.05, None),  # the Ashen Steppes (Burning Steppes): a black dragon
    'plague':      ('#9ab030', '#18200a', '#e8ff90', '#d8d8b8', 0.05, None),  # the Blighted Marches (Plaguelands): a skull
    'snow':        ('#6ac0f0', '#06203a', '#e0f8ff', '#e8f8ff', 0.4, None),   # Dun Khaldar (Winterspring): a snowflake
    # The rest of WoW's zones and dungeons (Steve, 2026-12-23), their symbols in zone_glyphs.json (scripts/zone_glyphs.py)
    'westfall':         ('#e0c050', '#2e2204', '#fff0b0', '#f0d070', 0.08, None),  # windmill
    'redridge':         ('#d07a4a', '#2c1006', '#ffd0b0', '#d8a888', 0.08, None),  # stone-bridge
    'dunmorogh':        ('#6ab0e0', '#081c30', '#e0f4ff', '#c8d0d8', 0.08, None),  # anvil
    'lochmodan':        ('#4a90c0', '#06182c', '#c0e8ff', '#7ac0a8', 0.08, None),  # sea-serpent
    'wetlands':         ('#6a9a5a', '#0c1c10', '#d8ffc8', '#c8a070', 0.08, None),  # fishing-boat
    'arathi':           ('#d0a850', '#2a1e08', '#fff0c0', '#c8c0b0', 0.08, None),  # castle-ruins
    'hillsbrad':        ('#8ab050', '#14200a', '#f0ffc0', '#c86a4a', 0.08, None),  # barn
    'alterac':          ('#9ab8d0', '#101c28', '#f0f8ff', '#c8a888', 0.08, None),  # ogre
    'silverpine':       ('#4a8a7a', '#06181a', '#c0f0e8', '#6aa088', 0.08, None),  # pine-tree
    'tirisfal':         ('#7a8a4a', '#12180a', '#e0f0a0', '#b0a8c8', 0.08, None),  # bat
    'epl':              ('#d07030', '#280e04', '#ffd0a0', '#d8c8a8', 0.08, None),  # crowned-skull
    'badlands':         ('#c88a50', '#28160a', '#ffe0b8', '#c0a080', 0.08, None),  # golem-head
    'searinggorge':     ('#e0602a', '#240a04', '#ffc090', '#a89080', 0.08, None),  # mine-wagon
    'blastedlands':     ('#e04a2a', '#2a0604', '#ffb0a0', '#f07040', 0.5, None),  # portal
    'deadwind':         ('#7a7aa0', '#0e0e1a', '#d8d8ff', '#b0a8b8', 0.08, None),  # stone-tower
    'eversong':         ('#e08a30', '#2c1204', '#ffe8a8', '#f0b040', 0.12, None),  # maple-leaf
    'ghostlands':       ('#4a7a98', '#081420', '#c0e8f0', '#9cc4cc', 0.12, None),  # haunting
    'azuremyst':        ('#4a70d8', '#0a1030', '#c8e0ff', '#a878f0', 0.2, None),   # crystal-growth
    'bloodmyst':        ('#c02840', '#2a040c', '#ffb8c0', '#f05868', 0.2, None),   # meteor-impact
    'enclave':          ('#7088a8', '#0c0a18', '#e0f0ff', '#70c8f0', 0.2, None),   # winged-sword
    'teldrassil':       ('#8a5ad8', '#160a30', '#e0c8ff', '#b890f0', 0.08, None),  # willow-tree
    'darkshore':        ('#4a7a9a', '#08141e', '#c0e0f0', '#d0d8e0', 0.08, None),  # lighthouse
    'durotar':          ('#e0702a', '#2c0e04', '#ffd0a0', '#c8c0b8', 0.08, None),  # crossed-axes
    'mulgore':          ('#a0c050', '#18240a', '#f8ffc0', '#b08058', 0.08, None),  # bison
    'thousandneedles':  ('#e09a60', '#2c1608', '#ffe8c8', '#d07a4a', 0.08, None),  # totem
    'desolace':         ('#a8a098', '#1c1a18', '#f0e8e0', '#b89878', 0.08, None),  # centaur
    'dustwallow':       ('#6a8a5a', '#0e160c', '#d8f0c0', '#8a7a6a', 0.08, None),  # spiked-dragon-head
    # Northrend's
    'borean':           ('#d08a50', '#24140a', '#ffe0c0', '#b8a08c', 0.08, None),  # mammoth
    'howlingfjord':     ('#4a9ab0', '#06202a', '#c8f4ff', '#c89a60', 0.08, None),  # longship's dragon prow
    'dragonblight':     ('#b0c8dc', '#141c28', '#ffffff', '#e0d8c4', 0.08, None),  # dragon's skull
    'grizzly':          ('#c87a30', '#241004', '#ffd8a0', '#8a5a38', 0.08, None),  # bear
    'zuldrak':          ('#6ab0a0', '#081c1a', '#d0fff0', '#b8b09a', 0.08, None),  # troll sun stone
    'sholazar':         ('#7ad040', '#0c2406', '#e8ffb0', '#4aa03a', 0.08, None),  # jungle
    'stormpeaks':       ('#5a8ae0', '#081430', '#d8e8ff', '#d0dcec', 0.2, None),   # peaks
    'icecrown':         ('#38a0d0', '#04121e', '#a0f0ff', '#8a94a8', 0.15, None),  # the helm
    'crystalsong':      ('#b05ae0', '#1a0830', '#f4d0ff', '#e0a0ff', 0.6, None),   # crystal
    'wintergrasp':      ('#d06040', '#240c08', '#ffd8c8', '#c0b0a0', 0.08, None),  # siege tower
    # Outland's
    'hellfire':         ('#d83a1a', '#2c0604', '#ffc0a0', '#90e040', 0.5, None),  # the portal
    'zangarmarsh':      ('#3a70d8', '#060e30', '#c0e0ff', '#ffa050', 0.3, None),  # mushrooms
    'terokkar':         ('#3a8a70', '#04201a', '#c0fff0', '#b0608c', 0.08, None),  # raven
    'nagrand':          ('#a8c040', '#1a2404', '#fcffc0', '#c8a060', 0.08, None),  # floating isles
    'bladesedge':       ('#e07a30', '#2a1004', '#ffd8a8', '#a87a58', 0.08, None),  # ogre
    'netherstorm':      ('#a040e8', '#14042c', '#f4c8ff', '#f090ff', 0.6, None),  # the storm
    'shadowmoon':       ('#58a828', '#081404', '#d8ffa0', '#90f030', 0.4, None),  # the volcano
    'ramparts':        ('#d8501c', '#240810', '#ffc890', '#8a6a70', 0.08, None),  # the ramparts
    'bloodfurnace':    ('#50b030', '#081204', '#d0ffa0', '#7a7488', 0.12, None),  # furnace
    'shatteredhalls':  ('#c02818', '#260404', '#ffb090', '#a08888', 0.08, None),  # spiked armour
    'slavepens':       ('#3a88b0', '#081424', '#c0f0ff', '#a8a8c0', 0.08, None),  # manacles
    'underbog':        ('#a07830', '#1a1406', '#ffe8a8', '#f09050', 0.2, None),  # mushroom
    'steamvault':      ('#30b0a0', '#04201e', '#c0fff4', '#c88a50', 0.08, None),  # valve
    'manatombs':       ('#3a78a8', '#061422', '#c8f0ff', '#c070f0', 0.5, None),  # crystals
    'auchenai':        ('#6a60c8', '#0e0a24', '#dcd4ff', '#b0a8c0', 0.08, None),  # coffin
    'sethekk':         ('#8a48b0', '#180826', '#f0d0ff', '#d0b070', 0.08, None),  # bird mask
    'shadowlab':       ('#38907a', '#061a18', '#c0ffe8', '#a088d8', 0.3, None),  # the scream
    'oldhillsbrad':    ('#c0a038', '#1e1804', '#fff0b0', '#d8b868', 0.08, None),  # hourglass
    'blackmorass':     ('#788838', '#141a06', '#f0ffb0', '#a080f0', 0.4, None),  # the rift
    'mechanar':        ('#a050c8', '#1a0828', '#f4d0ff', '#d8a860', 0.08, None),  # gears
    'botanica':        ('#8a58b8', '#160a24', '#f0dcff', '#80c850', 0.08, None),  # vine flower
    'arcatraz':        ('#c03878', '#240618', '#ffc8e0', '#9088c8', 0.08, None),  # prisoner
    'magisters':       ('#e0a038', '#3a0c08', '#fff0b8', '#e8c050', 0.3, None),  # the sun
    'moltencore':       ('#f05a18', '#280604', '#ffd890', '#ffa030', 0.35, None),  # a man of fire
    'blackwinglair':    ('#c8481c', '#100608', '#ffc890', '#6a5a78', 0.05, None),  # dragon's head
    'onyxiaslair':      ('#d87828', '#1c0c06', '#ffe0b0', '#9a82a8', 0.05, None),  # eggs
    'zulgurub':         ('#3a8a3c', '#06180a', '#eaffc0', '#d0a050', 0.1, None),  # stepped pyramid
    'ahnruins':         ('#e08a34', '#2a0e06', '#ffe6b0', '#7a68c0', 0.1, None),  # scarab
    'ahntemple':        ('#6a38b0', '#0c0418', '#ffd8a0', '#ff9a40', 0.2, None),  # C'Thun's eye
    'naxxramas':        ('#4cb82c', '#0e0620', '#e0ffc0', '#a884d0', 0.12, None),  # the necropolis
    'icecrowncitadel':  ('#2c4c7c', '#060c1c', '#d8f0ff', '#58a8e0', 0.2, None),  # the crown and who wears it
    'trialcrusader':    ('#8a5a34', '#2a1810', '#ffe8a0', '#c07c28', 0.2, None),  # the crusaders' ring
    'ulduar':           ('#4c6484', '#141c2c', '#ffdc80', '#b87c28', 0.2, None),  # the titans' city
    'obsidiansanctum':  ('#5c2418', '#140808', '#ffb050', '#e8481c', 0.3, None),  # the sea of lava
    'eyeofeternity':    ('#3c3478', '#0c0a20', '#a8d0ff', '#5078e0', 0.35, None),  # the rune disc
    'archavon':         ('#6c7c64', '#1c2820', '#f0d890', '#a87838', 0.12, None),  # the vault
    'rubysanctum':      ('#c86c94', '#2c3818', '#ff7048', '#a82418', 0.15, None),  # the great red tree
    'zulaman':          ('#3c8c8c', '#0c1c18', '#f8f0c8', '#c86428', 0.12, None),  # the eagle god
    'sunwell':          ('#e89838', '#4c1040', '#fff4b8', '#ffd860', 0.3, None),  # the Sunwell
    'blacktemple':      ('#3c9c34', '#081808', '#e4ffb8', '#7a3ca8', 0.12, None),  # Illidan's wings
    'serpentshrine':    ('#1c90a0', '#041c28', '#d8fff8', '#50c0b8', 0.12, None),  # Vashj's serpents
    'tempestkeep':      ('#a048c8', '#200c38', '#fff0c0', '#f0a040', 0.12, None),  # the phoenix's sun
    'hyjalsummit':      ('#4c9048', '#0c2014', '#f0ffd8', '#a08050', 0.12, None),  # the World Tree
    'karazhan':         ('#3c4cb0', '#0c0c28', '#fff0b0', '#e0a040', 0.12, None),  # Medivh's tower
    'gruulslair':       ('#c0502c', '#2c0c08', '#ffe0c0', '#d88858', 0.12, None),  # the gronn
    'magtheridonslair': ('#1c9c64', '#04201c', '#d8ffe0', '#e05840', 0.12, None),  # the pit lord
    'utgardekeep':      ('#b85a24', '#1a0a06', '#ffd8a8', '#a8a4ac', 0.08, None),  # helm
    'utgardepinnacle':  ('#5a80b0', '#0a1424', '#dcecff', '#e0b858', 0.08, None),  # longhouse
    'nexus':            ('#3a88e0', '#061a3c', '#d0f0ff', '#b0d8ff', 0.08, None),  # ice crystals
    'oculus':           ('#5a50d0', '#0c0834', '#d8d4ff', '#e0b860', 0.08, None),  # the rings
    'azjolnerub':       ('#207888', '#04161e', '#b8fff4', '#8ca8c0', 0.08, None),  # spider
    'ahnkahet':         ('#2c7850', '#04180e', '#c8ffd8', '#a878e0', 0.08, None),  # tentacles
    'draktharon':       ('#b06830', '#201006', '#ffe0b0', '#48b8b0', 0.08, None),  # troll idol
    'violethold':       ('#8a48d0', '#180830', '#ecd8ff', '#c0b0e0', 0.08, None),  # the prisoner
    'gundrak':          ('#4c9038', '#0a1c06', '#e0ffc0', '#e0c060', 0.08, None),  # rhino horn
    'hallsofstone':     ('#4078a0', '#081624', '#d0f0ff', '#c89058', 0.08, None),  # titan forge
    'hallsoflightning': ('#a08828', '#1c1604', '#fff8c0', '#ffe060', 0.08, None),  # storm
    'culling':          ('#d86020', '#280c04', '#ffd8a0', '#ff9840', 0.08, None),  # the burning city
    'trialchampion':    ('#d0a840', '#30200a', '#fff8d8', '#e8e4d8', 0.08, None),  # the lists
    'forgeofsouls':     ('#7048c8', '#100828', '#e4d4ff', '#c0a0ff', 0.08, None),  # souls
    'pitofsaron':       ('#4c8878', '#081814', '#d4fff0', '#70c8a0', 0.08, None),  # saronite cart
    'hallsofreflection':('#3078b0', '#041424', '#d0f4ff', '#a0d8f0', 0.08, None),  # the mirror
    'silithus':         ('#d8a840', '#2a1c04', '#fff0b0', '#9a7ab8', 0.08, None),  # scarab-beetle
    'moonglade':        ('#5ab0a0', '#06201e', '#c8fff0', '#e0f0f0', 0.08, None),  # stag-head
    'ragefire':         ('#f0601a', '#2c0804', '#ffc080', '#f09040', 0.5, None),  # fire-bowl
    'wailingcaverns':   ('#4aa05a', '#061c0c', '#c0ffc8', '#80d070', 0.08, None),  # snake-spiral
    'cave':             ('#c08a4a', '#20140a', '#ffe0b0', '#d04a3a', 0.08, None),  # pirate-hat
    'shadowfang':       ('#5a6aa8', '#0a0c20', '#c8d4ff', '#a8acc0', 0.08, None),  # wolf-head
    'blackfathom':      ('#2a90b0', '#041a26', '#b0f0ff', '#90c8d0', 0.08, None),  # trident
    'stockade':         ('#8a8a90', '#141416', '#e8e8f0', '#b8b8c0', 0.08, None),  # handcuffs
    'gnomeregan':       ('#6ac04a', '#0a1c08', '#d8ffc0', '#c8a060', 0.08, None),  # cog
    'razorfenkraul':    ('#c06a3a', '#26100a', '#ffd0b0', '#e8dcc0', 0.08, None),  # boar-tusks
    'scarletgraveyard': ('#a04050', '#1e080c', '#ffc0c8', '#b8b0b8', 0.08, None),  # tombstone
    'scarletlibrary':   ('#d04a3a', '#28080a', '#ffc0b0', '#d8a870', 0.08, None),  # bookshelf
    'scarletarmoury':   ('#d03a3a', '#280608', '#ffb8b0', '#d8d8e0', 0.08, None),  # crossed-swords
    'scarletcathedral': ('#e04a3a', '#2c0608', '#ffc8b0', '#f0d8b0', 0.08, None),  # church
    'razorfendowns':    ('#7a8a5a', '#10160c', '#e0f0c0', '#d8d0b0', 0.08, None),  # tribal-mask
    'uldaman':          ('#d0a050', '#241806', '#fff0c0', '#b8a888', 0.08, None),  # obelisk
    'zulfarak':         ('#e8b050', '#2c1a04', '#fff0c0', '#d8a860', 0.08, None),  # egyptian-temple
    'maraudon':         ('#a060d0', '#180a28', '#f0c8ff', '#e09af0', 0.5, None),  # crystal-cluster
    'sunkentemple':     ('#5ab080', '#061e14', '#c8ffe0', '#a8d0a0', 0.08, None),  # aztec-calendar-sun
    'blackrockdepths':  ('#f0702a', '#240a06', '#ffd090', '#a8a0a0', 0.08, None),  # anvil-impact
    'lowerblackrock':   ('#c0502a', '#200a06', '#ffc0a0', '#7aa05a', 0.08, None),  # orc-head
    'upperblackrock':   ('#e84a1a', '#280604', '#ffb080', '#d06040', 0.08, None),  # dragon-spiral
    'diremauleast':     ('#5aa050', '#0a1c0a', '#d0ffc0', '#8aa868', 0.08, None),  # shambling-mound
    'diremaulwest':     ('#6a6ae0', '#0c0c30', '#d0d0ff', '#b8c0ff', 0.5, None),  # crystal-ball
    'diremaulnorth':    ('#d0a040', '#241804', '#fff0b0', '#f0c850', 0.08, None),  # crown
    'crypt':            ('#5ab0a0', '#081c1c', '#c8fff0', '#d0d8c0', 0.08, None),  # skull-staff
    'stratholmeliving': ('#f06a2a', '#2a0a04', '#ffc890', '#f0a050', 0.5, None),  # burning-embers
    'stratholmedead':   ('#7ab0a0', '#0c1a1c', '#d0fff0', '#d8d8c8', 0.08, None),  # ribcage
}

def tidy(cu, eps=1e-3):
    """Each outline rebuilt without doubled points (where a segment ends where the next begins, or the outline closes on
    its start): the importer keeps them, and filling a shape with a zero-length edge can leave a stray sliver, a thin
    line across the icon. Scraps of fewer than three points are dropped."""
    shapes = []
    for sp in cu.splines:
        pts = [[p.co.copy(), p.handle_left.copy(), p.handle_right.copy()] for p in sp.bezier_points]
        out = []
        for q in pts:
            if out and (q[0] - out[-1][0]).length < eps: out[-1][2] = q[2]  # (merged: the first's way in, the second's way out)
            else: out.append(q)
        if len(out) > 1 and (out[0][0] - out[-1][0]).length < eps: out[0][1] = out[-1][1]; out.pop()
        if len(out) >= 3: shapes.append(out)
    cu.splines.clear()
    for pts in shapes:
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1); sp.use_cyclic_u = True
        for p, (co, hl, hr) in zip(sp.bezier_points, pts):
            p.handle_left_type = p.handle_right_type = 'FREE'; p.co, p.handle_left, p.handle_right = co, hl, hr


os.makedirs(OUT, exist_ok=True)
for k, (hot, dark, rim, col, glow, extra) in ZONE_ICONS.items():
    if ONLY and k not in ONLY: continue
    sc = reset()
    backdrop(rgb(hot), rgb(dark)); lights(rgb(rim))
    o = glyph(f'zone_{k}', 3.0, solid(f'zone_{k}', rgb(col), 0.45, glow), depth=0.2)
    if o.type == 'CURVE': tidy(o.data)  # (`glyph` hands back a mesh these days)
    if extra: extra()
    sc.render.filepath = os.path.join(OUT, k + '.png')
    bpy.ops.render.render(write_still=True)
    print('wrote', k)
