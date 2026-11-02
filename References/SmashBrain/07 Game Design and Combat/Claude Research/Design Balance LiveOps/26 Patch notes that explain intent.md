---
title: "Patch notes that explain intent"
tags: [research, design, liveops, communication, community]
date: 2026-10-25
status: research-complete-implementation-false
---
# Patch notes that explain intent

**Purpose.** Write SMASH update notes that tell players what changed *and why*, so balance changes build trust instead of anger, and so the vault keeps a readable history.

## Mechanism
- **Overwatch's Director's Take** posts explain reasoning, share data (for example early-season win rates and an internal "tankiness" metric), and preview upcoming changes with timing promised later. They frame changes in terms of each hero's fantasy.
- **Heroes of the Storm** devs explained their win-rate band and why they limit changes per patch, which helps players accept small patches.
- **Roblox update announcements** (Creator Hub > Events & Updates) go to opted-in players' notification streams. Limits: 60 characters, at most one every three days. Roblox's own guidance: announce new, exciting, accessible things; avoid vague text like "bug fixes"; avoid flooding players.
- Roblox's social link rules mean in-game text cannot contain Discord or web links, only "links on our game page" ([67](67%20Discord%20community%20management%20for%20a%20Roblox%20game.md)).

## Application to Smash Universe
Template for each SMASH patch note (in game, on Discord, and in the vault):
1. **Headline** (one line, also usable as the 60-character update announcement): "New hero: Aquaman + Kahndaq night event".
2. **New**: heroes, skins, maps, modes.
3. **Balance**, one line per hero, each with intent:
   - "Doomsday: X damage 18 -> 16. He won too many rounds against new players without being hard to play."
   - "Green Arrow: C cooldown 9.6 -> 8.4 s. He was picked often but placed low."
4. **Fixes**, specific: "Fixed Batman's glide ending early near walls", not "bug fixes".
5. **Known issues** with honest status.
6. **What's next** only if confident.

Write numbers players can feel (seconds, damage), never internal ids. Keep the tone neutral; no blaming players for "abusing" a bug the game shipped.

## Failure checklist
- [ ] Update announcement says "Bug fixes and improvements".
- [ ] Notes list nerfs without reasons.
- [ ] Notes promise dates that slip.
- [ ] In-game patch panel contains a Discord URL (Community Standards violation).
- [ ] The vault Timeline has no matching dated line.

## Sources
- Overwatch, Director's Take (communication of reasoning and data): https://overwatch.blizzard.com/en-us/news/24107495 (summary).
- Blizzard Watch, HotS devs explaining balance: https://blizzardwatch.com/2018/05/16/heroes-storm-devs-explain-make-balance-changes (summary).
- Roblox, Experience events and updates (update announcements: 60 characters, once every three days, best practices): https://create.roblox.com/docs/production/promotion/experience-events. Read in full.
- Roblox, Social media links (no links inside the game): https://create.roblox.com/docs/production/promotion/social-media-links. Read in full.

## Evidence limits
The example numbers are illustrative, not real SMASH values.

## Next exercise
Rewrite the last three SMASH Timeline entries as player-facing patch notes using the template, and check each balance line has a reason.

Related: [Track L index](INDEX.md) · [25 Patch cadence](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md) · [48 Notifications](48%20Experience%20notifications%20and%20update%20announcements.md) · [Live content calendars and player trust](../../Development%20Studies/Analytics%20and%20live%20operations/Live%20content%20calendars%20and%20player%20trust.md)
