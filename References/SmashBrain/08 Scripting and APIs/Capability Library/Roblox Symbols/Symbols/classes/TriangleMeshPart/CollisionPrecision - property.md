---
title: TriangleMeshPart.CollisionPrecision — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TriangleMeshPart/properties/TriangleMeshPart.CollisionPrecision
owner: TriangleMeshPart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TriangleMeshPart.yaml
source_sha256: ba418eb13e367621557b53df5ba89886e402a975a54443c3f8b29db740095333
member_sha256: c292a5f24c4bcec1a7b39e1b13f0a8d29ea6e0f8c972add7150fe4e4cf36f6ac
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TriangleMeshPart.CollisionPrecision — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#trianglemeshpart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
TriangleMeshPart.CollisionPrecision: float
```

Quantifies how precise or performant a [CollisionFidelity.Tunable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CollisionFidelity.md)
collision geometry is, from `0` to `1`.

This property describes the precision-to-performance tradeoff of the
part's collision geometry when [TriangleMeshPart.CollisionFidelity](CollisionFidelity%20-%20property.md)
is set to [CollisionFidelity.Tunable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CollisionFidelity.md). A value of `0` favors maximum
performance with the simplest collision mesh, while a value of `1` favors
maximum precision with a collision mesh that closely matches the visual
mesh.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Collision",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart#CollisionPrecision) · [Exact member record](../../../Records/Members/c1b3454c42338eaed18f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
