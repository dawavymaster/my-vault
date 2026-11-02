---
title: Hero-shooter and battle-royale UI lessons (Valorant, Apex, Fortnite)
tags: [ui, valorant, apex, fortnite, evidence-gap]
date: 2026-10-25
---
# Hero-shooter and battle-royale UI lessons

## Purpose
Record what could and could not be verified about Valorant, Apex Legends and Fortnite UI, and the safe lessons for SMASH.

## Mechanism (what was found)
- **Riot (Valorant)**: job postings ask visual designers for systemic design, typography, colour theory and illustration, and interfaces with a strong grasp of readability, hierarchy, platform and player behaviour. A third-party "design.md" reconstruction claims Valorant CTAs are skewed about -6 degrees to evoke knife edges (unverified).
- **Apex (Respawn/EA)**: postings require working within the established visual language and readability standards; a designer describes the cosmetic browser as one core template with modular components (shared preview logic, footers depending on item type and equip state).
- **Fortnite**: no primary UI art-direction source found this pass.
- **Riot (League) gameplay clarity** principles also apply to HUD/VFX hierarchy: visual attention proportional to importance.

## Application to SMASH
- Use a **core template + modules** for the Shop/Collection item views (preview area, info block, action footer that changes with owned/equipped/locked state) - avoids each screen drifting into its own style.
- A small consistent **skew angle** (e.g., 10-12 degrees) for all slanted bars and tags gives a family resemblance; choose one angle and reuse it.
- Hierarchy proportional to importance (League): ultimate ready and low HP get the loudest treatment.

## Failure checklist
- [ ] Each screen built from scratch with different components.
- [ ] Several different skew angles.
- [ ] Copying a shooter's minimal sci-fi look (not Inked Steel).
- [ ] Treating unverified claims as studio rules.

## Sources
- Hitmarker Riot Valorant visual designer posting (search summary), https://hitmarker.net/jobs/riot-games-visual-design-artist-valorant-738647. Job posting.
- Webdesignhot "design.md/valorant" (search summary; third-party), https://www.webdesignhot.com/design.md/valorant/. Lead only.
- EA Apex UI intern posting (search summary), https://ea.gr8people.com/jobs/180156/ui-design-intern-apex-legends. Job posting.
- LinkedIn post on Apex S24 cosmetic browser (search summary), https://pl.linkedin.com/in/illia-viatsiorats. Practitioner post.
- Riot clarity article, https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/. Official.

- Interface In Game, Valorant catalogue, https://interfaceingame.com/games/valorant/ (fetched directly 2026-10-25: lists about 24 screens, including main menu, lobby, buy phase, arsenal, agent select, combat report and Ace/Clutch overlays, but the previews came back as placeholders, so no visual observation was possible). A screenshot reference library to open in a browser later.

## Evidence limits
This is the weakest note in the track: no official Valorant/Apex/Fortnite UI talks were read. GDC Vault talks are the next source.

## Next exercise
Locate GDC Vault talks on Valorant/Apex UI in a future pass and replace the leads with primary statements.

Related: [INDEX](INDEX.md) · [Fighting-game HUD lessons](35%20Fighting-game%20HUD%20lessons.md) · [What makes game UI look authored](30%20What%20makes%20game%20UI%20look%20authored.md)
