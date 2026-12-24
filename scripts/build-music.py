#!/usr/bin/env python3
"""Builds the zone music into public/sounds/music_<ground>[_N].ogg from CC0 tracks on OpenGameArt.

Steve (2026-12-17): music like WoW's, "very subtle and can sometimes be mistaken for just ambience". So every track
here is slow, soft and drum-free (strings, pads, piano, flute; picked by mood for each zone, and checked for steady
beats on spectrograms), and the game plays one now and then with long silences between (audio.ts, `setMusic`).

Sources: the zuujis-cc0 GitHub mirrors of OpenGameArt's CC0 music (github.com/zuujis-cc0/opengameart-music[-N]),
cloned into MIRROR as r-music[-N] (a blobless clone and `git checkout HEAD -- <path>` of the files below is enough).
Credits in public/sounds/CREDITS.md and on the Credits screen (main.ts).
Usage: python3 scripts/build-music.py MIRROR [key ...]   (keys: only those, the rest left as they are)
Each is cut to at most CAP seconds (fading out over the last FADE), levelled, and written as stereo Ogg Vorbis at
32 kHz, 40 kbps (soft pads don't need more).

Levels are for a phone (2026-12-24): its speaker plays next to nothing below about 300 Hz, so dark, low pieces levelled
as a whole came out silent (the old crypt drone 28 dB down). So each is measured above 300 Hz and brought to PHONE
there, its bass eased back (a low shelf) where it would otherwise boom on headphones past FULL.
"""
import re, subprocess, sys, os, glob
from concurrent.futures import ThreadPoolExecutor

MIRROR, ONLY = sys.argv[1], sys.argv[2:]
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'sounds')
CAP, FADE = 210, 12
PHONE, FULL = -23, -17  # LUFS: above 300 Hz, and at most as a whole

