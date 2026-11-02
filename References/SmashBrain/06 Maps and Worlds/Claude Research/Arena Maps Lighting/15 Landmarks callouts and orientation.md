---
title: Landmarks, callouts and orientation
tags: [maps, landmarks, wayfinding, orientation, research, track-n]
date: 2026-10-25
---
# Landmarks, callouts and orientation

## Purpose
After every respawn, knockback or cutscene, a fighter should know where they are within a second. Teammates in 2v2 should be able to name places quickly.

## Mechanism (own words)
**Landmarks**
- The Level Design Book calls a landmark (point of interest) a unique, memorable mass. It works only if players find it relevant during play; decoration in the far skybox doesn't orient anyone.
- Hierarchy comes from local **contrast** in height, density, orientation (a rotated object breaking the grid) and shape (a round thing among boxes).

**How players navigate (the book's wayfinding chapter)**
- They look where they are moving.
- They rarely look up unless something draws them.
- They notice contrast in colour, shape, light and movement.
- Navigation aids range from subtle to direct. The book estimates that a minority of players notice subtle aids, while solid barriers are understood by nearly everyone.
- People orient by "compassing" with the sun or a landmark, and by aiming at visible targets.

**Placeholder colours and callouts**
- Roblox's laser-tag greybox puts placeholder colours on floors and walls of key areas. A player who can see one colour can work out roughly where they are and which spawn is nearer.
- Valorant names callout locations with short, easy-to-say names and uses colour to separate areas. Their example is a yellow container on one site.

## Application to Smash Universe
**Three-tier landmark hierarchy per map (proposal):**

| Tier | Seen from | Metropolis example | Kahndaq example | Gotham example |
|---|---|---|---|---|
| Global (compass) | everywhere, above roofs | Daily Planet globe | Great Sphinx (sun in the west) | Bat-Signal beam |
| District | 2 to 3 blocks | LexCorp tower, S.T.A.R. Labs | temple pylon gate | construction crane, Wayne building |
| Local | inside a pocket | Superman statue in the roundabout | a well, palm cluster | a gargoyle, a diner sign |

**Rules:**
1. Every focal pocket gets one local landmark, unique in **shape**, not just colour. That helps colour-blind players.
2. The global landmark must be visible from every spawn, which gives instant orientation after respawn.
3. **Callout names** of 1 to 2 words, recorded in each map note so bots, UI and voice lines can reuse them: "Roundabout", "Planet Roof", "Lex Plaza", "Monorail Station".
4. **Floor identity:** each quadrant gets a slightly different paving pattern or material. This follows the laser-tag colour-zone idea in the subtle form the owner prefers: Kahndaq wanted a uniform, dusty ground, so use material and wear rather than bright colours.
5. **Sun as compass:** a fixed sun direction per map (ClockTime and GeographicLatitude) gives a constant light-side and shadow-side cue. Keep it stable during a round.
6. Placing a landmark high isn't enough, because players rarely look up. Repeat its colour or shape at eye level: Daily Planet blue-and-gold signage at street level in its quadrant.

## Failure checklist
- [ ] Two pockets that look the same.
- [ ] The global landmark hidden from a spawn.
- [ ] Landmarks that differ only by colour.
- [ ] No written callout names in the map note.
- [ ] Landmarks only above eye level.
- [ ] The sun direction changing mid-round.

## Sources (what was read)
- The Level Design Book, [Composition](https://book.leveldesignbook.com/process/blockout/massing/composition): landmarks and hierarchy through contrast.
- The Level Design Book, [Wayfinding](https://book.leveldesignbook.com/process/blockout/wayfinding): read the strategies, aids by certainty, and the three scene composition guidelines.
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): placeholder colour zones.
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): callouts and colour-coded areas.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md), [Landmark hierarchy from skyline to local doorway](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md).

## Evidence limits
- Visibility of each landmark from each spawn wasn't checked.
- The callout names are suggestions.

## Next exercise
Screenshot the view from every spawn on each map and tick whether the global landmark is visible. Draft a callout list per map for the owner to approve.

Related: [16 Spatial composition over shot composition](16%20Spatial%20composition%20over%20shot%20composition.md) · [19 Floor readability](19%20Floor%20readability%20under%20a%20looking-down%20camera.md) · [28 Metropolis art direction](28%20Metropolis%20art%20direction.md) · [INDEX](INDEX.md)
