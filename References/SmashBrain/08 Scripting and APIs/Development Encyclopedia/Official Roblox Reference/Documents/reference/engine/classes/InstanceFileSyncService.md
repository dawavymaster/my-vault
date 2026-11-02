---
title: InstanceFileSyncService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InstanceFileSyncService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InstanceFileSyncService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InstanceFileSyncService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InstanceFileSyncService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service for interacting with file sync from a plugin.


The `InstanceFileSyncService` service provides an interface for plugins to
interact with the file sync system (currently known as **Script Sync**). It
allows querying the sync status of instances and retrieving instances based on
file paths.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### InstanceFileSyncService:GetAllInstances

Returns an array of all instances currently involved in file
synchronization.


Returns an array containing every [Instance](Instance.md) that is currently being
tracked or synchronized by file sync.


**Returns**

- result (`Instances`): Returns an array of [Instances](Instance.md).


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### InstanceFileSyncService:GetStatus

Returns the synchronization status of a specific instance.


Returns the current [InstanceFileSyncStatus](../enums/InstanceFileSyncStatus.md) of the provided
[Instance](Instance.md). This indicates whether the instance is synced as a root,
as a descendant, or if it is in an error state.


**Parameters**

- instance (`Instance`): The instance to check.


**Returns**

- result (`InstanceFileSyncStatus`): Returns the [InstanceFileSyncStatus](../enums/InstanceFileSyncStatus.md) for the instance.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### InstanceFileSyncService:GetSyncedInstance

Returns the instance corresponding to a given file path.


Returns the [Instance](Instance.md) associated with the specified absolute file
path. Returns `nil` if the path is not mapped to any instance.


**Parameters**

- filePath (`string`): The absolute path to the file.


**Returns**

- result (`Instance?`): Returns the Instance being synced to the file path, if one exists.
Otherwise, returns nil.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### InstanceFileSyncService.StatusChanged

Fires when the synchronization status of an instance changes.


This event fires when the [InstanceFileSyncStatus](../enums/InstanceFileSyncStatus.md) of an
[Instance](Instance.md) changes. It passes the affected instance and the new file
sync status enum value.


**Parameters**

- instance (`Instance`): The instance whose status changed.


- status (`InstanceFileSyncStatus`): The new synchronization status.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#instancefilesyncservice) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
