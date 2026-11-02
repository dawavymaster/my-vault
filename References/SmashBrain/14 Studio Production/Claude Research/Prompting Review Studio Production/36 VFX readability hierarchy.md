---
title: "VFX readability hierarchy"
tags: [research, claude-campaign, track-f, vfx, art-direction, readability]
date: 2026-10-25
---
# VFX readability hierarchy

Related: [Track F index](INDEX.md) · [Art direction prompt patterns](09%20Art%20direction%20prompt%20patterns.md) · [Art bible for SMASH](17%20Art%20bible%20for%20SMASH.md) · [Non-mesh VFX research](../../../03%20VFX/Non-mesh%20Production/INDEX.md)

## Purpose

To give VFX briefs and reviews a shared vocabulary for gameplay readability, so effects serve the fight and are not just spectacle. It also fits the owner's rules: no blinding white, no screen-blocking effects, fast clearing.

## Mechanism

Riot's League of Legends VFX style guide (read via the VFX Apprentice summary and search excerpts):
- **Goals:** gameplay clarity, minimal clutter, the champion's theme, and surprise and delight.
- **Primary vs secondary.** The primary element carries the gameplay signal (high contrast, opacity, clear silhouette, for example the border of an area). Secondary elements add flavour at lower value, opacity and saturation.
- **Scale of importance.** Visual size and intensity track gameplay impact. A basic attack never looks like an ultimate.
- **Value range.** Avoid pure black and pure white. Mid-tones for the body, with the brightest values saved for the impact moment.
- **Saturation as focus.** Keep surroundings muted so effects can stand out.
- **One dominant hue**, with complements as small accents.
- **Motion.** The leading edge is the brightest. Timing is a short anticipation, an impact peak in the first quarter of the lifetime, then a smooth fade.
- **Keep it short.** Lingering effects hide silhouettes and cost frame rate.

## Application to SMASH

This matches existing owner rules (element colours, no blinding white or bloom, nothing screen-blocking, craters clearing fast). Add to every VFX brief:
- **Primary element:** what the defender must read (origin, direction, area, timing), for example the shockwave ring on the ground for the Haymaker slam.
- **Secondary:** dust, wisps, accent sparks (Spider-Man's red and blue only as small accents, as the owner specified).
- **Importance tier:** M1, X/C/V, G, ultimate, with relative size and brightness caps.
- **Timeline:** anticipation, peak by 25% of the lifetime, cleared by the stated time.
- **Carrier:** non-mesh (ParticleEmitter, Beam, Trail, flipbook). Green Lantern constructs only as mesh.

## Failure checklist

- [ ] No primary element is named, so everything is equally loud.
- [ ] A basic move's effect rivals an ultimate.
- [ ] A pure white flash lasts more than a frame or two.
- [ ] The effect hides the target's silhouette at gameplay distance.

## Sources

- [official-derived] VFX Apprentice, "10 design tips from the League of Legends VFX style guide", https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips. Read via a fetched summary.
- [official, not opened] Riot VFX style guide PDF, https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf. The Nexus article link redirected and the PDF was not read directly.

## Evidence limits

Riot's rules come from a MOBA viewed from top-down. SMASH has a third-person arena camera, so adapt the scale and distance. The guide was read second-hand.

## Next exercise

Write the primary/secondary/tier table for Spider-Man's Haymaker VFX and review the installed effect against it from the gameplay camera.
