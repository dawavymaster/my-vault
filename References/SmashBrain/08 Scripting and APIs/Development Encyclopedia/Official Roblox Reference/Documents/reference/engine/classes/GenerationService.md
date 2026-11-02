---
title: GenerationService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GenerationService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GenerationService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GenerationService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GenerationService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service that allows developers to generate 3D objects from text prompts.


`GenerationService` enables you to generate 3D objects from text prompts using
Roblox's Cube 3D foundation model. This enables the generation of objects like
environmental props in-experience, as well as fully functional models like
vehicles that drive, planes that fly, and weapons that shoot.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### GenerationService:GenerateMeshAsync

Starts the generation of a new 3D mesh from a text prompt and returns
unique IDs used to track and retrieve the result.


Starts the generation of a new 3D mesh from a text prompt and returns
unique IDs used to track and retrieve the result. Must be called from
server scripts. You can optionally receive intermediate results, such as
the untextured mesh, by providing an `intermediateResultCallback`
function.

After the generation is complete, use
[LoadGeneratedMeshAsync()](GenerationService.md)
to load and display the generated mesh.

#### Error Codes

| Error                                      | Description                                                              | Recommended action                                                                   |
| ------------------------------------------ | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| Rate limit exceeded                        | The maximum number of mesh generations has been exceeded for the minute. | Wait until the rate limit resets.                                                    |
| Moderation failed                          | The mesh generation was flagged for moderation.                          | Review and modify the prompt to ensure it adheres to Roblox's moderation guidelines. |
| Internal server error                      | An unexpected issue occurred on the server.                              | Retry the request later or check server status for issues.                           |
| Character limit exceeded                   | The input prompt length for this generation request exceeded the limit.  | Reduce the number of characters in the `Prompt` string of the `input` dictionary.    |
| Service overloaded                         | The service is overloaded.                                               | Retry the request later.                                                             |
| Size dimensions must all be greater than 0 | Invalid size provided.                                                   | Change the size to above `0`.                                                        |


**Code Samples:** ["GenerationService-ClientSideMeshGeneration", "GenerationService-ServerSideMeshGeneration", "GenerationService-ClientSideMeshGeneration-WithSuggestedSize", "GenerationService-ServerSideMeshGeneration-WithSuggestedSize", "GenerationService-StarterPlayerScripts-WithSuggestedSize"]

**Parameters**

- inputs (`Dictionary`): A dictionary containing the mesh generation prompts. Currently, the
only supported key is the `Prompt` (string) that describes the mesh to
generate.


- player (`Player`): The [Player](Player.md) requesting the generation.


