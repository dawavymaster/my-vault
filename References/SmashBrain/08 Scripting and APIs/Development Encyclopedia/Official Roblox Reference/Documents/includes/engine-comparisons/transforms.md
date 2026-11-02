---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/engine-comparisons/transforms.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/engine-comparisons/transforms.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/engine-comparisons/transforms.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

{props.engine}'s transforms and Roblox's [CFrames](../../reference/engine/datatypes/CFrame.md) serve similar purposes in representing 3D transformations of objects:

- Both transforms and [CFrames](../../reference/engine/datatypes/CFrame.md) represent the position and rotation of an object in 3D space. Transforms include scale, whereas Roblox uses a [BasePart.Size](../../reference/engine/classes/BasePart.md) property that isn't part of the [CFrame](../../reference/engine/datatypes/CFrame.md).
- Both support multiplication for complex transformations and have built-in methods for other manipulations.

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
