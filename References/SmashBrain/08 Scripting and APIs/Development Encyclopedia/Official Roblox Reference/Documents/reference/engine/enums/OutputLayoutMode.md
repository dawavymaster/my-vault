---
title: OutputLayoutMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/OutputLayoutMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/OutputLayoutMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OutputLayoutMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/OutputLayoutMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the orientation of the Output panel in Roblox Studio.


`OutputLayoutMode` controls how the Output panel is oriented and docked within
the Roblox Studio window. The selected value is exposed through the
`Output Layout Mode` property on the [Studio](../classes/Studio.md) settings object. Defaults
to [OutputLayoutMode.Vertical](OutputLayoutMode.md).


## Items

### Horizontal

Docks the Output panel horizontally along the top or bottom edge of the
Studio window.


**Value:** 0

### Vertical

Docks the Output panel vertically along the left or right edge of the
Studio window.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
