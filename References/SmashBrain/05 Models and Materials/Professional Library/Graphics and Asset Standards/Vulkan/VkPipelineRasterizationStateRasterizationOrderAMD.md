---
title: "VkPipelineRasterizationStateRasterizationOrderAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRasterizationStateRasterizationOrderAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineRasterizationStateRasterizationOrderAMD - Structure defining rasterization order for a graphics pipeline

## C Specification

The rasterization order to use for a graphics pipeline is specified by
adding a `VkPipelineRasterizationStateRasterizationOrderAMD` structure
to the `pNext` chain of a [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)
structure.

The `VkPipelineRasterizationStateRasterizationOrderAMD` structure is
defined as:

```c
typedef struct VkPipelineRasterizationStateRasterizationOrderAMD {
    VkStructureType            sType;
    const void*                pNext;
    VkRasterizationOrderAMD    rasterizationOrder;
} VkPipelineRasterizationStateRasterizationOrderAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `rasterizationOrder` is a `VkRasterizationOrderAMD` value
    specifying the primitive rasterization order to use.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_RASTERIZATION_STATE_RASTERIZATION_ORDER_AMD`
*  `rasterizationOrder` must be a valid `VkRasterizationOrderAMD` value

### Structure Chaining
Extends the structure::
  * [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)

If the ``VK_AMD_rasterization_order`` device extension is not enabled
or the application does not request a particular rasterization order through
specifying a `VkPipelineRasterizationStateRasterizationOrderAMD`
structure then the rasterization order used by the graphics pipeline
defaults to `VK_RASTERIZATION_ORDER_STRICT_AMD`.

## See Also

reflink:VK_AMD_rasterization_order, `VkRasterizationOrderAMD`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRasterizationStateRasterizationOrderAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkStructureType](VkStructureType.md).
