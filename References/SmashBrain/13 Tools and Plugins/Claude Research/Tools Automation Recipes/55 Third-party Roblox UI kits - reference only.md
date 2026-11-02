---
title: "Third-party Roblox UI kits - reference only"
tags: [tools, figma, ui, kits, community, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Third-party Roblox UI kits: reference only

## Purpose
The brief asked for Figma Community resources for game UI. This note records what one search found and decides how SMASH may use such kits: as references and anti-references, never as shipped art.

## What was found (leads, one search on 2026-10-25)
| Lead | Type | Notes |
| --- | --- | --- |
| Coral Lab "Roblox Game UI Kit" (corallab.gumroad.com) | free Gumroad download | menus in dark and light, splash screens, icons, button states, layered illustrations. Not confirmed as a Figma-native file |
| "Figma UI Components for Studio" (DevForum thread 864263) | free Figma components | 15 components for **Studio plugin** UI, not game HUDs |
| "General UI Kit Lite" (rblx-essentials on itch.io) | free lite version of a paid kit | panels, buttons and sounds. A Studio asset, not Figma |
| Assorted "best free Roblox UI" pages (vcu.edu mirror, pabau) | SEO spam | ignored |

No Figma Community file of a free Roblox **HUD** was found in the search results. Searching Figma Community directly wasn't done (search budget).

## Decision
1. **Don't import third-party kits into the SMASH Figma file as building blocks.**
   - The owner requires the game's own Theme089 / Inked Steel chrome and has specifically banned the generic "AI look". Most free kits *are* that look: rounded rectangles, thin strokes and glossy corners.
   - Licences on Gumroad and itch.io kits vary, and shipping their art can break the terms.
2. **Do use them as anti-references.** Put a kit screenshot next to a SMASH design in review, labelled "what we are not doing". That makes the anti-AI-look checklist concrete.
3. **Studio-plugin UI kits are irrelevant** to player-facing UI.
4. **Genre references** for authored-looking game UI come from shipped games (Persona 5, fighting-game HUDs, hero shooters), as track E documents, not from kits.

## Applying it to SMASH
For a new screen, the reference pack is:
- SMASH's existing Theme089 screens;
- the owner's reference cards (`11 UI and UX/SMASH UI/refs`);
- one or two shipped-game references from track E;
- optionally, one kit screenshot as an explicit anti-reference.

## Failure checklist
- "Starting from a free kit to save time", which brings in the AI look.
- Shipping kit art without a licence check.
- Confusing Studio-plugin component kits with game UI.
- Treating SEO list pages as sources.

## Sources
- One WebSearch on 2026-10-25 ("figma.com community file Roblox UI kit game HUD template free"), with the results listed above. **All are community leads. None was downloaded or opened beyond the search summary.**
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): Theme089 reuse and the no-AI-look rule.

## Evidence limits
Only the search summaries were read. Licences, quality and file formats are unverified.

## Next exercise
None needed. If the owner asks about kits, show this note and two anti-reference screenshots.

Related: [Track P index](INDEX.md) · [53 components](53%20Figma%20components%20variants%20and%20variables%20for%20Theme089.md) · [E UI craft](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md) · [C23 UI plugins](../Tools%20Plugins%20Integrations/23%20UI%20plugins%20-%20AutoScale%20Lite%20Interface%20Tools%20Codify%20UI%20Labs.md)
