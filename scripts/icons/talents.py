"""The talents' pictures, class by class and tree by tree (src/engine/talentTrees.ts): a row is a shape from extras.py in
the colours of what it's about. One that betters an ability wears that ability's own icon (src/ui/talentIcons.ts), the
first in its class to; every other is here. `=name` is an ability's picture, for a talent that's all but that ability."""
from extras import *
from extras import _bloodfall, _figure, _hide, _row, _tidetotem, _totem, _twofires


ICE = stuff('#7ab0d8', .8, 24, 'ice', dark='#143050'); GREENSKIN = stuff('#6a8a50', .4, 14); PALE = stuff('#7a6a90', .4, 14); VIOLET = stuff('#b080d0', .4, 14); PELT = stuff('#8a6038', .2, 14, 'fur', dark='#2a180c'); EMBER = stuff('#b04018', .5, 16, 'brush', dark='#2a0804')

L = lambda f, *a, **k: (lambda: f(*a, **k))
TALENTS = {
    'knight': dict(
        # Arms
        deflection=L(crossed, 'storm', 'moonsteel_broadsword'), tacticalMastery=L(mind, 'red', '#b87848'), angerManagement=L(vortex, 'red'), deepWounds=L(wound, 'red', 'gutgore_ripper', 1.3), twohandedWeaponSpecialization=L(poised, 'gold', 'arced_war_axe', 1.5, (.18, -.24)),
        impale=L(wound, 'red', 'relentless_edge', 1.7, (.3, -.34)), poleaxeSpecialization=L(hit, 'steel', 'dark_edge', 1.55, (.2, -.26)), sweepingStrikes=L(slashes, 'fire', '#ff7a18'), maceSpecialization=L(poised, 'earth', 'vigil_mace', 1.4), swordSpecialization=L(poised, 'storm', 'viskag', 1.4),
        bloodFrenzy=lambda: _bloodfall(), endlessRage=L(blaze, 'red', 1.3),
        # Fury
        boomingVoice=L(beast, 'gold', 'lion', 1.1, (0, 0)), cruelty=L(hit, 'red', 'havocs_call', 1.45), armoredToTheTeeth=L(jaws, 'steel'), unbridledWrath=L(blaze, 'fire'), piercingHowl=L(beast, 'red', 'wolf', 1.15, tint='#a02818'), bloodCraze=L(pulse, 'red'), commandingPresence=L(wings, 'gold'),
        dualWieldSpecialization=L(crossed, 'fire', 'arced_war_axe', 'moonsteel_broadsword', 1.4), improvedExecute='=execute_sword', enrage=L(rage, 'red'), precision=L(target, 'gold'), deathWish=L(deathshead, 'red'), improvedIntercept=L(stride, 'red'), improvedBerserkerRage=L(rage, 'fire', EMBER),
        flurry=L(fan, 'fire', 'moonsteel_broadsword'), bloodthirst=L(wound, 'red', 'gorehowl', 1.55, (.24, -.3)), rampage=L(slashes, 'red', '#ff3418'),
        # Protection
        shieldSpecialization=L(shield, 'steel'), anticipation=L(stride, 'steel'), improvedBloodrage=L(vortex, 'fire', 4), toughness=L(chestplate, 'steel'), ironWill=L(mind, 'steel', '#a08870'), lastStand=L(helmheart, 'gold'), improvedShieldBlock=L(ward, 'steel', 'vigil_heater'),
        improvedRevenge=L(crossed, 'red', 'viskag', 'vigil_mace', 1.35), defiance=L(rage, 'gold', SKIN, STEEL), improvedSunderArmor=L(hit, 'earth', 'blackrock_mace', 1.45), vitality=L(pulse, 'gold', '#c03020'), improvedDefensiveStance=L(shield, 'gold', 'highguard_heater'),
        focusedRage=L(orb, 'red', 3), concussionBlow='=concussionblow', improvedShieldBash=L(shield, 'fire', 'vigil_heater', '#ff8030'), onehandedWeaponSpecialization=L(poised, 'steel', 'silverwrought_champion', 1.4), incite=L(rage, 'steel', STEEL, DARKSTEEL), shieldSlam=L(shield, 'red', 'vigil_heater', '#ff4020'), shockwave=L(ring, 'earth', 'volcanic_hammer')),
    'archer': dict(
        # Beast Mastery
        improvedAspectOfTheHawk=L(wings, 'gold', '#d8a860', '#5a2c0c'), enduranceTraining=L(beast, 'green', 'wolf', 1.15), focusedFire=L(arrows, 'fire', 2), improvedAspectOfTheMonkey=L(palm, 'green', PELT, None), thickHide=L(pelt, 'gold'), pathfinding=L(stride, 'green'), bestialSwiftness=L(beast, 'gold', 'tiger', 1.05, (0, 0), flames=False),
        unleashedFury=L(beast, 'red', 'wolf', 1.15, tint='#a02818', tk=.5), improvedMendPet=L(palm, 'green'), ferocity=lambda: jawsof('red'), spiritBond=L(ghostly, 'green', _figure, .98, (0, -.02)), bestialDiscipline=L(beast, 'earth', 'bear', 1.15, flames=False), frenzy=L(slashes, 'red', '#ff3418'),
        serpentsSwiftness=L(beast, 'green', 'raptor', 1.12), theBeastWithin=L(beast, 'red', 'bear', 1.15, tint='#8a1810', tk=.55),
        # Marksmanship
        efficiency=L(strike, 'green'), improvedHuntersMark='=mark', lethalShots=L(target, 'red'), hawkEye=L(target, 'gold'), mortalShots=L(arrows, 'red', 1, True), scatterShot='=scatter', carefulAim=L(target, 'storm'), rangedWeaponSpecialization=L(arrows, 'gold'), trueshotAura=L(arrows, 'storm', 2), piercingShots=L(arrows, 'red', 3, True),
        # Survival
        monsterSlaying=L(deathshead, 'green'), humanoidSlaying=L(deathshead, 'gold'), deflection=L(crossed, 'storm', 'merc_sword'), entrapment=L(web, 'green'), improvedWingClip=L(wings, 'frost', '#a0c8e0', '#204868'), survivalist=L(beast, 'green', 'bear', 1.15, flames=False), deterrence=L(crossed, 'gold', 'merc_sword', 'moonsteel_broadsword'),
        trapMastery=L(jaws, 'frost'), surefooted=L(stride, 'gold'), improvedFeignDeath=L(ghostly, 'shadow'), killerInstinct=L(claws, 'red'), counterattack=L(hit, 'storm', 'merc_sword', 1.4), exposeWeakness=L(wound, 'red', 'claw_chromaggus', 1.4), lightningReflexes=L(bolts, 'storm')),
    'mage': dict(
        # Arcane
        arcaneSubtlety=L(palm, 'arcane', VIOLET, None), arcaneFocus=L(beacon, 'arcane'), wandSpecialization=L(poised, 'arcane', 'mana_wand', 1.3), magicAbsorption=L(vortex, 'arcane'), arcaneConcentration=L(mind, 'arcane', '#a070c0'), magicAttunement=L(ward, 'arcane'), arcaneFortitude=L(chestplate, 'arcane', DARKSTEEL),
        prismaticCloak=L(ghostly, 'arcane', _figure, .98, (0, -.02)), arcaneMeditation=L(mind, 'frost', '#7090b8'), arcaneMind=L(orb, 'arcane', 1), arcaneInstability=L(orb, 'pink', 4), netherwindPresence=L(vortex, 'storm'), arcanePower=L(rage, 'arcane', VIOLET, GOLD), missileBarrage=L(rain, 'arcane'),
        # Fire
        worldInFlames=L(rain, 'fire'), impact=L(ring, 'fire'), ignite=L(ghostly, 'red', drift=(-.2, .5)), flameThrowing=L(palm, 'fire', EMBER), improvedFireBlast='=fireblast', incineration=L(blaze, 'red'), moltenShields=L(ward, 'fire', 'vigil_heater'), playingWithFire=L(rage, 'fire', EMBER), burningSoul=L(ghostly, 'fire', drift=(.1, .5)),
        improvedFireWard=L(shield, 'fire', 'highguard_heater', '#ff7020'), masterOfElements=lambda: _twofires(), criticalMass=L(orb, 'fire'), blastWave=L(vortex, 'fire'), firePower=L(blaze, 'fire'), combustion=L(beacon, 'fire'), hotStreak='=pyroblast',
        # Frost
        frostWarding=L(ward, 'frost'), elementalPrecision=L(target, 'frost'), iceShards=L(crystals, 'frost'), frostbite=L(palm, 'frost', ICE), permafrost=L(ring, 'frost'), coldSnap=L(vortex, 'frost'), frostChanneling=L(rage, 'frost', ICE, STEEL), shatter=L(crystals, 'frost', True),
        iceBlock=L(chestplate, 'frost', ICE), frozenCore=L(orb, 'frost', 2), arcticWinds=L(wings, 'frost', '#c0e0f8', '#3070a8'), wintersChill=L(deathshead, 'frost', '#a0c0d8', '#60d0ff'), iceBarrier=L(shield, 'frost', 'highguard_heater', '#60c0ff'), fingersOfFrost=L(grasp, 'frost', '#90c0e0')),
    'rogue': dict(
        # Assassination
        remorselessAttacks=L(hit, 'red', 'deadly_kris'), malice=L(deathshead, 'red'), ruthlessness=L(crossed, 'red', 'gutgore_ripper', z=1.2), murder=L(wound, 'red', 'kingsfall', 1.3), relentlessStrikes=L(fan, 'red', 'kingsfall'), lethality=L(wound, 'red', 'gutgore_ripper', 1.3), improvedPoisons=L(hit, 'rot', 'toxic_revenger', 1.4),
        sealFate=L(poised, 'red', 'kingsfall'), findWeakness=L(target, 'red'), vigor=L(rage, 'gold'), hungerForBlood=lambda: _bloodfall(),
        # Combat
        improvedSinisterStrike='=sinister', lightningReflexes=L(poised, 'gold', 'kingsfall'), deflection=L(crossed, 'storm', 'scalpel', z=1.2), precision=L(target, 'gold'), endurance=L(chestplate, 'gold', LEATHER), riposte='=riposte', improvedSprint=L(stride, 'gold'), closeQuartersCombat=L(rage, 'steel', SKIN, STEEL),
        dualWieldSpecialization=L(crossed, 'gold', 'viskag', 'merc_sword', 1.3), maceSpecialization=L(poised, 'earth', 'vigil_mace', 1.4), swordSpecialization=L(poised, 'storm', 'viskag', 1.4), weaponExpertise=L(fan, 'gold', 'shard_virtuous'), aggression=L(hit, 'fire', 'viskag'), savageCombat=L(slashes, 'red', '#ff3418'),
        adrenalineRush=L(blaze, 'gold'), preyOnTheWeak=lambda: jawsof('red'),
        # Subtlety
        masterOfDeception=L(ghostly, 'shadow', _figure, .98, (0, -.02)), opportunity=L(hit, 'shadow', 'deadly_kris'), sleightOfHand=L(palm, 'gold'), elusiveness=L(vortex, 'shadow'), camouflage=L(stride, 'shadow'), initiative=L(poised, 'shadow', 'gutgore_ripper', 1.3), ghostlyStrike=L(ghostly, 'frost'),
        improvedAmbush='=ambush', setup=L(crossed, 'shadow', 'deadly_kris', 'scalpel', 1.2), quickRecovery=L(pulse, 'green'), serratedBlades=L(wound, 'red', 'claw_chromaggus', 1.4), heightenedSenses=L(mind, 'shadow', '#80608a'), preparation=L(orb, 'shadow'), dirtyDeeds=L(deathshead, 'shadow'), hemorrhage=L(wound, 'red', 'deadly_kris', 1.3),
        deadliness=L(poised, 'red', 'scalpel'), premeditation=L(beacon, 'shadow'), shadowDance=L(fan, 'shadow', 'kingsfall')),
    'priest': dict(
        # Discipline
        unbreakableWill=L(mind, 'gold'), wandSpecialization=L(poised, 'gold', 'mana_wand', 1.3), twinDisciplines=L(crossed, 'gold', 'mana_wand', z=1.2), improvedPowerWordFortitude=L(palm, 'gold', cuff=GOLD), improvedPowerWordShield='=pwshield', martyrdom=L(helmheart, 'gold'), innerFocus=L(beacon, 'frost'),
        meditation=L(mind, 'frost', '#7090b8'), improvedInnerFire=L(blaze, 'gold'), mentalAgility=L(vortex, 'gold'), mentalStrength=L(orb, 'gold', 2), divineSpirit=L(ghostly, 'gold', _figure, .98, (0, -.02)), forceOfWill=L(ward, 'gold'),
        # Holy
        healingFocus=L(palm, 'green', cuff=GOLD), improvedRenew=L(leafed, 'gold'), holySpecialization=L(beacon, 'gold'), divineFury=L(blaze, 'fire'), spellWarding=L(ward, 'storm'), blessedRecovery=L(pulse, 'gold', '#c03020'), inspiration=L(chestplate, 'gold'), holyReach=L(wings, 'gold', '#f0d080'), searingLight=L(rain, 'gold'),
        divineProvidence=L(orb, 'gold', 5), spiritOfRedemption=L(wings, 'frost', '#e0ecf8', '#5080b0'), spiritualGuidance=L(rage, 'gold', SKIN, GOLD), spiritualHealing=L(tide, 'gold'), lightwell=L(ring, 'gold'), surgeOfLight=L(bolts, 'gold', '#ffd050'),
        # Shadow
        spiritTap=L(ghostly, 'shadow'), blackout=L(mind, 'shadow', '#80608a'), shadowAffinity=L(palm, 'shadow', PALE), shadowFocus=L(beacon, 'shadow'), shadowResilience=L(ward, 'shadow'), focusedMind=L(orb, 'pink', 1), shadowWeaving='=weaving', shadowPower=L(deathshead, 'shadow', '#7a5a98', '#ff80ff'),
        vampiricEmbrace=L(pulse, 'shadow', '#7a1450'), improvedVampiricEmbrace=L(pulse, 'red', '#5a1040'), darkness=L(orb, 'shadow'), shadowform=L(ghostly, 'shadow', _figure, .98, (0, -.02)), vampiricTouch=L(grasp, 'shadow')),
    'warlock': dict(
        # Affliction
        suppression=L(bound, 'shadow'), improvedCurseOfWeakness=L(deathshead, 'rot', eyes='#d0f040'), improvedDrainSoul='=drainsoul', felConcentration=L(mind, 'fel', '#6a8a50'), amplifyCurse=L(deathshead, 'shadow', '#7a5a98', '#ff80ff'), empoweredCorruption=L(orb, 'rot', 3), curseOfExhaustion=L(grasp, 'rot'),
        siphonLife=L(pulse, 'fel', '#7a1420'), shadowEmbrace=L(grasp, 'shadow'), shadowMastery=L(orb, 'shadow', 3), darkPact=L(palm, 'shadow', PALE), pandemic=L(ghostly, 'rot', drift=(.5, -.4)),
        # Demonology
        improvedHealthstone=L(crystals, 'fel'), improvedImp=L(imp, 'red'), demonicEmbrace=L(grasp, 'fel'), improvedHealthFunnel=L(vortex, 'fel'), improvedVoidwalker=L(beast, 'shadow', 'voidwalker', 1.1), felIntellect=L(orb, 'fel', 2), improvedSayaad=L(beast, 'pink', 'succubus', 1.15, flames=False), felDomination=L(rage, 'fel', GREENSKIN),
        felStamina=L(beast, 'fel', 'felhound', 1.1), masterSummoner=L(ring, 'fel'), unholyPower=L(blaze, 'fel'), demonicResilience=L(ward, 'fel'), demonicSacrifice=L(deathshead, 'fel', eyes='#c0ff40'), improvedFirestone=L(orb, 'fire', 7), masterDemonologist=lambda: demonform('shadow'), demonicTactics=L(claws, 'fel'),
        soulLink=L(bound, 'fel', heart(stuff('#5a8a20', .8, 18, 'brush'))), metamorphosis=lambda: demonform('fel'),
        # Destruction
        cataclysm=L(vortex, 'fire'), bane=L(beacon, 'shadow'), aftermath=L(ring, 'fire'), improvedFirebolt=L(imp, 'fire'), devastation=L(orb, 'fire', 2), shadowburn='=shadowburn', destructiveReach=L(rain, 'fire'), moltenSkin=L(chestplate, 'fire', EMBER), pyroclasm=L(blaze, 'fire'),
        ruin=L(deathshead, 'fire', '#3a2018', '#ffb030'), emberstorm=L(ghostly, 'fire', drift=(.1, .5)), conflagrate=lambda: _twofires()),
    'paladin': dict(
        # Holy
        divineStrength=L(rage, 'gold', SKIN, GOLD), divineIntellect=L(mind, 'gold', '#d09048'), improvedSealOfRighteousness=L(ring, 'gold', 'vigil_mace'), healingLight=L(palm, 'gold', cuff=GOLD), improvedLayOnHands=L(helmheart, 'gold'), unyieldingFaith=L(ward, 'gold'), illumination=L(beacon, 'gold'),
        improvedBlessingOfWisdom=L(orb, 'gold', 4), divineFavor=L(wings, 'gold', '#f0d080'), holyPower=L(blaze, 'gold'), holyShock=L(bolts, 'gold', '#ffd050'), infusionOfLight=L(vortex, 'gold'),
        # Protection
        improvedDevotionAura=L(wings, 'gold', core=cuirass()), redoubt=L(shield, 'gold', 'highguard_heater'), precision=L(target, 'gold'), toughness=L(chestplate, 'gold'), blessingOfKings=L(beast, 'gold', 'lion', 1.1, (0, 0), flames=False), improvedRighteousFury=L(rage, 'fire', SKIN, STEEL), shieldSpecialization=L(shield, 'steel'),
        anticipation=L(stride, 'gold'), improvedHammerOfJustice=L(poised, 'storm', 'vigil_mace', 1.45), improvedConcentrationAura=L(mind, 'storm'), ardentDefender=L(ward, 'fire', 'highguard_heater'), blessingOfSanctuary=L(ward, 'storm', 'vigil_heater'), onehandedWeaponSpecialization=L(poised, 'gold', 'silverwrought_champion', 1.4),
        combatExpertise=L(crossed, 'steel', 'silverwrought_champion', 'vigil_mace', 1.35), holyShield=L(shield, 'fire', 'vigil_heater', '#ffc040'), hammerOfTheRighteous=L(hit, 'gold', 'vigil_mace', 1.4),
        # Retribution
        improvedBlessingOfMight=L(rage, 'steel', STEEL, GOLD), benediction=L(palm, 'steel', cuff=GOLD), improvedJudgement='=judgement', improvedSealOfTheCrusader='=crusader', deflection=L(crossed, 'storm', 'grand_crusader', z=1.35), vindication=L(hit, 'steel', 'grand_crusader', 1.45), conviction=L(hit, 'gold', 'flarethorn', 1.4),
        pursuitOfJustice=L(stride, 'steel'), eyeForAnEye=L(crossed, 'fire', 'flarethorn', z=1.3), crusade=L(poised, 'steel', 'grand_crusader', 1.45), twohandedWeaponSpecialization=L(poised, 'fire', 'dawnmaul', 1.5, (.2, -.28), 40), sanctityAura=L(ring, 'gold'), vengeance=L(wings, 'fire', '#f0a050', '#702008')),
    'shaman': dict(
        # Elemental
        convection=L(vortex, 'storm'), elementalWarding=L(ward, 'storm'), elementalFocus=L(beacon, 'storm'), improvedFireTotems='=searing', eyeOfTheStorm=L(vortex, 'steel', 4), earthsGrasp=L(palm, 'earth', STONE, None), callOfThunder=L(bolts, 'storm'), elementalDevastation=lambda: _twofires(), stormReach=L(palm, 'storm'), elementalFury=L(orb, 'fire', 6), lightningMastery=L(orb, 'storm', 1),
        lightningOverload=L(crystals, 'storm', True),
        # Enhancement
        ancestralKnowledge=L(ghostly, 'storm', _figure, .98, (0, -.02)), shieldSpecialization=L(shield, 'storm'), guardianTotems=lambda: _totemed('earth', '#8a6a40', '#ffd890'), thunderingStrikes=L(hit, 'storm', 'infused_warmaul', 1.55, (.26, -.34), 40), improvedGhostWolf=lambda: _ghostwolf(), improvedLightningShield=L(ward, 'storm', 'vigil_heater'),
        enhancingTotems=lambda: _totemed('green', '#4a7a30', '#b0ffa0'), spiritWeapons=L(poised, 'frost', 'arced_war_axe', 1.45, (.14, -.2), tint='#60c0ff'), anticipation=L(stride, 'storm'), flurry=L(fan, 'storm', 'arced_war_axe', 1.3), toughness=L(chestplate, 'earth', LEATHER), improvedWeaponTotems=lambda: _totemed('fire', '#8a3018', '#ffb060'),
        elementalWeapons=L(hit, 'fire', 'volcanic_hammer', 1.4), shamanisticFocus=L(mind, 'storm', '#6a8a50'), weaponMastery=L(crossed, 'storm', 'arced_war_axe', 'infused_warmaul', 1.4), stormstrike='=stormstrike',
        # Restoration
        improvedHealingWave=L(tide, 'green'), tidalFocus=L(tide, 'frost'), improvedReincarnation=L(helmheart, 'earth'), ancestralHealing=L(leafed, 'green'), naturesGuidance=L(target, 'green'), healingFocus=L(mind, 'frost', '#8a9a70'), totemicMastery=lambda: _totemed('storm', '#4060a0', '#b0d0ff'), healingGrace=L(palm, 'green'),
        tidalMastery=L(orb, 'frost', 5), healingWay=L(vortex, 'green'), naturesSwiftness=L(beacon, 'green'), blessingOfTheEternals=L(rain, 'green'), purification=L(tide, 'storm'), manaTideTotem=lambda: _tidetotem(), earthShield=L(shield, 'earth', 'highguard_heater', '#a07840')),
    'druid': dict(
        # Feral
        ferocity=lambda: jawsof('red'), primalFury=L(beast, 'fire', 'bear', 1.15), felineSwiftness=L(beast, 'gold', 'tiger', 1.05, (0, 0), flames=False), feralCharge='=wildcharge', sharpenedClaws=L(claws, 'red'), predatoryStrikes=L(strike, 'red'), predatoryInstincts=L(beast, 'green', 'tiger', 1.05, (0, 0), '#30284a', .65),
        primalPrecision=L(target, 'green'), omenOfClarity=L(beacon, 'green'), heartOfTheWild=L(pulse, 'green', '#a83018'), leaderOfThePack=L(beast, 'earth', 'lion', 1.1, (0, 0), flames=False), primalGore=L(slashes, 'red', '#ff3418'),
        # Guardian
        thickHide=L(pelt, 'gold'), naturalReaction=L(strike, 'gold'), survivalOfTheFittest=L(beast, 'green', 'bear', 1.15), infectedWounds=L(slashes, 'rot', '#b0d020'), feralSwiftness=L(stride, 'green'), faerieFire='=faeriefire', protectorOfThePack=L(beast, 'gold', 'bear', 1.15, flames=False), nurturingInstinct=L(palm, 'green'),
        kingOfTheJungle=L(beast, 'fire', 'lion', 1.1, (0, 0)), naturalPerfection=L(leafed, 'gold'), survivalInstincts=L(helmheart, 'green'), improvedThorns=lambda: _thorned(), rendAndTear=L(claws, 'red', 4), toothAndClaw=lambda: jawsof('gold'), savageDefense=L(ward, 'red', 'vigil_heater'), pulverize=L(ring, 'earth'),
        # Restoration
        improvedMarkOfTheWild=L(strike, 'green'), furor=L(rage, 'red', PELT), naturalist=L(leafed, 'green'), improvedEnrage=L(blaze, 'red'), reflection=L(mind, 'green', '#a07048'), insectSwarm=L(web, 'green'), naturalShapeshifter=L(ghostly, 'green', _figure, .98, (0, -.02)), tranquilSpirit=L(orb, 'green', 3),
        improvedRejuvenation=L(vortex, 'green'), naturesSwiftness=L(bolts, 'green', '#80ff60'), giftOfNature=L(palm, 'gold', PELT, None), improvedTranquility=L(rain, 'green'), improvedRegrowth=L(tide, 'green'), swiftmend=L(beacon, 'gold'), treeOfLife=L(wings, 'green', '#8ac850', '#1c4a10')),
    'dreadknight': dict(
        # Blood
        butchery=L(wound, 'red', 'gorehowl', 1.55, (.24, -.3)), bladeBarrier=L(fan, 'red', 'runed_soulblade'), bladedArmor=L(chestplate, 'red', DARKSTEEL), scentOfBlood=L(beast, 'red', 'wolf', 1.15, tint='#701010', tk=.6), twohandedWeaponSpecialization=L(poised, 'red', 'gorehowl', 1.5, (.2, -.26)), darkConviction=L(hit, 'red', 'runed_soulblade'),
        deathRuneMastery=L(ring, 'red'), improvedRuneTap=L(helmheart, 'red'), spellDeflection=L(crossed, 'red', 'runed_soulblade', z=1.3), vendetta=L(deathshead, 'red'), bloodyStrikes=L(slashes, 'red', '#ff3418'), veteranOfTheThirdWar=L(mind, 'red', '#8a7a78'), bloodyVengeance=L(rage, 'red', PALE, DARKSTEEL),
        abominationsMight=L(beast, 'rot', 'ghoul', 1.1, (0, 0), '#8a9a40', .5), improvedDeathStrike=L(wound, 'red', 'runed_soulblade', 1.45), vampiricBlood=L(pulse, 'red'), willOfTheNecropolis=L(ward, 'red', 'vigil_heater'), dancingRuneWeapon=L(poised, 'arcane', 'runed_soulblade', 1.45), bloodGorged=lambda: _bloodfall(),
        # Frost
        runicPowerMastery=L(orb, 'frost', 1), toughness=L(chestplate, 'frost', DARKSTEEL), blackIce=L(crystals, 'shadow'), nervesOfColdSteel=L(crossed, 'frost', 'frostguard', z=1.2), icyTalons=L(claws, 'frost'), lichborne=L(deathshead, 'frost', '#a0c0d8', '#60d0ff'), annihilation=L(crystals, 'frost', True), killingMachine=L(hit, 'frost', 'lich_blade', 1.45),
        chillOfTheGrave=L(ghostly, 'frost'), frigidDreadplate=L(ward, 'frost'), glacierRot=L(ring, 'frost'), deathchill=L(palm, 'frost', ICE), mercilessCombat=L(wound, 'frost', 'icefall', 1.45), threatOfThassarian=L(fan, 'frost', 'frostguard'), howlingBlast=L(vortex, 'frost'), tundraStalker=L(beast, 'frost', 'wolf', 1.15, tint='#80b8e0', tk=.55),
        # Unholy
        viciousStrikes=L(hit, 'rot', 'apolyon', 1.45), virulence=L(orb, 'rot', 2), anticipation=L(stride, 'shadow'), ravenousDead=L(beast, 'shadow', 'ghoul', 1.1, (0, 0)), outbreak=L(vortex, 'rot'), necrosis=L(grasp, 'rot'), onAPaleHorse=L(stride, 'rot'), bloodcakedBlade=L(wound, 'red', 'gressil', 1.4), nightOfTheDead=L(deathshead, 'rot', eyes='#d0f040'),
        unholyBlight=L(rain, 'rot'), impurity=L(blaze, 'rot'), dirge=L(ghostly, 'rot'), magicSuppression=L(ward, 'fel'), desolation=L(ring, 'rot'), masterOfGhouls=L(bound, 'shadow', fist(PALE, DARKSTEEL)), ghoulFrenzy=L(beast, 'red', 'ghoul', 1.1, (0, 0), '#a02818', .45), ebonPlaguebringer=L(beacon, 'rot')),
}


