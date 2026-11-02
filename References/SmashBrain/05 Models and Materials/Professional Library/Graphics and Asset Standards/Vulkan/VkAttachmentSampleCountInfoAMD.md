---
title: "VkAttachmentSampleCountInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentSampleCountInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAttachmentSampleCountInfoAMD - Structure specifying command buffer inheritance info for dynamic render pass instances

## C Specification

The
`VkAttachmentSampleCountInfoAMD`
or
`VkAttachmentSampleCountInfoNV`
structure is defined as:

```c
typedef struct VkAttachmentSampleCountInfoAMD {
    VkStructureType                 sType;
    const void*                     pNext;
    uint32_t                        colorAttachmentCount;
    const VkSampleCountFlagBits*    pColorAttachmentSamples;
    VkSampleCountFlagBits           depthStencilAttachmentSamples;
} VkAttachmentSampleCountInfoAMD;
```

```c
typedef VkAttachmentSampleCountInfoAMD VkAttachmentSampleCountInfoNV;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `colorAttachmentCount` is the number of color attachments specified
    in a render pass instance.
  * `pColorAttachmentSamples` is a pointer to an array of
    [VkSampleCountFlagBits](VkSampleCountFlagBits.md) values defining the sample count of color
    attachments.
  * `depthStencilAttachmentSamples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md)
    value defining the sample count of a depth/stencil attachment.

## Description

If [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`renderPass` is
dlink:VK_NULL_HANDLE, `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
is specified in [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`flags`, and the
`pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes
`VkAttachmentSampleCountInfoAMD`, then this structure defines the sample
counts of each attachment within the render pass instance.
If `VkAttachmentSampleCountInfoAMD` is not included, the value of
[VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples` is
used as the sample count for each attachment.
If [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`renderPass` is not
dlink:VK_NULL_HANDLE, or
`VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT` is not specified in
[VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`flags`, parameters of this structure
are ignored.

`VkAttachmentSampleCountInfoAMD` can also be included in the
`pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md).
When a graphics pipeline is created without a `VkRenderPass`, if this
structure is included in the `pNext` chain of
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), it specifies the sample count of
attachments used for rendering.
If this structure is not specified, and the pipeline does not include a
`VkRenderPass`, the value of
[VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`rasterizationSamples` is
used as the sample count for each attachment.
If a graphics pipeline is created with a valid `VkRenderPass`,
parameters of this structure are ignored.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ATTACHMENT_SAMPLE_COUNT_INFO_AMD`

### Structure Chaining
Extends the structures::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_AMD_mixed_attachment_samples, reflink:VK_KHR_dynamic_rendering, reflink:VK_NV_framebuffer_mixed_samples, reflink:VK_VERSION_1_3, [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentSampleCountInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md).
