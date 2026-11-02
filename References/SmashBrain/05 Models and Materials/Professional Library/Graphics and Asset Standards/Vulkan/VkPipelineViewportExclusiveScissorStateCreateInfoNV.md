---
title: "VkPipelineViewportExclusiveScissorStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineViewportExclusiveScissorStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineViewportExclusiveScissorStateCreateInfoNV - Structure specifying parameters controlling exclusive scissor testing

## C Specification

The `VkPipelineViewportExclusiveScissorStateCreateInfoNV` structure is
defined as:

```c
typedef struct VkPipelineViewportExclusiveScissorStateCreateInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           exclusiveScissorCount;
    const VkRect2D*    pExclusiveScissors;
} VkPipelineViewportExclusiveScissorStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `exclusiveScissorCount` is the number of exclusive scissor
    rectangles.
  * `pExclusiveScissors` is a pointer to an array of `VkRect2D`
    structures defining exclusive scissor rectangles.

## Description

If the `VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_NV` dynamic state is enabled
for a pipeline, the `pExclusiveScissors` member is ignored.

When this structure is included in the `pNext` chain of
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), it defines parameters of the exclusive
scissor test.
If this structure is not included in the `pNext` chain, it is equivalent
to specifying this structure with an `exclusiveScissorCount` of `0`.

### Valid Usage
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `exclusiveScissorCount` must be `0` or `1`
  * 
    `exclusiveScissorCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports`
  * 
    `exclusiveScissorCount` must be `0` or greater than or equal to the
    `viewportCount` member of [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VIEWPORT_EXCLUSIVE_SCISSOR_STATE_CREATE_INFO_NV`

### Structure Chaining
Extends the structure::
  * [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)

## See Also

reflink:VK_NV_scissor_exclusive, `VkRect2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineViewportExclusiveScissorStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [VkStructureType](VkStructureType.md).
