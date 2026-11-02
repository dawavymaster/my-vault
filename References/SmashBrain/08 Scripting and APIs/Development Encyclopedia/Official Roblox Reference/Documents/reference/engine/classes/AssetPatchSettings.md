---
title: AssetPatchSettings — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AssetPatchSettings.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetPatchSettings.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AssetPatchSettings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetPatchSettings.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Configures a single patch asset built by [IncrementalPatchBuilder](IncrementalPatchBuilder.md) and
served through [AssetDeliveryProxy](AssetDeliveryProxy.md).


Defines the settings for an asset produced by [IncrementalPatchBuilder](IncrementalPatchBuilder.md)
and served through [AssetDeliveryProxy](AssetDeliveryProxy.md) during local debugging and
hot-reload. An `AssetPatchSettings` instance can only be parented to an
[IncrementalPatchBuilder](IncrementalPatchBuilder.md), and its [Name](Instance.md) represents
the patch ID. Each child provides the content ID and cache location that the
builder uses when it registers a completed patch.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### AssetPatchSettings.ContentId

The content ID used to override this patch asset when it is served by
[AssetDeliveryProxy](AssetDeliveryProxy.md).


The content ID used to override this asset when it is served by
[AssetDeliveryProxy](AssetDeliveryProxy.md), for example
`rbxasset://models/DataModelPatch/DataModelPatch.rbxm`. When
[IncrementalPatchBuilder](IncrementalPatchBuilder.md) finishes a build, it registers the
serialized patch under this content ID so that requests for that asset
return the patched content. Defaults to an empty string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### AssetPatchSettings.OutputPath

The filesystem path where the built patch asset is cached; when empty, an
in-memory cache is used instead.


The output path for the local cache of the patch asset, for example
`/path/to/content/models/DataModelPatch/DataModelPatch.rbxm`. When set,
[IncrementalPatchBuilder](IncrementalPatchBuilder.md) writes each completed patch to this path,
creating any missing parent directories. Defaults to an empty string; when
empty, no file is written and an in-memory cache is used instead.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### AssetPatchSettings.PatchId

An identifier for distinguishing patches under a single
[IncrementalPatchBuilder](IncrementalPatchBuilder.md). Has no effect.


An identifier for distinguishing patches under a single
[IncrementalPatchBuilder](IncrementalPatchBuilder.md). Has no effect. Defaults to an empty
string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#assetpatchsettings) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
