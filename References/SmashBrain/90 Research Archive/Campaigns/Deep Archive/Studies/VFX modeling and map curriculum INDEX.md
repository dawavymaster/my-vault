---
title: VFX modeling and map curriculum
date: 2026-10-14
tags: [smash, research, vfx, modeling, maps, curriculum]
---

This curriculum connects effect construction, Blender model quality and arena-map design. It is written for SMASH’s battleground-fighter format: strong silhouettes, readable attacks, useful escape routes and responsive movement take priority over decorative density. The owner’s current scope is written research and tutorial/reference videos. This lane does not supply or adopt models, material packs, HDRIs or other raw assets.

## Review status

The 27 video candidates total 12 hours 39 minutes 59 seconds according to creator or public YouTube metadata. Their titles, uploaders and durations were checked; their footage and audio were not played in this research lane. The study notes combine checked primary documentation with original design exercises. They do not claim tutorial outcomes have been reproduced or that the current game has been tested. Root-managed downloads and subsequent visual reviews should be recorded separately.

No exact video ID from these candidates appeared in the existing Quality Expansion reference-note text at the time of this check. That is an identifier comparison, not a guarantee that the same topic or creator has never been referenced elsewhere. Public tutorial availability does not establish a CC0 or CC-BY license for the video or its linked project files.

## Study sequence

- [Sprite and flipbook authoring for nonmesh effects](VE01%20Sprite%20and%20flipbook%20authoring%20for%20nonmesh%20effects.md): Design readable sprites and image sequences before adding particle density.
- [Lightning trails and beams with readable power paths](VE02%20Lightning%20trails%20and%20beams%20with%20readable%20power%20paths.md): Keep lightning, beams, trails and afterimages connected to a clear action.
- [Materialization shields and disappearance states](VE03%20Materialization%20shields%20and%20disappearance%20states.md): Give shields and constructs coherent formation, impact and cleanup states.
- [Fire ice smoke and impacts as distinct materials](VE04%20Fire%20ice%20smoke%20and%20impacts%20as%20distinct%20materials.md): Make fire, ice, dust and impact responses behave like distinct materials.
- [Smooth model silhouettes topology and sculpting](VE05%20Smooth%20model%20silhouettes%20topology%20and%20sculpting.md): Separate silhouette geometry, shading, topology and sculpted detail.
- [Modular kits UV density and material consistency](VE06%20Modular%20kits%20UV%20density%20and%20material%20consistency.md): Build reusable arena kits with consistent scale, UVs and surface detail.
- [Kahndaq sand rock and organic terrain transitions](VE07%20Kahndaq%20sand%20rock%20and%20organic%20terrain%20transitions.md): Apply Kahndaq’s dusty sand direction to usable arena terrain.
- [Gotham and Metropolis arena composition and navigation](VE08%20Gotham%20and%20Metropolis%20arena%20composition%20and%20navigation.md): Design Gotham and Metropolis around engagement, escape and orientation.
- [Cinematic sets lighting and camera clearance](VE09%20Cinematic%20sets%20lighting%20and%20camera%20clearance.md): Stage cinematic sets around readable poses and camera clearance.
- [Arena runtime budgets collision destruction and VFX readability](VE10%20Arena%20runtime%20budgets%20collision%20destruction%20and%20VFX%20readability.md): Test overlap, collision, destruction, remote effects and streaming together.

## Practical order for the next production study

Begin with one small arena pocket and one representative attack. Use placeholder geometry to establish route width, camera clearance and an escape path. Study the curved shapes and collision of the central obstacle before adding texture detail. Then add a single effect whose source, path and impact remain readable against that environment. This creates a bounded comparison that reveals whether a problem comes from the animation, effect, material, camera or map.

For models, prioritize Jonathan Lampel’s topology workshop, Pedro Augusto’s hard-surface talk and Josh Gambrell’s trim-sheet lesson. For map construction, pair Polygon Runway’s modular study with Ryan King’s terrain installments. For effects, start with Simon Trümpler’s texture talk, one Pierrick Picaut source-art session and the Gabriel Aguiar tutorial closest to the intended power. Watching every video in order is unnecessary; record the decisions and unresolved questions from the relevant one, then test an original small exercise.

Kahndaq studies should retain dusty, gritty sand and restrained gold. Gotham studies should maintain clear dark character silhouettes against layered architecture. Metropolis studies should use cleaner broad surfaces without making bright attacks disappear into bright scenery. These are proposed adaptations of the owner’s direction, not edits to existing maps.

## Verified tutorial and reference video candidates

IDs below match [the candidate manifest](../Records/vfx_media_candidates.json). Durations are metadata values, not manual playback measurements. The manifest preserves exact URLs, source provenance, subject, proposed SMASH use, license status and download notes.

