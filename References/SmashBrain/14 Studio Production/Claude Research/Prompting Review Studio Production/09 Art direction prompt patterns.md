---
title: "Art direction prompt patterns"
tags: [research, claude-campaign, track-f, prompting, art-direction, visual]
date: 2026-10-25
---
# Art direction prompt patterns

Related: [Track F index](INDEX.md) · [Art bible for SMASH](17%20Art%20bible%20for%20SMASH.md) · [Examples and anti-examples](03%20Examples%20and%20anti-examples.md) · [Master prompt pack](34%20Master%20prompt%20pack.md) · [VFX readability hierarchy](36%20VFX%20readability%20hierarchy.md)

## Purpose

To write visual briefs in terms that can be checked: observable properties, explicit values, tie-breakers and a named method. "Make it detailed" or "make it fluid" cannot be checked.

## Mechanism

Four patterns, taken from public art bibles, Riot's VFX guide and Anthropic's design guidance:

1. **Observable properties, not adjectives.** Translate "detailed" into seam lines, shading bands, muscle highlights and material texture. Translate "fluid" into successive breaking, hip-shoulder coil, arcs, apex hang and settle. The owner did this himself on 2026-10-25 for the Haymaker. Do it for him every time.
2. **Explicit values where they decide the look.** Public art bibles state light direction, shadow colour and grid sizes as actual values, not moods ([makko review](https://blog.makko.ai/what-public-game-art-bibles-say/)). Use real numbers: R6 head about 1.19 studs, lens recess 0.023 studs, VFX gone by about 1.5 s.
3. **Tie-breakers.** 0 A.D.'s bible says gameplay beats realism when they conflict. SMASH needs its own: readability at gameplay distance beats detail; the owner's latest dated word beats older notes; approved in-game method beats outside references for construction.
4. **Hierarchy.** Riot separates primary elements (the gameplay signal: high contrast, clear silhouette) from secondary flavour (lower value and opacity). Name the primary read in every brief.

Plus Anthropic's altitude rule: specific enough to steer, loose enough to leave craft.

## Application to SMASH

Brief skeleton for any visual asset:
- **Read at distance:** what must be recognisable at gameplay camera distance (silhouette, emblem, colour blocks).
- **Construction method:** named approved example (for example, lantern method).
- **Observable detail list:** 5 to 8 concrete features from the reference.
- **Values:** sizes, colours (from the reference image, sampled), timings.
- **Tie-breaker:** which rule wins if two conflict.
- **Banned:** the specific clichés (shells, AI-look strokes, sprites as effect bodies).

## Failure checklist

- [ ] My brief has an adjective with no observable translation.
- [ ] No primary read is named.
- [ ] Colours are described in words when the reference could be sampled.
- [ ] No tie-breaker, so the helper chose detail over readability.

## Sources

- [community lead] makko.ai review of four public art bibles, https://blog.makko.ai/what-public-game-art-bibles-say/. Read via summary.
- [official-derived] Riot VFX style guide via VFX Apprentice, https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips. Read. The original PDF, https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf, was not opened.
- [official] Anthropic frontend design blog (specificity altitude), https://www.claude.com/blog/improving-frontend-design-through-skills. Read via summary.

## Evidence limits

These are craft conventions from other studios, adapted to SMASH. They have not been measured on SMASH deliveries.

## Next exercise

Rewrite the owner's 2026-10-25 skin feedback ("too simple; add shading, seams, muscle highlights, material texture") into an observable detail list for OG Captain America. Check the next Figma design against it item by item.
