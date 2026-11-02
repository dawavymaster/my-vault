---
title: Shape language for effects
tags: [vfx, principles, shape, design]
date: 2026-10-25
---
# Shape language for effects

## Purpose
Choose silhouettes that say what the force is before colour or detail does. Use this when picking textures, flipbook frames and beam profiles for a hero.

## Mechanism (own words)
Character design's shape language carries straight into effects: circles read soft or friendly, squares read stable, triangles read dangerous or fast. Riot's head of creative says strong VFX artists understand balanced and imbalanced shapes and can make one simple shape expressive through timing alone. Riot's style guide asks for hand-drawn shapes that mix hard and soft edges. It rules out photo textures and noisy procedural detail, and it warns that stacking too many alpha shapes makes forms illegible. Genshin's anime look stacks hard-edged, jagged, vector-like shapes. Its slashes have a sharp front edge and an expanding tail, and its impacts use radial "manga action lines".

Rules for SMASH:
- **Direction lives in asymmetry.** A teardrop or crescent points; a circle doesn't. Projectile, dash and slash textures need a heavy leading edge and a tapering tail.
- **Impact means radial and spiky.** Blunt hits get bright, spiky starbursts; cuts get a thin slash line across the target (the hit-spark convention).
- **Energy uses clean curves; matter uses broken clumps.** Beams, auras and lantern energy use smooth, continuous curves. Dust, rock and ice use angular fragments.
- **Soft or hard depends on the job.** The primary layer gets a hard edge so it reads at distance. Secondary layers get soft, blurred edges and act as texture only.
- **One shape family per hero.** Thor is forked and angular. Superman is clean circles and rings. Green Lantern is geometric, hard-edged energy. Flash is thin streaks.

## Roblox recipe
Texture set per hero. Author in Figma at 256 or 512 px, white on transparent, and add colour with `Color`:

| Texture | Shape | Use |
|---|---|---|
| T_Core | hard 4- to 8-point star with a bright centre | impact core |
| T_Streak | long tapered spike, heavy end at the top of the image | `VelocityParallel` sparks and speed lines |
| T_Ring | thin ring at 6-10% of the width, slightly broken | shockwave |
| T_Crescent | crescent with a sharp outer edge | slash arc, swipe |
| T_Puff | soft but lumpy cloud with 3-5 lobes | dust, smoke |
| T_Shard | angular fragment, 2-3 variants per flipbook cell | debris, ice |

Keep 8-12% transparent padding on each edge. Check every texture against the [texture moderation note](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md): no text, links or symbols.

## Failure checklist
- A soft round blob used for a directional attack.
- Soft and hard shapes at equal weight, so neither reads.
- More than three overlapping alpha shapes in the core region.
- Photo smoke or noise textures that clash with the cel look.
- One hero's effects mix shape families for no reason.

## Sources
- [Riot head of creative on VFX artists](https://www.vfxapprentice.com/blog/riot-games-head-creative-vfx-artist-needs): read; balanced and imbalanced shapes, timing on a simple shape.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; hand-drawn shapes, alpha stacking.
- [Genshin stylized VFX breakdown](https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown): read; hard-edged layered shapes, slash front edge, radial lines.
- Search-result summaries only: character shape language (a Binus design article) and the hit-spark convention (TVTropes "Hit Spark").

## Evidence limits
The shape-to-hero mapping is an original proposal. Check it against each hero's vault note and the owner's reference clips before use.

## Next test
Make two versions of T_Core, one round and one spiky, with the same timing. Show both on an M1 to a reviewer at gameplay distance and ask which reads as the harder hit.

Related: [Track index](INDEX.md) · [Motion and the leading edge](06%20Motion%20and%20the%20leading%20edge.md) · [Flipbook authoring](07%20Flipbook%20authoring%20for%20Roblox.md)
