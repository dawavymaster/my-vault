---
title: ContextActionService:GetBoundActionInfo — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContextActionService/methods/ContextActionService:GetBoundActionInfo
owner: ContextActionService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContextActionService.yaml
source_sha256: 38278733faeb7c90400e8832a3c9533fc150b7c6d886de1ae35d80b8efe1f215
member_sha256: 2c4eea89500a22302eef0260cabf4451e3c23a60a0c8205ec6351c2dd9818de2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContextActionService:GetBoundActionInfo — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContextActionService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contextactionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContextActionService:GetBoundActionInfo(actionName: string) -> Dictionary
```

Get a table of information about a bound action given its name originally
passed to [BindAction](BindAction%20-%20method.md).

GetBoundActionInfo returns a table with the following keys describing a
bound action given its name. To get the same information for all actions
at once, use
[GetAllBoundActionInfo](GetAllBoundActionInfo%20-%20method.md).

<table>
<tr>
  <th>Name</th>
  <th>Type</th>
  <th>Description</th>
</tr>
<tr>
  <td><code>stackOrder</code></td>
  <td>number</td>
  <td>

Describes the index of the action on the stack (increasing)

</td>
</tr>
<tr>
  <td><code>priorityLevel</code>*</td>
  <td>number</td>
  <td>

Describes the
<code>Class.ContextActionService:BindActionAtPriority()|priority</code>
level of the action

</td>
</tr>
<tr>
  <td><code>createTouchButton</code></td>
  <td>bool</td>
  <td>

Describes whether a touch button should be created on
<code>Class.UserInputService.TouchEnabled|TouchEnabled</code> devices

</td>
</tr>
<tr>
  <td><code>inputTypes</code></td>
  <td>table</td>
  <td>

The input types passed to
<code>Class.ContextActionService:BindAction()|BindAction</code> for which
this action will trigger

</td>
</tr>
<tr>
  <td><code>description</code>†</td>
  <td>string</td>
  <td>

The description of action set by
<code>Class.ContextActionService:SetDescription()|SetDescription</code>

</td>
</tr>
<tr>
  <td><code>title</code>†</td>
  <td>string</td>
  <td>

The title of the action set by
<code>Class.ContextActionService:SetTitle()|SetTitle</code>

</td>
</tr>
<tr>
  <td><code>image</code>†</td>
  <td>string</td>
  <td>

The image of the action's touch button set by
<code>Class.ContextActionService:SetImage()|SetImage</code>

</td>
</tr>
</table>

\* Priority level will still be included even if
[BindActionAtPriority](BindActionAtPriority%20-%20method.md)
wasn't used - by default it will be 2000.

† Indicates that this field will be `nil` if the associated method was not
called for the given action.

### Parameters

**actionName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the action originally passed to BindAction.

### Returns

**Result 1** — `Dictionary`

A dictionary with keys describing the bound action, including
stackOrder, priorityLevel, createTouchButton, inputTypes, description,
title, and image.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContextActionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContextActionService#GetBoundActionInfo) · [Exact member record](../../../Records/Members/d5ae50cf65b601d2abfc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
