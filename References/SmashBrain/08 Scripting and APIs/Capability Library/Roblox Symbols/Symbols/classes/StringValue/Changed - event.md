---
title: StringValue.Changed — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StringValue/events/StringValue.Changed
owner: StringValue
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StringValue.yaml
source_sha256: 556312b27e506242997ee779e289d72bbc3653f83cf29a41aa44219579aeeecb
member_sha256: c5604597d4ff9bc053f7478d02b233e897626d074825aa74fe393b993f7f7643
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StringValue.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StringValue.Changed — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StringValue.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stringvalue) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ValueBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueBase.md).

### Declaration

```text
StringValue.Changed(value: string)
```

Fires whenever [StringValue.Value](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StringValue.md) is changed.

Fires whenever the [IntValue.Value](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntValue.md) changes. It runs with the new
value being stored in the argument object, instead of a string
representing the property being changed.

Listening for the `Changed` signal can be useful in games that use
`StringValues` to track values like NPC names or item descriptions.

### Parameters

**value** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The new value after the change.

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
  "how-to-use-stringvalue-changed"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StringValue.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StringValue#Changed) · [Exact member record](../../../Records/Members/354c851d8c3f8c340605.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
