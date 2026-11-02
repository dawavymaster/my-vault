---
title: "VkMultiviewPerViewAttributesInfoNVX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkMultiviewPerViewAttributesInfoNVX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMultiviewPerViewAttributesInfoNVX - Structure specifying the multiview per-attribute properties

## C Specification

The `VkMultiviewPerViewAttributesInfoNVX` structure is defined as:

```c
typedef struct VkMultiviewPerViewAttributesInfoNVX {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           perViewAttributes;
    VkBool32           perViewAttributesPositionXOnly;
} VkMultiviewPerViewAttributesInfoNVX;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `perViewAttributes` specifies that shaders compiled for this
    pipeline write the attributes for all views in a single invocation of
    each vertex processing stage.
    All pipelines executed within a render pass instance that includes this
    bit must write per-view attributes to the `*PerViewNV[]` shader
    outputs, in addition to the non-per-view (e.g. `Position`) outputs.
  * `perViewAttributesPositionXOnly` specifies that shaders compiled for
    this pipeline use per-view positions which only differ in value in the x
    component.
    Per-view viewport mask can also be used.

## Description

When dynamic render pass instances are being used, instead of specifying
`VK_SUBPASS_DESCRIPTION_PER_VIEW_ATTRIBUTES_BIT_NVX` or
`VK_SUBPASS_DESCRIPTION_PER_VIEW_POSITION_X_ONLY_BIT_NVX` in the subpass
description flags, the per-attribute properties of the render pass instance
must be specified by the `VkMultiviewPerViewAttributesInfoNVX`
structure.
Include the `VkMultiviewPerViewAttributesInfoNVX` structure in the
`pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) when creating a
graphics pipeline for dynamic rendering, [VkRenderingInfo](VkRenderingInfo.md) when starting
a dynamic render pass instance, and [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
when specifying the dynamic render pass instance parameters for secondary
command buffers.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MULTIVIEW_PER_VIEW_ATTRIBUTES_INFO_NVX`

### Structure Chaining
Extends the structures::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_NVX_multiview_per_view_attributes, reflink:VK_VERSION_1_3, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMultiviewPerViewAttributesInfoNVX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
