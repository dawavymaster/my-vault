---
title: DragDetector:SetDragStyleFunction — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DragDetector/methods/DragDetector:SetDragStyleFunction
owner: DragDetector
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DragDetector.yaml
source_sha256: 92e6c2d5dbaadfdfd750fa1a420fee657804cccc39d4c2a7c1543f0126eb133a
member_sha256: 9cb41481f6f6ddf36054c9c24a640c43355f9b2500ffac96b2ab50c9569239e0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DragDetector:SetDragStyleFunction — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#dragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ClickDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md).

### Declaration

```text
DragDetector:SetDragStyleFunction(function: Function) -> ()
```

Passes a function to be used if and only if
[DragStyle](DragStyle%20-%20property.md) is set to
[DragDetectorDragStyle.Scriptable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DragDetectorDragStyle.md).

Passes a function to be used if and only if
[DragStyle](DragStyle%20-%20property.md) is set to
[DragDetectorDragStyle.Scriptable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DragDetectorDragStyle.md). The given function is called when
responding to a [DragContinue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md) signal, it
receives the signal's world space cursor ray with type [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md), and
it returns a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) containing the desired location and
orientation of the pivot in world space.

If the function returns `nil`, the object will not be moved. This is
useful if the script has not yet collected all the information it needs to
give the correct answer, or in temporary cases where you want the object
to stay where it is.

### Parameters

**function** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Function for monitoring [DragContinue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md)
signals. This function receives the signal's world space cursor ray
and it returns a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) containing the desired location and
orientation of the pivot in world space. If this function returns
`nil`, the object will not be moved.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Physics",
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DragDetector#SetDragStyleFunction) · [Exact member record](../../../Records/Members/6d6197e3a02fde118f65.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
