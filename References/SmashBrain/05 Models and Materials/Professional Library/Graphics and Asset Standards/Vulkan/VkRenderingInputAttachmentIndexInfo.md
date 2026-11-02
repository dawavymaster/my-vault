---
title: "VkRenderingInputAttachmentIndexInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# VkRenderingInputAttachmentIndexInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderingInputAttachmentIndexInfo - Structure specifying input attachment indices

## C Specification

The `VkRenderingInputAttachmentIndexInfo` structure is defined as:

```c
typedef struct VkRenderingInputAttachmentIndexInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           colorAttachmentCount;
    const uint32_t*    pColorAttachmentInputIndices;
    const uint32_t*    pDepthInputAttachmentIndex;
    const uint32_t*    pStencilInputAttachmentIndex;
} VkRenderingInputAttachmentIndexInfo;
```

```c
typedef VkRenderingInputAttachmentIndexInfo VkRenderingInputAttachmentIndexInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `colorAttachmentCount` is the number of elements in
    `pColorAttachmentInputIndices`.
  * `pColorAttachmentInputIndices` is a pointer to an array of
    `colorAttachmentCount` `uint32_t` values defining indices for
    color attachments to be used as input attachments.
  * `pDepthInputAttachmentIndex` is either `NULL`, or a pointer to a
    `uint32_t` value defining the index for the depth attachment to be
    used as an input attachment.
  * `pStencilInputAttachmentIndex` is either `NULL`, or a pointer to a
    `uint32_t` value defining the index for the stencil attachment to be
    used as an input attachment.

## Description

This structure allows applications to remap attachments to different input
attachment indices.

Each element of `pColorAttachmentInputIndices` set to a value of
`VK_ATTACHMENT_UNUSED` indicates that the corresponding attachment will
not be used as an input attachment in this pipeline.
Any other value in each of those elements will map the corresponding
attachment to a `InputAttachmentIndex` value defined in shader code.

If `pColorAttachmentInputIndices` is `NULL`, it is equivalent to setting
each element to its index within the array.

If `pDepthInputAttachmentIndex` or `pStencilInputAttachmentIndex`
are set to `NULL`, they map to input attachments without a
`InputAttachmentIndex` decoration.
If they point to a value of `VK_ATTACHMENT_UNUSED`, it indicates that
the corresponding attachment will not be used as an input attachment in this
pipeline.
If they point to any other value it maps the corresponding attachment to a
`InputAttachmentIndex` value defined in shader code.

This structure can be included in the `pNext` chain of a
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) structure to set this state for a
pipeline.
If this structure is not included in the `pNext` chain of
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), it is equivalent to specifying this
structure with the following properties:

  * `colorAttachmentCount` set to
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`.
  * `pColorAttachmentInputIndices` set to `NULL`.
  * `pDepthInputAttachmentIndex` set to `NULL`.
  * `pStencilInputAttachmentIndex` set to `NULL`.

This structure can be included in the `pNext` chain of a
[VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) structure to specify inherited state
from the primary command buffer.
If this structure is not included in the `pNext` chain of
[VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), it is equivalent to specifying this
structure with the following properties:

  * `colorAttachmentCount` set to
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`colorAttachmentCount`.
  * `pColorAttachmentInputIndices` set to `NULL`.
  * `pDepthInputAttachmentIndex` set to `NULL`.
  * `pStencilInputAttachmentIndex` set to `NULL`.

### Valid Usage
  * 
    If the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled, and
    `pColorAttachmentInputIndices` is not `NULL`, each element must be
    `VK_ATTACHMENT_UNUSED`
  * 
    If the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled,
    `pDepthInputAttachmentIndex` must be a valid pointer to a value of
    `VK_ATTACHMENT_UNUSED`
  * 
    If the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled,
    `pStencilInputAttachmentIndex` must be a valid pointer to a value
    of `VK_ATTACHMENT_UNUSED`
  * 
    Elements of `pColorAttachmentInputIndices` that are not
    `VK_ATTACHMENT_UNUSED` must each be unique
  * 
    Elements of `pColorAttachmentInputIndices` that are not
    `VK_ATTACHMENT_UNUSED` must not take the same value as the content
    of `pDepthInputAttachmentIndex`
  * 
    Elements of `pColorAttachmentInputIndices` that are not
    `VK_ATTACHMENT_UNUSED` must not take the same value as the content
    of `pStencilInputAttachmentIndex`
  * 
    `colorAttachmentCount` must be less than or equal to
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)
  * 
    Elements of `pDepthInputAttachmentIndex`,
    `pStencilInputAttachmentIndex`, and
    `pColorAttachmentInputIndices` that are not
    `VK_ATTACHMENT_UNUSED` must be less than
    [`maxPerStageDescriptorInputAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorInputAttachments)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDERING_INPUT_ATTACHMENT_INDEX_INFO`
*  If `colorAttachmentCount` is not `0`, and `pColorAttachmentInputIndices` is not `NULL`, `pColorAttachmentInputIndices` must be a valid pointer to an array of `colorAttachmentCount` `uint32_t` values
*  If `pDepthInputAttachmentIndex` is not `NULL`, `pDepthInputAttachmentIndex` must be a valid pointer to a valid `uint32_t` value
*  If `pStencilInputAttachmentIndex` is not `NULL`, `pStencilInputAttachmentIndex` must be a valid pointer to a valid `uint32_t` value

### Structure Chaining
Extends the structures::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_KHR_dynamic_rendering_local_read, reflink:VK_VERSION_1_4, [VkStructureType](VkStructureType.md), [vkCmdSetRenderingInputAttachmentIndices](vkCmdSetRenderingInputAttachmentIndices.md), [vkCmdSetRenderingInputAttachmentIndices](vkCmdSetRenderingInputAttachmentIndices.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderingInputAttachmentIndexInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCmdSetRenderingInputAttachmentIndices](vkCmdSetRenderingInputAttachmentIndices.md).
