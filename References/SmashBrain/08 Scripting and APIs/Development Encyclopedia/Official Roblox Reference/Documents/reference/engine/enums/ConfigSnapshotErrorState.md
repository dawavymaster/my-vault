---
title: ConfigSnapshotErrorState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ConfigSnapshotErrorState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ConfigSnapshotErrorState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ConfigSnapshotErrorState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ConfigSnapshotErrorState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the error state of a [ConfigSnapshot](../classes/ConfigSnapshot.md) object.


Indicates whether a [ConfigSnapshot](../classes/ConfigSnapshot.md) loaded its configuration data
successfully. Read the [ConfigSnapshot.Error](../classes/ConfigSnapshot.md) property (which defaults
to [ConfigSnapshotErrorState.None](https://create.roblox.com/docs/reference/engine/enums/ConfigSnapshotErrorState.md%29) to check for errors before calling
[ConfigSnapshot:GetValue()](../classes/ConfigSnapshot.md).


## Items

### None

Indicates the snapshot loaded successfully with no error; this is the
default state.


**Value:** 0

### LoadFailed

Indicates the snapshot failed to load because the underlying config
service was unavailable at construction time.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
