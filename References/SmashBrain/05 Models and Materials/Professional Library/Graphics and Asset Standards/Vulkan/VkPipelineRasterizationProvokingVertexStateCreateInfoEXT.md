---
title: "VkPipelineRasterizationProvokingVertexStateCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRasterizationProvokingVertexStateCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineRasterizationProvokingVertexStateCreateInfoEXT - Structure specifying provoking vertex mode used by a graphics pipeline

## C Specification

For a given primitive topology, the pipeline's provoking vertex mode
determines which vertex is the provoking vertex.
To specify the provoking vertex mode, include a
`VkPipelineRasterizationProvokingVertexStateCreateInfoEXT` structure in
the [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`pNext` chain when
creating the pipeline.

The `VkPipelineRasterizationProvokingVertexStateCreateInfoEXT` structure
is defined as:

```c
typedef struct VkPipelineRasterizationProvokingVertexStateCreateInfoEXT {
    VkStructureType             sType;
    const void*                 pNext;
    VkProvokingVertexModeEXT    provokingVertexMode;
} VkPipelineRasterizationProvokingVertexStateCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `provokingVertexMode` is a `VkProvokingVertexModeEXT` value
    selecting the provoking vertex mode.

## Description

If this structure is not provided when creating the pipeline, the pipeline
will use the `VK_PROVOKING_VERTEX_MODE_FIRST_VERTEX_EXT` mode.

If the [`provokingVertexModePerPipeline`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-provokingVertexModePerPipeline) limit is `VK_FALSE`, then all
pipelines bound within a render pass instance must have the same
`provokingVertexMode`.

### Valid Usage
  * 
    If `provokingVertexMode` is
    `VK_PROVOKING_VERTEX_MODE_LAST_VERTEX_EXT`, then the
    [`provokingVertexLast`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-provokingVertexLast) feature
    must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_RASTERIZATION_PROVOKING_VERTEX_STATE_CREATE_INFO_EXT`
*  `provokingVertexMode` must be a valid `VkProvokingVertexModeEXT` value

### Structure Chaining
Extends the structure::
  * [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)

## See Also

reflink:VK_EXT_provoking_vertex, `VkProvokingVertexModeEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRasterizationProvokingVertexStateCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkStructureType](VkStructureType.md).