| ID | Creator or speaker | Video | Duration |
| --- | --- | --- | --- |
| DAV001 | Gabriel Aguiar | [Unity VFX Graph - Materialize Objects Effect Tutorial](https://www.youtube.com/watch?v=S6CDLfXQZ78) | 17:23 |
| DAV002 | Gabriel Aguiar | [Unity VFX Graph - Electric Arc Tutorial](https://www.youtube.com/watch?v=8NWqTKYEIlU) | 16:04 |
| DAV003 | Gabriel Aguiar | [Unity VFX Graph - Sword Slash Tutorial](https://www.youtube.com/watch?v=Er99e0OOBgc) | 16:17 |
| DAV004 | Gabriel Aguiar | [Unity VFX Graph - Stylized Laser Beam Tutorial](https://www.youtube.com/watch?v=_SaBXY-Ejqo) | 20:27 |
| DAV005 | Gabriel Aguiar | [Unity VFX Graph - Dragon Fire Breath Tutorial](https://www.youtube.com/watch?v=cZRp8Jr1xx0) | 19:10 |
| DAV006 | Gabriel Aguiar | [Unity VFX Graph - Fire Tornado Effect Tutorial](https://www.youtube.com/watch?v=gLWe_Wzc8Xc) | 19:44 |
| DAV007 | Gabriel Aguiar | [Unity VFX Graph - Shield Effect Tutorial](https://www.youtube.com/watch?v=IZAzckJaSO8) | 18:11 |
| DAV008 | Gabriel Aguiar | [Unity VFX Graph - Stylized Smoke Tutorial](https://www.youtube.com/watch?v=dPJQuD93-Ks) | 13:38 |
| DAV009 | Gabriel Aguiar | [Unity VFX Graph - Meteor Rain Tutorial ( Trails + Trigger Events )](https://www.youtube.com/watch?v=w3Xzzs1TWpk) | 18:26 |
| DAV010 | Gabriel Aguiar | [STYLIZED FIRE in Unity VFX Graph Tutorial](https://www.youtube.com/watch?v=XQlFokCzU6M) | 20:17 |
| DAV011 | Gabriel Aguiar | [Unity VFX Graph - Ice Attack Tutorial](https://www.youtube.com/watch?v=gfOaGvNQ28U) | 24:25 |
| DAV012 | Gabriel Aguiar | [Unity Shader Graph - Stylized Trails Tutorial](https://www.youtube.com/watch?v=wvK6MNlmCCE) | 17:32 |
| DAV013 | Gabriel Aguiar | [Unity Shader Graph - Toxic Waterfall Effect Tutorial](https://www.youtube.com/watch?v=uOhWT6TxZgE) | 19:27 |
| DAV014 | Gabriel Aguiar | [Unity 5 - Game Effects VFX - Cartoon Boom Explosion](https://www.youtube.com/watch?v=hlGZsUkAmsc) | 18:43 |
| DAV015 | Gabriel Aguiar | [CHARACTER TRAIL TUTORIAL in Unity](https://www.youtube.com/watch?v=7vvycc2iX6E) | 15:11 |
| DAV016 | Pierrick Picaut | [How I create stylised 2D VFX in Blender](https://www.youtube.com/watch?v=jJyP5pLJxqk) | 34:15 |
| DAV017 | Pierrick Picaut | [How I create stylised 2D VFX for my character animation](https://www.youtube.com/watch?v=JGASKaCDf-Y) | 2:04:55 |
| DAV018 | Ben Cloward | [Flipbook Animation - UE4 Materials 101 - Episode 5](https://www.youtube.com/watch?v=ZWAF_f2aP9s) | 16:48 |
| DAV019 | Simon Trümpler | [How to (Not) Create Textures for VFX](https://www.youtube.com/watch?v=KaNDezgsg4M) | 54:34 |
| DAV020 | Josh Gambrell | [Trim Sheets: A Complete Tutorial](https://www.youtube.com/watch?v=sny8ot97Ixc) | 49:25 |
| DAV021 | Ian Hubert | [World Building in Blender - Ian Hubert](https://www.youtube.com/watch?v=whPWKecazgM) | 35:44 |
| DAV022 | Polygon Runway | [Modular Buildings Tutorial in Blender 2.92 — Polygon Runway](https://www.youtube.com/watch?v=I53joCFVJmo) | 18:03 |
| DAV023 | Ryan King Art | [Creating Realistic Rocky Mountains in Blender - Part 1 (Tutorial)](https://www.youtube.com/watch?v=n-c2MMLmNBw) | 18:49 |
| DAV024 | Ryan King Art | [Creating Realistic Rocky Mountains in Blender - Part 2 (Tutorial)](https://www.youtube.com/watch?v=O7o6lNBbaBQ) | 14:55 |
| DAV025 | Jonathan Lampel | [Building Good Topology and Retopology — Blender Conference 2024](https://www.youtube.com/watch?v=PAK5zQONgvs) | 50:29 |
| DAV026 | Pedro Augusto | [Hardsurface Modeling Techniques for Games](https://www.youtube.com/watch?v=UlUuwrXoWis) | 33:52 |
| DAV027 | Leonardo Betancur Díaz | [The Sculpting, Modeling and Node tools - key players in the game art pipe — Blender Conference 2025](https://www.youtube.com/watch?v=ETzWo2xUCbE) | 33:15 |

## What to record when viewing

For each selected video, record the version and the precise section actually watched. Separate the creator’s explanation from your own interpretation. Capture a few meaningful frames only when they support a concrete observation: a silhouette change, an edge treatment, an impact phase or a topology decision. Do not describe motion from a thumbnail. Do not infer frame counts, exact camera angles or performance from an unmeasured clip.

Translate the visual problem into Roblox deliberately. Blender renders, Unity VFX Graph and Unreal materials may use features that have no direct counterpart in the game’s current pipeline. Preserve the visual intent with supported objects and the established project transforms. Compare the result in actual combat, including misses, interruptions and multiple remote players. Store the resulting evidence with the eventual implementation task rather than marking the research note as a completed game fix.

## Evidence and scope records

- [Video candidate metadata](../Records/vfx_media_candidates.json)
- [Study validation manifest](../Records/vfx_studies_manifest.json)

This collection is a curriculum and research archive. It does not change damage, rigs, character movement, VFXForge settings, map geometry or live Studio scripts.

Related: [Archive](../INDEX.md) · [Study index](INDEX.md) · [Media library](../Media/INDEX.md)
