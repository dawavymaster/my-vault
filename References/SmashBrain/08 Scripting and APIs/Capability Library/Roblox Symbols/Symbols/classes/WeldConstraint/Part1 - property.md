---
title: WeldConstraint.Part1 — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WeldConstraint/properties/WeldConstraint.Part1
owner: WeldConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WeldConstraint.yaml
source_sha256: 344f634a90c8e7d414d6b5bf448e4c86b2d3d2124285d4fad99a5c4cddcd2b8c
member_sha256: cd1a10058f8877e865cc178c52b6bf7b6e2532429fbd5caa1e771f0a69452df4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WeldConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WeldConstraint.Part1 — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WeldConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#weldconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
WeldConstraint.Part1: BasePart
```

The second part connected by the constraint.

The [WeldConstraint.Part0](Part0%20-%20property.md) and `Part1` properties of a
[WeldConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WeldConstraint.md) set which two [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) the weld connects.
As soon as both properties are set and the weld is
[WeldConstraint.Enabled](Enabled%20-%20property.md), the weld will lock the two parts together.

If `Part0` or `Part1` are ever set to new parts, then the `WeldConstraint`
will instantly link the new part. The old part will no longer be
constrained.

**Type:** `BasePart` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Parts",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "WeldConstraint-Part1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WeldConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WeldConstraint#Part1) · [Exact member record](../../../Records/Members/271f082a7ba3e77e5c6a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
