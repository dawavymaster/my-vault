---
title: "VkPipelineViewportStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# VkPipelineViewportStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineViewportStateCreateInfo - Structure specifying parameters of a newly created pipeline viewport state

## C Specification

The `VkPipelineViewportStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineViewportStateCreateInfo {
    VkStructureType                       sType;
    const void*                           pNext;
    VkPipelineViewportStateCreateFlags    flags;
    uint32_t                              viewportCount;
    const VkViewport*                     pViewports;
    uint32_t                              scissorCount;
    const VkRect2D*                       pScissors;
} VkPipelineViewportStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `viewportCount` is the number of viewports used by the pipeline.
  * `pViewports` is a pointer to an array of [VkViewport](VkViewport.md)
    structures, defining the viewport transforms.
    If the viewport state is dynamic, this member is ignored.
  * `scissorCount` is the number of [scissors](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-scissor) and
    must match the number of viewports.
  * `pScissors` is a pointer to an array of `VkRect2D` structures
    defining the rectangular bounds of the scissor for the corresponding
    viewport.
    If the scissor state is dynamic, this member is ignored.

## Description

### Valid Usage
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `viewportCount` must not be greater than `1`
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `scissorCount` must not be greater than `1`
  * 
    `viewportCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports`
  * 
    `scissorCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports`
  * 
    The `x` and `y` members of `offset` member of any element of
    `pScissors` must be greater than or equal to `0`
  * 
    Evaluation of $(`offset`.x {plus} `extent`.width)$ must not
    cause a signed integer addition overflow for any element of
    `pScissors`
  * 
    Evaluation of $(`offset`.y {plus} `extent`.height)$ must
    not cause a signed integer addition overflow for any element of
    `pScissors`
  * 
    If `scissorCount` and `viewportCount` are both not dynamic, then
    `scissorCount` and `viewportCount` must be identical
  * 
    If the graphics pipeline is being created with
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` set then `viewportCount`
    must be `0`, otherwise
    `viewportCount` must be greater than `0`
  * 
    If the graphics pipeline is being created with
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` set then `scissorCount`
    must be `0`, otherwise
    `scissorCount` must be greater than `0`
  * 
    If the `viewportWScalingEnable` member of a
    [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md) structure included in
    the `pNext` chain is `VK_TRUE`, the `viewportCount` member
    of the [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md) structure must
    be greater than or equal to
    `VkPipelineViewportStateCreateInfo`::`viewportCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VIEWPORT_STATE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkPipelineViewportCoarseSampleOrderStateCreateInfoNV](VkPipelineViewportCoarseSampleOrderStateCreateInfoNV.md), [VkPipelineViewportDepthClampControlCreateInfoEXT](VkPipelineViewportDepthClampControlCreateInfoEXT.md), `VkPipelineViewportDepthClipControlCreateInfoEXT`, [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md), [VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md), [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md), or [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`

## See Also

reflink:VK_VERSION_1_0, [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), tlink:VkPipelineViewportStateCreateFlags, `VkRect2D`, [VkStructureType](VkStructureType.md), [VkViewport](VkViewport.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineViewportStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineViewportCoarseSampleOrderStateCreateInfoNV](VkPipelineViewportCoarseSampleOrderStateCreateInfoNV.md), [VkPipelineViewportDepthClampControlCreateInfoEXT](VkPipelineViewportDepthClampControlCreateInfoEXT.md), [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md), [VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md), [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md), [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md), [VkStructureType](VkStructureType.md), [VkViewport](VkViewport.md).
