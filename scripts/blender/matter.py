# What a landmark's part is made of, told to the game so it needn't guess from the colour (Steve 2026-12-27, the solid blocks at
# the Reliquary of Agony: tan stone had come out as planks, and boulders, bone, snow and hides as bricks or roof tiles).
# A paint made with `Paint(...)` is a natural thing's (rock, earth, snow), a `Stone`'s is laid blocks; those made with `P(...)`
# are told by name here, plain (plaster, cloth, hide, bone, metal) unless listed. Greens and what isn't found keep the guess.
# The export names each one's material `<model>~<matter>`; scripts/landmarks.mjs puts it in the corners' alpha; paint.ts draws it.
import sys

WOOD = set('''ANCD ANCW APFRAME BARKB BEARD BEARW BOGW DMAWP DOCKW FANGD FANGW FORDW GATET GATEW GLOOMW GWOOD HALFW HWOOD INNW LOGD LOGEND LOGW MAULW
MAWWOOD MUDW NCAP NTIMB NWOOD OLDWOOD PLANK RATWOOD ROWET ROWEW RUSTW SHEDW SLATS SMOKE SPEARD SPEARF SPEARW STAKEW STRATW SWWOOD THATCHN TIMBER
TIMBER_D TOTEMW VDARK VENTW VOLD VOLW VORDIN VRWOOD VWOOD'''.split())
STONE = set('VSTONE GREYB GREYB_D RELD RELR'.split())
GUESS = set('''ARKMOSS FERNL GARL HAKMOSS LARISM LEAFH MOSSF MOSSY OLIVEF STATG SWLEAF VINEL IVYT RUBYG SHADEF VORDM RELM RELM2 RELMD RELMD2 VOID PANE
SPOREV GRAPE LEAF BUSH'''.split())
BARK = set('VORD GREYBARK PALEBARK WTRUNK IRONT PILLB'.split())  # (trunks big enough to be scenery: `Paint`s, but wood)
SMOOTH = set('SHELL'.split())  # (`Stone`s that aren't laid in blocks: the Draenei's domes)


def matters():
    """Each paint in the landmarks' scripts (by id) and what it's of."""
    out = {}
    for mod in list(sys.modules.values()):
        for name, v in list(getattr(mod, '__dict__', {}).items()):
            kind = type(v).__name__
            if kind == 'Paint':
                if name in GUESS or v.glow: continue
                out[id(v)] = 'wood' if name in WOOD | BARK else 'stone' if name in STONE else 'rock' if v.refine else 'plain'
            elif kind == 'Stone':
                for p in (*v.tones, v.trim, v.foot, v.joint): out[id(p)] = 'plain' if name in SMOOTH else 'stone'
    return out
