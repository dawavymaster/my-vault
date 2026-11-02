---
title: "Collision proxies that respect visible openings"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Collision proxies that respect visible openings

Roblox collision fidelity is an approximation; even its precise decomposition is not a one-to-one visual mesh. [Official mesh collision guidance](https://create.roblox.com/docs/parts/meshes).

SMASH collision should support movement and combat around the asset's meaningful shape. A doorway, arch, bench gap or railing opening must be evaluated as playable space, not merely as a visible hole. A broad collision approximation can seal that opening even when the art looks clear. Conversely, overly detailed collision can catch movement on small decorative features that should not determine navigation.

Define the intended interaction surface first. Separate decorative complexity from the simple shape a moving avatar should encounter. A collision proxy may need fewer features than the visual mesh while preserving important passages and cover boundaries. Do not assume that selecting the most detailed setting is the best answer for every object.

The failure case is a hero stopped by an invisible barrier inside an arch, or a dash catching on individual stones along a wall. For future validation, inspect collision visualization and traverse the asset using the relevant avatar sizes and approved movement modes. Check walking, turning close to edges and approaching at shallow angles. Compare projectile or line-of-sight expectations separately because their queries may use different filters. Record the proxy's intentional deviations from the art. Any gameplay-affecting collision change needs its own implementation review; these notes describe how to identify and evaluate the mismatch without claiming the current arena has been tested.

Related: [Discipline index](INDEX.md) · [Pivots and true dimensions through the importer](Pivots%20and%20true%20dimensions%20through%20the%20importer.md) · [Distance simplification that protects the silhouette](Distance%20simplification%20that%20protects%20the%20silhouette.md) · [Asset acceptance when documentation and previews disagree](Asset%20acceptance%20when%20documentation%20and%20previews%20disagree.md)

## Sources and evidence scope

- [Roblox - Meshes](https://create.roblox.com/docs/parts/meshes)

<!-- development:bridge -->
## Cross-discipline consequence

[Clearance envelopes for walking turning and dashing](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md) — Collision simplification must preserve the playable opening for approved motion.
<!-- /development:bridge -->
