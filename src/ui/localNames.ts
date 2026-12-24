import type { EnemyType } from '../engine/tuning';
import type { ZoneKind } from '../engine/world';

/** What a zone calls a mob it shares with others: WoW gives each raid's dragonkin and elementals names of their own. */
export const LOCAL_NAMES: Partial<Record<ZoneKind, Partial<Record<EnemyType, string>>>> = {
  obsidiansanctum: { talonguard: 'Onyx Sanctum Guardian', wyrmkin: 'Onyx Blazemistress', scalebane: 'Onyx Flightcaptain', talonwing: 'Onyx Broodgeneral', whelp: 'Twilit Whelp' },
  rubysanctum: { talonguard: 'Charrscale Assaulter', wyrmkin: 'Charrscale Invoker', scalebane: 'Charrscale Elite', talonwing: 'Charrscale Commander' },
  archavon: { stonerevenant: 'Archavan Warder', stormrevenant: 'Tempest Warden', flamerevenant: 'Flame Warden', frostwarder: 'Frost Warden' },
  ulduar: { irondwarf: 'Steelforge Defender', ironvrykul: 'Dark Rune Ravagor', runeconstruct: 'Runeforge Sentry', flamerevenant: 'Molten Rager', iceelemental: 'Winter Rumble', jormungar: 'Winter Jormunger', lasher: 'Forest Swarmling', frayer: 'Guardian Lashling', panther: 'Sanctum Prowler', faceless: 'Faceless Terror', duskzealot: 'Twilit Guardian', duskdoomsayer: 'Twilit Frost Mage', stonerevenant: 'Rubble', powerspark: 'Lightning Spark' },
  trialcrusader: { shivarra: 'Mistress of Pains', infernal: 'Felflame Infernall', nerubian: 'Nerubian Burrow-Warden', scarab: 'Swarming Scarab' },
};
