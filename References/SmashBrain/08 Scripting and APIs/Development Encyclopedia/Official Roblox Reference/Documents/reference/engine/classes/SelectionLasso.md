---
title: SelectionLasso — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelectionLasso.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionLasso.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionLasso

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionLasso.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract class for [SelectionPartLasso](SelectionPartLasso.md) and [SelectionPartLasso](SelectionPartLasso.md).


The SelectionLasso class is an abstract class of which the inheritors are able
to be attached to an object of the [Humanoid](Humanoid.md) class or the
[BasePart](BasePart.md) class. They can also be attached to a point in the
tridimensional space indicated by a Vector3 value.


**Inherits:** [GuiBase3d](GuiBase3d.md)

**Descendants:** [SelectionPartLasso](SelectionPartLasso.md), [SelectionPointLasso](SelectionPointLasso.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### SelectionLasso.Humanoid

The Humanoid that the Lasso belongs to, and will come from.


The Humanoid that the Lasso belongs to, and will come from.


**Type:** Humanoid

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
