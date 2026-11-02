---
title: HandlesStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HandlesStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HandlesStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HandlesStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HandlesStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the visual style of [Handles](../classes/Handles.md) object handles.


Determines the visual style of [Handles](../classes/Handles.md) object handles. Setting
[Handles.Style](../classes/Handles.md) to a value from this enum controls whether the handles
rendered on each face of the adornee appear as spheres
([HandlesStyle.Resize](https://create.roblox.com/docs/reference/engine/enums/HandlesStyle.md%29) or as directional arrows
([HandlesStyle.Movement](https://create.roblox.com/docs/reference/engine/enums/HandlesStyle.md%29). The default value of [Handles.Style](../classes/Handles.md) is
[HandlesStyle.Resize](HandlesStyle.md).


## Items

### Resize

Renders [Handles](../classes/Handles.md) as sphere shapes for resizing an adornee along its
face axes (the default style).


**Value:** 0

### Movement

Renders [Handles](../classes/Handles.md) as directional arrow shapes for translating an
adornee along its face axes.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
