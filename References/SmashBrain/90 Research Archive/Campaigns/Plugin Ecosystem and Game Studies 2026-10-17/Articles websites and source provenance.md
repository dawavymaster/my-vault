---
title: "Articles websites and source provenance"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Articles websites and source provenance

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Sources inspected

The independently written [Eclipse tutorial index](https://eclipseanimator.wiki/tutorials/) is useful for finding chapter links to just7 and Nisky. It is not the plugin creator's documentation. Its chapter links led to the Nisky walkthrough reviewed in this collection. Independent sites that summarize the same creator video are dependent sources, not several independent confirmations of a feature.

The primary Roblox [ParticleEmitters guide](https://create.roblox.com/docs/effects/particle-emitters) explains lifetime-driven properties, orientation options and the cost of large or overlapping transparent particles. The primary [Beams guide](https://create.roblox.com/docs/effects/beams) describes attachment-based endpoints and warns that visual quality varies with graphics settings. Those engine facts support the experiments in the non-mesh lab; the lab's concrete recipes are original proposals, not official optimal values.

Riot's [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) frames readability around recognizable silhouettes, attention proportional to gameplay significance and restrained noise. It also discusses effects matching gameplay boundaries. [Behind the Scenes of VFX Updates](https://www.leagueoflegends.com/en-us/news/dev/dev-behind-the-scenes-of-vfx-updates/) prioritizes correcting misleading indicators and readability ahead of thematic embellishment. These are primary production accounts from a different game, not evidence that Roblox has identical rendering or combat constraints.

## Original evidence-handling method

For every useful source, record three fields: what was actually observed, what the author claims, and what we propose to do in SMASH. A creator's video caption can establish that they associate a piece with Eclipse; it cannot prove the exported runtime behavior. A repository can establish a method in a certain revision; it cannot prove the user's installed module has it. A popular game's visual can inspire a shape or rhythm; it cannot reveal its hidden server logic.

Resolve identity before aggregating results. Eclipse may refer to unrelated software. VFX Forge searches return unrelated Unity repositories, VFX channels, studios named Forge and a Roblox game called The Forge. Reject those as plugin documentation unless an explicit source connects them to zilibobi's tool. Do not download a same-name repository and treat it as the user's plugin.

Keep dates and versions attached to the conclusion. The 2023 Garou video is a historical aesthetic comparison, while the Nisky Eclipse guide is from October 2026. Neither should be silently presented as a current exhaustive feature list. A future assistant should be able to determine whether a source needs rechecking without reading the whole archive.

Community dissatisfaction is valuable as a source of test cases. It is weak evidence for a general verdict. One camera glitch report should prompt a minimal reproduction; it should not become “Eclipse cameras are broken.” Likewise, a flashy short should prompt a multi-view readability test, not “this is AAA quality.” Evaluate actual artifacts with the task's acceptance conditions.

Related: [Source ledger](Records/source-ledger.json) · [Cross-game transfer](Cross-game%20animation%20and%20VFX%20transfer.md).
