---
title: UniqueIdLookupService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UniqueIdLookupService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniqueIdLookupService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UniqueIdLookupService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniqueIdLookupService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Team Create service that maps [UniqueId](Instance.md) to and from
RFC-4122 strings; not for experience scripts.


Not intended for experience scripts. Used by Team Create and Studio
collaboration to map between an [Instance](Instance.md)'s
[UniqueId](Instance.md) (a 128-bit identifier) and its canonical
RFC-4122 string form, and to resolve the live instance from that string.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### UniqueIdLookupService:GetOrCreateUniqueIdRemoteCommand

Returns the RFC-4122 string form of the instance's
[UniqueId](Instance.md), creating one if the instance does not
already have it.


Returns the RFC-4122 string representation of the given [Instance](Instance.md)'s
[UniqueId](Instance.md). If the instance does not yet have one,
a [UniqueId](Instance.md) is generated for it (and for any
descendants that lack one) before the string is returned.


**Parameters**

- instance (`Instance`): The instance whose [UniqueId](Instance.md) to read or
create.


**Returns**

- result (`string`): The instance's [UniqueId](Instance.md) as an RFC-4122
string.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Unknown"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uniqueidlookupservice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
