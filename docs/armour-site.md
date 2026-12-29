# The armour's own site

GitHub Pages holds 1 GB a site, and the game had reached 910 MB. Steve, 2026-12-29: "Can't we do all of it and move some to a different repository or another solution?"

The public repo `stephen-gale/questfall-armour` publishes `models/wear` and `models/tiers` at `stephen-gale.github.io/questfall-armour/`, the same origin as the game, so saves, the offline copy and loading are unchanged.

**Nothing is done by hand, and no file is ever committed there.** Armour is made and committed in this repo as ever:

1. That repo's workflow runs by the hour. It takes the commit of the last game that went live, packs its armour (`scripts/armour-site.mjs`) and publishes it with `list.json`, every file's hash. If nothing has changed it stops.
2. A deploy of the game reads that list (`armourSite`, `vite.config.ts`), leaves out every file that's there to the byte, and the game asks for those there (`ELSEWHERE`, `src/ui/asset.ts`).
3. New or changed armour comes with the game itself until the other site has caught up. If the other site has no list, the game holds everything.

A build at home holds everything too (`ARMOUR_SITE=<its address>` makes it act as a deploy does). GitHub stops an hourly workflow after 60 days without a commit to its repo: the game still works, only new armour stays in the game's own site; press "Enable workflow" on its Actions page.
