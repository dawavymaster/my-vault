---
title: EditableMesh:RaycastLocal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableMesh/methods/EditableMesh:RaycastLocal
owner: EditableMesh
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableMesh.yaml
source_sha256: 651ee351f71685090ff2cd1583c46a71bf7e7dc20bef423a7b9e349ff05b5576
member_sha256: cdadaae2b81e8a9b3acb16af11a31ccf4b4c9c1adc0fe3983e5b8fdc46eabde5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableMesh:RaycastLocal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editablemesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableMesh:RaycastLocal(origin: Vector3, direction: Vector3) -> Tuple
```

Casts a ray and returns the intersection point, face ID, and barycentric
coordinates.

Casts a ray and returns the face ID, point of intersection, barycentric
coordinates, and the 3 vertex IDs that the barycentric coordinates
correspond to. The inputs and outputs of this method are in the mesh's
local object space. When the mesh is skinned, this raycast operates
against the bind-pose geometry, not the deformed mesh as it appears at
runtime.

A **barycentric coordinate** is a way of specifying a point within a
triangle as a weighted combination of the triangle's 3 vertices. This is
useful as a general way of blending vertex attributes. See this method's
code sample as an illustration.

Because a barycentric coordinate is defined over exactly 3 vertices, when
the hit face is a quad, the coordinate and the returned vertex IDs refer
to 3 of the quad's 4 vertices forming the corners of the sub-triangle that
was hit. Use the returned vertex IDs, rather than the face's full vertex
list, to identify which vertices the weights apply to.

### Parameters

**origin** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Origin of the ray in the mesh's local object space.

**direction** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Direction of the ray.

### Returns

**Result 1** — `Tuple`

Tuple of the face ID, point of intersection, barycentric coordinates,
and the 3 vertex IDs that the barycentric coordinates weight.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [
    "DynamicGeneration"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "EditableMesh-RaycastLocal"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableMesh#RaycastLocal) · [Exact member record](../../../Records/Members/fadac73709603b7444a1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
