---
title: StudioPlaceUpdateFailureReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StudioPlaceUpdateFailureReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioPlaceUpdateFailureReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioPlaceUpdateFailureReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioPlaceUpdateFailureReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes why a place publish or update operation failed in Roblox Studio.


Describes why a place publish or update operation failed in Roblox Studio.
This enum is passed as the `reason` parameter of the `GamePublishFinished`
event when `success` is `false`.


## Items

### Other

The place publish or update failed for an unspecified or generic reason.


**Value:** 0

### TeamCreateConflict

The place publish failed because a Team Create server currently holds a
lock on the place.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
