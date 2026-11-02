---
title: AssetFetchStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AssetFetchStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AssetFetchStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AssetFetchStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AssetFetchStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the download state of an asset requested through
[ContentProvider](../classes/ContentProvider.md).


Describes the download state of an asset requested through
[ContentProvider](../classes/ContentProvider.md). Every content ID has exactly one status at any given
time, transitioning from [AssetFetchStatus.None](AssetFetchStatus.md) (never requested) to
[AssetFetchStatus.Loading](AssetFetchStatus.md) (fetch in progress) and finally to a terminal
state of [AssetFetchStatus.Success](AssetFetchStatus.md), [AssetFetchStatus.Failure](AssetFetchStatus.md), or
[AssetFetchStatus.TimedOut](AssetFetchStatus.md).

Query the current status with [ContentProvider:GetAssetFetchStatus()](../classes/ContentProvider.md)
and listen for transitions with
[ContentProvider:GetAssetFetchStatusChangedSignal()](../classes/ContentProvider.md).


## Items

### Success

The asset loaded successfully.


**Value:** 0

### Failure

The asset failed to load successfully. Subsequent attempts are likely to
fail; there may be something wrong with the [Content](../datatypes/Content.md)
string.


**Value:** 1

### None

The engine has no information about this asset. The engine never tried to
load it.


**Value:** 2

### Loading

The engine is in the middle of trying to load this asset.


**Value:** 3

### TimedOut

The engine tried to load this asset but timed out. Future attempts to load
may succeed.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
