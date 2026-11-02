---
title: "VkRenderingAreaInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderingAreaInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderingAreaInfo - Structure describing rendering area granularity query info

## C Specification

The `VkRenderingAreaInfo` structure is defined as:

```c
typedef struct VkRenderingAreaInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           viewMask;
    uint32_t           colorAttachmentCount;
    const VkFormat*    pColorAttachmentFormats;
    VkFormat           depthAttachmentFormat;
    VkFormat           stencilAttachmentFormat;
} VkRenderingAreaInfo;
```

```c
typedef VkRenderingAreaInfo VkRenderingAreaInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `viewMask` is the viewMask used for rendering.
  * `colorAttachmentCount` is the number of entries in
    `pColorAttachmentFormats`.
  * `pColorAttachmentFormats` is a pointer to an array of [VkFormat](VkFormat.md)
    values defining the format of color attachments used in the render pass
    instance.
  * `depthAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the depth attachment used in the render pass instance.
  * `stencilAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the stencil attachment used in the render pass instance.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDERING_AREA_INFO`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [vkGetRenderingAreaGranularity](vkGetRenderingAreaGranularity.md), [vkGetRenderingAreaGranularity](vkGetRenderingAreaGranularity.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderingAreaInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [vkGetRenderingAreaGranularity](vkGetRenderingAreaGranularity.md).