def _totemed(c, wood, glow): p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 14, k=1.2)); _totem(p, wood, glow, at=(0, .02), k=.65); p.add(sparks(rim, 18, 4)); return p
def _ghostwolf(): p, r, rim, halo = pic('storm'); p.add(swirl(r, arms=3, twist=1.8, R=1.4, k=.5, eye=.01)); l = model('wolf', 1.15, (.08, -.02), rim=rim, tint='#80c0ff', tintk=.8, light=1.4); p.add(spirit(l, r, 5, 2.5, .8, (.35, -.25), 1.0)); return p
def _thorned():
    p, r, rim, halo = pic('green'); p.add(rays(halo, (0, 0), 14, k=.8)); m = stuff('#6a4a20', .4, 14, 'brush', dark='#1c1006'); s = [((math.cos(a) * .42, math.sin(a) * .42, .1), (math.cos(a) * .98, math.sin(a) * .98, .15), .1) for a in [i / 12 * math.tau + .1 for i in range(12)]]
    def wreath(q): x, y, z = q.T; return [(np.hypot(np.hypot(x, y) - .46 - .03 * np.sin(np.arctan2(y, x) * 6), z) - .11, m)]
    p.lay(solid(also(wreath, shards(s, stuff('#a08040', .6, 18, 'bone', dark='#2a1a08'))), rim), halo=halo, halok=.8); return p


_ALL = {f'talents/{c}_{t}': (abilities.ICONS[f[1:]] if isinstance(f, str) else f) for c, ts in TALENTS.items() for t, f in ts.items()}
ICONS = {k: _row(i + 1, f) for i, (k, f) in enumerate(_ALL.items())}
