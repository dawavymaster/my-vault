---
title: GeneratedFolder — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GeneratedFolder.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeneratedFolder.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GeneratedFolder

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeneratedFolder.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container that stores [ProceduralModel](ProceduralModel.md) generation results.


`GeneratedFolder` is a container used to represent non-source-of-truth data in
the [DataModel](DataModel.md). These are branches that are deterministically generated
from other parts of the [DataModel](DataModel.md) instead of containing
source-of-truth data.

`GeneratedFolder` is primarily used by [ProceduralModel](ProceduralModel.md) to store
generation results. It can also be used by plugins or other tools to organize
generated content.


**Inherits:** [Folder](Folder.md)

**Memory Category:** BaseParts

## Methods

### GeneratedFolder:SetPrimaryPart

Specifies which part within the `GeneratedFolder` should be set as the
[PrimaryPart](Model.md) of the [ProceduralModel](ProceduralModel.md).


This method allows a generator module to specify which part within the
`GeneratedFolder` should be set as the
[PrimaryPart](Model.md) of the [ProceduralModel](ProceduralModel.md) that
results get parented to.

Generation of results happens outside of the [DataModel](DataModel.md) and doesn't
have direct access to the [ProceduralModel](ProceduralModel.md) instance being
generated. As a result, the generator must use this method instead of
setting the [PrimaryPart](Model.md) directly.


**Parameters**

- part (`BasePart`): The [BasePart](BasePart.md) inside this `GeneratedFolder` to designate as the
[PrimaryPart](Model.md) of the resulting
[ProceduralModel](ProceduralModel.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#generatedfolder) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
