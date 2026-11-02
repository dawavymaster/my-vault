---
title: "VkDeviceImageMemoryRequirements"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkDeviceImageMemoryRequirements

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceImageMemoryRequirements - (None)

## C Specification

The `VkDeviceImageMemoryRequirements` structure is defined as:

```c
typedef struct VkDeviceImageMemoryRequirements {
    VkStructureType             sType;
    const void*                 pNext;
    const VkImageCreateInfo*    pCreateInfo;
    VkImageAspectFlagBits       planeAspect;
} VkDeviceImageMemoryRequirements;
```

```c
typedef VkDeviceImageMemoryRequirements VkDeviceImageMemoryRequirementsKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pCreateInfo` is a pointer to a [VkImageCreateInfo](VkImageCreateInfo.md) structure
    containing parameters affecting creation of the image to query.
  * `planeAspect` is a [VkImageAspectFlagBits](VkImageAspectFlagBits.md) value specifying the
    aspect corresponding to the image plane to query.
    This parameter is ignored unless
    `pCreateInfo`->tiling is
    `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, or
    `pCreateInfo`->flags has `VK_IMAGE_CREATE_DISJOINT_BIT` set.

## Description

### Valid Usage
  * 
    The `pCreateInfo`->pNext chain must not contain a
    [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md) structure
  * 
    `pCreateInfo`->tiling must not be
    `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`
  * 
    Applications also must not call
    `vkGetDeviceImageMemoryRequirements` with a [VkImageCreateInfo](VkImageCreateInfo.md)
    whose `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure with non-zero `externalFormat`
  * 
    Applications also must not call
    `vkGetDeviceImageMemoryRequirements` with a [VkImageCreateInfo](VkImageCreateInfo.md)
    whose `pNext` chain includes a [VkExternalFormatQNX](VkExternalFormatQNX.md) structure
    with non-zero `externalFormat`
  * 
    If `pCreateInfo`->format specifies a _multi-planar_ format and
    `pCreateInfo`->flags has `VK_IMAGE_CREATE_DISJOINT_BIT` set then
    `planeAspect` must not be `VK_IMAGE_ASPECT_NONE_KHR`
  * 
    If `pCreateInfo`->flags has `VK_IMAGE_CREATE_DISJOINT_BIT` set
    and if the `pCreateInfo`->tiling is `VK_IMAGE_TILING_LINEAR` or
    `VK_IMAGE_TILING_OPTIMAL`, then `planeAspect` must be a single
    valid [multi-planar aspect mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect) bit
  * 
    If `planeAspect` is not 0 and `pCreateInfo`->flags does not have
    `VK_IMAGE_CREATE_DISJOINT_BIT` set, then `planeAspect` must be a
    valid [VkImageAspectFlagBits](VkImageAspectFlagBits.md) value

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_IMAGE_MEMORY_REQUIREMENTS`
*  `pNext` must be `NULL`
*  `pCreateInfo` must be a valid pointer to a valid [VkImageCreateInfo](VkImageCreateInfo.md) structure

## See Also

reflink:VK_KHR_maintenance4, reflink:VK_VERSION_1_3, [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md), `vkGetDeviceImageMemoryRequirements`, `vkGetDeviceImageMemoryRequirements`, [vkGetDeviceImageSparseMemoryRequirements](vkGetDeviceImageSparseMemoryRequirements.md), [vkGetDeviceImageSparseMemoryRequirements](vkGetDeviceImageSparseMemoryRequirements.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceImageMemoryRequirements).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md), [VkStructureType](VkStructureType.md), [vkGetDeviceImageSparseMemoryRequirements](vkGetDeviceImageSparseMemoryRequirements.md).
