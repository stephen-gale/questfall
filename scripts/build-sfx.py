#!/usr/bin/env python3
"""Builds the game's premium sound effects into one sprite: public/sounds/sfx.ogg plus public/sounds/sfx.json.

The sources are the Sonniss #GameAudioGDC bundles (royalty-free, no credit needed, but not to be handed on "as sound
effects"), kept only in the private repo stephen-gale/questfall-sound-src (Ogg copies, one folder per bundle part and
library; docs/sounds.md says what is there). So the raw recordings never enter this public repo: only the trimmed
takes the game plays, packed end to end into one file (sfx.json gives each cue's takes as [start, length] in seconds,
which src/ui/audio.ts slices back out). One CC0 sound (OpenGameArt's Bow.wav) comes from CC0 (a folder holding it).

Usage: python3 scripts/build-sfx.py SRC CC0 [nobeds | bed ...]   (nobeds: only the sprite; names of beds: only those)
  SRC  a clone of stephen-gale/questfall-sound-src
  CC0  a folder holding Bow.wav (OpenGameArt "battle sound effects", CC0; zuujis-cc0/opengameart-sound-effect-12)

Each cue is a list of takes (the game picks one at random each time); each take is one source, or several layered
(a list of layers). A source is (file name fragment, options):
  take=k   the k-th separate take in a multi-take recording (cut at its silences)
  at=s     start at s seconds          len=s   keep s seconds (else to the end of the take, at most MAXLEN)
  hit=pre  start pre seconds before the loudest moment (skips a long whoosh before an impact)
  gain=db  this layer's level against the others  delay=s   start the layer s seconds in
  rate=r   resample (r>1 higher and shorter)
  hp=hz    high-pass: cut what's below hz (an impact's boom out of an icy crack)
  fade=s   fade the layer out over its last s seconds (a ringing chord cut short without a click)
  swell=s  fade the layer in over its first s seconds (a roar rising out of a drum hit)
A cue whose sources aren't to hand (the CC0 folder left out) keeps its takes from the sprite already built.
Every take is faded, normalised to -1 dB peak and written mono 44.1 kHz; loudness against other sounds is set in
audio.ts (play's volume).
"""
import glob, json, os, subprocess, sys
import numpy as np

SRC, CC0 = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'sounds')
SR = 44100
MAXLEN = 2.5
GAP = 0.12  # silence between takes in the sprite (so a slice never bleeds into the next)

_index = None


def find(frag):
    global _index
    if _index is None:
        _index = sorted(glob.glob(os.path.join(SRC, '**', '*.ogg'), recursive=True)) + sorted(glob.glob(os.path.join(CC0, '*')))
    hits = [f for f in _index if frag in os.path.basename(f)]
    assert hits, f'no source matches {frag!r}'
    return hits[0]


_cache = {}


def load(f):
    if f not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        _cache[f] = np.frombuffer(raw, np.float32).copy()
    return _cache[f]


def takes(x, thr_db=-35, gap=0.12, minlen=0.12):
    """The separate takes in a recording: runs above the threshold, split at gaps of silence (as (start, end))."""
    hop = 256; n = len(x) // hop
    env = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)); on = env > env.max() * 10 ** (thr_db / 20)
    out, i, g = [], 0, int(gap * SR / hop)
    while i < n:
        if not on[i]: i += 1; continue
        j = last = i
        while j < n and j - last < g:
            if on[j]: last = j
            j += 1
        a, b = max(0, i - 4) * hop, min(len(x), (last + 6) * hop)
        if b - a >= minlen * SR: out.append((a, b))
        i = j
    return out


def trim_tail(x, thr_db=-50):
    """Cut the quiet tail: everything after the sound last rises above thr_db below its peak."""
    hop = 256; n = len(x) // hop
    if n < 2: return x
    env = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    loud = np.nonzero(env > env.max() * 10 ** (thr_db / 20))[0]
    return x[:min(len(x), (loud[-1] + 2) * hop)] if len(loud) else x


def layer(frag, take=None, at=None, len=None, hit=None, gain=0.0, delay=0.0, rate=1.0, tail=-50, hp=None, fade=None, swell=None):
    x = load(find(frag))
    if take is not None:
        a, b = takes(x)[take]; x = x[a:b + int(0.4 * SR)]  # (a little past the take's end: room for the tail fade)
    if at is not None: x = x[int(at * SR):]
    if hit is not None:
        k = int(np.argmax(np.abs(x))); x = x[max(0, k - int(hit * SR)):]
    else:  # start at the sound, not the silence before it
        on = np.nonzero(np.abs(x) > np.abs(x).max() * 0.02)[0]
        if len_ok(on): x = x[max(0, on[0] - int(0.005 * SR)):]
    x = x[:int((len if len is not None else MAXLEN) * SR)]
    x = trim_tail(x, tail)
    if hp is not None:  # (a soft high-pass, in the frequency domain: an octave's roll-off below hz)
        F = np.fft.rfft(x); f = np.fft.rfftfreq(len_(x), 1 / SR)
        x = np.fft.irfft(F * np.clip(np.log2(np.maximum(f, 1) / (hp / 2)), 0, 1), len_(x)).astype(np.float32)
    if rate != 1.0:
        idx = np.arange(0, len_(x) - 1, rate); x = np.interp(idx, np.arange(len_(x)), x).astype(np.float32)
    if fade is not None:
        k = min(len_(x), int(fade * SR)); x = x.copy(); x[-k:] *= np.linspace(1, 0, k, dtype=np.float32) ** 2
    if swell is not None:
        k = min(len_(x), int(swell * SR)); x = x.copy(); x[:k] *= np.linspace(0, 1, k, dtype=np.float32) ** 2
    x = x * 10 ** (gain / 20) / (np.abs(x).max() + 1e-9)
    return np.concatenate([np.zeros(int(delay * SR), np.float32), x])


len_ok = lambda a: a.size > 0
len_ = lambda a: a.shape[0]


