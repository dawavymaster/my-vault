---
title: ProceduralModel.Generator — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProceduralModel/properties/ProceduralModel.Generator
owner: ProceduralModel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProceduralModel.yaml
source_sha256: 6adc3c89e3e483c92b269c57144e8e6afd6924f349671d1e892bcd405b7233f1
member_sha256: 49a5d573c0adbcba33ab4437a21cf943d989e9dc6a221e1baba28b171fad9d01
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProceduralModel.Generator — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proceduralmodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
ProceduralModel.Generator: ModuleScript
```

A reference to a [ModuleScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md) that contains code which defines how
the `ProceduralModel` generates its contents in response to parameter
changes.

A reference to a [ModuleScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md) containing code that defines how the
`ProceduralModel` generates its contents in response to parameter changes.

Setting `Generator` triggers generation using the new generator module.
The `Attributes` table exported by the module is automatically applied as
default attribute values on the `ProceduralModel`.

Clearing `Generator` preserves the current contents of the
`ProceduralModel`, and prevents further generation until a new generator
is assigned.

Guidelines for writing the generator module's `OnGenerate` function:

- Only write results into the provided `targetContainer`. `OnGenerate`
  should not modify the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) directly; writes elsewhere may
  not interact correctly with engine systems.
- `OnGenerate` is allowed to yield and call yielding methods (for example,
  [GeometryService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GeometryService.md) CSG APIs). Generation is considered complete
  whenever `OnGenerate` returns.
- Calling `parameters:Pause()` inside long-running loops lets the engine
  break up work. It only yields when needed to avoid dropping frames, so
  calls are low-cost when the frame budget is not exceeded.

**Type:** `ModuleScript` — [ModuleScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md)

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
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ProceduralModel-Generator-Default",
  "ProceduralModel-Generator-Ladder"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProceduralModel#Generator) · [Exact member record](../../../Records/Members/c74ed7f2389057637522.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
