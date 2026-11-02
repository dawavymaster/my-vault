---
title: Camera clearance for over-the-shoulder fighting
tags: [maps, camera, clearance, readability, research, track-n]
date: 2026-10-25
---
# Camera clearance for over-the-shoulder fighting

## Purpose
Arenas must leave room for the camera as well as the body. In a third-person brawler the camera is a second "player" moving through the level. When it collides, pops in, or ends up behind foliage, the fighter loses track of the opponent at the worst moment.

## Mechanism (own words)
- **Smash's fixed answer.** The Ultimate team fixed the gameplay camera at about 30 degrees of pitch. A steeper angle would hide ledges and make distances hard to judge. They also kept detail densest near the fighting area.
- **Roblox's tutorial rule.** The laser-tag greybox keeps halls at 10 studs or more partly so "the camera can safely maneuver the map without interfering with geometry".
- **Valorant's rule.** Riot's environment artists put most detail above player height so peeks and angles stay simple.

The common idea: decide where the camera lives, then keep that volume clean.

In Roblox the default camera zooms in when geometry sits between the camera and the subject. A tall wall right behind a fighter therefore forces a close, cramped view. Semi-transparent foliage between camera and fighter adds overdraw (see [55](55%20Transparency%20overdraw%20and%20foliage.md)) and hides the target.

## Application to Smash Universe
- **SMASH camera:** over-the-shoulder, zoom 6.5 to 11.5 studs, pitch starting at -8 degrees ([Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md)). At 11.5 studs back and slightly above the head, the camera sits about 12 studs behind and 7 to 9 studs above the floor.
- **Camera volume rule (proposal):** in plazas and main alleys, nothing taller than 3 studs (low cover) within 12 studs behind a likely fighting position, unless that thing is the wall the fight is pinned against.
- **Pinned fights:** fights against walls are fine. The camera then swings to the side, so side clearance matters more: at least 6 studs.
- **Overhangs:** awnings, balconies and monorail tracks over fight spaces need at least 18 studs of clearance. If they sit lower, the camera clips into them on every jump.
- **Foliage and banners:** keep translucent dressing out of the camera volume. Put it on walls above 12 studs or at plaza edges.
- **Cutscenes:** G-ultimate cameras need extra room. Reserve one "cinematic pocket" per map (a plaza at least 60 studs across with an open sky) for ultimates that fire near buildings. See [Reserving camera space inside detailed architecture](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reserving%20camera%20space%20inside%20detailed%20architecture.md).
- **Monorail (Metropolis):** at Y 48 it's well above the camera, but its pillars are tall LOS blockers. Keep them out of plaza centres.

## Failure checklist
- [ ] Camera pops in more than once a minute in a normal fight (measure it).
- [ ] Tall props placed exactly where fighters are knocked back.
- [ ] An awning, sign or bridge between 10 and 17 studs over a fight lane.
- [ ] Foliage or a translucent banner sitting between the camera and a common fight spot.
- [ ] An ultimate cutscene camera that clips into buildings on one side of the map.
- [ ] Interiors with ceilings below 18 studs where full fights are expected.

## Sources (what was read)
- Nintendo Everything report of the [CEDEC 2019 Smash Ultimate art talk](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/): about 30-degree camera, foreground/mid/background layering, ledge highlighting. A secondary report of a talk, so treat it as a lead.
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): detail above player height.
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): 10-stud halls for camera movement.
- Vault: [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md), [Monorail](../../SMASH%20Maps/Monorail.md).

## Evidence limits
- The camera height was worked out from the zoom range and pitch, not read from the camera code.
- Pop-in rates were never measured.

## Next exercise
In a test place, log the distance between the camera and its target every frame during 2-minute bot fights in each arena. Mark the locations where it drops below 6.5 studs, which signals a collision pop.

Related: [03 Building metrics for SMASH arenas](03%20Building%20metrics%20for%20SMASH%20arenas.md) · [19 Floor readability under a looking-down camera](19%20Floor%20readability%20under%20a%20looking-down%20camera.md) · [20 Smash stage design philosophy](20%20Smash%20stage%20design%20philosophy.md) · [INDEX](INDEX.md)
