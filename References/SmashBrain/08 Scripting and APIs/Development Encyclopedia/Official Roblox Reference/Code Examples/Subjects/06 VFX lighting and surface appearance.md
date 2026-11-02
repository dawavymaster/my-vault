---
title: "06 VFX lighting and surface appearance"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 06 VFX lighting and surface appearance

Read for beams, particle recipes, sky/light settings and surface appearance. Native carriers can imply depth without physically volumetric rendering; unrelated mesh APIs are routed separately.

These are imported documentation fragments, not reviewed implementations. Name each carrier and spatial owner, then plan side/rear/background tests and measured workload checks instead of assuming a front-view effect is complete.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

For carrier definitions and guides beyond this small literal-fence subset, use [the effects guide index](../../Indexes/effects.md); exported file counts do not measure the complete VFX documentation coverage.

## Context groups

13 unique files are reachable through 14 source occurrences in 10 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### environment/skybox.md

[Read the containing document](../../Documents/environment/skybox.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/41/skybox--41f93854578f86a9b054.luau) · [all provenance](../Snippets/41/skybox--41f93854578f86a9b054.provenance.json) — Orientation

### parts/textures-decals.md

[Read the containing document](../../Documents/parts/textures-decals.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/2f/textures-decals--2f81eb93320ad7e420b4.luau) · [all provenance](../Snippets/2f/textures-decals--2f81eb93320ad7e420b4.provenance.json) — Animate textures

### reference/engine/classes/Beam.md

[Read the containing document](../../Documents/reference/engine/classes/Beam.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/c7/beam--c7de24145d5926dfad49.luau) · [all provenance](../Snippets/c7/beam--c7de24145d5926dfad49.provenance.json) — Beam.Color
- [Fence 2 — 6 lines](../Snippets/c6/beam--c6135bd4d1808285b245.luau) · [all provenance](../Snippets/c6/beam--c6135bd4d1808285b245.provenance.json) — Beam.Transparency

### reference/engine/classes/Lighting.md

[Read the containing document](../../Documents/reference/engine/classes/Lighting.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/e8/lighting--e817321116c742ebf06e.luau) · [all provenance](../Snippets/e8/lighting--e817321116c742ebf06e.provenance.json) — Lighting.TimeOfDay

### reference/engine/classes/Sky.md

[Read the containing document](../../Documents/reference/engine/classes/Sky.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/41/skybox--41f93854578f86a9b054.luau) · [all provenance](../Snippets/41/skybox--41f93854578f86a9b054.provenance.json) — Sky.SkyboxOrientation

### tutorials/use-case-tutorials/lighting/create-flickering-lights.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/lighting/create-flickering-lights.md) before combining or changing these fragments.

- [Fence 1 — 59 lines](../Snippets/4b/create-flickering-lights--4b9b8c56a5c82edc00d3.luau) · [all provenance](../Snippets/4b/create-flickering-lights--4b9b8c56a5c82edc00d3.provenance.json) — Script the light flicker

### tutorials/use-case-tutorials/vfx/create-volcanoes.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/vfx/create-volcanoes.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/fb/create-volcanoes--fb11f5f173d88abc1747.luau) · [all provenance](../Snippets/fb/create-volcanoes--fb11f5f173d88abc1747.provenance.json) — Smoke plume

### tutorials/use-case-tutorials/vfx/create-waterfalls.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/vfx/create-waterfalls.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/02/create-waterfalls--02db2f4fb5a90a2f1178.luau) · [all provenance](../Snippets/02/create-waterfalls--02db2f4fb5a90a2f1178.provenance.json) — Configure foam
- [Fence 2 — 2 lines](../Snippets/50/create-waterfalls--50bfb83b6f9814b8c85f.luau) · [all provenance](../Snippets/50/create-waterfalls--50bfb83b6f9814b8c85f.provenance.json) — Configure mist

### tutorials/use-case-tutorials/vfx/laser-traps-with-beams.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/vfx/laser-traps-with-beams.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/44/laser-traps-with-beams--4409928b4c59db66a237.luau) · [all provenance](../Snippets/44/laser-traps-with-beams--4409928b4c59db66a237.provenance.json) — Script damage behavior

### tutorials/use-case-tutorials/vfx/use-particles-for-explosions.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/vfx/use-particles-for-explosions.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/2f/use-particles-for-explosions--2f9d91f47dcef06eb954.luau) · [all provenance](../Snippets/2f/use-particles-for-explosions--2f9d91f47dcef06eb954.provenance.json) — Script setup
- [Fence 2 — 16 lines](../Snippets/ad/use-particles-for-explosions--ad2bb5c1a8d6df1aea46.luau) · [all provenance](../Snippets/ad/use-particles-for-explosions--ad2bb5c1a8d6df1aea46.provenance.json) — Script setup
- [Fence 3 — 17 lines](../Snippets/d5/use-particles-for-explosions--d599e5c5dac78adab8fc.luau) · [all provenance](../Snippets/d5/use-particles-for-explosions--d599e5c5dac78adab8fc.provenance.json) — Play the explosion

## Related responsibilities

[All subjects](../README.md) · [Animation rigs and character presentation](04%20Animation%20rigs%20and%20character%20presentation.md) · [Audio sound and voice interfaces](07%20Audio%20sound%20and%20voice%20interfaces.md) · [Profiling diagnostics scheduling and parallel work](14%20Profiling%20diagnostics%20scheduling%20and%20parallel%20work.md)

