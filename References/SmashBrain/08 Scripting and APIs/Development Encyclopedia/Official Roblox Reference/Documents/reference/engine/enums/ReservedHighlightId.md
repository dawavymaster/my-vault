---
title: ReservedHighlightId — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ReservedHighlightId.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReservedHighlightId.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReservedHighlightId

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReservedHighlightId.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the built-in reserved role assigned to a [Highlight](../classes/Highlight.md) via its
`ReservedId` property.


`ReservedHighlightId` enumerates the system-reserved roles used to distinguish
Studio selection, hover, active (last-selected), and CSG visualization
[Highlight](../classes/Highlight.md) instances from ordinary developer-created ones. The
`ReservedId` property (accessible only at `RobloxScript` security level and
hidden from the Properties panel) stores this value. Its default is
[ReservedHighlightId.Standard](ReservedHighlightId.md), which marks the instance as a normal,
non-reserved highlight available for general scripted use.


## Items

### Standard

Marks a [Highlight](../classes/Highlight.md) as a standard, non-reserved instance not tied to
any built-in system state.


**Value:** 0

### Active

Marks a [Highlight](../classes/Highlight.md) as the last-selected object in Studio.


**Value:** 131072

### Hover

Marks a [Highlight](../classes/Highlight.md) as the hover-state indicator, applied to an
object currently under the mouse cursor.


**Value:** 262144

### Selection

Marks a [Highlight](../classes/Highlight.md) as the selection-state indicator, applied to a
selected object in Studio.


**Value:** 524288

### NegatedPart

Marks a [Highlight](../classes/Highlight.md) used for CSG negated-part visualization in
Roblox Studio.


**Value:** 1048576

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
