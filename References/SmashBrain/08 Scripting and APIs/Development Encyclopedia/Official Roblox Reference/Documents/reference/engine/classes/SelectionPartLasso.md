---
title: SelectionPartLasso — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelectionPartLasso.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionPartLasso.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionPartLasso

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionPartLasso.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An instance used to display a "lasso" between a [Humanoid](Humanoid.md) Torso and a
[BasePart](BasePart.md).


An instance used to display a "lasso" between a [Humanoid](Humanoid.md) Torso and a
[BasePart](BasePart.md). It should be noted that the [GuiBase3d.Transparency](GuiBase3d.md)
property doesn't currently work.


**Inherits:** [SelectionLasso](SelectionLasso.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** SelectionPartLasso has been deprecated. Developers are advised to use the
`Class.Beam` object instead.


**Memory Category:** Instances

## Properties

### SelectionPartLasso.Part

Sets the target of the lasso object.


Sets the target of the lasso object.


**Type:** BasePart

**Deprecation Message:** SelectionPartLasso has been deprecated. Developers are advised to use the
`Class.Beam` object instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
