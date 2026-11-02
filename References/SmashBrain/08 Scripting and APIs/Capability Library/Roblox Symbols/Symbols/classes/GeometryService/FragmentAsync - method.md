---
title: GeometryService:FragmentAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GeometryService/methods/GeometryService:FragmentAsync
owner: GeometryService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GeometryService.yaml
source_sha256: 716defe01b4825672cb75a0c0726184292832abee706f3ced39ccd342dcc96d6
member_sha256: 03c7878c038ae96f144ee3d288a8a3bc6cad3a860d0155854e9a2132882db184
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GeometryService:FragmentAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GeometryService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#geometryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GeometryService:FragmentAsync(part: BasePart, sites: Array, options: Dictionary = nil) -> Array
```

Breaks a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) into multiple [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) instances,
according to the pattern of points passed in, by using voronoi
decomposition.

Breaks a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) into multiple [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) instances,
according to the pattern of points passed in, by using voronoi
decomposition. [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) is not supported. Similar to
[Clone()](../Instance/Clone%20-%20method.md), the returned parts have no set
[Parent](../Instance/Parent%20-%20property.md).

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.

### Parameters

**part** — `BasePart` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md), [PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md), or [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) to operate
on.

**sites** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Array of `Vector3` defining the site positions. Each site will become
a separate part. You can also provide a jagged 2D array of `Vector3`
by including inner arrays of `Vector3` as elements of the outer array.
Each inner array will have all of its voronoi cells merged into a
single part. [GeometryService:GenerateFragmentSites](GenerateFragmentSites%20-%20method.md) can be used
to easily create this input.

**options** — `Dictionary`

Default field: `"nil"`.

Options table containing all the controls for the method:

- `CollisionFidelity` — The value of
  [CollisionFidelity](../TriangleMeshPart/CollisionFidelity%20-%20property.md) in the
  resulting parts, with one caveat: If a 2D array of sites is
  provided, this collision fidelity will only be applied to parts
  which came from more than one site. The others will be given `Hull`
  precision.
- `RenderFidelity` — The value of
  [RenderFidelity](../MeshPart/RenderFidelity%20-%20property.md) in the resulting
  parts.
- `FluidFidelity` — The value of
  [FluidFidelity](../TriangleMeshPart/FluidFidelity%20-%20property.md) in the
  resulting parts.
- `SplitApart` — Boolean controlling whether a part should be split
  into multiple parts if it contains multiple connected components.
  Default is `true` (split).

### Returns

**Result 1** — `Array`

Array of [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) along with mapping info. Each array element
is a Dictionary with two elements:
`{ “Instance”: instance, “Index”: index }`. `Index` is the index in
the outer array of sites; in other words, it tells you which group of
sites this instance came from. Note that it is possible for multiple
instances to have the same index, if SplitApart is `true`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "CSG"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GeometryService-FragmentAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GeometryService#FragmentAsync) · [Exact member record](../../../Records/Members/be6d04796886ac1a3391.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
