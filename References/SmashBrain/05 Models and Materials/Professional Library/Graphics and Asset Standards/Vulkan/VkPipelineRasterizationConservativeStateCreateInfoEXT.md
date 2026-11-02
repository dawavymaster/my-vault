---
title: "VkPipelineRasterizationConservativeStateCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRasterizationConservativeStateCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineRasterizationConservativeStateCreateInfoEXT - Structure specifying conservative raster state

## C Specification

If the `pNext` chain of [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)
includes a `VkPipelineRasterizationConservativeStateCreateInfoEXT`
structure, then that structure includes parameters controlling conservative
rasterization.

`VkPipelineRasterizationConservativeStateCreateInfoEXT` is defined as:

```c
typedef struct VkPipelineRasterizationConservativeStateCreateInfoEXT {
    VkStructureType                                           sType;
    const void*                                               pNext;
    VkPipelineRasterizationConservativeStateCreateFlagsEXT    flags;
    VkConservativeRasterizationModeEXT                        conservativeRasterizationMode;
    float                                                     extraPrimitiveOverestimationSize;
} VkPipelineRasterizationConservativeStateCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `conservativeRasterizationMode` is the conservative rasterization
    mode to use.
  * `extraPrimitiveOverestimationSize` is the extra size in pixels to
    increase the generating primitive during conservative rasterization at
    each of its edges in `X` and `Y` equally in screen space beyond the base
    overestimation specified in
    [VkPhysicalDeviceConservativeRasterizationPropertiesEXT](VkPhysicalDeviceConservativeRasterizationPropertiesEXT.md)::`primitiveOverestimationSize`.
    If `conservativeRasterizationMode` is not
    `VK_CONSERVATIVE_RASTERIZATION_MODE_OVERESTIMATE_EXT`, this value is
    ignored.

## Description

If this structure is not included in the `pNext` chain,
`conservativeRasterizationMode` is considered to be
`VK_CONSERVATIVE_RASTERIZATION_MODE_DISABLED_EXT`, and conservative
rasterization is disabled.

Polygon rasterization can be made conservative by setting
`conservativeRasterizationMode` to
`VK_CONSERVATIVE_RASTERIZATION_MODE_OVERESTIMATE_EXT` or
`VK_CONSERVATIVE_RASTERIZATION_MODE_UNDERESTIMATE_EXT` in
`VkPipelineRasterizationConservativeStateCreateInfoEXT`.

**NOTE**
If [`conservativePointAndLineRasterization`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-conservativePointAndLineRasterization) is supported, conservative
rasterization can be applied to line and point primitives, otherwise it must
be disabled.

### Valid Usage
  * 
    `extraPrimitiveOverestimationSize` must be in the range of `0.0` to
    [VkPhysicalDeviceConservativeRasterizationPropertiesEXT](VkPhysicalDeviceConservativeRasterizationPropertiesEXT.md)::`maxExtraPrimitiveOverestimationSize`
    inclusive

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_RASTERIZATION_CONSERVATIVE_STATE_CREATE_INFO_EXT`
*  `flags` must be `0`
*  `conservativeRasterizationMode` must be a valid `VkConservativeRasterizationModeEXT` value

### Structure Chaining
Extends the structure::
  * [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)

## See Also

reflink:VK_EXT_conservative_rasterization, `VkConservativeRasterizationModeEXT`, tlink:VkPipelineRasterizationConservativeStateCreateFlagsEXT, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRasterizationConservativeStateCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceConservativeRasterizationPropertiesEXT](VkPhysicalDeviceConservativeRasterizationPropertiesEXT.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkStructureType](VkStructureType.md).
