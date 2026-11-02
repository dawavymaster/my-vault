---
title: Path — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Path.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Path

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores the result of paths created by [PathfindingService:CreatePath()](PathfindingService.md).


`Path` objects store the result of paths created by
[PathfindingService:CreatePath()](PathfindingService.md).

Once a `Path` object is created, you can call
[ComputeAsync()](Path.md) with a starting point and ending
point. This will attempt to compute a valid path for a character to move
along, based on default or custom parameters passed to
[CreatePath()](PathfindingService.md). If
[ComputeAsync()](Path.md) successfully finds a path, the
`Path` object will have a [Status](Path.md) value of
[PathStatus.Success](../enums/PathStatus.md). Otherwise the status will be
[PathStatus.NoPath](../enums/PathStatus.md) which can occur if there are obstacles between the
two points (and no way around) or if the points are inside of solid objects.

In addition to [ComputeAsync()](Path.md), `Path` objects have
the [GetWaypoints()](Path.md) method which returns a list of
waypoints representing the points a character should follow in sequence to get
from the beginning to the end of the path.

Finally, `Path` objects can be **connected** to the
[Blocked](Path.md) event which will fire if, at any time during the
path's existence, the path is blocked. Note that this can occur **behind** a
character moving along the path, not just in front of it.

See [Pathfinding](../../../characters/pathfinding.md) for details on
implementing character pathfinding.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### Path.Status

The [PathStatus](../enums/PathStatus.md) of the generated `Path`.


The [PathStatus](../enums/PathStatus.md) of the generated `Path`.


**Type:** PathStatus

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### Path:CheckOcclusionAsync

Checks if a path is blocked starting at a specific waypoint.


This function checks if a path is blocked starting at the waypoint
indicated by **start**.

It returns the first waypoint of occlusion if blocked, -1 if not. it
returns an error if **start** is less than 0 or greater than the number of
waypoints in the `Path`.


**Parameters**

- start (`int`): The 1-based index of the waypoint from which to begin checking for
occlusion.


**Returns**

- result (`int`): The 1-based index of the first blocked waypoint starting from `start`,
or `-1` if the path is not blocked.


**Tags:** ["Yields"]

**Deprecation Message:** This function has been superseded by the `Class.Path.Blocked|Blocked`
event which you can connect to a `Path` object and should be used instead.
This lets you detect if the path becomes blocked at any time during its
existence.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Path:ComputeAsync

Computes a `Path` from a start position to an end position.


This function computes a `Path` from a start position to an end position.
This function is not automatically called when a path is created and must
be invoked each time the path needs to be updated.

Once the path is computed, it will have a series of waypoints that, when
followed, can lead a character along the path. These points are gathered
with the [GetWaypoints()](Path.md) function.


**Parameters**

- start (`Vector3`): The world position where the computed path begins.


- finish (`Vector3`): The world position where the computed path finishes.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Path:GetPointCoordinates

Returns a table of `Path` instances.


This function returns a table of `Path` instances.


**Returns**

- result (`Array`): An array of [Vector3](../datatypes/Vector3.md) positions for each waypoint in the
path.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by
`Class.Path:GetWaypoints()|GetWaypoints()` which should be used in all new
work instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Path:GetWaypoints

Returns an array of points in the path.


This method returns an array of all the
[PathWaypoints](../datatypes/PathWaypoint.md) in a `Path` as computed by
[ComputeAsync()](Path.md).

Each waypoint in the array specifies a [Vector3](../datatypes/Vector3.md) position and
[PathWaypointAction](../enums/PathWaypointAction.md) to take when the waypoint is reached. The array
is arranged in the order of waypoints from the path start to path end.

If a path could not be computed, this function will return an empty array.


**Code Samples:** ["Path-GetWaypoints1"]

**Returns**

- result (`Array`): An array of [PathWaypoints](../datatypes/PathWaypoint.md) ordered from path
start to path end.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### Path.Blocked

Fires when the computed path becomes blocked.


Fires when the computed path becomes blocked. Note that paths may become
blocked somewhere **behind** the agent, such as a pile of rubble falling
on a path as the agent runs away. See
[blocked paths](../../../characters/pathfinding.md#blocked-paths) for
details on checking the forward waypoint progress of an agent along a
path.


**Parameters**

- blockedWaypointIdx (`int`): The 1-based index of the waypoint at which the path became blocked.


**Security:** None

**Capabilities:** ["Basic"]

### Path.Unblocked

Fires when a computed path that was blocked becomes unblocked.


Fires when a computed path that was blocked becomes unblocked. Note that a
blocked path may become unblocked somewhere **behind** the agent,
effectively making reaction to this event unnecessary. See
[blocked paths](../../../characters/pathfinding.md#blocked-paths) for
details on checking the forward waypoint progress of an agent along a
path.


**Parameters**

- unblockedWaypointIdx (`int`): The 1-based index of the waypoint at which the path became unblocked.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#path) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
