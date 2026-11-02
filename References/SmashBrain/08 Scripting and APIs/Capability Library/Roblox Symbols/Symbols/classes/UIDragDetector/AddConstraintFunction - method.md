---
title: UIDragDetector:AddConstraintFunction — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIDragDetector/methods/UIDragDetector:AddConstraintFunction
owner: UIDragDetector
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIDragDetector.yaml
source_sha256: 63e9ff0dff42c110460a744693e3a765a2956315b8516c0a27a701b90ea8ffa1
member_sha256: a27c128c80619c7ad72a17a670202acf411e41391fc0806b514d1ac4971c3caf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIDragDetector:AddConstraintFunction — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIDragDetector.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uidragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIDragDetector:AddConstraintFunction(priority: int, function: Function) -> RBXScriptConnection
```

Adds a function to modify or constrain proposed motion.

Adds a function to modify or constrain proposed motion. The function takes
an input [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) (position) and float (rotation) of **proposed**
motion and returns a [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) and float of **modified** or
unmodified motion. You can add multiple functions which will be called in
order by `priority`, passing the results along in a chain.

The input is expressed in the space defined by the
[DragSpace](DragSpace%20-%20property.md) property, either as a delta or
the final desired position/rotation based on the
[DragRelativity](DragRelativity%20-%20property.md) property. The output
should be expressed in the same space and relativity, unless overridden by
returning a specified [UIDragDetectorDragRelativity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragRelativity.md) and
[UIDragDetectorDragSpace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragSpace.md) as the third and fourth return values.

To remove an added constraint function, call
[Disconnect()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) on the returned
connection object.

### Parameters

**priority** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The order of priority for functions added via this method. Higher
values take precedence over lower values.

**function** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Function for modifying or constraining proposed motion. This function
takes in input [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) and float of **proposed** motion and
returns a [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) and float of **modified** or unmodified
motion. It can optionally return an
[UIDragDetectorDragRelativity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragRelativity.md) and [UIDragDetectorDragSpace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragSpace.md)
as the third and fourth return values as output overrides.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

Use this connection object to remove the constraint function.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector#AddConstraintFunction) · [Exact member record](../../../Records/Members/3f297d021af2c887785d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
