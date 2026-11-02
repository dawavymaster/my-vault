---
title: PathWaypoint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/PathWaypoint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PathWaypoint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PathWaypoint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PathWaypoint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A description of the steps required to reach the next waypoint in a path.


The `PathWaypoint` data type is constructed by a [PathWaypointAction](../enums/PathWaypointAction.md)
action, [Vector3](Vector3.md) position, and [string](../libraries/string.md) label which is used
by the [PathfindingService](../classes/PathfindingService.md) to create points along a generated path.


## Constructors

### PathWaypoint.new

Returns a [PathWaypoint](PathWaypoint.md) object from the given [Vector3](Vector3.md)
position, [PathWaypointAction](../enums/PathWaypointAction.md) action, and optional string label.


Returns a [PathWaypoint](PathWaypoint.md) object from the given [Vector3](Vector3.md)
position, [PathWaypointAction](../enums/PathWaypointAction.md) action, and optional string label.


**Parameters**

- position (`Vector3`): The 3D position of the waypoint.


- action (`PathWaypointAction`): The action to perform at the waypoint.


- label (`string`): The name of the navigation area that generates the waypoint.


## Properties

### PathWaypoint.Action

The action to perform at this waypoint.


The action to perform at this waypoint as an [PathWaypointAction](../enums/PathWaypointAction.md).


**Type:** PathWaypointAction

### PathWaypoint.Position

The 3D position of this waypoint.


The 3D position of this waypoint.


**Type:** Vector3

### PathWaypoint.Label

The name of the navigation area that generates this waypoint.


The name of the navigation area that generates this waypoint. Automatic
jump links have `Jump` as their label.


**Type:** string

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#pathwaypoint) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
