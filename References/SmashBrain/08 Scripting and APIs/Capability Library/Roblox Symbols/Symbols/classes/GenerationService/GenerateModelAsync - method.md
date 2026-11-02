---
title: GenerationService:GenerateModelAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GenerationService/methods/GenerationService:GenerateModelAsync
owner: GenerationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GenerationService.yaml
source_sha256: 10f63f13a058ad247096040966afe5c3bec5db982031f8e8fc707fe0621668ee
member_sha256: 3a3afe8d5e999dde8d6d1af22dcaedaa474b2e78850785a5094793fab1638ce6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GenerationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GenerationService:GenerateModelAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GenerationService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#generationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GenerationService:GenerateModelAsync(inputs: Dictionary, schema: Dictionary, options: Dictionary?) -> Tuple
```

Enables generation of multi-mesh geometries according to provided `inputs`
and a `schema`.

Enables generation of multi-mesh geometries according to provided `inputs`
and a `schema`.

Provide creative direction through `inputs`: a `TextPrompt`, an `Image` to
condition on visually, or both. Control the output structure through
`schema`, supplying either a built-in `PredefinedSchema` or a custom
`SchemaDefinition` that names the parts to produce.

This method throws an error during the generation process for issues like
prompt rejection, generation timeouts, `schema` mismatches, or backend
service errors. It's recommended to wrap it in a
[LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) to catch such errors.

See [this guide](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/parts/model-generation.md) for more detailed
examples including usage of a `Behaviors` module to connect functional
behaviors to generated models.

### Parameters

**inputs** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A table representing conditioning inputs with the following keys:

- `TextPrompt` — String description of the object to generate.
  Required unless an `Image` is provided; you must supply at least one
  of `TextPrompt` or `Image`.
- `Image` — Optional [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) referencing an image asset
  (for example, the result of [Content.fromAssetId()](../../datatypes/Content/fromAssetId%20-%20constructor.md)) used
  to visually condition the generation. Supply it together with or
  instead of `TextPrompt`.
- `Size` — Optional [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) describing the object size to
  generate. This is only approximate; scale the model extents
  post‑generation if you need a specific size.
- `MaxTriangles` — Optional integer describing the maximum number of
  triangles that the returned model will contain. Lower values result
  in more faceted and low-poly generations.
- `GenerateTextures` — `true` (default) textures the resulting
  generation, while `false` will not generate textures.

**schema** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Table representing the generation schema. Provide exactly one of the
following keys:

- `PredefinedSchema` — String selecting a built-in schema. Current
  valid options are `Car5` for a basic vehicle chassis consisting of
  five [Models](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md), or `Body1` which results in a single mesh
  output.
- `SchemaDefinition` — Table describing a custom multi-part structure.
  It contains a `Groups` array of part-name strings (one entry per
  desired part); the returned [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) is organized to match the
  named groups. Use this instead of `PredefinedSchema` when you need a
  structure the predefined schemas don't cover.

**options** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Currently not used; reserved for future customization options.

### Returns

**Result 1** — `Tuple`

Tuple with the following elements:

- A standard [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) container instance that is compliant with
  the specified `schema`.
- A table containing a UUID and other metadata about the generation.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GenerationService-Basic-Car5",
  "GenerationService-Custom-Schema",
  "GenerationService-Image-Conditioning"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GenerationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GenerationService#GenerateModelAsync) · [Exact member record](../../../Records/Members/bbf6cabfb32ea92cfbb4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
