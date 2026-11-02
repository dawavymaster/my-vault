---
title: ContextActionService:SetImage — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContextActionService/methods/ContextActionService:SetImage
owner: ContextActionService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContextActionService.yaml
source_sha256: 38278733faeb7c90400e8832a3c9533fc150b7c6d886de1ae35d80b8efe1f215
member_sha256: 112c2121db0fc4cda7584c1b5c69224247ec940da3f2e145dc0f582aeeef4a11
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContextActionService:SetImage — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContextActionService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contextactionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContextActionService:SetImage(actionName: string, image: string) -> ()
```

If `actionName` key contains a bound action, then `image` is set as the
image of the touch button.

This method sets the image shown on a touch button created by
[BindAction()](BindAction%20-%20method.md). Specifically, it
sets the [ImageLabel.Image](../ImageLabel/Image%20-%20property.md) property of the [ImageLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageLabel.md)
within the [ImageButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) that would be returned by
[GetButton](GetButton%20-%20method.md). If no such bound
action exists (e.g. nothing is returned by GetButton), this function does
nothing and throws no error.

This function is part of a family of methods that customize the touch
button of an action. Others in this family include
[SetPosition](SetPosition%20-%20method.md) and
[SetTitle](SetTitle%20-%20method.md).

### Parameters

**actionName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the action originally passed to BindAction.

**image** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The value to which the Image property should be set.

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
    "Input"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "contextactionservice-touch-button"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContextActionService#SetImage) · [Exact member record](../../../Records/Members/680da05b32b39b0aa59e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
