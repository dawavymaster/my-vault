---
title: File — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/File.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/File.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# File

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/File.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An asset loaded from a file on disk.


An object that represents an asset loaded from a file on a local disk. Files
generate a temporary asset ID in the form `rbxtemp://` which can be used in
Studio without uploading the asset, but will be destroyed when the
[File](File.md) is destroyed or when the Studio session ends. Temporary asset IDs
are not shared across [collaborative](../../../projects/collaboration.md)
sessions.

The default [Name](Instance.md) of a [File](File.md) instance will be the
filename on disk, excluding the path but including the extension.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### File.Size

The size of the file on disk, in bytes.


The file size (in bytes) of the local file associated with this
[File](File.md).


**Type:** int64

**Tags:** ["Hidden", "ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AssetRead"]

## Methods

### File:GetBinaryContents

Reads the contents of the [File](File.md) as a string.


This function is used to read the contents of the [File](File.md) as a raw
binary string. This allows the file to be uploaded to web endpoints, or to
be processed by plugins.


**Returns**

- result (`string`): A raw binary string representation of the [File](File.md) contents.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### File:GetTemporaryId

Gets a `rbxtemp://` asset ID for this [File](File.md).


This function is used to retrieve a temporary asset ID associated with the
[File](File.md). The ID can be used like `rbxassetid://`, for example it can
be assigned to the [Image](ImageLabel.md) property of an
[ImageLabel](ImageLabel.md).

Throws an error if the file does not exist on disk.


**Returns**

- result (`ContentId`): The temporary asset ID.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#file) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
