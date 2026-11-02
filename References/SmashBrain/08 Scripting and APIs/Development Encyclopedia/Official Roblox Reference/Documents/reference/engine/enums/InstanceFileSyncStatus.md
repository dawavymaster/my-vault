---
title: InstanceFileSyncStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InstanceFileSyncStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InstanceFileSyncStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InstanceFileSyncStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InstanceFileSyncStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the file sync status of an Instance.


Describes the file sync status of an [Instance](../classes/Instance.md).


## Items

### NotSynced

The [Instance](../classes/Instance.md) is not being synced or errored.


**Value:** 0

### Errored

The [Instance](../classes/Instance.md) is a sync root that has errored and stopped syncing.


**Value:** 1

### SyncedAsRoot

The [Instance](../classes/Instance.md) is being synced as the root of a sync tree.


**Value:** 2

### SyncedAsDescendant

The [Instance](../classes/Instance.md) is being synced because it is a descendant of a sync
root.


**Value:** 3

### AncestorErrored

The [Instance](../classes/Instance.md) is not currently being synced because the root of its
sync tree is `Errored`.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
