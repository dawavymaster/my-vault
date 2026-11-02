---
title: "VkPipelineRasterizationLineStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRasterizationLineStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineRasterizationLineStateCreateInfo - Structure specifying parameters of a newly created pipeline line rasterization state

## C Specification

Line segment rasterization options are controlled by the
`VkPipelineRasterizationLineStateCreateInfo` structure.

The `VkPipelineRasterizationLineStateCreateInfo` structure is defined
as:

```c
typedef struct VkPipelineRasterizationLineStateCreateInfo {
    VkStructureType            sType;
    const void*                pNext;
    VkLineRasterizationMode    lineRasterizationMode;
    VkBool32                   stippledLineEnable;
    uint32_t                   lineStippleFactor;
    uint16_t                   lineStipplePattern;
} VkPipelineRasterizationLineStateCreateInfo;
```

```c
typedef VkPipelineRasterizationLineStateCreateInfo VkPipelineRasterizationLineStateCreateInfoKHR;

```

```c
typedef VkPipelineRasterizationLineStateCreateInfo VkPipelineRasterizationLineStateCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `lineRasterizationMode` is a `VkLineRasterizationMode` value
    selecting the style of line rasterization.
  * `stippledLineEnable` enables [stippled
    line rasterization](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-lines-stipple).
  * `lineStippleFactor` is the repeat factor used in stippled line
    rasterization.
  * `lineStipplePattern` is the bit pattern used in stippled line
    rasterization.

## Description

If `stippledLineEnable` is `VK_FALSE`, the values of
`lineStippleFactor` and `lineStipplePattern` are ignored.

### Valid Usage
  * 
    If `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR`, then the
    [`rectangularLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rectangularLines) feature must be
    enabled
  * 
    If `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_BRESENHAM`, then the
    [`bresenhamLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bresenhamLines) feature must be
    enabled
  * 
    If `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR_SMOOTH`, then the
    [`smoothLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-smoothLines) feature must be enabled
  * 
    If `stippledLineEnable` is `VK_TRUE` and
    `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR`, then the
    [`stippledRectangularLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-stippledRectangularLines)
    feature must be enabled
  * 
    If `stippledLineEnable` is `VK_TRUE` and
    `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_BRESENHAM`, then the
    [`stippledBresenhamLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-stippledBresenhamLines)
    feature must be enabled
  * 
    If `stippledLineEnable` is `VK_TRUE` and
    `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR_SMOOTH`, then the
    [`stippledSmoothLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-stippledSmoothLines) feature
    must be enabled
  * 
    If `stippledLineEnable` is `VK_TRUE` and
    `lineRasterizationMode` is `VK_LINE_RASTERIZATION_MODE_DEFAULT`,
    then the [`stippledRectangularLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-stippledRectangularLines) feature must be enabled and
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`strictLines` must be `VK_TRUE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_RASTERIZATION_LINE_STATE_CREATE_INFO`
*  `lineRasterizationMode` must be a valid `VkLineRasterizationMode` value

### Structure Chaining
Extends the structure::
  * [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)

## See Also

reflink:VK_EXT_line_rasterization, reflink:VK_KHR_line_rasterization, reflink:VK_VERSION_1_4, `VkBool32`, `VkLineRasterizationMode`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRasterizationLineStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkStructureType](VkStructureType.md).
