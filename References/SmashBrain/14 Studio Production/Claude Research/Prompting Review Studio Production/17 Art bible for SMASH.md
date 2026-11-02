---
title: "Art bible for SMASH (structure proposal)"
tags: [research, claude-campaign, track-f, production, art-bible, style-guide]
date: 2026-10-25
---
# Art bible for SMASH (structure proposal)

Related: [Track F index](INDEX.md) · [Art direction prompt patterns](09%20Art%20direction%20prompt%20patterns.md) · [Distributional convergence and the AI look](07%20Distributional%20convergence%20and%20the%20AI%20look.md) · [VFX readability hierarchy](36%20VFX%20readability%20hierarchy.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [UI direction - Inked Steel](../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)

## Purpose

To propose one consolidated, checkable visual rulebook. Today SMASH's visual rules are spread across a 45 KB dated preferences file, UI notes, workflows and research. An art bible gathers the current state of every rule into explicit values, tie-breakers, approved and rejected examples, and a recurring-mistakes list.

## Mechanism

Public art bibles share a pattern:
- a stated tie-breaker for conflicts (0 A.D.: gameplay over realism);
- light direction with ambiguity resolved;
- shadow as an actual colour value;
- a detail or readability floor (0 A.D. models nothing smaller than a hand);
- a named list of recurring mistakes;
- concrete numbers early (Wesnoth: canvas size, a minimum frame count per attack; Liberated Pixel Cup: camera angle and grid).

Typical sections: visual identity statement, palette, lighting, characters (silhouette, proportions), environments, UI language, VFX, asset standards, prohibitions. An art bible works because it is *consulted*: it is the brief's source of truth.

The makko review notes a gap that matters to AI pipelines. Bibles assume a human artist who gets feedback. Generated work needs an explicit list of properties that must stay constant every time.

## Application to SMASH: proposed table of contents

1. **Identity:** "Injustice: Gods Among Us in Roblox form". Comic-bold, physical, high detail. Tie-breakers: readability at gameplay distance first; owner's newest dated word over older notes; approved in-game method over outside references.
2. **Characters:** blocky slim R6 for all heroes (female included, 2026-10-24). Lantern skin method. Catalog hair, best match. Recessed lenses inside masks. Measured head (about 1.19 studs).
3. **Surfaces:** flat bold comic suits with shading, seams, muscle highlights and material texture (2026-10-25). No text, links or hashtags in textures.
4. **UI:** Theme089/Inked Steel and Inked Plate kit values. Banned patterns. Subtitle style (plain white text, no background).
5. **VFX:** non-mesh carriers. Element colours. No blinding white or bloom. Primary/secondary hierarchy. Fast clearing. Green Lantern exception.
6. **Animation:** rigid R6 limits, approved locomotion pack, quality vocabulary (coil, successive breaking, apex hang, settle).
7. **Maps:** high-detail meshes, quick-clearing craters.
8. **Recurring mistakes:** shells, basic hair, AI-look borders, sprites as effect bodies, see-through afterimages for Flash, the mirrored import, tight-crop reference misreads.
9. **Approved and rejected galleries** (links to images).

Each line links back to its dated source in Owner preferences, so the bible stays a view and does not become a second source of truth that drifts.

## Failure checklist

- [ ] The bible contradicts a newer dated preference (it was not updated).
- [ ] Rules are adjectives without values.
- [ ] No recurring-mistakes section.
- [ ] Helpers are briefed from the 45 KB file instead of the relevant bible section.

## Sources

- [community lead] makko.ai review of 0 A.D., Liberated Pixel Cup, Wesnoth and Riot VFX guides, https://blog.makko.ai/what-public-game-art-bibles-say/. Read via summary.
- [community lead] Ixie Gaming, art pipelines from style guide, https://www.ixiegaming.com/blog/high-performance-game-art-pipelines-from-style-guide-to-engine-ready/ (search summary).
- [vault] Owner preferences (visual style and 2026-10-24/25 sections). Read.

## Evidence limits

This is a structure proposal. The bible itself has not been written in this track because it needs an owner-facing consolidation pass. The public bibles were reviewed second-hand.

## Next exercise

Draft sections 2 and 4 (characters, UI) as `Rules/Art bible.md` with links to their dated sources, and ask the owner to confirm them.
