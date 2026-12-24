import type { EnemyType } from '../engine/tuning';
import type { ZoneKind } from '../engine/world';

/** What a zone calls a mob it shares with others: WoW gives each raid's dragonkin and elementals names of their own. */
export const LOCAL_NAMES: Partial<Record<ZoneKind, Partial<Record<EnemyType, string>>>> = {
  obsidiansanctum: { talonguard: 'Onyx Sanctum Guardian', wyrmkin: 'Onyx Blazemistress', scalebane: 'Onyx Flightcaptain', talonwing: 'Onyx Broodgeneral', whelp: 'Twilit Whelp' },
  rubysanctum: { talonguard: 'Charrscale Assaulter', wyrmkin: 'Charrscale Invoker', scalebane: 'Charrscale Elite', talonwing: 'Charrscale Commander' },
  archavon: { stonerevenant: 'Archavan Warder', stormrevenant: 'Tempest Warden', flamerevenant: 'Flame Warden', frostwarder: 'Frost Warden' },
};
