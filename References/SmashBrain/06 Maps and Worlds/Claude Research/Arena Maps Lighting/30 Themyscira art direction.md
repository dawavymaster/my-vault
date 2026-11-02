---
title: Themyscira art direction
tags: [maps, themyscira, wonder-woman, art-direction, mediterranean, research, track-n]
date: 2026-10-25
---
# Themyscira art direction

## Purpose
A style card for a possible future Themyscira arena (Wonder Woman's island). It's a bright, natural counterpart to Metropolis' urban daylight. This is research only; the map isn't scheduled.

## Mechanism (own words)
**Comics**
- Since the late-1980s reboot, Themyscira has been drawn as a city built entirely in Greco-Roman style, as if from around 1200 BCE. Amazons wear Greek garments and period armour.
- The island is hidden and has at times been a group of floating islands.
- Later stories add mythic creatures (Pegasi, centaurs, griffins).
- Adaptations place it in the Aegean or Eastern Mediterranean.

**Wonder Woman (2017)**
- The production filmed Themyscira on the **Cilento Coast** in southern Italy, chosen by production designer Aline Bonetto for clear, calm water and mild weather after considering 47 countries.
- Digital cliffs were added in post.
- The director and cinematographer said the film's look drew on John Singer Sargent's paintings: warm Mediterranean light, luminous whites, soft shadows coloured by bounce light.

## Application to Smash Universe
**Style card (proposal), "Sargent Coast Marble":**

| Aspect | Rule |
|---|---|
| Time of day | late morning (ClockTime about 10.5), sun high but angled, so shadows are short and soft |
| Value key | **light map, but not white**. Marble pavements at luma 150 to 190, never 230+, so heroes in white or gold (Wonder Woman, Superman) still read. White marble is the biggest readability risk on this map |
| Palette | warm marble `#E8DCC8`, terracotta roofs `#B5652F`, Aegean water `#2F7FA0`, olive and cypress green `#5E6B3A`, bronze `#9C7A3C`, accent sky blue `#7FB6D9` |
| Shape language | columns, pediments, stepped amphitheatre seating, cliffside terraces; curved arenas (a coliseum ring is a natural combat pocket) |
| Layout idea | an amphitheatre pocket (ring, central sand floor, tiered seating as a mezzanine plane), a colonnade lane (ranged duels, pillar cover), and a cliff-edge temple terrace with the barrier set back from the drop |
| Global landmark | a giant Athena or Hippolyta statue on the cliff, visible from all spawns |
| Atmosphere | low density, slightly blue-teal haze over the sea for depth; optional Glare for sun-side drama (low values) |
| Materials | MaterialVariant marble with Organic tiling; sand terrain in the arena floor; Expanded Terrain lets grass, sand and rock colour variants sit side by side ([49](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md)) |
| Moderation | Greek inscriptions are text; avoid any text textures or check them all |

**Readability warning:** a white-marble map is the Smash "toned-down background" rule in its hardest form. Use warm off-white, roughness 0.6+ to avoid specular glare, and break large marble floors with darker sand or mosaic borders outside the fight band.

Exact values are in [65 Recipe Themyscira cliff temple](65%20Recipe%20Themyscira%20cliff%20temple.md).

## Failure checklist
- [ ] Pure white marble making white-costumed heroes vanish.
- [ ] Glossy marble reflecting the sun into the camera.
- [ ] A cliff drop with no barrier set back (falls).
- [ ] Inscriptions or signage texture with unchecked text.
- [ ] Sea water looking like a void edge (water needs a horizon and haze).

## Sources (what was read)
- Wikipedia, [Themyscira (DC Comics)](https://en.wikipedia.org/wiki/Themyscira_(DC_Comics)): architecture and setting, read via a summary fetch.
- Wikipedia, [Wonder Woman (2017 film)](https://en.wikipedia.org/wiki/Wonder_Woman_(2017_film)): filming location, production designer, Sargent influence, read via a summary fetch.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md).

## Evidence limits
- No reference images were inspected. A real build must first assemble and view a reference packet: Cilento coast photos, Sargent paintings, comic panels.
- The map isn't on the owner's work queue.

## Next exercise
Collect a 12-image reference board (owner-approved sources) into `SmashBrain/91 Shared References/Reference Collections/` and annotate the value range of the marble in each.

Related: [65 Recipe Themyscira cliff temple](65%20Recipe%20Themyscira%20cliff%20temple.md) · [27 Art direction pillars](27%20Art%20direction%20pillars%20for%20a%20superhero%20arena%20roster.md) · [33 Value structure](33%20Value%20structure%20fighter%20versus%20background.md) · [INDEX](INDEX.md)