# ground[_N]: (file in the mirror, seconds to start at). Several to a ground play in turn, one at a time.
MUSIC = {
    # The city (Stormwind's calm strings): Wolfgang_'s At Home and Holizna's Quiet Village.
    'town': ('r-music-57/at-home-orchestral/cinematic-calm.wav', 0),
    'town_2': ('r-music-22/quiet-village-collection/quiet_village/Quiet Village/02 HoliznaCC0 - Quiet Village 3.ogg', 0),
    # Alderwood (Elwynn's open fields).
    'plains': ('r-music-60/springs-pastorales/spring_-_pastorale_iii_0.ogg', 0),  # Spring Spring (2026-12-24: Yoiyami's Sunset Plains was synth pads)
    'plains_2': ('r-music-46/among-mountains/relaxing_not_looped.wav', 0),  # 1khaled_khalil1
    'plains_3': ('r-music-60/springs-pastorales/spring_-_pastorale_ii_0.ogg', 0),  # Spring Spring
    # The Highbough Wilds (Ashenvale's old forest).
    'forest': ('r-music-40/shades-of-a-forest/shades_of_a_forest.flac', 0),  # Tsorthan Grove
    'forest_2': ('r-music-30/cathedral-in-the-forest-ambient-loop/forest_2_0.ogg', 0),  # congusbongus
    'forest_3': ('r-music/a-dreamy-forest/forest_1.wav', 0),  # Sen
    # Mistvale (Moonglade / Teldrassil: night elves).
    'moonwood': ('r-music-38/mists-in-the-elven-lands/08_mists_in_the_elven_lands.flac', 0),  # The Oracle
    'moonwood_2': ('r-music-6/moonlit-lullaby-for-the-lost/moonlit_lullaby_for_the_lost.flac', 0),  # Tsorthan Grove
    'moonwood_3': ('r-music-52/moonlit-clouds/moonlit_clouds.wav', 0),  # Tsorthan Grove
    'cave': ('r-music-32/crystal-caverns/refraction.flac', 0),  # Tsorthan Grove
    'cave_2': ('r-music-29/ancient-caverns-horror-ambient-loop/caverns_0.ogg', 0),  # congusbongus
    'crypt': ('r-music-29/ambience-of-a-fallen-age/ruins_of_an_ancient_culture_.wav', 0),  # Umplix
    'crypt_2': ('r-music-16/eyes-in-the-shadows/eyes_in_the_shadows.flac', 0),  # Tsorthan Grove
    # Duskpine Forest (Duskwood / Silverpine).
    'haunted': ('r-music-55/the-forest-of-no-memory/the_forest_of_no_memory.wav', 0),  # Tsorthan Grove
    'haunted_2': ('r-music-50/haunted-memories/haunted_memories.wav', 0),  # Umplix
    'haunted_3': ('r-music-5/lanterns-in-the-hollowed-forest/lanterns_in_the_hollowed_forest.flac', 0),  # Tsorthan Grove
    'swamp': ('r-music-29/ambience-of-a-fallen-age/a_forgotten_world.wav', 0),  # Umplix
    'swamp_2': ('r-music-22/pale-season/pale_season.flac', 0),  # Tsorthan Grove
    'desert': ('r-music-42/the-ancient-legend/the_ancient_legend_0.wav', 0),  # vitalezzz (2026-12-24: for Tozan's Telos, one more of his MIDI-ish pieces)
    'desert_2': ('r-music-37/lost-in-the-desert/lost_in_the_desert.mp3', 0),  # Eldritch Grim
    # Dun Khaldar (Dun Morogh's snow).
    'snow': ('r-music-37/mevalian-winter/mevalian_winter.flac', 0),  # Tsorthan Grove
    'snow_2': ('r-music-51/kingdom-of-icereach/kingdom_of_icereach.mp3', 0),  # Tsorthan Grove
    'snow_3': ('r-music-24/sleep-snow/sleep_snow.flac', 0),  # Tsorthan Grove
    # The Ashen Steppes (Burning Steppes).
    'peaks': ('r-music-32/dark-ambient-drone/dark_ambient_drone.flac', 0),  # Tsorthan Grove
    'peaks_2': ('r-music-29/ambience-of-a-fallen-age/the_abyss.wav', 0),  # Umplix
    # The Thornmaw jungle (Stranglethorn): slow, mysterious and drum-free (Steve 2026-12-21: Tozan's Jungle Sway and
    # Kothari Forest Glade were "too modern").
    'jungle': ('r-music-42/tell-us-green-man/09_tell_us_green_man.flac', 0),  # The Oracle
    'jungle_2': ('r-music-38/mysterious-winds/mysteriouswinds.mp3', 0),  # A_Thor
    # Emberfern Crater (Un'Goro): slow, hushed temple pieces for a lost primeval bowl (Steve 2026-12-21: the jungle's
    # Tozan pair it borrowed sounded "too modern"; he wants it "a bit mysterious").
    'crater': ('r-music-54/somber-temple/somber_temple_-_meditative.flac', 0),  # Tsorthan Grove
    'crater_2': ('r-music-55/temple-of-harmony/temple_of_harmony.flac', 0),  # Tsorthan Grove
    'crater_3': ('r-music-18/hidden-temple/hidden_temple_0.wav', 0),  # Eldritch Grim
    'cove': ('r-music-53/shores-of-imagination/high_tide_0.flac', 0),  # Tsorthan Grove
    'cove_2': ('r-music-20/merchants-and-sea-salt/merchants_and_sea_salt.wav', 0),  # NBJDLukasAbsolute
    'canyons': ('r-music-29/ambientloading-screen-game-music-pack/monoliths.mp3', 0),  # SpringySpringo
    'canyons_2': ('r-music-67/unexplored-short-ver-orchestra-music/Unexplored short ver.mp3', 0),  # TAD
    # The Verdant Fells (the Hinterlands): tranquil woodwinds and strings (Steve 2026-12-20: the old pair sounded synthy).
    'hinterlands': ('r-music-60/springs-pastorales/spring_-_pastorale_iv_0.ogg', 0),  # Spring Spring
    'hinterlands_2': ('r-music-60/springs-pastorales/spring_-_pastorale_i_0.ogg', 0),  # Spring Spring
    # The Jadeblight Weald (Felwood).
    'felwood': ('r-music-44/the-winged-forest/the_winged_forest.mp3', 0),  # Tsorthan Grove
    'felwood_2': ('r-music-29/ambientloading-screen-game-music-pack/caller_0.mp3', 0),  # SpringySpringo
    # The Plaguelands: a ruined country, bleak and quiet.
    'plague': ('r-music-77/village-ruins/Village Ruins - isaiah658.ogg', 0),  # isaiah658
    'plague_2': ('r-music-66/the-plague/The Plague.Wav', 0),  # Indieteur
    # The Barrens and their like: dry, empty grassland.
    'barrens': ('r-music-45/wastelands/wastelands.flac', 0),  # Tsorthan Grove
    'barrens_2': ('r-music-80/lost-in-the-meadows/lost in the meadows_0.flac', 0),  # HaelDB
    # Outland's broken lands and the arcane halls.
    'nether': ('r-music-16/endless-void/endless_void.flac', 0),  # Tsorthan Grove
    'nether_2': ('r-music-4/forbidden-space/forbidden_space_v2.wav', 0),  # SkyleTheFrench
    # Dungeons and raids, by who built them (SOUNDSCAPE in src/ui/soundscape.ts says which plays where).
    'scarlet': ('r-music-63/chant/chant_0.ogg', 0),  # christislord
    'scarlet_2': ('r-music-47/cathedral-0/cathedral.wav', 0),  # Umplix
    'scourge': ('r-music-32/dark-ambient-drone-2/dark_ambient_drone_2.flac', 0),  # Tsorthan Grove
    'scourge_2': ('r-music-80/evil-temple-ambiance-loop/evil_temple.ogg', 0),  # HaelDB
    'blackrock': ('r-music-80/dark-shrine-loop/qubodup-yd-DarkShrineLoop-OpenGameArt.flac', 0),  # qubodup
    'blackrock_2': ('r-music-32/dark-ambient-drone/dark_ambient_drone.flac', 170),  # Tsorthan Grove
    'titan': ('r-music-55/the-chamber-of-celestial-peace/the_chamber_of_celestial_peace.flac', 0),  # Tsorthan Grove
    'titan_2': ('r-music-46/ancient-temple-1/ancient_temple.wav', 0),  # Umplix
    'elven': ('r-music-2/beyond-the-frozen-veil/synth-thetic_-_beyond_the_frozen_veil_-_cc0/Beyond the Frozen Veil.flac', 0),  # Synth-thetic
    'elven_2': ('r-music-55/the-seeing-pool/the_seeing_pool_no_sfx.wav', 0),  # Umplix
    'sunk': ('r-music-5/iridescent-deep/iridescent_deep_flac/Iridescent Deep (Alternate).flac', 0),  # Tsorthan Grove
    'sunk_2': ('r-music-16/eyes-of-the-ocean/eyes_of_the_ocean.flac', 0),  # Tsorthan Grove
    'tinker': ('r-music-80/factory-ambiance/Factory.ogg', 0),  # yd
    'tinker_2': ('r-music-32/crystal-caverns/gem.flac', 0),  # Tsorthan Grove
    'keep': ('r-music-48/dark-castle-part-i/dark_castle_-_part1.wav', 0),  # Umplix
    'keep_2': ('r-music-67/within-the-abandoned-castle/within the abandoned castle V2_0.ogg', 0),  # Spring Spring
}



