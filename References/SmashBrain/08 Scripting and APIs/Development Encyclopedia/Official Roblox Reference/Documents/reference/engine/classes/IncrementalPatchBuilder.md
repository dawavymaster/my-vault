---
title: IncrementalPatchBuilder — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/IncrementalPatchBuilder.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IncrementalPatchBuilder

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Builds signed incremental patches for hot-reloading a running client from
script changes detected by a separate file watcher.


Internal tooling service, not for creator game scripts. A separate
file-watcher system detects changes in a mapped subtree of scripts; this
service rebuilds an in-memory patch tree and serializes that tree into a
signed binary patch that can be delivered to a running client for hot-reload.

Builds are debounced so rapid successive edits coalesce into a single patch
build. When [SerializePatch](IncrementalPatchBuilder.md) is
`true`, the resulting patch is delivered through [AssetDeliveryProxy](AssetDeliveryProxy.md)
and written to the configured output path.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### IncrementalPatchBuilder.AddPathsToBundle

Whether each script in the patch is tagged with a `FilePath` attribute
recording its on-disk source path.


Defaults to `false`. When `true`, and the builder is running alongside a
`CoreScriptSyncService`, each script instance added to the patch is given
a `FilePath` attribute set to the on-disk path of the file it was synced
from. When `false`, no path attributes are written.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### IncrementalPatchBuilder.BuildDebouncePeriod

The interval, in seconds, used to debounce rebuilds so that rapid script
changes are coalesced into a single patch build.


Defaults to `0.1` (100 milliseconds). When the separate file watcher
reports a script change, the builder waits this interval before
rebuilding, and any additional changes that arrive during the window are
batched into the same build. Larger values reduce redundant rebuilds
during bursts of edits, at the cost of added latency before the patch
updates.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### IncrementalPatchBuilder.HighCompression

Whether the serialized patch is written with high-compression settings.


Defaults to `false`. When `true`, the builder writes the binary patch with
high-compression settings, trading additional build time for a smaller
patch.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### IncrementalPatchBuilder.SerializePatch

Whether a completed build is serialized into a signed binary patch.


Defaults to `true`. When `true`, each successful build is serialized into
a signed binary patch, delivered through [AssetDeliveryProxy](AssetDeliveryProxy.md), and
written to the configured output path. When `false`, the builder still
produces the in-memory patch tree but skips serialization, so no patch
file is emitted.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### IncrementalPatchBuilder.UseFileLevelCompressionInsteadOfChunk

Whether per-chunk compression is skipped so that the patch is compressed
at the file level instead.


Defaults to `false`. When `true`, the builder disables the serializer's
per-chunk compression, storing the patch's chunks uncompressed so that
compression can be applied at the file level instead. This property takes
precedence over
[ZstdCompression](IncrementalPatchBuilder.md): when it
is `true`, the Zstandard setting has no effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### IncrementalPatchBuilder.ZstdCompression

Whether per-chunk compression of the patch uses the Zstandard algorithm.


Defaults to `false`. When `true`, the builder compresses the patch's
chunks with the Zstandard algorithm. This applies only while
[UseFileLevelCompressionInsteadOfChunk](IncrementalPatchBuilder.md)
is at its default of `false`, because that property takes precedence and
disables per-chunk compression entirely.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#incrementalpatchbuilder) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
