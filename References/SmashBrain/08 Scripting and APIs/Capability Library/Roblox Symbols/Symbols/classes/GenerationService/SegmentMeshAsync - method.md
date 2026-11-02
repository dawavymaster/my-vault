---
title: GenerationService:SegmentMeshAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GenerationService/methods/GenerationService:SegmentMeshAsync
owner: GenerationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GenerationService.yaml
source_sha256: 10f63f13a058ad247096040966afe5c3bec5db982031f8e8fc707fe0621668ee
member_sha256: 9e8229638948cd0a782f2e9a2bb00df68eb4b4093e3f1dec4278e3535516c566
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GenerationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GenerationService:SegmentMeshAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GenerationService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#generationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GenerationService:SegmentMeshAsync(meshPart: MeshPart, schema: Dictionary, options: Dictionary?) -> Tuple
```

Segments an existing [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) into multiple named parts according
to a provided schema, returning a [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) organized by the schema
groups.

Segments an existing [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) into multiple named parts according
to a provided schema and returns a [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) with the segmented parts
organized by the schema groups.

The `schema` parameter accepts the same structure as
[GenerateModelAsync()](GenerateModelAsync%20-%20method.md):
either a `PredefinedSchema` string (such as `"Car5"` for a five-part
vehicle chassis or `"Body1"` for a single-mesh output) or a
`SchemaDefinition` table with a `Groups` array of custom part names.

This method can only be called from Roblox Studio (edit mode or plugin
context). For published mesh assets, the caller must have edit permission
for the asset. Wrap calls in [LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) to handle errors
such as permission failures or mesh export issues.

### Parameters

**meshPart** — `MeshPart` — [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) to segment. Must contain mesh geometry (either an
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or a published mesh asset the caller has edit
permission for).

**schema** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A table specifying how to segment the mesh. Provide exactly one of
`PredefinedSchema` (a string such as `"Car5"` or `"Body1"`) or
`SchemaDefinition` (a table with a `Groups` array of part-name strings
defining the segmentation structure).

**options** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Has no effect.

### Returns

**Result 1** — `Tuple`

A tuple containing a [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) whose children are organized
according to the specified schema (each group as a child [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md)
with a [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) inside), and a table with a `UUID` key holding
the backend job identifier.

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
    "DynamicGeneration"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GenerationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GenerationService#SegmentMeshAsync) · [Exact member record](../../../Records/Members/281337715d0f1c9eab49.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
