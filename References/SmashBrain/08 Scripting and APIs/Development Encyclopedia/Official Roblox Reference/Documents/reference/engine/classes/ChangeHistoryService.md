---
title: ChangeHistoryService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ChangeHistoryService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChangeHistoryService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Must** be used by plugins to communicate to Studio how to undo and redo the
changes which they make to the experience.


Plugin developers **must** use [ChangeHistoryService](ChangeHistoryService.md) to tell Studio how
to undo and redo changes that their plugins make to experiences by recording.
Before making changes, a plugin calls
[ChangeHistoryService:TryBeginRecording()](ChangeHistoryService.md), remembering the identifier
it assigns, then after making changes, the Plugin calls
[ChangeHistoryService:FinishRecording()](ChangeHistoryService.md) to complete the recording.

Plugins may also programmatically invoke an undo or redo through
[ChangeHistoryService:Undo()](ChangeHistoryService.md) or [ChangeHistoryService:Redo()](ChangeHistoryService.md).

[ChangeHistoryService](ChangeHistoryService.md) is not enabled at runtime, so calling its methods
in a running experience has no effect.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### ChangeHistoryService:FinishRecording

Communicates to Studio that the identified recording is finished and to
take the final operation to complete the recording.


Completes a recording that was started with
[TryBeginRecording()](ChangeHistoryService.md). Pass
the `identifier` returned by that call along with an
[FinishRecordingOperation](../enums/FinishRecordingOperation.md) describing what to do with the recorded
changes:

- [FinishRecordingOperation.Commit](../enums/FinishRecordingOperation.md) adds the changes to the undo/redo
  history as a new waypoint.
- [FinishRecordingOperation.Cancel](../enums/FinishRecordingOperation.md) discards the recording and
  reverts the changes it captured. The `identifier` is ignored for this
  operation, so a plugin can cancel its own in-progress recording without
  knowing the identifier.
- [FinishRecordingOperation.Append](../enums/FinishRecordingOperation.md) merges the recording into the
  waypoint that immediately precedes it rather than creating a new one.

When the recording finishes, this method fires
[OnRecordingFinished](ChangeHistoryService.md),
forwarding the `finalOptions` table. It raises an error if the calling
plugin has no recording in progress, or if `operation` is not
[FinishRecordingOperation.Cancel](../enums/FinishRecordingOperation.md) and `identifier` does not match the
active recording. It has no effect when the service is disabled or while
an undo or redo is in progress.


**Code Samples:** ["ChangeHistoryService-TryBeginRecording1"]

**Parameters**

- identifier (`string`): Identifies the recording from the previous call to
[TryBeginRecording()](ChangeHistoryService.md).
If the operation is [FinishRecordingOperation.Cancel](../enums/FinishRecordingOperation.md), this value
is ignored, and the recording is determined by context.


- operation (`FinishRecordingOperation`): Specifies the operation to take.


- finalOptions (`Dictionary?`): Optional table of values to pass to
[OnFinishRecording](ChangeHistoryService.md).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:GetCanRedo

Returns whether there is an action available to redo and, if so, the name
of that action.


Reports whether [Redo()](ChangeHistoryService.md) currently has
an action available to replay. It returns a boolean that is `true` when a
redoable waypoint exists ahead of the current position in the undo/redo
history; when that boolean is `true`, it also returns the name of the
waypoint that the next redo would replay.

The boolean is `false`, with no name returned, when the redo stack is
empty because the newest waypoint is already the current one, or when the
service is disabled (which is always the case at runtime).


**Returns**

- result (`Tuple`): `true` followed by the name of the action that would be redone when a
redo is available; otherwise `false`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:GetCanUndo

Returns whether there is an action available to undo and, if so, the name
of that action.


Reports whether [Undo()](ChangeHistoryService.md) currently has
an action available to revert. It returns a boolean that is `true` when an
undoable waypoint exists at the current position in the undo/redo history;
when that boolean is `true`, it also returns the name of the waypoint that
the next undo would revert.

The boolean is `false`, with no name returned, when the undo stack is
empty because the position is already at the base waypoint, or when the
service is disabled (which is always the case at runtime).


**Returns**

- result (`Tuple`): `true` followed by the name of the action that would be undone when an
undo is available; otherwise `false`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:IsRecordingInProgress

Returns whether the plugin currently has a recording in progress,
optionally checking for a specific recording identifier.


Reports whether the calling plugin has a recording in progress that was
started with
[TryBeginRecording()](ChangeHistoryService.md).

When called without an `identifier`, it returns `true` if any recording is
active for the plugin. When an `identifier` is supplied, it returns `true`
only if the active recording's identifier matches that value. It returns
`false` when the service is disabled or when the plugin has no active
recording.


**Parameters**

- identifier (`string?`): Optional identifier of a specific recording to check for. When
omitted, the method reports whether _any_ recording is in progress for
the plugin.


**Returns**

- result (`boolean`): `true` if a matching recording is in progress; otherwise `false`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:Redo

Re-executes the most recently undone action, advancing forward through the
undo/redo history.


Replays the waypoint immediately ahead of the current position in the
undo/redo history, redoing the action that a matching
[Undo()](ChangeHistoryService.md) had reverted, and advances the
redo pointer forward by one waypoint. After the waypoint is replayed, it
fires [OnRedo](ChangeHistoryService.md) with the name of the
redone waypoint.

This method raises an error if a play is already in progress, if the
service is disabled (which is always the case at runtime), or if there is
nothing left to redo. Call
[GetCanRedo()](ChangeHistoryService.md) first to confirm a
redo is available.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:ResetWaypoints

