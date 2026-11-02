---
title: TweenBase:Pause — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TweenBase/methods/TweenBase:Pause
owner: TweenBase
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TweenBase.yaml
source_sha256: e20237eb6219bdeea711c39311abd6e5e69a3d9cb3557fb23988760f1d24fd29
member_sha256: 0acb353208b9c3ad1792568aa77a6f964c7c1d7d8da6a4b068a86c8331a3306e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenBase.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TweenBase:Pause — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TweenBase.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#tweenbase) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TweenBase:Pause() -> ()
```

Halts playback of the tween. Doesn't reset its progress variables, meaning
that if you call [TweenBase:Play()](Play%20-%20method.md), the tween resumes playback from
the moment it was paused.

Halts playback of the tween. Doesn't reset its progress variables, meaning
that if you call [TweenBase:Play()](Play%20-%20method.md), the tween resumes playback from
the moment it was paused.

If you want to reset the progress variables of the tween, use
[TweenBase:Cancel()](Cancel%20-%20method.md).

You can only pause tweens that are in the
[PlaybackState](PlaybackState%20-%20property.md) of
[ PlaybackState.Playing](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PlaybackState.md); tweens in other states won't pause. If a
tween is in a different [PlaybackState](PlaybackState%20-%20property.md) such
as [ PlaybackState.Delayed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PlaybackState.md) (as a result of its
[TweenInfo.DelayTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) being greater than 0), attempting to pause
the tween will fail and the tween will play following its specified delay
time.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Tween-Pausing"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenBase.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TweenBase#Pause) · [Exact member record](../../../Records/Members/f629f313c55983e86661.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
