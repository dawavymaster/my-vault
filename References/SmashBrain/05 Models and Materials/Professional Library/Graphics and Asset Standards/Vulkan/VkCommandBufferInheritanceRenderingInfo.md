---
title: "VkCommandBufferInheritanceRenderingInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferInheritanceRenderingInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCommandBufferInheritanceRenderingInfo - Structure specifying command buffer inheritance info for dynamic render pass instances

## C Specification

The `VkCommandBufferInheritanceRenderingInfo` structure is defined as:

```c
typedef struct VkCommandBufferInheritanceRenderingInfo {
    VkStructureType          sType;
    const void*              pNext;
    VkRenderingFlags         flags;
    uint32_t                 viewMask;
    uint32_t                 colorAttachmentCount;
    const VkFormat*          pColorAttachmentFormats;
    VkFormat                 depthAttachmentFormat;
    VkFormat                 stencilAttachmentFormat;
    VkSampleCountFlagBits    rasterizationSamples;
} VkCommandBufferInheritanceRenderingInfo;
```

```c
typedef VkCommandBufferInheritanceRenderingInfo VkCommandBufferInheritanceRenderingInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkRenderingFlagBits](VkRenderingFlagBits.md) used by the render
    pass instance.
  * `viewMask` is the view mask used for rendering.
  * `colorAttachmentCount` is the number of color attachments specified
    in the render pass instance.
  * `pColorAttachmentFormats` is a pointer to an array of [VkFormat](VkFormat.md)
    values defining the format of color attachments.
  * `depthAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the depth attachment.
  * `stencilAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the stencil attachment.
  * `rasterizationSamples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) specifying
    the number of samples used in rasterization.

## Description

If the `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
`VkCommandBufferInheritanceRenderingInfo` structure, then that structure
controls parameters of dynamic render pass instances that the
[VkCommandBuffer](VkCommandBuffer.md) can be executed within.
If [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`renderPass` is not
dlink:VK_NULL_HANDLE, or
`VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT` is not specified in
[VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`flags`, parameters of this structure
are ignored.

If `colorAttachmentCount` is `0` and the
[`variableMultisampleRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-variableMultisampleRate) feature
is enabled, `rasterizationSamples` is ignored.

If `depthAttachmentFormat`, `stencilAttachmentFormat`, or any
element of `pColorAttachmentFormats` is `VK_FORMAT_UNDEFINED`, it
indicates that the corresponding attachment is unused within the render pass
and writes to those attachments are discarded.

### Valid Usage
  * 
    If `colorAttachmentCount` is not `0`, `rasterizationSamples`
    must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
  * 
    If the [`variableMultisampleRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-variableMultisampleRate) feature is not enabled,
    `rasterizationSamples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md)
    value
  * 
    If `depthAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format that includes a depth component
  * 
    If `depthAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format with [potential format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If any element of `pColorAttachmentFormats` is not
    `VK_FORMAT_UNDEFINED`, it must be a format with
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
    , or `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV` if the
    [`linearColorAttachment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-linearColorAttachment) feature
    is enabled
  * 
    If `stencilAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format that includes a stencil aspect
  * 
    If `stencilAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format with [potential format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `depthAttachmentFormat` is not `VK_FORMAT_UNDEFINED` and
    `stencilAttachmentFormat` is not `VK_FORMAT_UNDEFINED`,
    `depthAttachmentFormat` must equal `stencilAttachmentFormat`
  * 
    If the [`multiview`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview) feature is not enabled,
    `viewMask` must be `0`
  * 
    The index of the most significant bit in `viewMask` must be less
    than [`maxMultiviewViewCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMultiviewViewCount)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_RENDERING_INFO`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkRenderingFlagBits](VkRenderingFlagBits.md) values
*  If `colorAttachmentCount` is not `0`, `pColorAttachmentFormats` must be a valid pointer to an array of `colorAttachmentCount` valid [VkFormat](VkFormat.md) values
*  `depthAttachmentFormat` must be a valid [VkFormat](VkFormat.md) value
*  `stencilAttachmentFormat` must be a valid [VkFormat](VkFormat.md) value
*  If `rasterizationSamples` is not `0`, `rasterizationSamples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_VERSION_1_3, [VkFormat](VkFormat.md), tlink:VkRenderingFlags, [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferInheritanceRenderingInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkFormat](VkFormat.md), [VkRenderingFlagBits](VkRenderingFlagBits.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md).
