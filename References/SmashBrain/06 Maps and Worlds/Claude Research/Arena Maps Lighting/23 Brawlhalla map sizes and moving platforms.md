---
title: Brawlhalla map sizes and moving platforms
tags: [maps, brawlhalla, platform-fighter, scale, research, track-n]
date: 2026-10-25
---
# Brawlhalla map sizes and moving platforms

## Purpose
Learn from Brawlhalla, the most successful free-to-play platform fighter, about two cheap levers: one map in several sizes, and geometry that changes on a timer.

## Mechanism (own words)
From the community wiki's map pages:
- **Sizes:** maps come in Small, Standard and Big. Every map has a Standard variant; only some have Small or Big. Small usually serves 1v1 and larger sizes serve free-for-all, though it varies per map. For example, Small Terminus is listed for 1v1 and 2v2 and Standard Terminus for FFA. Small Mammoth Fortress is for 1v1 and Standard for 2v2 and FFA.
- **Map sets:** lobbies default to an "Auto" set that picks the pool from the player count. There are separate FFA (3 to 4 players) and 1v1 sets. Ranked players can ban two maps.
- **Timed geometry:**
  - Mammoth Fortress has one soft platform that moves between four positions in a fixed order, staying 20 to 22 s at each.
  - Standard Terminus has two hanging wall pieces that start merging after about 47 s, take about 21 s to close the top gap and open side gaps, then reverse.
  Both are slow, predictable changes rather than hazards.
- **Themes:** maps carry a theme and a backstory (Terminus is a dense prison city at night with buildings even hanging from the ceiling), but the playfield is a simple, clean platform layout in front of a busy background.

## Application to Smash Universe
1. **Scale variants (proposal):** for each detailed map, define a smaller barrier ring and spawn set for low player counts or duels. The geometry is shared and only the boundary changes (see [01](01%20Arena%20size%20versus%20player%20count.md) and [22](22%20Competitive%20variants%20and%20hazard%20toggles.md)). A server rule picks the ring from the queued player count, like Brawlhalla's Auto set.
2. **Timed layout changes:** slow, telegraphed geometry changes on a schedule of 20 s or more give a round a sense of phases without randomness. Examples:
   - The Metropolis monorail station doors open and close on the train cycle, changing which route is short.
   - Gotham's construction crane swings a beam to a new position every 30 s, opening a roof route.
   - Watchtower blast shutters rotate, changing the ring's cut-throughs.
   Rules: clear audio and light warning 3 s ahead, never crush a fighter, and slow movement (Level Design Book: moving cover must be slow or huge).
3. **Busy background, clean playfield:** Terminus is a good parallel for SMASH Gotham. The skyline can be dense and dark while the fight band stays simple and readable.
4. **Map bans:** if a ranked mode arrives, a "ban two maps" rule is a familiar, cheap fairness tool.

## Failure checklist
- [ ] Geometry that changes faster than players can learn it, or without warning.
- [ ] A moving piece that can crush or trap fighters.
- [ ] Size variants with spawns not re-checked (note 09).
- [ ] A background so busy it leaks into the playfield.

## Sources (what was read)
- Brawlhalla Wiki (wiki.gg), read as raw wikitext: [Maps](https://brawlhalla.wiki.gg/wiki/Maps), [Map Set](https://brawlhalla.wiki.gg/wiki/Map_Set), [Terminus](https://brawlhalla.wiki.gg/wiki/Terminus), [Mammoth Fortress](https://brawlhalla.wiki.gg/wiki/Mammoth_Fortress), [Kings Pass](https://brawlhalla.wiki.gg/wiki/Kings_Pass). Community wiki, a lead.
- The Level Design Book, [Cover](https://book.leveldesignbook.com/process/combat/cover): moving cover advice.
- No official Blue Mammoth design article was found in this pass.

## Evidence limits
- Fan-wiki data, with no developer rationale.
- The timings are as documented on the wiki and weren't verified in game.

## Next exercise
List one possible timed change per SMASH map, with its period, telegraph and safety rule, for the owner to choose from. Don't implement anything.

Related: [01 Arena size versus player count](01%20Arena%20size%20versus%20player%20count.md) · [11 Stage hazards that stay fair](11%20Stage%20hazards%20that%20stay%20fair.md) · [22 Competitive variants](22%20Competitive%20variants%20and%20hazard%20toggles.md) · [INDEX](INDEX.md)
