---
title: MeshPart:ApplyMesh — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MeshPart/methods/MeshPart:ApplyMesh
owner: MeshPart
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MeshPart.yaml
source_sha256: b8d4dabea775a6de8916eed16d88304fdf4c3bb3225f7548b45eab18d7c71052
member_sha256: 5c4f7b2b249fcd1bf625e954948495000408d1ac6554e1d4927de039e126600f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MeshPart:ApplyMesh — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#meshpart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [TriangleMeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md).

### Declaration

```text
MeshPart:ApplyMesh(meshPart: Instance) -> ()
```

Overwrites the [MeshContent](MeshContent%20-%20property.md),
[TextureContent](TextureContent%20-%20property.md), and collision geometry
properties of this [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) from the given source `meshPart`.

Overwrites the [MeshContent](MeshContent%20-%20property.md),
[TextureContent](TextureContent%20-%20property.md), and collision geometry
properties of this [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) from the given source `meshPart`.

Most of these properties are read-only and cannot be changed during
runtime on their own directly. To keep
[MeshContent](MeshContent%20-%20property.md) and physics data in sync, they
must be updated together.

Copies the following properties:

- [MeshPart.MeshContent](MeshContent%20-%20property.md) (implicitly updates
  [MeshId](MeshId%20-%20property.md))
- [MeshPart.TextureContent](TextureContent%20-%20property.md) (implicitly updates
  [TextureID](TextureID%20-%20property.md))
- [MeshPart.RenderFidelity](RenderFidelity%20-%20property.md)
- [MeshPart.CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) (with any internal collision
  geometry)
- [MeshPart.FluidFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) (with any internal aero geometry)
- [MeshPart.MeshSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)

### Parameters

**meshPart** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The source [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) whose
[MeshContent](MeshContent%20-%20property.md),
[TextureContent](TextureContent%20-%20property.md), and collision geometry
(along with [RenderFidelity](RenderFidelity%20-%20property.md),
[CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md),
[FluidFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md), and
[MeshSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)) are copied onto this part. The
object must be a [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md), otherwise the call throws an error.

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MeshPart#ApplyMesh) · [Exact member record](../../../Records/Members/276a3214dae48c95c8ed.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
