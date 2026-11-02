---
title: RenderFidelity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RenderFidelity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RenderFidelity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RenderFidelity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RenderFidelity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the level of detail that solid modeled and mesh parts will be shown
in.


This enum determines the level of detail that
[meshes](../../../parts/meshes.md) and
[solid modeled](../../../parts/solid-modeling.md) parts will be shown in. The
default is **Automatic**, meaning the object's detail is based on its distance
from the camera as outlined in the following table.

<table>
    <thead>
        <tr>
            <th>Distance From Camera</th>
            <th>Render Fidelity</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Less than 250 studs</td>
            <td>Highest</td>
        </tr>
        <tr>
            <td>250 to 500 studs</td>
            <td>Medium</td>
        </tr>
        <tr>
            <td>500 or more studs</td>
            <td>Lowest</td>
        </tr>
    </tbody>
</table>


## Items

### Automatic

Object's level of detail is dynamically controlled by its distance from
the camera (see table above).


**Value:** 0

### Precise

Object is rendered in the highest fidelity regardless of its distance from
the camera.


**Value:** 1

### Performance

Push performance as much as possible, trying to maintain quality if
possible, and discarding appearance if that's necessary to reach
performance. This means that the performance will always be excellent, but
mesh visuals may be affected negatively.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