Clears the undo/redo history by collapsing it into a single base waypoint.


Records the current state as a waypoint named `base` and then merges every
existing waypoint into that single waypoint, leaving no actions to undo or
redo. Use this to establish a clean starting point so that later
[Undo()](ChangeHistoryService.md) calls cannot revert past the
current state.

This method has no effect when the service is disabled (which is always
the case at runtime).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:SetEnabled

Sets whether or not the ChangeHistoryService is enabled.


Sets whether or not the ChangeHistoryService is enabled. When set to
false, the undo/redo list is cleared, and does not repopulate. When set to
true again, the original list is not restored, but further operations
append to the list once more


**Parameters**

- state (`boolean`): Whether to enable (`true`) or disable (`false`) the service.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:SetWaypoint

Sets a new waypoint which can be used as an undo or redo point.


This method will be **deprecated soon** in favor of
[TryBeginRecording()](ChangeHistoryService.md).

[ChangeHistoryService](ChangeHistoryService.md) tracks plugin history as a stream of property
changes. [SetWaypoint()](ChangeHistoryService.md) creates
a cut in that stream of property changes so that the undo and redo actions
know where to stop.

By convention, user-invoked actions in Studio **must** call
[SetWaypoint()](ChangeHistoryService.md) _after_
completing their set of changes to the experience. Calling it **before** a
set of changes may clean up another misbehaving plugin which failed to set
a waypoint, but it's a poor reason to justify such usage in your own
plugin.


**Code Samples:** ["ChangeHistoryService-SetWaypoint1"]

**Parameters**

- name (`string`): The name to assign to the new waypoint, which appears in the undo/redo
history.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:TryBeginRecording

Begins tracking changes made to the data model into a recording.


This method begins a recording to track changes to the data model. You
**must** call it prior to making changes to avoid future warnings or
errors.

When the recording is completed, you call
[FinishRecording()](ChangeHistoryService.md) with the
returned recording identifier to complete the recording and update the
undo/redo stack.

This method will return `nil` if it fails to begin a recording. Recordings
fail if the plugin already has a recording in progress, or if the user is
in a solo playtest.

You may use
[IsRecordingInProgress()](ChangeHistoryService.md)
to check the recording status of the plugin.


**Code Samples:** ["ChangeHistoryService-TryBeginRecording1"]

**Parameters**

- name (`string`): Name of the action being performed suitable for logging and coding
purposes.


- displayName (`string?`): Name of the action being performed to display to the user.


**Returns**

- result (`string?`): A unique string identifier for the recording on success, or `nil` if
the recording could not be started.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ChangeHistoryService:Undo

Reverts the most recent action, stepping backward through the undo/redo
history.


Unplays the waypoint at the current position in the undo/redo history,
reverting the most recent recorded action, and steps the undo pointer back
by one waypoint. After the waypoint is reverted, it fires
[OnUndo](ChangeHistoryService.md) with the name of the undone
waypoint.

This method raises an error if a play is already in progress, if the
service is disabled (which is always the case at runtime), or if there is
nothing left to undo. Call
[GetCanUndo()](ChangeHistoryService.md) first to confirm an
undo is available.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### ChangeHistoryService.OnRecordingFinished

Fired when the user completes an action. Parameters come from
[TryBeginRecording()](ChangeHistoryService.md) and
[FinishRecording()](ChangeHistoryService.md).


Fires when a recording started with
[TryBeginRecording()](ChangeHistoryService.md) is
completed through
[FinishRecording()](ChangeHistoryService.md). The
`operation` argument reports how the recording was finished (`Commit`,
`Cancel`, or `Append`), and `finalOptions` is the optional table that was
passed to `FinishRecording()`.


**Parameters**

- name (`string`): Name of the action being performed suitable for logging and coding
purposes.


- displayName (`string?`): Name of the action being performed to display to the user.


- identifier (`string?`): The identifier for the recording.


- operation (`FinishRecordingOperation`): The [FinishRecordingOperation](../enums/FinishRecordingOperation.md) that completed the recording,
either `Commit`, `Cancel`, or `Append`.


- finalOptions (`Dictionary?`): Optional table from
[ FinishOperation()](ChangeHistoryService.md).


**Security:** PluginSecurity

### ChangeHistoryService.OnRecordingStarted

Fired when the user begins an action. Parameters come from
[TryBeginRecording()](ChangeHistoryService.md).


Fires when a plugin begins a recording with
[TryBeginRecording()](ChangeHistoryService.md),
carrying the same `name` and `displayName` values that were passed to that
call.


**Parameters**

- name (`string`): Name of the action being performed suitable for logging and coding
purposes.


- displayName (`string?`): Name of the action being performed to display to the user.


**Security:** PluginSecurity

### ChangeHistoryService.OnRedo

Fires after an action is redone, reporting the name of the action that was
replayed.


Fires immediately after [Redo()](ChangeHistoryService.md) replays
a waypoint, whether the redo was triggered by the user through Studio or
invoked programmatically. The `waypoint` argument is the name of the
action that was redone, matching the name that was recorded for that
waypoint.


**Parameters**

- waypoint (`string`): The name of the waypoint (action) that was redone.


**Security:** PluginSecurity

### ChangeHistoryService.OnUndo

Fires after an action is undone, reporting the name of the action that was
reverted.


Fires immediately after [Undo()](ChangeHistoryService.md) reverts
a waypoint, whether the undo was triggered by the user through Studio or
invoked programmatically. The `waypoint` argument is the name of the
action that was undone, matching the name that was recorded for that
waypoint.


**Parameters**

- waypoint (`string`): The name of the waypoint (action) that was undone.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#changehistoryservice) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
