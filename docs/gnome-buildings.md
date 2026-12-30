# The gnomes' buildings

Steve, 2026-12-30: "Any other structures we need to add? Have you got gnome ones?" We had a tower at Gnomeregan (really WoW's two-storey house, with cogs on it),
the raceway's hut and the pumping station's deck. Checked from WoW's own list of what stands where (`scripts/wow-maps/townbuildings.py`), three places fell short.

| Place | WoW's buildings | Was | Now |
|---|---|---|---|
| Gnomeregan, Dun Morogh | the great door, two huts, a two-storey house, a landing pad | the house alone | `lm_gnomeregan`: all but the pad |
| Toshley's Station, Blade's Edge | a hut, a two-storey house, three scaffolds | a crashed machine | `lm_toshley`: both houses, a scaffold, the scrap wall, engines, vats |
| Fizzcrank Airstrip, Borean Tundra | the control tower, a two-storey house, a scaffold | a runway with a tank on legs | `lm_fizzcrank_strip`: runway, tower, house, planes |

Pictures (Warcraft Wiki's, kept out of this repository): `Gnomeregan_Entrance`, `Gnomeregan`, `Toshleys_Station`, `Toshley`, `Fizzcrank_Airstrip`, `Mirage_Raceway`; players' videos for the backs.

**How they're made:** `scripts/blender/lm_gnome.py`. The single ones are models of their own for anywhere else a gnome lives: `lm_gn_hut` (6 m across), `lm_gn_house` (6.5 m)
and `lm_gn_tower` (4.5 m, 12.8 high); the three places are laid out of the same ones. Gnomeregan's green gas is two rows in `BY_HAND` (`src/ui/vapours.ts`).
