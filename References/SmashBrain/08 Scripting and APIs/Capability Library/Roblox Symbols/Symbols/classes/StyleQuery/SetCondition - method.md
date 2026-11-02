---
title: StyleQuery:SetCondition — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StyleQuery/methods/StyleQuery:SetCondition
owner: StyleQuery
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StyleQuery.yaml
source_sha256: 256431d737ec75e44cce3f0b9d3007c35a389381cc17d066d34957fb07523967
member_sha256: 81e578190d30300f3fece718cfa3a503adad589adfe6bffa93286f3482c7b8ed
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleQuery.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StyleQuery:SetCondition — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleQuery.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stylequery) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StyleQuery:SetCondition(name: string, value: Variant) -> ()
```

Sets a new condition (or modifies an existing condition) for the
`StyleQuery`. The `name` parameter should be a valid condition of
`StyleQuery`, and the assigned value should match the condition's value
type, for example [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) for `MaxSize` or
[PreferredInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredInput.md) for `PreferredInput`.

Attempts to assign invalid condition names such as `"Size"` or `"Input"`
will silently fail. Type mismatches such as [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) for `MaxSize`
or `string` for `ReducedMotionEnabled` will also fail.

To set multiple conditions for a `StyleQuery` at once, see
[SetConditions()](SetConditions%20-%20method.md).

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Condition name to set, for example `"MinSize"`.

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Condition value to set, for example [Vector2.new(100, 0)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md).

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
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "StyleQuery-SetCondition"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleQuery.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StyleQuery#SetCondition) · [Exact member record](../../../Records/Members/d2de6019d5005346f1a3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
