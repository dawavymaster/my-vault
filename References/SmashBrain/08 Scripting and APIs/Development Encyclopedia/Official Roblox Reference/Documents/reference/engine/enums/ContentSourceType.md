---
title: ContentSourceType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ContentSourceType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ContentSourceType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ContentSourceType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ContentSourceType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The source type of a [Content](../datatypes/Content.md) value.


The source type of [Content](../datatypes/Content.md) value. Indicates which properties of a
[Content](../datatypes/Content.md) contain the referenced content.


## Items

### None

Empty value with no source type. Does not reference any content or hold
any non‑`nil` value.


**Value:** 0

### Uri

An [asset URI](../../../projects/assets/index.md#asset-uris) `string`
value contained in [Content.Uri](../datatypes/Content.md).


**Value:** 1

### Object

A non-`nil` [Object](../classes/Object.md) reference contained in
[Content.Object](../datatypes/Content.md).


**Value:** 2

### Opaque

A non-`nil` `Opaque` reference contained in [Content.Opaque](../datatypes/Content.md).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