def loudest(y):
    """How loud its loudest 0.4 s is, as a whole and on a phone (`ear`)."""
    w = int(0.4 * SR)
    if len_(y) <= w: y = np.pad(y, (0, w + 1 - len_(y)))
    return np.max([ear(y[i:i + w]) for i in range(0, len_(y) - w + 1, SR // 10)], axis=0)


def level_of(cue):
    """What a cue is levelled to on a phone (dB, `loudest`; None: to its peak, with a TRIM in audio.ts)."""
    return LEVEL.get(cue, LEVEL.get(cue.split('_')[0]))


def make(take, level=None):
    """One take: a single source or a list of layers, mixed, faded and normalised (to -1 dB peak, or with `level`, to
    that loudness on a phone, its bass at most 4 dB over it, the odd peak rounded off)."""
    parts = [layer(*s) if isinstance(s, str) else layer(s[0], **s[1]) for s in (take if isinstance(take, list) else [take])]
    y = np.zeros(max(len_(p) for p in parts), np.float32)
    for p in parts: y[:len_(p)] += p
    fi, fo = min(len_(y), int(0.003 * SR)), min(len_(y), int(0.06 * SR))
    y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)
    gain = 10 ** (-1 / 20) / (np.abs(y).max() + 1e-9)
    if level is not None:
        full, phone = loudest(y)
        y = y * min(10 ** (min(level - phone, level + 4 - full) / 20), 2.5 * gain)
        return np.tanh(y / 0.89) * 0.89 if np.abs(y).max() > 0.89 else y
    return y * gain


S = lambda frag, **o: (frag, o)  # a source with options

# ---------------------------------------------------------------------------------------------------------------
# The cues. Library names in docs/sounds.md. Keys are the sample keys audio.ts plays.
# How loud (level_of), by the start of the key or the key itself: a sword's hit is about -20.
LEVEL = {'u_levelUp': -12.5, 'u_achieve': -15, 'u_standing': -17.5, 'v': -16, 's': -20, 'a': -20, 'p_crit': -18, 'cast_fireBlast': -22, 'cast_pyroblast': -21, 'cast_ignite': -22, 'cast_throw': -23, 'land_hex': -21,
         **{f'u_{k}': -16 for k in ('chest', 'discover', 'found', 'rare', 'gather', 'victory', 'portal', 'takeoff')}}
DD_IMPACTS = 'SWSH_SWING IMPACTS Quick Heavy'
AXE = 'Long Two-Handed Axe Flesh Hit'
SHIELD = 'Metal Shield Block Hits'
CUES = {
    # Melee: swings (David Dumais Weapon Swings and Melee Weapons, Gorification), hits on flesh, blocks, parries.
    'p_swing': [S('NormalSwings39'), S('HighSwings15'), S('Swing 3 Large 03'), S('HighSwings15', rate=0.86), S('Swing 3 Large 03', rate=1.12),  # (2026-12-24: two knives' swings here were all bass, silent on a phone)
                S('whoosh_weapon_knife_swing_04')],
    'p_swingHeavy': [S('LowSwings31', len=0.9), S('DesignedSwings12', len=0.8), S('SWING SCRAPE Swift', len=0.8)],
    'p_hit': [S(AXE, take=0, hit=0.01, len=0.5), S(AXE, take=1, hit=0.01, len=0.5), S(AXE, take=2, hit=0.01, len=0.5), S(AXE, take=4, hit=0.01, len=0.5),
              S('from flesh - medium - 14', len=0.4), S('medium metal blade wet impact', len=0.5), S('crunchy flesh impact', hit=0.01, len=0.4),
              S('Sword Slash Impact V2 Assorted 18', hit=0.02, len=0.5)],
    'p_hitHeavy': [S('flesh and bone crunch - hard - 5', hit=0.01, len=0.6), S(DD_IMPACTS, take=1, hit=0.02, len=0.6),
                   S(DD_IMPACTS, take=4, hit=0.02, len=0.6), S(DD_IMPACTS, take=9, hit=0.02, len=0.6), S('GORESplt_Gore Designed', len=0.8)],
    'p_crit': [S('bone break wet juicy - hard - 2', len=0.8, hit=0.01, tail=-70)],
    'p_block': [S(SHIELD, take=k, hit=0.005, len=0.55) for k in range(5)] + [S('punch_blocked_02')],
    'p_parry': [S('METAL SWING HIT Weapon Swing To Metallic', hit=0.01, len=1.1), S('large metal knife ring - 8', len=1.0)],
    # The Warrior's moves.
    'p_charge': [[S('Whip By', len=1.0), S('Active Yell 19', gain=-4, delay=0.02)]],
    'p_chargeHit': [[S('4 x Punch, Body 02', take=k, len=0.45), S('GORESplt_Gore Designed', gain=-6, len=0.6)] for k in range(4)],
    'p_thunderclap': [[S('explosion_large_no_tail_03'), S('Impact - Large Space 02', gain=-3)]],
    'p_whirlwind': [S('WINDDsgn_Wind, Rush, Whoosh, Long x5 01', len=0.9)],
    'p_hammerJustice': [[S('anvil_impact_005', len=1.2), S('flesh and bone crunch - hard - 5', gain=-6, len=0.5)]],
    # Projectiles: cast_<missile> when it flies, land_<missile> where it lands (missileOf in audio.ts).
    'cast_arcaneBolt': [S('W_a_P_Spell_Whoosh_19', hit=0.2, len=0.9)],
    'land_arcaneBolt': [S('Magic_Spells_Impact_Creation20', hit=0.03, len=1.0)],
    'cast_fireBlast': [[S('FIREWhsh_Whoosh Fire Deep Growl', hit=0.25, len=1.0, hp=200), S('mountain_dweller_texture_fire_whoosh_003', hit=0.25, len=0.9, gain=-3)]],
    'land_fireBlast': [S('explosion_med_long_tail_01', len=1.4)],
    # Frostbolt (Steve, 2026-12-16: "sounds more like an explosion"): a crystalline frost cast with glassy shards over
    # it, and a landing of cracking, shattering ice, the impact's low boom filtered out (hp).
    'cast_frostbolt': [[S('CastLong_Frost03', hit=0.15, len=1.1), S('GLASMvmt_Whoosh Glass Crystal', hit=0.35, len=0.9, gain=-7, delay=0.05)]],
    'land_frostbolt': [[S('Magic_Spells_Impact_Ice13', hit=0.02, len=1.1, hp=900), S('Ice Crack hammer pull short', hit=0.02, len=1.0, gain=-3),
                        S('Designed Ice - RAW07', hit=0.05, len=0.9, gain=-9, delay=0.04)]],
    'cast_missiles': [S('CastShort_Push14', len=1.1)],
    'land_missiles': [S('Magic_Explosion_Short19', len=1.0)],
    'cast_ignite': [S('mountain_dweller_texture_fire_whoosh_003', hit=0.25, len=1.0)],
    'land_ignite': [S('Explosion Small Blast Enemy Death', len=1.0)],
    'cast_iceLance': [S('GLASMvmt_Whoosh Glass Crystal', hit=0.25, len=1.0)],
    'land_iceLance': [S('Ice Crack hammer pull short', len=1.2)],
    'cast_pyroblast': [[S('FIREWhsh_Whoosh Fire Deep Growl', hit=0.35, len=1.4, rate=0.85, hp=160), S('mountain_dweller_texture_fire_whoosh_003', hit=0.25, len=0.9, rate=0.8, gain=-3), S('Whoosh,Sound Design,Blast,Watery', gain=-6, len=1.2)]],
    'land_pyroblast': [[S('explosion_large_08', len=1.8), S('explosion_med_long_tail_01', gain=-4, len=1.4)]],
    'cast_holy': [S('MAGAngl_Magic Light Spell Enchantment Potion Effect Tonal Bright 03', hit=0.2, len=1.1)],
    'land_holy': [S('Impact Hit Rapid Chord Reverb', hit=0.03, len=1.3)],
    'cast_shadow': [S('CastLong_Combo_Dark02', hit=0.25, len=1.1)],
    'land_shadow': [S('Monster Tentacle Modulated Creature Shadow', hit=0.05, len=1.0)],
    'cast_lightning': [S('CastShort_Electricity_General08', len=1.0)],
    'land_lightning': [S('ArcDesign15', hit=0.02, len=0.7)],
    'cast_waterbolt': [S('water_blast_projectile_spell_03')],
    'land_waterbolt': [S('Magic_Spells_Impact_Water_Low23', len=1.3)],
    'cast_hex': [S('GAMEMisc_Magic Creation 23', hit=0.25, len=1.2)],
    'land_hex': [S('Scary ghost impact effect', hit=0.03, len=1.4, hp=200)],
    'cast_rock': [S('mountain_dweller_tool_axe_whoosh_impact_003', len=0.5)],
    'land_rock': [S('Rock_Impact_Slide_Various_Garbage_MONO_09'), S('Designed Rocks - RAW08', take=0, hit=0.02, len=1.0)],
    'cast_bow': [[S('Bow.wav'), S('PARTICLES_WHOOSH_Arrow 01', gain=-8, delay=0.03, len=0.6)]],
    # A Hunter's gun: an old piece, so a crack of powder and a short round boom, not a modern rifle's snap; its ball strikes with a thud.
    'cast_gun': [[S('tank_artillery_cannon_shot_012', hit=0.004, len=1.0, rate=r, hp=260, fade=0.55), S('explosion_mortar_002_01', hit=0.003, len=0.35, rate=r * 1.1, hp=900, fade=0.25)] for r in (1.5, 1.65)],
    'land_gun': [S('cannonball impact 005', hit=0.005, len=0.5, rate=1.5, hp=200, fade=0.3)],
    'land_bow': [S('Arrow Hit Rattle', hit=0.01, len=0.7)],
    'cast_throw': [S('HighSwings15', rate=1.15), S('whoosh_weapon_knife_swing_04')],
    # Loot and the town.
    'u_drop': [S('Ting Coins')],
    'u_epicDrop': [[S('Impact - Dark Bass 05', len=1.2), S('Power Up Bright Positive Successful', gain=-2, delay=0.05),
                    S('Magic Christmas Bells 2', at=6.72, len=2.2, gain=-5, delay=0.15)]],
    'u_pickup': [S('Money,Coins,Handle', hit=0.04)],
    'u_sell': [S('Drop In Cash Register')],
    'u_equip': [S('CLOTHFlp_Action Inventory Open Flip')],
    'u_learn': [S('Antique Books Flicking Through Pages 11', len=1.0)],
    # All of a quest's objectives done (Steve, 2026-12-18: the synth chime sounded like a mobile game): a harp's
    # glissando falling into a ringing chord (CB Sound Design Dreamcatcher), its tail faded.
    'u_questReady': [S('Harp_Glissando_10b', at=0.18, len=2.4, rate=1.12, fade=1.2)],
    # The rest of the synthesised beeps, recorded (Steve, 2026-12-18: "update all synth beeps to something more fitting").
    'u_questItem': [S('Metallic Bell_ 22', len=0.9, fade=0.6)],
    'u_questAccept': [S('Antique Books Slow Page Turns 6', take=0, len=1.1, fade=0.4)],
    'u_questDone': [[S('coins sack throwing mono', len=1.2, fade=0.5), S('Metallic Bell_ 22', len=2.4, gain=-5, delay=0.08, fade=1.6)]],
    # The three dings (Steve, 2026-12-27: "Make it truly exciting to see a ding"). All that's in one is tuned to one chord (`rate`), and what lands lands at
    # DING.land s (src/ui/ding.ts), with the light. A level: a rush of air, then a kettledrum and a boom, horns and an organ opening in C major, a harp and hand bells running up over them.
    'u_levelUp': [[S('W_a_P_Epic_Whoosh_8', hit=0.27, len=0.6, gain=-9, fade=0.3),
                   S('Timpani_Hit_Fienup_001', rate=0.876, len=3.0, delay=0.27, fade=1.6), S('Cinematic Hit_MWSFX', hit=0.02, len=2.0, gain=-3, delay=0.26, fade=1.2),
                   S('Magic_Spells_Impact_Creation20', len=1.2, delay=0.27, fade=0.6), S('Power Up Bright Positive', gain=-3, delay=0.27, fade=0.6), S('80,TheGong', rate=0.944, len=4.0, gain=-7, delay=0.27, fade=2.4),
                   S('Cinematic Horn_MWSFX', at=0.22, rate=0.873, len=3.4, gain=-6, delay=0.25, fade=1.9),
                   S('Discovery_01-03_Organ-A_WET', at=7.0, len=4.0, gain=-6, delay=0.25, swell=0.12, fade=1.6),
                   S('Harp_Glissando_10b', at=0.18, rate=1.414, len=3.4, gain=-5, delay=0.29, fade=1.6),
                   *[S('Metallic Bell_ 22', rate=r, len=2.2, gain=g, delay=0.34 + k * 0.1, fade=1.4) for k, (r, g) in enumerate([(0.846, -8), (1.066, -7), (1.268, -6), (1.692, -4)])],
                   S('eternity_synth_chimes_texture_001', at=2.2, rate=0.794, len=2.6, gain=-9, delay=0.7, swell=0.5, fade=1.6)]],
    # A new standing with a faction, the lesser one: a soft drum, two bells and the harp, in G.
    'u_standing': [[S('W_a_P_Epic_Whoosh_8', hit=0.27, len=0.5, gain=-16, fade=0.25), S('Timpani_Hit_Fienup_001', rate=1.31, len=1.6, gain=-6, delay=0.27, fade=1.1), S('Magic_Spells_Impact_Creation20', rate=1.2, len=0.8, gain=-9, delay=0.27, fade=0.4),
                    S('Harp_Glissando_10b', at=0.18, rate=1.059, len=2.4, gain=-2, delay=0.27, fade=1.5),
                    *[S('Metallic Bell_ 22', rate=r, len=1.8, gain=g, delay=0.32 + k * 0.13, fade=1.2) for k, (r, g) in enumerate([(1.268, -10), (1.6, -8)])]]],
    # An achievement: the harp and bells it had (he'd turned a horn down: "like a debuff"), now over a drum and the organ, in A flat.
    'u_achieve': [[S('W_a_P_Epic_Whoosh_8', hit=0.27, len=0.6, gain=-12, fade=0.3), S('Timpani_Hit_Fienup_001', rate=0.695, len=2.6, gain=-2, delay=0.27, fade=1.6), S('Magic_Spells_Impact_Creation20', rate=0.9, len=1.0, gain=-4, delay=0.27, fade=0.6),
                   S('Discovery_01-03_Organ-A_WET', len=2.0, gain=-5, delay=0.25, fade=0.9), S('Harp_Glissando_10b', at=0.18, rate=1.12, len=3.2, gain=-2, delay=0.27, fade=1.8),
                   S('Tonal Bright 03', rate=0.794, len=2.2, gain=-12, delay=0.35, fade=1.0),
                   *[S('Metallic Bell_ 22', rate=r, len=2.2, gain=g, delay=0.45 + k * 0.11, fade=1.4) for k, (r, g) in enumerate([(1.007, -9), (1.344, -8), (1.694, -7), (2.013, -6)])]]],
    'u_hearthCast': [S('Tonal Swell_01', len=5.3, fade=0.4)],
    'u_release': [S('afterlife_ambient_sfx_transition_001', at=0.3, len=4.2, fade=2.0)],
    'u_revive': [[S('Tonal Bright 03', len=2.4, fade=1.0), S('heaven_synth_chord_phrase_002_01', at=4.0, len=3.0, gain=-4, fade=1.6)]],
    'u_clear': [S('BELLMEN_Traditional horns', at=1.6, len=2.8, fade=1.2)],
    'u_scrape': [S('SWING SCRAPE Swift Melee Weapon Swing With A Long Blade 14', len=1.2, fade=0.5)],
    'u_click': [S('UI Button Analog Vintage Double Click')],
    'u_fly': [S('Whoosh Transition 049', len=1.8, fade=0.8)],
    'u_shrine': [S('MAGAngl_Magic Light Spell Enchantment Potion Effect Tonal Bright 03', len=2.2)],
    'u_hearthed': [S('Magic_Transformation03')],
    # Enter world (Steve, 2026-12-18: WoW's is "a bit like a drum and dragon at the same time"): a deep timpani and a
    # cinematic boom struck together, a dragon's roar swelling out of them, pitched down, over a low horn braam.
    'u_enterWorld': [[S('Timpani_Hit_Fienup_001', len=3.4, rate=0.85, fade=1.6),
                      S('DSGNBoom_Cinematic Hit_MWSFX_CF 05', len=3.2, gain=-3, fade=1.6),
                      S('Dragon Roaring 4', at=0.2, len=2.5, rate=0.85, gain=-1, delay=0.06, swell=0.45, fade=1.2),
                      S('DSGNBram_Cinematic Horn_MWSFX_CF 05', len=3.0, gain=-11, delay=0.04, fade=1.8)]],
    'u_bossRises': [S('Braam 035', len=3.6, tail=-40)],
    'u_die': [S('voice_male_b_death_low_09', len=2.4)],
    # Every ability its own (the review of 2026-12-24; which plays which: src/ui/skillSounds.ts).
    's_freeze': [[S('ICEBrk_Skill Freeze Whoosh', len=1.4, hp=250), S('Magic_Spells_CastShort_Ice_General24', len=1.4, gain=-4)]],
    's_ward': [[S('Magic_Spells_CastLong_Air_Charm02', hit=0.3, len=1.6, fade=0.7), S('Tonal Bright 03', len=1.4, gain=-9, delay=0.1, fade=0.8)]],
    's_wardHit': [S('Magic_Spells_Impact_Air24', hit=0.02, len=0.5, rate=1.25, hp=300, fade=0.3)],
    's_wardBreak': [[S('glass_impact_break_small_014'), S('Magic_Spells_Impact_Air24', hit=0.02, len=0.9, gain=-3, hp=250)]],
    's_scream': [[S('Scene 016 - STEM B - Scream', hit=0.35, len=1.5, fade=0.6), S('Exhale,Ghost,Evil', len=1.4, gain=-8)]],
    's_shout': [[S('voice_male_b_battle_shout_short_09', rate=0.88), S('Magic_Spells_Impact_Air24', hit=0.02, len=1.0, gain=-7)]],
    's_howl': [[S('Reverse_Delay_Demon_03', len=1.6, rate=0.9, fade=0.6), S('GrowlMonster_Roar_26', len=1.5, gain=-3, fade=0.4)]],
    's_roar': [[S('LargeMonster11_Roar03', len=1.5, rate=0.85), S('Yeti groan 21', take=0, hit=0.3, len=1.4, gain=-6)]],
    's_fan': [[S('HighSwings15', rate=1.2), S('whoosh_weapon_knife_swing_04', delay=0.06), S('HighSwings15', rate=1.05, delay=0.11), S('whoosh_weapon_knife_swing_04', rate=0.9, delay=0.17), S('Metal Sword Sheath 04', len=0.6, gain=-9, delay=0.03)]],
    's_bleed': [[S('small metal blade flesh movement with rip', len=0.6), S(AXE, take=1, hit=0.01, len=0.4, gain=-6)],
                [S('small metal blade flesh movement with rip', len=0.6, rate=0.88), S(AXE, take=2, hit=0.01, len=0.4, gain=-6)]],
    's_poison': [[S('dry ice sizzle', len=0.9, gain=-5, fade=0.4), S('medium metal blade wet impact', len=0.5)]],
    's_stun': [[S('punch_general_body_impact_03', len=0.5), S('4 x Punch, Body 02', take=1, len=0.45, gain=-2)]],
    's_step': [[S('W_a_P_Epic_Whoosh_8', hit=0.25, len=0.8, fade=0.4), S('Exhale,Ghost,Evil', len=0.8, gain=-10, fade=0.4)]],
    's_blink': [S('casting_charge_matter_grow_04', len=1.0, fade=0.4)],
    's_leap': [S('Whoosh Transition 066', hit=0.3, len=0.9, fade=0.4)],
    's_steel': [[S('Metal Sword Sheath 04', len=0.8), S('whoosh_weapon_knife_swing_04', gain=-6, delay=0.1)]],
    's_meteor': [[S('explosion_large_08', len=1.8), S('falling_rock_rubble_008', len=2.4, gain=-4, fade=1.0), S('Designed Fire - Impacts - Large, ignition 03', len=1.6, gain=-6, hp=120, fade=0.8)]],
    's_quake': [[S('falling_rock_rubble_008', at=0.4, len=1.4, fade=0.7), S('Designed Rocks - RAW08', take=0, hit=0.02, len=1.0, gain=-4)]],
    's_blast': [[S('explosion_med_long_tail_01', len=1.2, fade=0.5), S('Designed Rocks - RAW08', take=0, hit=0.02, len=1.0, gain=-5)]],
    's_slam': [[S('4 x Punch, Body 02', take=2, len=0.45), S('falling_rock_rubble_008', len=1.0, gain=-5, fade=0.6)]],
    's_fury': [[S('Designed Fire - Swooshes - Burst, evolving 34', hit=0.15, len=1.4, hp=160, fade=0.7), S('SWING SCRAPE Swift Melee Weapon Swing With A Long Blade 14', len=1.0, gain=-8, fade=0.4)]],
    's_furyBlow': [[S('flesh and bone crunch - hard - 5', hit=0.01, len=0.6), S('Designed Fire - Impacts - Large, ignition 03', len=0.9, hp=160, gain=-3, fade=0.5)]],
    's_storm': [[S('MagicPack2_ElectricitySpells_Spell2-002', hit=0.05, len=1.4, fade=0.5), S('THUN_InsJ_Thunder_Extremely-Close_03', hit=0.05, len=2.0, gain=-5, fade=1.0)]],
    's_chain': [[S('electric_surge_blast_04', len=1.2, hp=150, fade=0.5), S('ArcDesign15', hit=0.02, len=0.7, gain=-4, delay=0.12)]],
    's_charge': [S('Magic_Spells_CastLong_Electricity11', len=1.4, fade=0.6)],
    's_drain': [S('dark_portal_wind_effect_04', at=0.5, len=1.5, swell=0.15, fade=0.8)],
    's_curse': [[S('evil presence, onslaught-004', at=1.0, len=1.3, swell=0.1, fade=0.7), S('Exhale,Ghost,Evil', len=1.2, gain=-5)]],
    's_totem': [[S('creature_wood_attack_impact_dust_006', len=0.7), S('Magic_Spells_CastShort_Air_Whistling04', len=1.2, gain=-7, delay=0.08, hp=200, fade=0.5)]],
    's_heal': [[S('Magic_Spells_CastLong_Air_Charm02', hit=0.3, len=1.6, rate=1.1, fade=0.7), S('Harp_Glissando_10b', at=0.18, len=1.4, gain=-9, fade=0.8)]],
    's_healWater': [[S('Magic_Spells_CastLong_Water_General05', hit=0.3, len=1.7, fade=0.7), S('Tonal Bright 03', len=1.4, gain=-10, delay=0.1, fade=0.8)]],
    's_regrow': [[S('Yeti grumble 02', len=1.0, gain=-3), S('Magic_Spells_CastLong_Air_Charm02', hit=0.3, len=1.5, gain=-2, fade=0.7)]],
    's_light': [[S('Impact Hit Rapid Chord Reverb', hit=0.03, len=1.8, fade=0.8), S('Magic_Spells_Impact_Air24', hit=0.02, len=1.2, gain=-3), S('Tonal Bright 03', len=1.6, gain=-6, fade=0.9)]],
    's_wings': [[S('heaven_synth_chord_phrase_002_01', at=0.3, len=2.4, fade=1.2), S('Magic_Spells_Impact_Air24', hit=0.02, len=1.2, gain=-3)]],
    's_shieldThrow': [[S('large metal knife ring - 8', len=1.0, fade=0.5), S('Swing 3 Large 03', gain=-3)]],
    's_bite': [S('Dinosaur Eating Meat 01', hit=0.04, len=0.4, hp=120, fade=0.15), S('GORESplt_Gore Designed', hit=0.03, len=0.35, rate=1.2, fade=0.15)],
    # The world's events.
    'u_chest': [[S('CST_Chest_Ancient_Close2', hit=0.05, len=1.2, rate=1.15, hp=120), S('DOORGate_Wooden Metal Hinge Creaks', take=0, len=1.0, gain=-7, delay=0.15, fade=0.4)]],
    'u_discover': [S('Discovery_01-03_Organ-A_WET', len=4.2, fade=2.4)],
    'u_found': [[S('eternity_synth_chimes_texture_001', at=0.4, len=2.6, gain=-4, swell=0.1, fade=1.5), S('Harp_Glissando_10b', at=0.18, len=2.2, rate=1.12, fade=1.2)]],
    'u_rare': [[S('Cinematic Horn Braam, Epic, Cinematic, Dark, Instrument, Huge-67', len=3.4, fade=1.6), S('GrowlMonster_Roar_26', len=1.8, gain=-9, delay=0.3, rate=0.8, fade=0.8)]],
    'u_gather': [[S('dark_portal_wind_effect_04', len=3.2, swell=0.5, fade=1.4), S('Timpani_Hit_Fienup_001', len=2.6, rate=0.9, gain=-3, fade=1.4)]],
    'u_victory': [[S('80,TheGong', len=3.6, fade=2.2), S('BELLMEN_Traditional horns', at=5.0, len=2.8, gain=-3, delay=0.1, fade=1.2), S('Harp_Glissando_10b', at=0.18, len=2.4, gain=-7, delay=0.3, fade=1.2)]],
    'u_portal': [[S('Magic_Transformation03', len=2.2, gain=-3, fade=1.0), S('dark_portal_wind_effect_04', at=1.5, len=2.2, gain=-5, swell=0.3, fade=1.0)]],
    'u_takeoff': [[S('Whoosh Transition 049', len=1.4, fade=0.6), S('W_a_P_Epic_Whoosh_8', hit=0.25, len=0.9, gain=-3, delay=0.45, fade=0.4)]],
}
# Mob voices (audio.ts VOICE maps each mob type to a family and a pitch): v_<family>_a when its camp spots you,
# v_<family>_x as it winds up a blow, v_<family>_d as it dies (a missing one falls back on another in audio.ts).
V = lambda frag, **o: S(frag, **{'len': 1.2, **o})
VOICES = {
    'orc': {'a': [V('Orc Male Attack Long Heavy', len=1.3), V('orc_grunt_003'), V('surprise_2')],
            'x': [V('attack_7'), V('hit_injured_5')],
            'd': [V('pain_scream_5', take=0, len=1.3), V('pain_scream_5', take=1, len=1.4)]},
    'troll': {'a': [V('troll_monster_taunt_03', len=1.6), V('troll_monster_growl_long_05', len=1.4)],
              'x': [V('troll_monster_hurt_pain_01')], 'd': [V('troll_monster_death_01', len=1.8)]},
    'small': {'a': [V('Cheeky sneaky find object 04'), V('amused surprised 24'), V('emote_interested_09')],
              'x': [V('Jaja silly talk gibberish 10', take=0, len=0.8), V('made up language 8', take=0), V('made up language 8', take=1)],
              'd': [V('emote_sad_02'), V('TinyMonster_Pain_199', take=2, len=1.2)]},
    'murloc': {'a': [[V('Cheeky sneaky find object 04', rate=1.15), V('Cartoon Bubbles Short', gain=-4, delay=0.05)],
                     [V('Underwater_Bubbles_Fienup_026', take=1), V('amused surprised 24', rate=1.2, gain=-2)]],
               'x': [[V('made up language 8', take=1, rate=1.2), V('Cartoon Bubbles Short', take=1, gain=-6)]],
               'd': [[V('emote_sad_02', rate=1.15), V('Underwater_Bubbles_Fienup_026', take=0, gain=-6)]]},
    'man': {'a': [V('battle_shout_short_09'), V('Active Yell 19')], 'x': [V("'Ai yah' 2")],
            'd': [V('voice_male_b_death_low_09', len=1.5)]},
    'woman': {'a': [V('Warrior Elf Princess Aggressive Yell'), V('Ashley, Woman, Anger Fight Grunt Big 02')],
              'x': [V('voice_female_a_attack_02'), V('Adult Warrior Breaths 40')], 'd': [V('Schoolgirl Fight Exhale 15', rate=0.85)]},
    'undead': {'a': [V('Corroded Thorat', len=1.5), V('Talking Mutant 1', len=1.3), V('Exhale,Ghost,Evil', len=1.5)],
               'x': [V('Screeching Breath Inhale'), V('Monster1_Breathing3')], 'd': [V('Flutter Death Vocal', len=1.6)]},
    'ghost': {'a': [V('Jumpscare Vocal Aggressive Whisper', len=1.5), V('Eerie ghost scary transition', len=1.8, hit=0.6)],
              'x': [V('Death Whistle Distortion_02'), V('Death Whistle DryPitch12')], 'd': [V('Reverse_Delay_Demon_03', len=2.0)]},
    'dog': {'a': [V('Shih Tzu_Growl', take=0), V('Shih Tzu_Growl', take=2), V('Yorkshire Terrier_Growl', take=2)],
            'x': [V('Dog Barks, Multiple', take=0), V('Dog Barks, Multiple', take=2), V('Dog Barks, Multiple', take=3)],
            'd': [V('Border Collie Mix_Whining', take=4)]},
    'worgen': {'a': [V('Werewolf Growl Menacing', len=1.6)], 'x': [V('Werewolf Growl Menacing', at=2.5, hit=0.05, len=0.9)],
               'd': [V('Monster9_Death10')]},
    'cat': {'a': [V('LargeMonster11_Roar03'), V('Creature Snarl 2', len=1.4)], 'x': [V('Monster06_Attack13')],
            'd': [V('Monster09_Death02', len=1.6)]},
    'bear': {'a': [V('Yeti grumble 02'), V('Yeti groan 21', take=0, hit=0.3, len=1.4)], 'x': [V('Yeti grumble 02', rate=1.1)],
             'd': [V('bear_pain_hurt_groan_01')]},
    'boar': {'a': [V('Pig Squeal and Snort-18', len=1.4), V('Pig_Grunt_09', take=0)], 'x': [V('Pig_Grunt_09', take=1, len=0.9)],
             'd': [V('Piggy bestial sad groan 02', take=0, len=1.5)]},
    # (2026-12-24: the families the dungeons', Outland's and Northrend's mobs had to do without.)
    'horse': {'a': [V('Pony Nicker Heavy_08', len=1.6, hp=120), V('HORSES - Snort 03', hit=0.1, len=1.2)], 'x': [V('Pony Blow_03')],
              'd': [V('Pony Whinny Heavy_05', len=1.5, rate=0.82, fade=0.6)]},
    'goat': {'a': [V('goat_call_03'), V('goat_call_03', rate=0.9)], 'x': [V('goat_call_03', len=0.35, rate=1.1, fade=0.15)], 'd': [V('goat_call_03', rate=0.72, fade=0.3)]},
    'demon': {'a': [V('voice_fun_man_character_deep_laugh_11', rate=0.72), V('Monster10_Call09', rate=0.85), V('GrowlMonster_Effort_92', len=1.4, rate=0.85)],
              'x': [V('GrowlMonster_Effort_92', len=0.9), V('Alien_Vox_4', len=0.8, rate=0.8)], 'd': [V('Monster9_Death10', rate=0.8), V('GroanyMonster_Pain_118', len=1.6, rate=0.8, fade=0.4)]},
    'demoness': {'a': [V('Mwa ha ha', len=1.7, fade=0.4), V('Warrior Elf Princess Aggressive Yell', rate=0.88)], 'x': [V('voice_female_a_attack_02', rate=0.9)],
                 'd': [V('ScreechMonster_Roar_34', len=1.4, rate=0.85, fade=0.6)]},
    'bones': {'a': [[V('GORE Crack bones crush', len=1.3), V('Exhale,Ghost,Evil', len=1.3, gain=-9)], [V('GORE Crack bones crush', at=6.0, len=1.3), V('Corroded Thorat', len=1.3, gain=-9)]],
              'x': [V('GOREBone_Bone Breaks Celery', take=0, len=0.6), V('GOREBone_Bone Breaks Celery', take=2, len=0.6)],
              'd': [[V('GORE Crack bones crush', at=12.0, len=1.4), V('Drop Fall Metal Rattle Scrap Debris_06', len=1.0, gain=-16, delay=0.1)]]},
    'wasp': {'a': [V('Honey bee colony_close', at=5.0, len=0.9, rate=0.8, hp=200, swell=0.2, fade=0.4)], 'x': [V('Honey bee colony_close', at=9.0, len=0.5, rate=1.1, hp=200, swell=0.1, fade=0.2)],
             'd': [V('crab_organic_texture_carapace_crack', take=0, rate=1.2)]},
    'frog': {'a': [V('ANMLAmph_Animal Frog Echo Short', len=1.3)], 'x': [V('ANMLAmph_Animal Frog Echo Short', len=0.5, rate=1.15, fade=0.2)],
             'd': [[V('ANMLAmph_Animal Frog Echo Short', len=1.2, rate=0.75, fade=0.4), V('Squishes_Orange_3', gain=-6)]]},
    'sea': {'a': [V('Designed Sea Beast Creature Pain', len=1.6, rate=0.8, fade=0.4), [V('Seals_08', len=1.4, rate=0.75), V('Underwater_Bubbles_Fienup_026', take=1, gain=-8)]],
            'x': [V('Seals_08', len=0.7, rate=0.85, fade=0.2)], 'd': [[V('Designed Sea Beast Creature Pain', at=2.4, len=1.6, rate=0.7, fade=0.7), V('Underwater_Bubbles_Fienup_026', take=0, gain=-7)]]},
    'robot': {'a': [V('Broken_Robot_Servo_Long_Static', len=1.5), [V('Servo_Short_Falling_Pitch_02', rate=1.2), V('Robo_Foley_Joints_Mvmt_002', len=1.0, gain=-5)]], 'x': [V('Servo_Short_Falling_Pitch_02')],
              'd': [[V('Bit_Erosion_Blast_Powerup_01', len=1.3, gain=-4, fade=0.5), V('Drop Fall Metal Rattle Scrap Debris_06')]]},
    'arcane': {'a': [V('energy flow, astonishment-001', at=1.0, len=1.5, swell=0.15, fade=0.5), V('eternity_synth_chimes_texture_001', at=0.6, len=1.4, rate=0.8, fade=0.5)],
               'x': [V('Electric_Energy_Ambient_Warble_Powerup_03', len=0.9, hp=250, fade=0.3)], 'd': [[V('glass_impact_break_small_014'), V('Magic_Spells_Impact_Creation20', hit=0.03, len=1.2, gain=-4)]]},
    'ice': {'a': [V('Ice Crack medium long squishy', len=1.5)], 'x': [V('ice_crack_break_078')], 'd': [V('block of ice crushed, heavy-015', len=1.6)]},
    'horror': {'a': [V('Monster Tentacle Modulated Creature Shadow', len=1.6), [V('GORE Wriggle tortured', len=1.4), V('Talking Mutant 1', len=1.3, rate=0.7, gain=-3)]],
               'x': [V('Alien_Vox_4', len=0.9, rate=0.7)], 'd': [[V('GORE Squeeze flesh', len=1.4), V('Flutter Death Vocal', len=1.6, rate=0.7, gain=-2)]]},
    'herd': {'x': [V('Large Herbivore Roar 01', take=0, len=0.7, rate=1.2, fade=0.2)], 'a': [V('Large Herbivore Roar 01', take=1, hit=0.4, len=2.0), V('Large Herbivore Roar 01', take=0, len=1.8)],
             'd': [V('Large Herbivore Roar 01', take=0, at=1.5, len=1.8)]},
    'raptor': {'a': [V('DRY_Raptor_roar_08', len=1.4), V('Raptor Flair', len=1.4)], 'x': [V('Raptor Flair', hit=0.1, len=0.8)],
               'd': [V('Hatchling Calling Out', take=1, rate=0.75)]},
    'trex': {'a': [V('DRY_T-Rex_roar_03'), V('ANMLRept_T Rex', len=2.0)], 'x': [V('Dinosaur Growl 3', len=0.9, rate=1.1, fade=0.25)], 'd': [V('Dinosaur Growl 3', len=2.0)]},
    'dragon': {'a': [V('Dragon Roaring 4', len=2.0)], 'x': [V('Dragon Short Huff'), V('Dragon Mouth Flutter 2')],
               'd': [V('Dragon Long Huff 2', len=2.0)]},
    'snake': {'a': [V('snake_hiss_03', len=1.4)], 'x': [V('snake_hiss_03', len=0.5, rate=1.2, fade=0.15)], 'd': [V('snake_hiss_03', len=1.3, rate=0.72, fade=0.8)]},
    # Birds (Steve, 2026-12-21: the kite's thin whistle "a high pitch mouse when aggro'd", the crow's caw-caw-caw "a
    # laughing duck when slain"): a raspy screech (the pterodactyl's, pitched up) with a hint of the kite's cry under its
    # start, and in death a single caw slowed to a croak over the screech's dying rasp.
    'bird': {'a': [[V('DRY_Pterodactyl_roar_01', rate=1.15, fade=0.2), V('Red Kite Call', take=0, len=0.45, rate=0.7, gain=-14, fade=0.25)],
                   [V('DRY_Pterodactyl_roar_07', len=0.72, rate=1.15, fade=0.2), V('Red Kite Call', take=3, len=0.45, rate=0.7, gain=-14, fade=0.25)]],
             'x': [V('DRY_Pterodactyl_roar_01', at=0.15, len=0.4, rate=1.3, fade=0.15)],
             'd': [[V('DRY_Pterodactyl_roar_07', at=0.74, len=0.8, rate=0.8, fade=0.45), V('bird_crow_call_caw', take=0, len=0.36, rate=0.65, gain=-4, fade=0.15)]]},
    'pterro': {'a': [V('DRY_Pterodactyl_roar_01'), V('DRY_Pterodactyl_roar_07', len=1.4)], 'x': [V('DRY_Pterodactyl_roar_01', at=0.15, len=0.5, rate=1.1, fade=0.15)],
               'd': [V('DRY_Pterodactyl_roar_07', at=0.74, len=1.1, rate=0.75, fade=0.6)]},
    'bat': {'a': [V('Small Species A Voices Skitter Squeak', take=0), V('Small Species A Voices Skitter Squeak', take=1)],
            'x': [V('One Long Squeal, High 07', len=0.6)], 'd': [V('Small Species A Voices Skitter Squeak', take=1, rate=0.7, fade=0.3)]},
    'bug': {'a': [V('Insect-Ants', len=1.2), V('Small Species A Voices Skitter Squeak', take=0, rate=0.7)],
            'x': [V('crab_organic_texture_attack_impact_009')], 'd': [V('crab_organic_texture_carapace_crack', take=0)]},
    'rock': {'a': [V('ELEM027 - Texture - Granular 3', len=1.5)], 'x': [V('Rock_Impact_Slide_Wood_Cave', take=0, len=1.0)],
             'd': [V('debris_falling_rock_dust_002', len=1.6)]},
    'air': {'a': [V('WINDInt_Loop Weather Wind Whipping', len=1.6)], 'x': [V('WINDDsgn_Wind, Rush, Whoosh, Long x5 01', len=0.9)], 'd': [V('W_a_P_Epic_Whoosh_8', hit=0.4, len=1.6, rate=0.8, fade=0.8)]},
    'water': {'a': [V('Underwater_Bubbles_Fienup_026', take=2, len=1.4)], 'x': [V('Water, Liquid Impact, Bubble, Sci Fi, Hit 04')],
              'd': [[V('water_splash_small_008', len=1.4), V('Underwater_Bubbles_Fienup_026', take=0, gain=-6)]]},
    'fire': {'a': [V('FIREWhsh_Whoosh Fire Deep Growl', len=1.4, hp=250)], 'x': [V('mountain_dweller_texture_fire_whoosh_003', hit=0.2, len=0.8)], 'd': [V('Explosion Small Blast Enemy Death')]},
    'ooze': {'a': [V('biohazard_creature_organic_texture_041', len=1.5, hp=200)], 'x': [V('Squishes_Orange_3')],
             'd': [V('biohazard_creature_organic_texture_analog_002')]},
    'tree': {'a': [V('forest_tree_wood_texture_creaking_016', take=0, len=1.6)], 'x': [V('creature_wood_attack_impact_dust_006')],
             'd': [V('creature_wood_texture_crack_heavy_rumble_006', len=2.0)]},
    'saw': {'a': [V('Chainsaw Working', at=5.0, len=1.4)], 'x': [V('Chainsaw Working', at=12.0, len=0.9)],
            'd': [V('Drop Fall Metal Rattle Scrap Debris_06')]},
    'mech': {'a': [V('steampunk_mechanical_mechanism_metal_008', take=0)], 'x': [V('demolisher_pneumatic_texture_007', len=1.0)],
             'd': [V('Drop Fall Metal Rattle Scrap Debris_06')]},
    'monster': {'a': [V('Monster4_Call2'), V('Monster10_Call09'), V('GrowlMonster_Roar_26', len=1.4)], 'x': [V('Monster11_Mouth2')],
                'd': [V('Monster9_Death10')]},
}
for fam, cues in VOICES.items():
    for k, tks in cues.items(): CUES[f'v_{fam}_{k}'] = tks

# Cues that are another cue's takes (no second copy in the sprite).
ALIAS = {
    'cast_fireball': 'cast_fireBlast', 'land_fireball': 'land_fireBlast', 'cast_arcaneShot': 'cast_bow', 'land_arcaneShot': 'land_arcaneBolt',
    'cast_killShot': 'cast_bow', 'land_killShot': 'p_hitHeavy', 'land_throw': 'p_hit', 'cast_moonfire': 'cast_holy', 'land_moonfire': 'land_holy',
    'cast_hammer': 'p_swingHeavy', 'land_hammer': 'p_hammerJustice',
}


# Ambience (2026-12-16): one bed per kind of ground, looped under the music (amb_<bed>.ogg; SOUNDSCAPE in
# src/ui/soundscape.ts says which zone or dungeon hears which), and loops for things you walk up to (amb_fire.ogg: a
# camp's fire). Each is BED seconds cut from its sources (layers mixed at their gains; one shorter than that goes round),
# its end cross-faded into its start so it loops without a seam. Their one-shots (abbey bells, thunder, dripping water)
# are cues in the sprite (a_*). No birdsong, crickets or flies (Steve, 2026-12-17) but the forest's own far birds.
# Levels are for a phone, as the music's (2026-12-24): each is brought to BED_PHONE above 300 Hz, weighted as the ear is,
# and to no more than BED_FULL as a whole. Before, the desert's was silent on a phone and the jungle's insects loudest of all.
BED, XF, BED_PHONE, BED_FULL = 30.0, 3.0, -26.5, -20.5
B = lambda frag, at, gain=0.0, **o: S(frag, at=at, len=BED + XF, gain=gain, tail=-120, **o)
AMBIENCE = {
    # The zones.
    'forest': [B('Spring Noon Deciduous Forest Gentle Wind Leaves Rustling', 10)],
    'moonwood': [B('Spring Night Deciduous Forest Many Tawny Owls', 5), B('Wind,Ext,Breeze,Treeline', 10, -8)],
    'haunted': [B('StormAmbience13_InMotionAudio', 20), B('Evil Spell Ambience', 30, -10)],
    'swamp': [B('WATRMvmt_Soft Movement 01', 0), B('organic_insect_ambience_001', 0, -9), B('Wind,Ext,Breeze,Reeds', 20, -8)],
    'jungle': [B('AMBTrop_Loop Ambience Jungle Night', 5, -5), B('Wind,Ext,Breeze,Treeline', 20)],
    'crater': [B('AMBTrop_Loop Ambience Jungle Night', 5, -12), B('Underwater_Bubbles_Fienup_026', 0, -14), B('Wind,Ext,Breeze,Grass,Tall', 10)],
    'desert': [B('Desert_Atmos_5', 5, hp=160), B('Wind,Ext,Whoosh,Whistle,Howl,Ringing', 20, -8)],
    'snow': [B('WINTER Forest windy whistling blizzard', 30)],
    'peaks': [B('Volcanic_Eruption', 20, -4), B('Wind_Heavy_Fienup_001', 30, -6)],
    'cove': [B('Beach_Ocean_Waves_Fienup_001', 20)],
    'canyons': [B('Wind,Ext,Whoosh,Whistle,Howl,Ringing', 20), B('Desert_Atmos_5', 20, -6, hp=160)],
    'fields': [B('Wind,Ext,Gust,Grasslands', 10), B('Wind,Ext,Breeze,Treeline', 30, -6)],
    'highlands': [B('Wind,Ext,Breeze,Treeline', 10), B('EFX SD Wind Soft Whistling Gusts 04', 0, -12)],
    'savanna': [B('Wind,Ext,Breeze,Grass,Tall', 10), B('Desert_Atmos_5', 20, -8, hp=160)],
    'plague': [B('Eye Of The Storm', 5), B('amb_JD_drone_gates_ofmydian', 20, -8)],
    'felwood': [B('Wind,Ext,Breeze,Reeds', 10), B('Dark Loop Mystic Forest Tonal', 0, -7)],
    'nether': [B('Planetary Exterior Drone 06', 10), B('TonalWind_Atmo_FluteLikeRoughMids', 10, -5)],
    # The weather, over whichever of those it is (src/ui/weather.ts).
    'rain': [B('RAINVege_InsJ_Ambience_Rain_Moderate_02', 5), B('RainLoopHeavy', 0, -8)],
    'gale': [B('Wind_Heavy_Fienup_001', 10), B('Wind,Ext,Whoosh,Whistle,Howl,Ringing', 40, -5)],
    # Dungeons and raids: indoors, so no weather.
    'cave': [B('cave_trickle_002', 0), B('Ocean_Cave_Resonant_Hole', 20, -10)],
    'crypt': [B('WINDInt_ChimneyWind05', 10), B('Evil Spell Ambience', 30, -8)],
    'scarlet': [B('Drone,Resonant,Bed,Solemn,Mystical', 10, -3), B('WINDInt_ChimneyWind05', 30)],
    'scourge': [B('Ice_and_Wind_Drone_6', 5), B('Evil Spell Ambience', 60, -6)],
    'gaol': [B('AMBRoom_Morgue Freezer Unit Room Tone', 5), B('cave_trickle_002', 0, -8)],
    'keep': [B('WINDInt_ChimneyWind05', 10), B('TonalWind_Atmo_SealLikeHowling', 10, -10)],
    'blackrock': [B('Volcanic_Eruption', 40), B('24 Campfire, Dropping Fresh Pine Branches', 60, -12), B('Groaning_Depths', 10, -8)],
    'tinker': [B('Factory Hall with Large Steam Mashines 02', 5), B('Steampunk Large Factory Machine 09', 0, -10)],
    'titan': [B('Atmospheric Drone 03', 10), B('WINDInt_ChimneyWind05', 20, -6)],
    'elven': [B('Dream_Drone_09', 5), B('TonalWind_Atmo_FluteLikeRoughMids', 25, -6)],
    'sunk': [B('Ocean_Cave_Resonant_Hole', 5), B('Evolving Underwater Bubbles', 5, -8)],
    'hive': [B('CREASmall_ Feeding Scratching', 0, -8), B('Ocean_Cave_Resonant_Hole', 20), B('evil presence, onslaught-004', 4, -14)],
    'fire': [B('24 Campfire, Dropping Fresh Pine Branches', 30)],
}
CUES['a_bells'] = [S('04 Church Bells, Near Distance', at=2, len=9, tail=-120), S('25 Church Bells, Far Distance', at=10, len=9, tail=-120)]
CUES['a_thunder'] = [S('THUN_InsJ_Thunder_Distant_01', hit=0.5, len=6, tail=-60), S('ambient thunder clap distant with rain', hit=0.5, len=6, tail=-60)]
PLOP = 'LIQMvmt_Liquid Movement Plop Slosh Single 07'
CUES['a_drip'] = [S(PLOP, hit=0.01, len=0.3, rate=r, hp=300, fade=0.2) for r in (1.9, 2.3)]
CUES['a_chains'] = [S('Chains_Metal_Movement_Distant_Moderate_02-01', fade=0.4), S('Chains_Metal_Movement_Distant_Short_01-02', fade=0.3)]
CUES['a_stones'] = [S('debris_falling_rock_dust_002', len=2.0, fade=0.8)]
CUES['a_groan'] = [S('DSGNRise_Tense Metallic Creaky Hits, Groan', len=2.5, swell=0.2, fade=1.2)]
CUES['a_steam'] = [S('AIRBrst_Steam Release Short 03', fade=0.3)]
CUES['a_whisper'] = [S('Exhale,Ghost,Evil', len=2.2, rate=0.85, swell=0.2, fade=1.0), S('Eerie ghost scary transition', hit=0.6, len=2.2, rate=0.8, swell=0.3, fade=1.0)]
CUES['a_chime'] = [S('eternity_synth_chimes_texture_001', at=0.4, len=2.5, rate=0.8, swell=0.3, fade=1.5), S('Enchanting_Bells_4', at=1.0, len=2.5, swell=0.2, fade=1.5)]


def ear(x):
    """How loud it is to the ear (dB), as a whole and above 300 Hz (a phone's speaker)."""
    F = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len_(x), 1 / SR)
    F *= np.where(f > 1500, 10 ** 0.4, 1) * np.clip(f / 60, 0, 1) ** 2  # (the K-weighting of LUFS, near enough)
    full = np.sqrt(2 * F.sum()) / len_(x); hi = np.sqrt(2 * (F * np.clip(f / 300, 0, 1) ** 8).sum()) / len_(x)
    return 20 * np.log10(full + 1e-9), 20 * np.log10(hi + 1e-9)


def rounds(x, n):
    """x going round and round to n samples, each time cross-faded into the last."""
    k = min(int(XF * SR), len_(x) // 3); up = np.linspace(0, 1, k, dtype=np.float32)
    out = x
    while len_(out) < n: out = np.concatenate([out[:-k], out[-k:] * (1 - up) + x[:k] * up, x[k:]])
    return out[:n]


def bed(layers):
    """A seamless loop: the mix's last XF seconds faded over its first."""
    n, k = int(BED * SR), int(XF * SR)
    y = np.zeros(n + k, np.float32)
    for frag, o in layers:
        p = rounds(layer(frag, **{**o, 'gain': 0}), n + k)
        y += p * 10 ** (o['gain'] / 20) / 10 ** (ear(p)[1] / 20)  # (layers against each other as a phone plays them)
    out = y[:n].copy(); fade = np.linspace(0, 1, k, dtype=np.float32)
    out[:k] = out[:k] * fade + y[n:n + k] * (1 - fade)
    # What stands out (an owl, a clang, a gust) eased back towards the rest: it comes round every half minute.
    F = np.fft.rfft(out); F[np.fft.rfftfreq(n, 1 / SR) < 300] = 0
    w = SR // 4; e = np.sqrt((np.fft.irfft(F, n)[:n // w * w].reshape(-1, w) ** 2).mean(1)) + 1e-9
    e = 20 * np.log10((np.roll(e, 1) + 2 * e + np.roll(e, -1)) / 4)
    ease = -0.7 * np.maximum(0, e - np.median(e) - 2.5)
    out *= 10 ** (np.interp(np.arange(n), (np.arange(len_(e)) + 0.5) * w, ease, period=n).astype(np.float32) / 20)
    for shelf in (0, 6, 12, 18, 24):  # (dB off the bass, as little as gets it heard)
        F = np.fft.rfft(out); f = np.fft.rfftfreq(n, 1 / SR)
        z = np.fft.irfft(F * 10 ** (-shelf / 20 * (1 - np.clip(np.log2(np.maximum(f, 1) / 110), 0, 1))), n).astype(np.float32)
        full, hi = ear(z); gain = min(BED_PHONE - hi, BED_FULL - full)
        if hi + gain > BED_PHONE - 1.5: break
    z *= 10 ** (gain / 20)
    peak = np.abs(z).max()
    if peak > 0.9: z = np.tanh(z / 0.9) * 0.9
    print(f'  bass -{shelf} dB, {full + gain:.1f} dB, {hi + gain:.1f} on a phone, peak {peak:.2f}')
    return z


def beds():
    """The beds (or, with names after SRC and CC0, only those)."""
    for g, layers in AMBIENCE.items():
        if len(sys.argv) > 3 and g not in sys.argv[3:]: continue
        x = bed(layers)
        subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '32000', '-c:a', 'libvorbis', '-q:a', '0',
                        os.path.join(OUT, f'amb_{g}.ogg')], input=x.tobytes(), check=True)
        print(f'amb_{g}.ogg: {os.path.getsize(os.path.join(OUT, f"amb_{g}.ogg")) // 1024} KB', flush=True)


