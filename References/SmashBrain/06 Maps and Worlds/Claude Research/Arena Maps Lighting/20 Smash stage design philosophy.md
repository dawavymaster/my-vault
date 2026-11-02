---
title: Smash stage design philosophy
tags: [maps, smash, stage-design, readability, art-direction, research, track-n]
date: 2026-10-25
---
# Smash stage design philosophy

## Purpose
Gather what Super Smash Bros. developers have said about stages and translate it into rules for SMASH, a crossover brawler with the same problem: many very different characters fighting in one shared space.

## Mechanism (own words)
**Melee-era comments by Sakurai, as reported by Source Gaming from the Melee website:**
- Fighters must be easy to identify. That's achieved mostly through stage **size** and by **toning down background colours** so they don't blend with or distract from the fighters.
- Because the camera moves, stages must look natural from **multiple angles**.
- Stages should be faithful to their source universe, but not so faithful that they stop working in Smash. Layouts can be simplified or made more complex.

**Ultimate-era, CEDEC 2019 talk reported via Famitsu, 4Gamer and Nintendo Everything:**
- Three goals: many characters existing in one world without looking out of place, stages that show each source's charm, and full HD at 60 fps.
- Characters were rebalanced to share one world. Realistic designs got sharper silhouettes with less fur and shadow detail; cartoony ones got more realistic materials and muted palettes.
- Lighting became more natural and picks up surrounding colours; improved indirect light makes characters sit in the space.
- Stages split into **foreground, midground and background**, with detail concentrated near the fighting area.
- **Platform edges and ledges were lit even when that wasn't realistic**, so players see where they can stand or grab.
- The camera was fixed at about **30 degrees**; a higher angle would hide ledges and confuse distance.
- Fighters stay readable at any camera distance.

**Other Ultimate structure (SmashWiki):**
- Every stage has a **Battlefield form** and an **Omega (Final Destination) form** with identical layouts that differ only in look and music.
- Stage hazards can be toggled.

## Application to Smash Universe
SMASH has the same crossover tension: Superman, Spider-Man, Sonic, Godzilla, Walter White and SpongeBob on one street.

**Rules taken from Smash (proposal):**
1. **The fighter is the brightest, most saturated thing near the fight.** Backgrounds and walls are at least one value step calmer (see [33](33%20Value%20structure%20fighter%20versus%20background.md)).
2. **Three depth bands per map:**
   - Fight band: the walkable arena and 20 studs beyond. Detailed but calm.
   - Mid band: buildings and backdrop inside the barrier. Silhouette-first.
   - Far band: skyline, pyramids, Earth. Low contrast, hazed.
   Detail budget goes to the fight band, saturation budget to landmarks.
3. **Light the usable edges.** Roof edges, ledges, stairs and Zip anchors get a little extra light or a rim (a SurfaceLight strip or SpotLight wash), even if unmotivated.
4. **One shared lighting language across maps,** so heroes look consistent: similar exposure, a neutral-ish key light, and the map mood carried by fill colour and atmosphere rather than heavy tints on the characters. That matches the owner rule that Gotham characters must not glow.
5. **Faithful but functional:** Metropolis should read as Metropolis (Daily Planet globe, deco) without copying a film layout that breaks the SMASH metrics.
6. **Performance is part of the design:** Smash held 60 fps with eight fighters. SMASH targets 6 fighters plus VFX on mobile, so map cost has to leave headroom for effects ([57](57%20Map%20performance%20measurement%20protocol.md)).

## Failure checklist
- [ ] Background saturation or brightness matching the heroes.
- [ ] Equal detail everywhere, with the fight zone no calmer than the skyline.
- [ ] Ledges and drops that don't read.
- [ ] A map lighting tint that recolours heroes (green Gotham Batman).
- [ ] A map that copies its source so literally that the metrics break.

## Sources (what was read)
- Source Gaming, [Melee stage design](https://sourcegaming.info/2017/07/22/melee_stage_design/): read via a summary fetch. Translated developer comments, a lead.
- Nintendo Everything, [Smash Ultimate devs on art and graphical style (CEDEC 2019)](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/): read via a summary fetch. A secondary report of a talk.
- SmashWiki, [Battlefield form](https://www.ssbwiki.com/Battlefield_form), [Stage hazard](https://www.ssbwiki.com/Stage_hazard).
- Search-result leads only, not read in full: GoNintendo and NintendoJo on Sakurai's 2023 YouTube episode about stage graphics. The video itself was not watched.

## Evidence limits
- Every Smash statement here is second-hand (translations and press reports).
- The Sakurai YouTube stage episode was not watched, so it is not evidence.

## Next exercise
Watch the Sakurai "Creating Games" stage-graphics episode (owner-approved viewing). Record timestamps where he discusses background contrast and add them here as primary evidence.

Related: [21 Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) · [22 Competitive variants and hazard toggles](22%20Competitive%20variants%20and%20hazard%20toggles.md) · [27 Art direction pillars](27%20Art%20direction%20pillars%20for%20a%20superhero%20arena%20roster.md) · [INDEX](INDEX.md)
