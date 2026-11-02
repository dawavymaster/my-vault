---
title: NameOcclusion — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/NameOcclusion.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NameOcclusion.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NameOcclusion

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NameOcclusion.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The NameOcclusion Enum is used to set the [Humanoid.NameOcclusion](../classes/Humanoid.md)
property.


`NameOcclusion` controls whether overhead name labels on [Humanoid](../classes/Humanoid.md)
characters are hidden when solid geometry blocks the line of sight between the
viewer and the character. When the local player's
[Humanoid.NameOcclusion](../classes/Humanoid.md) is set to `EnemyOcclusion` or `OccludeAll`, the
engine performs a raycast; if the character's head is behind a solid part, the
name label is not rendered for that frame. Setting the value to `NoOcclusion`
skips the raycast entirely and names are always visible regardless of
intervening geometry.


## Items

### NoOcclusion

Do not occlude (hide) any humanoid names.


**Value:** 0

### EnemyOcclusion

Occlude (hide) all enemy humanoid names.


**Value:** 1

### OccludeAll

Occlude (hide) all humanoid names.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
