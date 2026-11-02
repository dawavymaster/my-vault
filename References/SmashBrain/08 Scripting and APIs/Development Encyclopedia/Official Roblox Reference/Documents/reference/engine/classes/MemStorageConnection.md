---
title: MemStorageConnection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MemStorageConnection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemStorageConnection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MemStorageConnection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemStorageConnection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a live binding created by `Bind()` on `MemStorageService`
that runs a callback whenever a memory-storage key changes.


A `MemStorageConnection` is the object returned by the `Bind()` and
`BindAndFire()` methods of `MemStorageService`. It wraps the underlying
subscription to a memory-storage key: while the connection is retained, the
callback supplied at bind time is invoked on each update to that key. The
connection is parented to the `MemStorageService` that created it.
Calling [MemStorageConnection:Disconnect()](MemStorageConnection.md), or allowing the object to
be destroyed, detaches it and stops any further callbacks.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MemStorageConnection:Disconnect

Ends the binding so its callback no longer runs when the associated
memory-storage key changes.


Detaches the connection from its parent `MemStorageService` and
disconnects the underlying subscription, so the callback supplied when the
connection was created is no longer invoked when the key is updated. This
is also called automatically when the [MemStorageConnection](MemStorageConnection.md) is
destroyed. Once disconnected, a connection cannot be re-established; bind
again to resume receiving updates.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#memstorageconnection) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
