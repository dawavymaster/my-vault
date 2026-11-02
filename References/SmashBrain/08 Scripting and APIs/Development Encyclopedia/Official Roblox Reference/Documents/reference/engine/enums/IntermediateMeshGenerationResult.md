---
title: IntermediateMeshGenerationResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/IntermediateMeshGenerationResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IntermediateMeshGenerationResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IntermediateMeshGenerationResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IntermediateMeshGenerationResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the type of result delivered via the intermediate-result callback
during an asynchronous mesh-generation operation.


`IntermediateMeshGenerationResult` is returned as the first argument to the
optional intermediate-result callback supplied to
[GenerateMeshAsync()](../classes/GenerationService.md). When the
backend finishes producing an intermediate version of the mesh before the
final result is ready, the callback fires with a value from this enum together
with a `generationId` string and a `contextId` string. The only current member
is [IntermediateMeshGenerationResult.HighQualityMesh](IntermediateMeshGenerationResult.md).

`GenerateMeshAsync` and `InternalGenerateMeshAsync` are deprecated; new code
should use
[GenerateModelAsync()](../classes/GenerationService.md), which
returns the generated `Model` directly to the calling coroutine and does not
use this enum.


## Items

### HighQualityMesh

Signals that the intermediate mesh delivered to the callback is
high-quality.


**Value:** 0

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
