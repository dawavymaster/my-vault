---
title: BodyPosition.D — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BodyPosition/properties/BodyPosition.D
owner: BodyPosition
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BodyPosition.yaml
source_sha256: 84747b30a65a8b77746d3b590006eb81b3643651ed84dc9576eb05c095462a87
member_sha256: 154be092d9ddbde1cc2fd455cf7c9ad928023705006248c71e04be70e50c0412
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyPosition.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BodyPosition.D — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyPosition.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bodyposition) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

This object is deprecated and should not be used for new work. Use
[AlignPosition](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignPosition.md) instead, and see the
[legacy conversion notes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/mover-constraints.md).

Owner declared inheritance: [BodyMover](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyMover.md).

### Declaration

```text
BodyPosition.D: float
```

Determines the amount of dampening to use in reaching the goal
[Position](Position%20-%20property.md).

This property determines how much dampening will be applied to the force
used toward reaching the goal [Position](Position%20-%20property.md). When
the assembly approaches the goal position it needs to decelerate,
otherwise it will move past the goal and have to stop and re-accelerate
back toward the goal. This is often creates an undesirable
"rubber‑banding" effect, avoided by applying dampening. The higher this
value is set, the greater the dampening curve becomes, or the slower the
assembly will approach the goal position.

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
  "category": "Goals",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyPosition.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BodyPosition#D) · [Exact member record](../../../Records/Members/20074199b18cbb032bcc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
