---
title: "VkPipelineColorBlendAdvancedStateCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkPipelineColorBlendAdvancedStateCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineColorBlendAdvancedStateCreateInfoEXT - Structure specifying parameters that affect advanced blend operations

## C Specification

If the `pNext` chain of [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md)
includes a `VkPipelineColorBlendAdvancedStateCreateInfoEXT` structure,
then that structure includes parameters that affect advanced blend
operations.

The `VkPipelineColorBlendAdvancedStateCreateInfoEXT` structure is
defined as:

```c
typedef struct VkPipelineColorBlendAdvancedStateCreateInfoEXT {
    VkStructureType      sType;
    const void*          pNext;
    VkBool32             srcPremultiplied;
    VkBool32             dstPremultiplied;
    VkBlendOverlapEXT    blendOverlap;
} VkPipelineColorBlendAdvancedStateCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcPremultiplied` specifies whether the source color of the blend
    operation is treated as premultiplied.
  * `dstPremultiplied` specifies whether the destination color of the
    blend operation is treated as premultiplied.
  * `blendOverlap` is a [VkBlendOverlapEXT](VkBlendOverlapEXT.md) value specifying how the
    source and destination sample's coverage is correlated.

## Description

If this structure is not present, `srcPremultiplied` and
`dstPremultiplied` are both considered to be `VK_TRUE`, and
`blendOverlap` is considered to be
`VK_BLEND_OVERLAP_UNCORRELATED_EXT`.

### Valid Usage
  * 
    If the [non-premultiplied
    source color](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-advancedBlendNonPremultipliedSrcColor) property is not supported, `srcPremultiplied` must
    be `VK_TRUE`
  * 
    If the [non-premultiplied
    destination color](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-advancedBlendNonPremultipliedDstColor) property is not supported, `dstPremultiplied`
    must be `VK_TRUE`
  * 
    If the [correlated overlap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-advancedBlendCorrelatedOverlap)
    property is not supported, `blendOverlap` must be
    `VK_BLEND_OVERLAP_UNCORRELATED_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_COLOR_BLEND_ADVANCED_STATE_CREATE_INFO_EXT`
*  `blendOverlap` must be a valid [VkBlendOverlapEXT](VkBlendOverlapEXT.md) value

### Structure Chaining
Extends the structure::
  * [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md)

## See Also

reflink:VK_EXT_blend_operation_advanced, [VkBlendOverlapEXT](VkBlendOverlapEXT.md), `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineColorBlendAdvancedStateCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlendOverlapEXT](VkBlendOverlapEXT.md), [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), [VkStructureType](VkStructureType.md).