- options (`Dictionary`): A dictionary for additional generation options to influence the
result. The optional `SuggestedSize` key ([Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3.md%29)
represents a size guide for the generated asset, meaning
`GenerationService` will attempt to create a model with a size and
proportion similar to the provided [Vector3](../datatypes/Vector3.md), although there
is no guarantee on the final output size.


- intermediateResultCallback (`Function?`): A callback function triggered with intermediate generation results.
Useful for retrieving early mesh versions before textures are applied.


**Returns**

- result (`Tuple`): A tuple of the generation ID (a unique ID returned for each invocation
of `GenerateMeshAsync()`) and context ID (not currently used).


**Tags:** ["Yields"]

**Deprecation Message:** This method is scheduled for future deprecation. Explore
`Class.GenerationService:GenerateModelAsync()|GenerateModelAsync()` as a
newer method.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### GenerationService:GenerateModelAsync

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
`LuaGlobals.pcall()` to catch such errors.

See [this guide](../../../parts/model-generation.md) for more detailed
examples including usage of a `Behaviors` module to connect functional
behaviors to generated models.


**Code Samples:** ["GenerationService-Basic-Car5", "GenerationService-Custom-Schema", "GenerationService-Image-Conditioning"]

**Parameters**

- inputs (`Dictionary`): A table representing conditioning inputs with the following keys:

- `TextPrompt` — String description of the object to generate.
  Required unless an `Image` is provided; you must supply at least one
  of `TextPrompt` or `Image`.
- `Image` — Optional [Content](../datatypes/Content.md) referencing an image asset
  (for example, the result of [Content.fromAssetId()](https://create.roblox.com/docs/reference/engine/datatypes/Content.md%29) used
  to visually condition the generation. Supply it together with or
  instead of `TextPrompt`.
- `Size` — Optional [Vector3](../datatypes/Vector3.md) describing the object size to
  generate. This is only approximate; scale the model extents
  post‑generation if you need a specific size.
- `MaxTriangles` — Optional integer describing the maximum number of
  triangles that the returned model will contain. Lower values result
  in more faceted and low-poly generations.
- `GenerateTextures` — `true` (default) textures the resulting
  generation, while `false` will not generate textures.


- schema (`Dictionary`): Table representing the generation schema. Provide exactly one of the
following keys:

- `PredefinedSchema` — String selecting a built-in schema. Current
  valid options are `Car5` for a basic vehicle chassis consisting of
  five [Models](Model.md), or `Body1` which results in a single mesh
  output.
- `SchemaDefinition` — Table describing a custom multi-part structure.
  It contains a `Groups` array of part-name strings (one entry per
  desired part); the returned [Model](Model.md) is organized to match the
  named groups. Use this instead of `PredefinedSchema` when you need a
  structure the predefined schemas don't cover.


- options (`Dictionary?`): Currently not used; reserved for future customization options.


**Returns**

- result (`Tuple`): Tuple with the following elements:

- A standard [Model](Model.md) container instance that is compliant with
  the specified `schema`.
- A table containing a UUID and other metadata about the generation.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### GenerationService:LoadGeneratedMeshAsync

Retrieves and loads a mesh generated by
[GenerationService:GenerateMeshAsync()](GenerationService.md) using the provided
`generationId`.


Retrieves and loads a mesh generated by
[GenerateMeshAsync()](GenerationService.md) using
the provided `generationId`. Must be called from client scripts.

The mesh can be returned as a [MeshPart](MeshPart.md) or [Model](Model.md). Because
editable meshes are not replicated, the loaded mesh is not replicated to
any other clients and can only be loaded once per `generationId`.


**Parameters**

- generationId (`string`): The unique ID returned by
[GenerateMeshAsync()](GenerationService.md).
Identifies the mesh to load.


**Returns**

- result (`MeshPart`): The generated asset, returned as a [Model](Model.md) with a single
[MeshPart](MeshPart.md) containing an [EditableMesh](EditableMesh.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### GenerationService:SegmentMeshAsync

Segments an existing [MeshPart](MeshPart.md) into multiple named parts according
to a provided schema, returning a [Model](Model.md) organized by the schema
groups.


Segments an existing [MeshPart](MeshPart.md) into multiple named parts according
to a provided schema and returns a [Model](Model.md) with the segmented parts
organized by the schema groups.

The `schema` parameter accepts the same structure as
[GenerateModelAsync()](GenerationService.md):
either a `PredefinedSchema` string (such as `"Car5"` for a five-part
vehicle chassis or `"Body1"` for a single-mesh output) or a
`SchemaDefinition` table with a `Groups` array of custom part names.

This method can only be called from Roblox Studio (edit mode or plugin
context). For published mesh assets, the caller must have edit permission
for the asset. Wrap calls in `LuaGlobals.pcall()` to handle errors
such as permission failures or mesh export issues.


**Parameters**

- meshPart (`MeshPart`): The [MeshPart](MeshPart.md) to segment. Must contain mesh geometry (either an
[EditableMesh](EditableMesh.md) or a published mesh asset the caller has edit
permission for).


- schema (`Dictionary`): A table specifying how to segment the mesh. Provide exactly one of
`PredefinedSchema` (a string such as `"Car5"` or `"Body1"`) or
`SchemaDefinition` (a table with a `Groups` array of part-name strings
defining the segmentation structure).


- options (`Dictionary?`): Has no effect.


**Returns**

- result (`Tuple`): A tuple containing a [Model](Model.md) whose children are organized
according to the specified schema (each group as a child [Model](Model.md)
with a [MeshPart](MeshPart.md) inside), and a table with a `UUID` key holding
the backend job identifier.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#generationservice) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
