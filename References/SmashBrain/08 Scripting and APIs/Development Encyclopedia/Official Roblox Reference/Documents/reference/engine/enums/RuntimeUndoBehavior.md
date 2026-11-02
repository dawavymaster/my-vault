---
title: RuntimeUndoBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RuntimeUndoBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RuntimeUndoBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RuntimeUndoBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RuntimeUndoBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how [ChangeHistoryService](../classes/ChangeHistoryService.md) records and handles undo history
during a Studio playtest session.


`RuntimeUndoBehavior` is the type of the
`ChangeHistoryService.RuntimeUndoBehavior` property and determines what Studio
does when a waypoint is requested (via
[ChangeHistoryService:SetWaypoint()](../classes/ChangeHistoryService.md) or the recording API) while the
game is in the run state (i.e., during a playtest). The three values offer
different trade-offs between undo granularity and physics-change handling.

The default behavior is [RuntimeUndoBehavior.Aggregate](RuntimeUndoBehavior.md): waypoints are
suppressed during the run, all runtime edits accumulate into a single
waypoint, and they are all reverted at once when the playtest stops or resets.


## Items

### Aggregate

Rejects waypoint requests during a run session; all runtime changes
accumulate into a single waypoint that is reverted together when the
session stops or resets.


**Value:** 0

### Snapshot

Accepts waypoint requests during a run session and captures a snapshot of
each instance's position and velocity at every waypoint boundary so that
physics state can be fully restored on undo.


**Value:** 1

### Hybrid

Accepts waypoint requests during a run session but excludes unsolicited
physics changes (position and velocity drift from simulation) from the
recorded history.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
