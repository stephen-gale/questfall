# What a landmark's part is made of, told to the game so it needn't guess from the colour (Steve 2026-12-27, the solid blocks at
# the Reliquary of Agony: tan stone had come out as planks, and boulders, bone, snow and hides as bricks or roof tiles).
# A paint made with `Paint(...)` is a natural thing's (rock, earth, snow), a `Stone`'s is laid blocks; those made with `P(...)`
# are told by name here, plain (plaster, cloth, hide, bone, metal) unless listed. Greens and what isn't found keep the guess.
# The export names each one's material `<model>~<matter>`; scripts/landmarks.mjs puts it in the corners' alpha; paint.ts draws it.
import re, sys

WOOD = set('''LIFTW LOGY HHW THW FORW FORD SIGNW ANCD ANCW APFRAME BARKB BEARD BEARW BOGW DMAWP DOCKW FANGD FANGW FORDW GATET GATEW GLOOMW GWOOD HALFW HWOOD INNW LOGD LOGEND LOGW MAULW
MAWWOOD MUDW NCAP NTIMB NWOOD OLDWOOD PLANK RATWOOD ROWET ROWEW RUSTW SHEDW SLATS SMOKE SPEARD SPEARF SPEARW STAKEW STRATW SWWOOD THATCHN TIMBER
KRAULW KRAULP SPIREW SPIREW_D TIMBER_D TOTEMW VDARK VENTW VOLD VOLW VORDIN VRWOOD VWOOD GBOARD GBOARD_D GPOST_TIMBER
SMOKED PRISONW PRISOND BOWLW CHARW IVARW VALW QUAYW PETR DEADW BHDARK SGW SGW2 CARW YPOLE VRPOST VRBOX FKWOOD SCAF TWIG TWIGF QDW ORBARK ORPOLE TPLK TPLK2'''.split())
STONE = set('HATST HATSTD AMANI AMANIP VSTONE GREYB GREYB_D RELD RELR TKSTONE TKSTONE2 TKSTONE3 JSTONE JSTONE2 JSTONE3 LHSTONE LHSTONE2 LHSTONE3 LHDARK EMARB EMARB2 EMARB3 EFLAG'.split())
WORN = set('TAN TAND CF_COPPER CF_COPPER_D CF_OLIVE CF_RUST CF_RUST_L CF_RUST_D BOTD BOTF BOTK BOTL GSTEEL GSTEEL_D GCOPPER GCOPPER_D GBRASS GTANK_PAINT GTANK_G BAYPLASTER BAYPLASTER_D GLABSKIN GLABDARK GSTONE_RIB GNPLATE_STEEL GNPLATE_D_STEEL GNCREAM_STEEL GN_COPPER GN_COPPER_D GNGREEN_STEEL GNRED_STEEL GNGREY_STEEL GN_TANPLATE GNYELLOW_PAINT GNBLACK_IRON TARMACG'.split())  # (Coilfang's plate and pipe: mottled as rock is, where plain's streaks looked like planks)
PLAIN = set('BHLACE BHRED RAVBLUE RAVPUR RAVPL VALP TPLUME DRAKRED MHMARK SMOKEH'.split())  # (cloth, hide and plaster whose names don't say so)
GUESS = set('''ARKMOSS FERNL GARL HAKMOSS LARISM LEAFH MOSSF MOSSY OLIVEF STATG SWLEAF VINEL IVYT RUBYG SHADEF VORDM RELM RELM2 RELMD RELMD2 VOID PANE
SPOREV GRAPE LEAF BUSH'''.split())
BARK = set('VORD GREYBARK PALEBARK WTRUNK IRONT PILLB'.split())  # (trunks big enough to be scenery: `Paint`s, but wood)
SMOOTH = set('SHELL'.split())  # (`Stone`s that aren't laid in blocks: the Draenei's domes)


