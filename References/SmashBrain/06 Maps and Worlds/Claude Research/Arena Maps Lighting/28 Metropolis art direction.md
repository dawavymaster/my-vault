---
title: Metropolis art direction
tags: [maps, metropolis, art-direction, superman, deco, research, track-n]
date: 2026-10-25
---
# Metropolis art direction

## Purpose
A style card for SMASH's Metropolis (CrossroadsCity). It sets down why the map should feel like Superman's city and gives concrete rules for future polish passes and builder briefs.

## Mechanism (own words)
- **Superman: The Animated Series.** Bruce Timm passed on copying the Fleischer cartoons and chose a bright, futuristic, optimistic "ocean liner" art deco instead, because it suited Superman.
- **Ocean-liner deco (Streamline Moderne)** has:
  - horizontal speed lines and rounded corners;
  - stepped setbacks and porthole and fin motifs;
  - polished metal trim;
  - pale stone in daylight.
- **Contrast with Gotham.** Batman: The Animated Series' "Dark Deco" uses the same architectural vocabulary in night and noir light. That makes the two cities ideal opposites: shared vocabulary, opposite value keys.

## Application to Smash Universe
**Existing owner direction (vault, keep):**
- Bright, clean, heroic deco downtown on a sunny afternoon (ClockTime about 15).
- References: Superman: The Animated Series, Man of Steel, Injustice 2's Metropolis stage.
- Palette: limestone `#E6D9BF`, bronze trim `#B4863C`, blue-teal glass `#2C5B7E`, Superman red `#C1121F`, blue `#123E8C`, gold `#E3B23C`, patina roofs `#5FA08A`.
- No grime, trash or graffiti.
- Animated ad screens and the monorail.

**Style card additions (proposal):**

| Aspect | Rule |
|---|---|
| Value key | **Light map**: walls and pavement in the upper-middle values (luma 120 to 190), shadows never below about 40 |
| Shape language | stepped setbacks, rounded corners, horizontal bands of 3 to 5 lines on facades, vertical fins on towers; avoid gothic spikes (that's Gotham) |
| Material set | limestone (matte, roughness 0.7 to 0.8), bronze trim (metalness 1, roughness 0.35), glass (dark teal, roughness 0.1 to 0.2, never pure mirror), terrazzo plaza paving |
| Colour placement | red and blue Superman colours only on flags, banners and the Daily Planet signage at 8 studs or higher; gold as trims; ground stays limestone and terrazzo |
| Light | warm sun from the west-southwest, cool sky fill; strong but soft-edged shadows (ShadowSoftness about 0.15 to 0.25) |
| Atmosphere | light warm haze for the skyline ring; the far skyline lower in contrast |
| Ads | lit screens at LightInfluence 0 and Brightness 2.4 are already set. Check they don't out-shine heroes: keep screen luma under 220, and never place a screen in a pocket's main sightline at eye level |
| Global landmark | Daily Planet globe |
| District landmarks | LexCorp, S.T.A.R. Labs, Galaxy Broadcasting |
| Local landmark | Superman statue roundabout |

**Do:** sunlit stone, chrome glints, flags, optimistic signage, clean streets.
**Don't:** litter piles, graffiti, grey overcast, neon-heavy night look, gold pavements.

Exact lighting values are in [62 Recipe Metropolis sunny deco plaza](62%20Recipe%20Metropolis%20sunny%20deco%20plaza.md).

## Failure checklist
- [ ] Grime or graffiti added for "detail".
- [ ] Ad screens brighter than heroes, or screens at eye level in a pocket.
- [ ] Superman red and blue on the ground or large walls (they compete with heroes).
- [ ] Mirror glass reflecting a bright sun into the camera.
- [ ] Overcast or grey grading.

## Sources (what was read)
- Wikipedia, [Superman: The Animated Series](https://en.wikipedia.org/wiki/Superman:_The_Animated_Series): Timm's art deco quote, read via a summary fetch.
- Wikipedia, [Batman: The Animated Series](https://en.wikipedia.org/wiki/Batman:_The_Animated_Series): the Dark Deco contrast.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Metropolis ad screens](../../SMASH%20Maps/Metropolis%20ad%20screens.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- The luma and roughness values are proposals that haven't been measured on the live map.
- Reference images were not re-inspected in this pass. Any visual task must open the actual references first, per the project workflow.

## Next exercise
Capture 8 gameplay-camera screenshots of Metropolis and measure the wall and floor luma and the brightest ad screen against this card.

Related: [27 Art direction pillars](27%20Art%20direction%20pillars%20for%20a%20superhero%20arena%20roster.md) · [62 Recipe Metropolis sunny deco plaza](62%20Recipe%20Metropolis%20sunny%20deco%20plaza.md) · [29 Gotham art direction](29%20Gotham%20art%20direction.md) · [INDEX](INDEX.md)
