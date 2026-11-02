---
title: "VkPipelineRenderingCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRenderingCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineRenderingCreateInfo - Structure specifying attachment formats

## C Specification

The `VkPipelineRenderingCreateInfo` structure is defined as:

```c
typedef struct VkPipelineRenderingCreateInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           viewMask;
    uint32_t           colorAttachmentCount;
    const VkFormat*    pColorAttachmentFormats;
    VkFormat           depthAttachmentFormat;
    VkFormat           stencilAttachmentFormat;
} VkPipelineRenderingCreateInfo;
```

```c
typedef VkPipelineRenderingCreateInfo VkPipelineRenderingCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `viewMask` is a bitfield of view indices describing which views are
    active during rendering.
    It must match [VkRenderingInfo](VkRenderingInfo.md)::`viewMask` when rendering.
  * `colorAttachmentCount` is the number of entries in
    `pColorAttachmentFormats`.
  * `pColorAttachmentFormats` is a pointer to an array of [VkFormat](VkFormat.md)
    values defining the format of color attachments used in this pipeline.
  * `depthAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the depth attachment used in this pipeline.
  * `stencilAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the stencil attachment used in this pipeline.

## Description

When a pipeline is created without a `VkRenderPass`, if the `pNext`
chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) includes this structure, it
specifies the view mask and format of attachments used for rendering.
If this structure is not specified, and the pipeline does not include a
`VkRenderPass`, `viewMask` and `colorAttachmentCount` are `0`,
and `depthAttachmentFormat` and `stencilAttachmentFormat` are
`VK_FORMAT_UNDEFINED`.
If a graphics pipeline is created with a valid `VkRenderPass`,
parameters of this structure are ignored.

If `depthAttachmentFormat`, `stencilAttachmentFormat`, or any
element of `pColorAttachmentFormats` is `VK_FORMAT_UNDEFINED`, it
indicates that the corresponding attachment is unused within the render
pass.
Valid formats indicate that an attachment can be used - but it is still
valid to set the attachment to `NULL` when beginning rendering.

If the render pass is going to be used with an external format resolve
attachment, a [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure must also be included
in the `pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), defining the
external format of the resolve attachment that will be used.

### Valid Usage
  * 
    `colorAttachmentCount` must be less than or equal to
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_RENDERING_CREATE_INFO`

### Structure Chaining
Extends the structure::
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_VERSION_1_3, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRenderingCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
