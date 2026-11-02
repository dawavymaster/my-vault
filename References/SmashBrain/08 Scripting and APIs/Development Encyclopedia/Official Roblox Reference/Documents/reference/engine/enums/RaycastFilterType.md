---
title: RaycastFilterType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RaycastFilterType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RaycastFilterType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RaycastFilterType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RaycastFilterType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used in a [RaycastParams](../datatypes/RaycastParams.md) object to determine how its
[FilterDescendantsInstances](../datatypes/RaycastParams.md)
list will be used.


Used in a [RaycastParams](../datatypes/RaycastParams.md) object to determine how its
[FilterDescendantsInstances](../datatypes/RaycastParams.md)
list will be used.


## Items

### Exclude

Every [BasePart](../classes/BasePart.md) in the raycast operation will be considered
**except** those that are descendants of objects in the filter list.


**Value:** 0

### Include

Only [BaseParts](../classes/BasePart.md) which are descendants of objects in the
filter list will be considered in the raycast operation.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
