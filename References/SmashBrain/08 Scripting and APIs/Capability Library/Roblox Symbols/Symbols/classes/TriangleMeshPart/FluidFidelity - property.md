---
title: TriangleMeshPart.FluidFidelity — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TriangleMeshPart/properties/TriangleMeshPart.FluidFidelity
owner: TriangleMeshPart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TriangleMeshPart.yaml
source_sha256: ba418eb13e367621557b53df5ba89886e402a975a54443c3f8b29db740095333
member_sha256: 8cc8fa1d5a490c310a88768a7a0bc1da3d612c78b8f8ca4ffdc56786b239bd49
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TriangleMeshPart.FluidFidelity — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#trianglemeshpart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
TriangleMeshPart.FluidFidelity: FluidFidelity
```

Determines the geometric representation used to compute aerodynamic forces
and torques.

Controls which geometric representation the physics engine uses when it
computes aerodynamic (fluid) forces and torques for the part. It defaults
to [FluidFidelity.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidFidelity.md), in which the engine selects a
representation on your behalf.

- [FluidFidelity.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidFidelity.md) — the engine chooses the representation;
  it currently evaluates fluid forces against the part's collision
  geometry.
- [FluidFidelity.UseCollisionGeometry](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidFidelity.md) — fluid forces are evaluated
  against the part's collision geometry, matching the shape used for
  collision detection.
- [FluidFidelity.UsePreciseGeometry](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidFidelity.md) — fluid forces are evaluated
  against the part's precise mesh geometry, producing more accurate forces
  at a higher computational cost.

Because this property has plugin-level write security, it is configured in
Studio rather than assigned by runtime scripts.

This setting only affects a part while fluid forces are active for the
place, which is governed by [Workspace.FluidForces](../Workspace/FluidForces%20-%20property.md) (an
[FluidForces](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidForces.md) value that defaults to `Default`; setting it to
`Experimental` enables the aerodynamic force model). When fluid forces are
not applied to the part, the chosen fidelity has no effect.

**Type:** `FluidFidelity` — [FluidFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidFidelity.md)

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
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart#FluidFidelity) · [Exact member record](../../../Records/Members/cdc838e37a76dee64344.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
