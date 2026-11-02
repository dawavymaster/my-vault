---
title: PathfindingService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PathfindingService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PathfindingService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to find logical paths between two points.


`PathfindingService` is used to find logical paths between two points,
ensuring that characters can move between the points without running into
walls or other obstacles. By default, the shortest path is calculated, but you
can implement pathfinding modifiers to compute smarter paths across various
materials, around defined regions, or through obstacles.

See [Pathfinding](../../../characters/pathfinding.md) for details on
implementing character pathfinding.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["using-the-pathfinding-service"]

## Properties

### PathfindingService.EmptyCutoff

Sets the percent of a voxel has to be occupied to be considered empty.
Defaults to 0.16.


This function worked with the legacy pathfinding system. The pathfinding
system currently uses a navigation grid and the EmptyCutoff is unused.

When the [PathfindingService](PathfindingService.md) computes a path using
[PathfindingService:ComputeRawPathAsync()](PathfindingService.md) or
[PathfindingService:ComputeRawPathAsync()](PathfindingService.md) it uses the voxel
representation of the world. A voxel is one cube in a grid overlaid on the
world. In this case the voxels being used are 4x4x4. This property sets
the percent of a voxel has to be occupied to be considered empty. Defaults
to 0.16.


**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated, since the legacy pathfinding system using it
has since been removed. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

## Methods

### PathfindingService:ComputeRawPathAsync

Computes and returns a [Path](Path.md) between two
[Vector3s](../datatypes/Vector3.md). If the given MaxDistance is greater than 512,
an error will be thrown. (MaxDistance is too large).


This function computes and returns a [Path](Path.md) between two
[Vector3s](../datatypes/Vector3.md). If the given MaxDistance is greater than 512,
an error will be thrown. (MaxDistance is too large).


**Parameters**

- start (`Vector3`): 

- finish (`Vector3`): 

- maxDistance (`float`): 

**Returns**

- result (`Path`): A [Path](Path.md) object.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This item has been superseded by
`Class.PathfindingService:FindPathAsync()` which should be used in all new
work instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### PathfindingService:ComputeSmoothPathAsync

Computes and returns a smooth [Path](Path.md) between two
[Vector3s](../datatypes/Vector3.md).


This function computes and returns a smooth [Path](Path.md) between two
[Vector3s](../datatypes/Vector3.md). This function fulfills the same purpose as
[PathfindingService:ComputeRawPathAsync()](PathfindingService.md), but creates a much
smoother path for an NPC to follow in comparison.


**Parameters**

- start (`Vector3`): 

- finish (`Vector3`): 

- maxDistance (`float`): 

**Returns**

- result (`Path`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This item has been superseded by
`Class.PathfindingService:FindPathAsync()` which should be used in all new
work instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### PathfindingService:CreatePath

Creates a [Path](Path.md) object based on the given agent parameters.


Creates a [Path](Path.md) object based on various agent parameters. Valid
keys and values in the `agentParameters` table are as follows:

<table>
    <thead>
        <tr>
            <th>Key</th>
            <th>Type</th>
            <th>Default</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>AgentRadius</code></td>
            <td>integer</td>
            <td><code>2</code></td>
            <td>Determines the minimum amount of horizontal space required
            for empty space to be considered traversable.</td>
        </tr>
        <tr>
            <td><code>AgentHeight</code></td>
            <td>integer</td>
            <td><code>5</code></td>
            <td>Determines the minimum amount of vertical space required
            for empty space to be considered traversable.</td>
        </tr>
        <tr>
            <td><code>AgentCanJump</code></td>
            <td>boolean</td>
            <td><code>true</code></td>
            <td>Determines whether jumping during pathfinding is
            allowed.</td>
        </tr>
        <tr>
            <td><code>AgentCanClimb</code></td>
            <td>boolean</td>
            <td><code>false</code></td>
            <td>Determines whether climbing <code>Class.TrussPart|TrussParts</code>
            during pathfinding is allowed.</td>
        </tr>
        <tr>
            <td><code>WaypointSpacing</code></td>
            <td>number</td>
            <td>4</td>
            <td>Determines the spacing between intermediate waypoints in
            path.</td>
        </tr>
        <tr>
            <td><code>Costs</code></td>
            <td>table</td>
            <td><code>{}</code></td>
            <td>Table of materials or defined
            <code>Class.PathfindingModifier|PathfindingModifiers</code> and their
            "cost" for traversal. Useful for making the agent prefer
            certain materials/regions over others.</td>
        </tr>
    </tbody>
</table>


**Code Samples:** ["pathfinding---creating-path-with-params"]

**Parameters**

- agentParameters (`Dictionary`): Lua table which lets you fine-tune the path based on various agent
parameters.


**Returns**

- result (`Path`): A [Path](Path.md) object.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### PathfindingService:FindPathAsync

Finds a [Path](Path.md) between the two provided points.


This function is used to find a [Path](Path.md) between two provided points.
This path uses the navigation grid created by [PathfindingService](PathfindingService.md)
and makes sure that the path can be followed by a regular-sized Roblox
character.

This function returns a [Path](Path.md) object which contains the coordinates
of the path. If no path is found between the two points, this function
will still return a [Path](Path.md) object, but that object's
[Path.Status](Path.md) will be [PathStatus.NoPath](../enums/PathStatus.md).

To get the waypoints of a [Path](Path.md) object, you can use the
[Path:GetWaypoints()](Path.md) function.


**Parameters**

- start (`Vector3`): Path start coordinates.


- finish (`Vector3`): Path finish coordinates.


**Returns**

- result (`Path`): A [Path](Path.md) object.


**Tags:** ["Yields"]

**Deprecation Message:** This function has been superseded by the sequential method of calling
`Class.PathfindingService:CreatePath()` followed by
`Class.Path:ComputeAsync()|Path`. This lets you create a `Class.Path`
object using various custom parameters and then compute or re-compute a
path on the same object if any dynamic changes within the place block the
path.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pathfindingservice) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
