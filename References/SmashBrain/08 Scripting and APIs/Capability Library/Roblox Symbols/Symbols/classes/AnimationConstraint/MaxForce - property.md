---
title: AnimationConstraint.MaxForce — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationConstraint/properties/AnimationConstraint.MaxForce
owner: AnimationConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationConstraint.yaml
source_sha256: ac6408c5217f72d1140fa4509eb54bf354fb3ee88c563e3509b918ab0067109c
member_sha256: 893e18fbc2d13f0cf462b7769773c85eaa7af4da6ca10abdbb7952c6a78b501b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationConstraint.MaxForce — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationConstraint.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AnimationConstraint.MaxForce: float
```

Maximum force magnitude the constraint can apply to achieve its goal.

Maximum force magnitude the constraint can apply to achieve its goal. Only
used if [IsKinematic](IsKinematic%20-%20property.md) is `false`.

**Type:** `float`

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
  "category": "Compliance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics",
    "Animation"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint#MaxForce) · [Exact member record](../../../Records/Members/1e0a0e4d122016955f97.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
