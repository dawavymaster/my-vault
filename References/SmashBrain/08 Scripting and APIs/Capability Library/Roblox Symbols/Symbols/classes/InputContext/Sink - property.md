---
title: InputContext.Sink — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputContext/properties/InputContext.Sink
owner: InputContext
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputContext.yaml
source_sha256: 434bcf195efe71e1e53115d865e1eaaa40766258a80683cb5f968b9d70a02306
member_sha256: 6b75f23f5efdbdef24f8520c0f7a2256d2272483cd68a712aed72d1d5b444f44
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputContext.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputContext.Sink — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputContext.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputcontext) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputContext.Sink: boolean
```

Determines whether input bindings of lower priority will be processed.

When `Sink` is set to `true`, inputs will not be processed for connected
[InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) bindings within contexts of lower
[Priority](Priority%20-%20property.md). Contexts with the same priority
will receive the input.

For example, if multiple contexts contain an [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) with a
binding to [KeyCode.E](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) and a higher priority context has `Sink` set
to `true`, the lower priority contexts will not receive the input signal
for [KeyCode.E](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) and will fire no events for it.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputContext.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputContext#Sink) · [Exact member record](../../../Records/Members/e2203025a159472a97fe.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