# The older scripts name their paints by what they are, and use `Paint(...)` for all of it: read from the name. Short names (`W`, `ST`) say
# nothing, so they keep the guess, unless the part is a lump or a tube of rock.
WOODY = re.compile(r'WOOD|^LOG(?!_END)|PLANK|BARK|TRUNK|TIMBER|POLE|STAKE|TWIG|STICK|DECK|^HULL|^POST|BEAM|FENCE_W|MASK|TIKI|TOTEM|ROOT|^PALM$|THORN(?!ROCK)|BRIAR|HUSK|NEST|^CTREE|WEATHER|DEADSN|HFROCK')
CLOTHY = re.compile(r'BONE(?!ST)|HIDE|CANVAS|CLOTH|SNOW|DRIFT|^ICE(?!RO)|FROST|GOLD|BRASS|BRONZE|COPPER|IRON|STEEL|METAL|ROPE|SAIL|TENT|BANNER|FLAG|LEATHER|FUR|TUSK|IVORY|CREAM|PLASTER'
                    r'|EGG|WAX|WEB|CORAL|^HORN|PUMPKIN|GILT|FEATHER|PELT|CHITIN|CARAP|APPLE|SHROOM|FUNGUS|^CAP|STEM|GILL|POD|BALLOON|SHIELD|PAINT|LEAD|TRED|^RED$|^BLUE$|GLAIVE|BLADE|CROCK|SACK|WHALE|SCALE|HAY|STRAW|CHAIN|SHADOW')
STONY = re.compile(r'STONE|SANDST|^MOON|^KEEP|^TIER|JADE|TITAN|^ELF|MARB|CRYPT|WALL|TROLL|BRICK|^PILL|KNEP|DWARF|GREYR|^SCAR|RUNEST')
ROCKY = re.compile(r'ROCK|CRAG|BASALT|^MESA|^ASH|^SAND$|EARTH|DIRT|MUD|SOIL|SHORE|CRUST|OBSID|SALT|MINERAL|HILL|TAR')
GREENS = re.compile(r'MOSS|LEAF|IVY|VINE|GRASS|BUSH|HEDGE|PINE|FROND|WEED|TURF|CROWN|FIR$|CYP|WHEAT|REED|ROOF|TILE|THATCH|SHINGLE')


def matters():
    """What a paint makes a part of: asked as (paint, whether the part's a lump or a tube); '' where only its colour can say."""
    new, out = 'human' in sys.modules, {}  # (scripts on human.py's kit tell stone from rock by its type)
    f, held = sys._getframe(1), []  # (the older scripts export from inside the function that built it: its own paints too)
    while f: held.append(f.f_locals); f = f.f_back
    for own in [getattr(mod, '__dict__', {}) for mod in list(sys.modules.values())] + held:
        for name, v in [(n, q) for n, o in list(own.items()) for q in (o if isinstance(o, (list, tuple)) else (o,))]:
            kind = type(v).__name__
            if kind == 'Paint':
                if id(v) in out or name in GUESS or v.glow: continue
                a = b = None  # (as a block, as a lump)
                if name in WOOD | BARK: a = 'wood'
                elif name in STONE: a = 'stone'
                elif name in WORN: a = 'rock'
                elif name in PLAIN: a = 'plain'
                elif GREENS.search(name): continue
                elif WOODY.search(name): a = 'wood'
                elif CLOTHY.search(name): a = 'plain'
                elif ROCKY.search(name): a = 'rock'
                elif STONY.search(name): a, b = 'rock' if new and v.refine else 'stone', 'rock'
                elif name in ('S', 'SD') and v.refine: a, b = 'stone', 'rock'
                elif name in ('R', 'RK'): a = 'rock'
                elif len(name) <= 2 and not v.refine: continue
                elif v.refine: a, b = 'rock' if new else '', 'rock'
                else: a = 'plain'
                out[id(v)] = (a, b or a)
            elif kind == 'Clay' and hasattr(v, 'hem'):  # (the goblins' daubed walls: lm_goblin.py)
                for p in (v.wall, v.foot, v.trim, v.hem, v.frieze): out[id(p)] = ('rock',) * 2
            elif kind == 'Stone':
                for p in (*v.tones, v.trim, v.foot, v.joint): out[id(p)] = ('plain',) * 2 if name in SMOOTH else ('stone',) * 2
    red = lambda p: not p.refine and not p.glow and p.base[0] > 3 * p.base[1]  # (hide and cloth painted on the spot: never roof tiles)
    return lambda paint, lump: out[id(paint)][lump] if id(paint) in out else 'plain' if red(paint) else ''