def old_takes(cue):
    """A cue's takes as the sprite already built has them (for a cue whose sources aren't to hand)."""
    ogg, js = os.path.join(OUT, 'sfx.ogg'), os.path.join(OUT, 'sfx.json')
    if not hasattr(old_takes, 'x'):
        old_takes.x = load(ogg) if os.path.exists(ogg) else None; old_takes.i = json.load(open(js)) if os.path.exists(js) else {}
    assert old_takes.x is not None and cue in old_takes.i, f'no sources for {cue} and no built sprite to keep it from'
    return [old_takes.x[int(a * SR):int((a + n) * SR)] for a, n in old_takes.i[cue]]


def main():
    sprite, index, t = [], {}, 0.0
    for cue, tks in CUES.items():
        index[cue] = []
        try: ys = [make(tk, level_of(cue)) for tk in tks]
        except AssertionError: ys = old_takes(cue); print(f'{cue}: kept from the built sprite')
        for y in ys:
            index[cue].append([round(t, 4), round(len_(y) / SR, 4)])
            sprite += [y, np.zeros(int(GAP * SR), np.float32)]
            t += len_(y) / SR + GAP
        print(f'{cue}: {len(tks)} take(s)')
    for a, b in ALIAS.items(): index[a] = index[b]
    x = np.concatenate(sprite)
    subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '3',
                    os.path.join(OUT, 'sfx.ogg')], input=x.astype(np.float32).tobytes(), check=True)
    json.dump(index, open(os.path.join(OUT, 'sfx.json'), 'w'), separators=(',', ':'))
    print(f'sfx.ogg: {t:.1f} s, {os.path.getsize(os.path.join(OUT, "sfx.ogg")) // 1024} KB')


if 'nobeds' not in sys.argv[3:4]: beds()
if len(sys.argv) < 4 or sys.argv[3] == 'nobeds': main()
