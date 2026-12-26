"""The talents' pictures, class by class (src/engine/talentTrees.ts): a row is a shape from extras.py in
the colours of what it's about. One that betters an ability wears that ability's own icon (src/ui/talentIcons.ts), the
first in its class to; every other is here. `=name` is an ability's picture, for a talent that's all but that ability."""
from extras import *
from extras import _bloodfall, _figure, _hide, _row, _tidetotem, _totem, _twofires


ICE = stuff('#7ab0d8', .8, 24, 'ice', dark='#143050'); GREENSKIN = stuff('#6a8a50', .4, 14); PALE = stuff('#7a6a90', .4, 14); VIOLET = stuff('#b080d0', .4, 14); PELT = stuff('#8a6038', .2, 14, 'fur', dark='#2a180c'); EMBER = stuff('#b04018', .5, 16, 'brush', dark='#2a0804')

L = lambda f, *a, **k: (lambda: f(*a, **k))
TALENTS = {
    'knight': dict(
        deepWounds=L(wound, 'red', 'gutgore_ripper', 1.3), twohandedWeaponSpecialization=L(poised, 'gold', 'arced_war_axe', 1.5, (.18, -.24)), impale=L(wound, 'red', 'relentless_edge', 1.7, (.3, -.34)),
        sweepingStrikes=L(slashes, 'fire', '#ff7a18'), cruelty=L(hit, 'red', 'havocs_call', 1.45), unbridledWrath=L(blaze, 'fire'), dualWieldSpecialization=L(crossed, 'fire', 'arced_war_axe', 'moonsteel_broadsword', 1.4),
        enrage=L(rage, 'red'), flurry=L(fan, 'fire', 'moonsteel_broadsword'), bloodthirst=L(wound, 'red', 'gorehowl', 1.55, (.24, -.3)), shieldSpecialization=L(shield, 'steel'), toughness=L(chestplate, 'steel'),
        lastStand=L(helmheart, 'gold'), improvedRevenge=L(crossed, 'red', 'viskag', 'vigil_mace', 1.35), improvedDefensiveStance=L(shield, 'gold', 'highguard_heater'),
        onehandedWeaponSpecialization=L(poised, 'steel', 'silverwrought_champion', 1.4), shockwave=L(ring, 'earth', 'volcanic_hammer'),
    ),
    'archer': dict(
        enduranceTraining=L(beast, 'green', 'wolf', 1.15), unleashedFury=L(beast, 'red', 'wolf', 1.15, tint='#a02818', tk=.5), ferocity=lambda: jawsof('red'), spiritBond=L(ghostly, 'green', _figure, .98, (0, -.02)),
        frenzy=L(slashes, 'red', '#ff3418'), efficiency=L(strike, 'green'), lethalShots=L(target, 'red'), mortalShots=L(arrows, 'red', 1, True), rangedWeaponSpecialization=L(arrows, 'gold'), trueshotAura=L(arrows, 'storm', 2),
        survivalist=L(beast, 'green', 'bear', 1.15, flames=False), deterrence=L(crossed, 'gold', 'merc_sword', 'moonsteel_broadsword'), surefooted=L(stride, 'gold'), counterattack=L(hit, 'storm', 'merc_sword', 1.4),
        lightningReflexes=L(bolts, 'storm'),
    ),
    'mage': dict(
        arcaneConcentration=L(mind, 'arcane', '#a070c0'), prismaticCloak=L(ghostly, 'arcane', _figure, .98, (0, -.02)), arcaneMeditation=L(mind, 'frost', '#7090b8'), arcaneMind=L(orb, 'arcane', 1),
        netherwindPresence=L(vortex, 'storm'), arcanePower=L(rage, 'arcane', VIOLET, GOLD), ignite=L(ghostly, 'red', drift=(-.2, .5)), masterOfElements=lambda: _twofires(), criticalMass=L(orb, 'fire'), blastWave=L(vortex, 'fire'),
        firePower=L(blaze, 'fire'), hotStreak='=pyroblast', iceShards=L(crystals, 'frost'), frostbite=L(palm, 'frost', ICE), shatter=L(crystals, 'frost', True), iceBlock=L(chestplate, 'frost', ICE),
        iceBarrier=L(shield, 'frost', 'highguard_heater', '#60c0ff'), fingersOfFrost=L(grasp, 'frost', '#90c0e0'),
    ),
    'rogue': dict(
        coldBlood=L(pulse, 'frost', '#5080c0'), malice=L(deathshead, 'red'), ruthlessness=L(crossed, 'red', 'gutgore_ripper', z=1.2), lethality=L(wound, 'red', 'gutgore_ripper', 1.3), findWeakness=L(target, 'red'), hungerForBlood=lambda: _bloodfall(),
        lightningReflexes=L(poised, 'gold', 'kingsfall'), riposte='=riposte', dualWieldSpecialization=L(crossed, 'gold', 'viskag', 'merc_sword', 1.3), swordSpecialization=L(poised, 'storm', 'viskag', 1.4),
        aggression=L(hit, 'fire', 'viskag'), adrenalineRush=L(blaze, 'gold'), camouflage=L(stride, 'shadow'), serratedBlades=L(wound, 'red', 'claw_chromaggus', 1.4), preparation=L(orb, 'shadow'), dirtyDeeds=L(deathshead, 'shadow'),
        deadliness=L(poised, 'red', 'scalpel'), shadowDance=L(fan, 'shadow', 'kingsfall'),
    ),
    'priest': dict(
        twinDisciplines=L(crossed, 'gold', 'mana_wand', z=1.2), improvedPowerWordShield='=pwshield', innerFocus=L(beacon, 'frost'), meditation=L(mind, 'frost', '#7090b8'), mentalAgility=L(vortex, 'gold'),
        forceOfWill=L(ward, 'gold'), divineFury=L(blaze, 'fire'), inspiration=L(chestplate, 'gold'), searingLight=L(rain, 'gold'), spiritOfRedemption=L(wings, 'frost', '#e0ecf8', '#5080b0'), spiritualHealing=L(tide, 'gold'),
        surgeOfLight=L(bolts, 'gold', '#ffd050'), spiritTap=L(ghostly, 'shadow'), shadowWeaving='=weaving', shadowPower=L(deathshead, 'shadow', '#7a5a98', '#ff80ff'), vampiricEmbrace=L(pulse, 'shadow', '#7a1450'),
        darkness=L(orb, 'shadow'), shadowform=L(ghostly, 'shadow', _figure, .98, (0, -.02)),
    ),
    'warlock': dict(
        siphonLife=L(pulse, 'fel', '#7a1420'), shadowEmbrace=L(grasp, 'shadow'), shadowMastery=L(orb, 'shadow', 3), pandemic=L(ghostly, 'rot', drift=(.5, -.4)), demonicEmbrace=L(grasp, 'fel'),
        felDomination=L(rage, 'fel', GREENSKIN), masterSummoner=L(ring, 'fel'), unholyPower=L(blaze, 'fel'), demonicResilience=L(ward, 'fel'), demonicTactics=L(claws, 'fel'), metamorphosis=lambda: demonform('fel'),
        cataclysm=L(vortex, 'fire'), bane=L(beacon, 'shadow'), ruin=L(deathshead, 'fire', '#3a2018', '#ffb030'), emberstorm=L(ghostly, 'fire', drift=(.1, .5)), conflagrate=lambda: _twofires(),
    ),
    'paladin': dict(
        divineStrength=L(rage, 'gold', SKIN, GOLD), illumination=L(beacon, 'gold'), divineFavor=L(wings, 'gold', '#f0d080'), holyPower=L(blaze, 'gold'), holyShock=L(bolts, 'gold', '#ffd050'),
        redoubt=L(shield, 'gold', 'highguard_heater'), toughness=L(chestplate, 'gold'), ardentDefender=L(ward, 'fire', 'highguard_heater'), blessingOfSanctuary=L(ward, 'storm', 'vigil_heater'),
        onehandedWeaponSpecialization=L(poised, 'gold', 'silverwrought_champion', 1.4), holyShield=L(shield, 'fire', 'vigil_heater', '#ffc040'), benediction=L(palm, 'steel', cuff=GOLD), conviction=L(hit, 'gold', 'flarethorn', 1.4),
        crusade=L(poised, 'steel', 'grand_crusader', 1.45), twohandedWeaponSpecialization=L(poised, 'fire', 'dawnmaul', 1.5, (.2, -.28), 40), vengeance=L(wings, 'fire', '#f0a050', '#702008'),
    ),
    'shaman': dict(
        convection=L(vortex, 'storm'), elementalFocus=L(beacon, 'storm'), improvedFireTotems='=searing', callOfThunder=L(bolts, 'storm'), stormReach=L(palm, 'storm'), elementalFury=L(orb, 'fire', 6),
        lightningMastery=L(orb, 'storm', 1), lightningOverload=L(crystals, 'storm', True), ancestralKnowledge=L(ghostly, 'storm', _figure, .98, (0, -.02)),
        thunderingStrikes=L(hit, 'storm', 'infused_warmaul', 1.55, (.26, -.34), 40), improvedLightningShield=L(ward, 'storm', 'vigil_heater'), flurry=L(fan, 'storm', 'arced_war_axe', 1.3),
        elementalWeapons=L(hit, 'fire', 'volcanic_hammer', 1.4), weaponMastery=L(crossed, 'storm', 'arced_war_axe', 'infused_warmaul', 1.4), improvedHealingWave=L(tide, 'green'), ancestralHealing=L(leafed, 'green'),
        healingGrace=L(palm, 'green'), purification=L(tide, 'storm'), earthShield=L(shield, 'earth', 'highguard_heater', '#a07840'),
    ),
    'druid': dict(
        ferocity=lambda: jawsof('red'), primalFury=L(beast, 'fire', 'bear', 1.15), sharpenedClaws=L(claws, 'red'), predatoryInstincts=L(beast, 'green', 'tiger', 1.05, (0, 0), '#30284a', .65), omenOfClarity=L(beacon, 'green'),
        heartOfTheWild=L(pulse, 'green', '#a83018'), leaderOfThePack=L(beast, 'earth', 'lion', 1.1, (0, 0), flames=False), thickHide=L(pelt, 'gold'), infectedWounds=L(slashes, 'rot', '#b0d020'),
        protectorOfThePack=L(beast, 'gold', 'bear', 1.15, flames=False), kingOfTheJungle=L(beast, 'fire', 'lion', 1.1, (0, 0)), survivalInstincts=L(helmheart, 'green'), toothAndClaw=lambda: jawsof('gold'),
        pulverize=L(ring, 'earth'), giftOfNature=L(palm, 'gold', PELT, None), treeOfLife=L(wings, 'green', '#8ac850', '#1c4a10'),
    ),
    'dreadknight': dict(
        epidemic=L(orb, 'rot', 2), bladeBarrier=L(fan, 'red', 'runed_soulblade'), bladedArmor=L(chestplate, 'red', DARKSTEEL), twohandedWeaponSpecialization=L(poised, 'red', 'gorehowl', 1.5, (.2, -.26)), darkConviction=L(hit, 'red', 'runed_soulblade'),
        bloodyVengeance=L(rage, 'red', PALE, DARKSTEEL), abominationsMight=L(beast, 'rot', 'ghoul', 1.1, (0, 0), '#8a9a40', .5), improvedDeathStrike=L(wound, 'red', 'runed_soulblade', 1.45),
        willOfTheNecropolis=L(ward, 'red', 'vigil_heater'), dancingRuneWeapon=L(poised, 'arcane', 'runed_soulblade', 1.45), blackIce=L(crystals, 'shadow'), nervesOfColdSteel=L(crossed, 'frost', 'frostguard', z=1.2),
        killingMachine=L(hit, 'frost', 'lich_blade', 1.45), mercilessCombat=L(wound, 'frost', 'icefall', 1.45), howlingBlast=L(vortex, 'frost'), ravenousDead=L(beast, 'shadow', 'ghoul', 1.1, (0, 0)), necrosis=L(grasp, 'rot'),
        unholyBlight=L(rain, 'rot'), desolation=L(ring, 'rot'),
    ),
}


_ALL = {f'talents/{c}_{t}': (abilities.ICONS[f[1:]] if isinstance(f, str) else f) for c, ts in TALENTS.items() for t, f in ts.items()}
ICONS = {k: _row(i + 1, f) for i, (k, f) in enumerate(_ALL.items())}
