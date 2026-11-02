---
title: ContextActionService:BindActionToInputTypes — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContextActionService/methods/ContextActionService:BindActionToInputTypes
owner: ContextActionService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContextActionService.yaml
source_sha256: 38278733faeb7c90400e8832a3c9533fc150b7c6d886de1ae35d80b8efe1f215
member_sha256: a71f8732699b379ff47bf452d76745091974835b5ad390d1cfcbdc3bee74a03e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContextActionService:BindActionToInputTypes — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContextActionService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contextactionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContextActionService:BindActionToInputTypes(actionName: string, functionToBind: Function, createTouchButton: boolean, inputTypes: Tuple) -> ()
```

Binds _functionToBind_ to input events such as key presses, mouse
movement, or controller input.

This function binds _functionToBind_ to input events such as key presses,
mouse movement, or controller input. The specific input types the engine
listens for are listed as parameters of BindAction. Whenever a player uses
any of these input types, the Roblox Engine calls "functionToBind".
BindAction sets the priorityLevel via [ContextActionPriority](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContextActionPriority.md) to
Default.Value, which is 2000. Use [ContextActionService:GetButton()](GetButton%20-%20method.md)
to control the priority of bound events.

In addition to input types, BindAction has a createTouchButton parameter.
When this is set to true it creates an [ImageButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) on any device
with a touchscreen. A [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) is also created to put the context
buttons into named ContextActionGui and is parented to [PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md).
The created ImageButton is parented to this ContextActionGui. GetButton
can be used to retrieve the button that was created.

If an input has more than one function bound to it, each function will be
placed on a stack. A stack obeys the principle of last in first out. So
the first object placed on the stack will be on the top. The next object
placed on the stack becomes the top and the previous object moves one
position down (like a stack of books). When the input is triggered, the
function at the top of the stack is called. If the function returns
[ContextActionResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContextActionResult.md).Pass this will continue down the stack. To
remove a function from being called by all input that it was bound by use
[ContextActionService:UnbindAction()](UnbindAction%20-%20method.md).

BindAction allows control over whether or not a bound action should be
processed by other actions on the stack using [ContextActionResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContextActionResult.md).
If [ContextActionResult.Pass](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContextActionResult.md) is returned in the callback function,
every action below it in the stack (last function called gets executed
first) will get a chance to process it. Anything other than Pass will be
treated as [ContextActionResult.Sink](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContextActionResult.md), including `nil`. It will also
sink if the callback is yielded.

### Deprecation notice

This item has been superseded by [ContextActionService:BindAction()](BindAction%20-%20method.md)
which should be used in all new work.

### Parameters

**actionName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**functionToBind** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**createTouchButton** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**inputTypes** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContextActionService#BindActionToInputTypes) · [Exact member record](../../../Records/Members/a82a132e44122d0a9e35.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
