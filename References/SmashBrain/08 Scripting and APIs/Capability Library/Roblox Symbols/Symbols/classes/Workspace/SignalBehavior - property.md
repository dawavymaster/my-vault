---
title: Workspace.SignalBehavior — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Workspace/properties/Workspace.SignalBehavior
owner: Workspace
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Workspace.yaml
source_sha256: 2b92adb3943e0ed523ad8df7289e83753da8421e71f469279cb8d0162197fc80
member_sha256: f656ea60a4f939120fc83a6dfabcb71ee04448f30f3ad328f7298e6a9d9909c4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Workspace.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Workspace.SignalBehavior — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#workspace) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [WorldRoot](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md).

### Declaration

```text
Workspace.SignalBehavior: SignalBehavior
```

Configures when the engine resumes event handlers.

This property determines whether event handlers will be resumed
immediately when the event fires, or deferred and then resumed at a later
resumption point. Resumption points currently include:

- Input processing (resumes once per input to be processed, see
  [UserInputService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserInputService.md))
- [RunService.PreRender](../RunService/PreRender%20-%20event.md)
- Legacy waiting script resumption such as `wait()`, `spawn()`, and
  `delay()`
- [RunService.PreAnimation](../RunService/PreAnimation%20-%20event.md)
- [RunService.PreSimulation](../RunService/PreSimulation%20-%20event.md)
- [RunService.PostSimulation](../RunService/PostSimulation%20-%20event.md)
- Waiting script resumption such as [task.wait()](../../libraries/task/wait%20-%20function.md),
  [task.spawn()](../../libraries/task/spawn%20-%20function.md), and [task.delay()](../../libraries/task/delay%20-%20function.md)
- [RunService.Heartbeat](../RunService/Heartbeat%20-%20event.md)
- [DataModel.BindToClose](../DataModel/BindToClose%20-%20method.md)

For more information, see
[Deferred Events](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/deferred.md).

**Type:** `SignalBehavior` — [SignalBehavior](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SignalBehavior.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotScriptable"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Workspace.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Workspace#SignalBehavior) · [Exact member record](../../../Records/Members/d1bba146d49b13830123.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