def level(src, start, length, af):
    """How loud it is (LUFS), as a whole and above 300 Hz."""
    out = []
    for hp in ('', 'highpass=f=300,highpass=f=300,'):
        err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-ss', str(start), '-t', f'{length:.2f}', '-i', src, '-af', af + hp + 'ebur128', '-f', 'null', '-'],
                             capture_output=True, text=True).stderr
        out.append(float(re.findall(r'I:\s+(-?[\d.]+) LUFS', err)[-1]))
    return out


def build(k):
    f, start = MUSIC[k]
    src = os.path.join(MIRROR, f)
    dur = float(subprocess.run(['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                               capture_output=True, text=True).stdout) - start
    length = min(dur, CAP)
    fade = f'afade=t=in:d=4,afade=t=out:st={length - FADE:.2f}:d={FADE}' if dur > CAP else 'afade=t=in:d=2,areverse,afade=t=in:d=3,areverse'
    for shelf in (0, 6, 12, 18):  # (dB off the bass, as little as gets it heard on a phone)
        af = f'bass=g=-{shelf}:f=220:w=0.7,' if shelf else ''
        full, phone = level(src, start, length, af)
        gain = min(PHONE - phone, FULL - full)
        if phone + gain > PHONE - 2: break
    subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-ss', str(start), '-t', f'{length:.2f}', '-i', src, '-ac', '2',
                    '-af', f'{af}{fade},volume={gain:.2f}dB,alimiter=limit=0.8:level=0', '-ar', '32000', '-c:a', 'libvorbis', '-b:a', '40k',
                    os.path.join(OUT, f'music_{k}.ogg')], check=True)
    return f'music {k} {length:.0f}s, bass -{shelf} dB, {gain:+.1f} dB: {full + gain:.1f} LUFS, {phone + gain:.1f} on a phone'


if not ONLY:
    for old in glob.glob(os.path.join(OUT, 'music_*.ogg')): os.remove(old)
with ThreadPoolExecutor(4) as pool:
    for line in pool.map(build, ONLY or MUSIC): print(line, flush=True)
