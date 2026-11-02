---
title: "VkRenderingAttachmentLocationInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# VkRenderingAttachmentLocationInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderingAttachmentLocationInfo - Structure specifying attachment locations

## C Specification

The `VkRenderingAttachmentLocationInfo` structure is defined as:

```c
typedef struct VkRenderingAttachmentLocationInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           colorAttachmentCount;
    const uint32_t*    pColorAttachmentLocations;
} VkRenderingAttachmentLocationInfo;
```

```c
typedef VkRenderingAttachmentLocationInfo VkRenderingAttachmentLocationInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `colorAttachmentCount` is the number of elements in
    `pColorAttachmentLocations`.
  * `pColorAttachmentLocations` is a pointer to an array of
    `colorAttachmentCount` `uint32_t` values defining remapped
    locations for color attachments.

## Description

This structure allows applications to remap the locations of color
attachments to different fragment shader output locations.

Each element of `pColorAttachmentLocations` set to
`VK_ATTACHMENT_UNUSED` will be inaccessible to this pipeline as a color
attachment; no location will map to it.
Each element of `pColorAttachmentLocations` set to any other value will
map the specified location value to the color attachment specified in the
render pass at the corresponding index in the
`pColorAttachmentLocations` array.
Any writes to a fragment output location that is not mapped to an attachment
must be discarded.

If `pColorAttachmentLocations` is `NULL`, it is equivalent to setting
each element to its index within the array.

This structure can be included in the `pNext` chain of a
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) structure to set this state for a
pipeline.
If this structure is not included in the `pNext` chain of
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), it is equivalent to specifying this
structure with the following properties:

  * `colorAttachmentCount` set to
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`.
  * `pColorAttachmentLocations` set to `NULL`.

This structure can be included in the `pNext` chain of a
[VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) structure to specify inherited state
from the primary command buffer.
If [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`renderPass` is not
dlink:VK_NULL_HANDLE, or
`VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT` is not specified in
[VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`flags`, members of this structure are
ignored.
If this structure is not included in the `pNext` chain of
[VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), it is equivalent to specifying this
structure with the following properties:

  * `colorAttachmentCount` set to
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`colorAttachmentCount`.
  * `pColorAttachmentLocations` set to `NULL`.

### Valid Usage
  * 
    If the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled, and
    `pColorAttachmentLocations` is not `NULL`, each element must be the
    value of its index within the array
  * 
    Elements of `pColorAttachmentLocations` that are not
    `VK_ATTACHMENT_UNUSED` must each be unique
  * 
    `colorAttachmentCount` must be less than or equal to
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)
  * 
    Each element of `pColorAttachmentLocations` must be less than
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDERING_ATTACHMENT_LOCATION_INFO`

### Structure Chaining
Extends the structures::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_KHR_dynamic_rendering_local_read, reflink:VK_VERSION_1_4, [VkStructureType](VkStructureType.md), [vkCmdSetRenderingAttachmentLocations](vkCmdSetRenderingAttachmentLocations.md), [vkCmdSetRenderingAttachmentLocations](vkCmdSetRenderingAttachmentLocations.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderingAttachmentLocationInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCmdSetRenderingAttachmentLocations](vkCmdSetRenderingAttachmentLocations.md).
