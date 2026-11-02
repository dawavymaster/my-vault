---
title: TweenBase.Completed — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TweenBase/events/TweenBase.Completed
owner: TweenBase
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TweenBase.yaml
source_sha256: e20237eb6219bdeea711c39311abd6e5e69a3d9cb3557fb23988760f1d24fd29
member_sha256: 218293c9fda6e45cdcad760908ba9c80504fabf2c985d2a76fcc63e375c17172
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenBase.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TweenBase.Completed — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TweenBase.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#tweenbase) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TweenBase.Completed(playbackState: PlaybackState)
```

Fires when the tween finishes playing or when stopped with
[TweenBase:Cancel()](Cancel%20-%20method.md).

Fires when the tween finishes playing or when stopped with
[TweenBase:Cancel()](Cancel%20-%20method.md).

Passes the [PlaybackState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PlaybackState.md) of the tween to any connected functions to
give an indication of why the tween ended. Note that calling
[TweenBase:Pause()](Pause%20-%20method.md) does not fire the `Completed` event.

### Parameters

**playbackState** — `PlaybackState` — [PlaybackState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PlaybackState.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [PlaybackState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PlaybackState.md) of the tween upon completion.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Tween-Completed",
  "Tween-Conflict",
  "Tween-Completed-2"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenBase.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TweenBase#Completed) · [Exact member record](../../../Records/Members/5dfa4b66945479c71b44.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
