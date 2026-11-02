---
title: SelectionPointLasso — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelectionPointLasso.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionPointLasso.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionPointLasso

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionPointLasso.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A 3D GUI object which displays a lasso between the defined Humanoid and a
given Vector3 point.


**Inherits:** [SelectionLasso](SelectionLasso.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The SelectionPointLasso class is deprecated. It should not be used for new
work.


**Memory Category:** Instances

## Properties

### SelectionPointLasso.Point

Sets the Vector3 target of the lasso object.


Sets the Vector3 target of the lasso object.


**Type:** Vector3

**Deprecation Message:** SelectionPartLasso has been deprecated. Developers are advised to use the
`Class.Beam` object instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
