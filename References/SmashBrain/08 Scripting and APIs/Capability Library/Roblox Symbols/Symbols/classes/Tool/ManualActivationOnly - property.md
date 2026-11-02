---
title: Tool.ManualActivationOnly — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Tool/properties/Tool.ManualActivationOnly
owner: Tool
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Tool.yaml
source_sha256: bc4b46bc647727b287b890a88a59937dded4091f574ab82b3337c6f2392bd3e0
member_sha256: 1dc3a72aeeee2dc588b366dfe42da2e4290dbd5f082f4643d2ed9f78b6368dbe
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Tool.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Tool.ManualActivationOnly — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Tool.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#tool) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BackpackItem](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BackpackItem.md).

### Declaration

```text
Tool.ManualActivationOnly: boolean
```

Controls whether the [Tool](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Tool.md) can be activated without executing
[Tool:Activate()](Activate%20-%20method.md).

This property controls whether the [Tool](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Tool.md) can be activated without
explicitly executing [Tool:Activate()](Activate%20-%20method.md) in a script.

When set to `true`, the tool will only fire [Tool.Activated](Activated%20-%20event.md) when
[Tool:Activate()](Activate%20-%20method.md) is called. This also suppresses the
[ContextActionService:BindActivate()](../ContextActionService/BindActivate%20-%20method.md) function.

When set to `false`, mouse clicks (when the tool is equipped) will also
fire [Tool.Activated](Activated%20-%20event.md).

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "sprint-tool"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Tool.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Tool#ManualActivationOnly) · [Exact member record](../../../Records/Members/d74c09505961aab46ebe.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
