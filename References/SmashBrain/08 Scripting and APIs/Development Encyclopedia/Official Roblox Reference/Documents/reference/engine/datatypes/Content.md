---
title: Content — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Content.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Content.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Content

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Content.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a reference to asset content stored externally or as an object
within the place.


The `Content` data type represents a reference to asset content stored
externally or as an object within the place, wrapping a single value of one of
the supported [ContentSourceType](../enums/ContentSourceType.md) values.

##### Warning

Replication is not yet supported for [Object](Content.md) values.
When an [Instance](../classes/Instance.md) with a [Content](Content.md) property containing a
[Object](Content.md) value is replicated, an unusable placeholder
[Object](../classes/Object.md) of the same type will be used instead of the [Object](../classes/Object.md)
itself, and any attempt to read or write the contents of that placeholder
object will throw. These placeholder objects will render as a cyan and magenta
checkerboard pattern.

This will be replaced with standard replication behavior in the future. For
now, do not use [EditableImage](../classes/EditableImage.md) or [EditableMesh](../classes/EditableMesh.md) as
[Content](Content.md) on the server on an [Instance](../classes/Instance.md) that can replicate to
clients.


## Constructors

### Content.fromUri

Returns a new `Content` with an
[asset URI](../../../projects/assets/index.md#asset-uris) `string` value
referencing content external to the place.


Returns a new `Content` with an
[asset URI](../../../projects/assets/index.md#asset-uris) `string` value
referencing content external to the place.

[Content.SourceType](Content.md) will be [Uri](../enums/ContentSourceType.md), and
[Content.Uri](Content.md) will contain a non‑`nil` `string` value.

If `uri` is empty, [Content.none](Content.md) will be returned instead.


**Parameters**

- uri (`string`): The [asset URI](../../../projects/assets/index.md#asset-uris) string.


### Content.fromAssetId

Returns a new `Content` from a numeric asset ID.


Returns a new `Content` from a numeric asset ID. This is a convenience
constructor equivalent to calling
`Content.fromUri("rbxassetid://" .. tostring(assetId))`.

[Content.SourceType](Content.md) will be [Uri](../enums/ContentSourceType.md), and
[Content.Uri](Content.md) will contain the formatted `rbxassetid://` URI
string.

If `assetId` is `0`, [Content.none](Content.md) will be returned instead.

Throws if `assetId` is non‑finite, for example [math.huge()](../libraries/math.md) or
`0/0`.


**Parameters**

- assetId (`number`): The numeric asset ID.


### Content.fromObject

Returns a new `Content` with a strong reference to an [Object](../classes/Object.md).


Returns a new `Content` with a strong reference to an [Object](../classes/Object.md).

[Content.SourceType](Content.md) will be [Object](../enums/ContentSourceType.md), and
[Content.Object](Content.md) will contain a non‑`nil` [Object](../classes/Object.md)
reference.

[Content.Object](Content.md) references are **strong** references that hold
**shared ownership** of the [Object](../classes/Object.md). Any [Content.Object](Content.md)
reference will extend the lifetime of that [Object](../classes/Object.md) and prevent it
from being garbage collected.

Throws if `object` is `nil`.


**Parameters**

- object (`Object`): The [Object](../classes/Object.md) to reference.


## Constants

### Content.none

An empty `Content` value with [Content.SourceType](Content.md) of
[None](../enums/ContentSourceType.md).


An empty `Content` value with [Content.SourceType](Content.md) of
[None](../enums/ContentSourceType.md).


**Type:** Content

## Properties

### Content.none

An empty `Content` value with [Content.SourceType](Content.md) of
[None](../enums/ContentSourceType.md).


An empty `Content` value with [Content.SourceType](Content.md) of
[None](../enums/ContentSourceType.md).


**Type:** Content

### Content.SourceType

The source type of the contained value.


The source type of the contained value. Indicates which property contains
a non‑`nil` value.


**Type:** Enum.ContentSourceType

### Content.Uri

A URI `string` if [Content.SourceType](Content.md) is
[Uri](../enums/ContentSourceType.md), otherwise `nil`.


A URI `string` if [Content.SourceType](Content.md) is
[Uri](../enums/ContentSourceType.md), otherwise `nil`.


**Type:** string?

### Content.Object

A reference to a non-`nil` [Object](../classes/Object.md) if [Content.SourceType](Content.md)
is [Object](../enums/ContentSourceType.md), otherwise `nil`.


A reference to a non-`nil` [Object](../classes/Object.md) if [Content.SourceType](Content.md)
is [Object](../enums/ContentSourceType.md), otherwise `nil`.


**Type:** Object?

### Content.Opaque

A reference to a non-`nil` `Opaque` content if
[Content.SourceType](Content.md) is [Opaque](../enums/ContentSourceType.md),
otherwise `nil`.


A reference to a non-`nil` `Opaque` content if
[Content.SourceType](Content.md) is [Opaque](../enums/ContentSourceType.md),
otherwise `nil`.


**Type:** Opaque?

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#content) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
