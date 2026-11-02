---
title: "VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR - Structure specifying the optimal image transfer granularity for a queue family

## C Specification

The `VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR`
structure is defined as:

```c
typedef struct VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR {
    VkStructureType    sType;
    void*              pNext;
    VkExtent3D         optimalImageTransferGranularity;
} VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `optimalImageTransferGranularity` is the optimal granularity for
    image copy operations in this queue family.

## Description

If this structure is included in the `pNext` chain of the
`VkQueueFamilyProperties2` structure passed to
[vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md), then it is filled with the
optimal image transfer granularity for the specified queue family.

The value returned in `optimalImageTransferGranularity` has a unit of
compressed texel blocks for images having a block-compressed format, and a
unit of texels otherwise.

Possible values of `optimalImageTransferGranularity` are:

  * $(0,0,0)$ specifies that an image copy operation is optimal only
    when copying whole mip levels, i.e. all of the following conditions are
    met:
    * The `x`, `y`, and `z` members of a `VkOffset3D` are
     zero.
    * The `width`, `height`, and `depth` members of a
     `VkExtent3D` parameter match the width, height, and depth of the
     image subresource corresponding to the parameter, respectively.
  * $(A~x~, A~y~, A~z~)$ where $A~x~$, $A~y~$, and $A~z~$
    are all integer powers of two.
    An image copy operation is optimal when all of the following conditions
    are met:
    * `width` of a `VkExtent3D` parameter is an integer multiple of
     $A~x~$, or else $`x` {plus} `width`$ equals the width
     of the image subresource corresponding to the parameter.
    * `height` of a `VkExtent3D` parameter is an integer multiple of
     $A~y~$, or else $`y` {plus} `height`$ equals the height
     of the image subresource corresponding to the parameter.
    * `depth` of a `VkExtent3D` parameter is an integer multiple of
     $A~z~$, or else $`z` {plus} `depth`$ equals the depth
     of the image subresource corresponding to the parameter.
    * If the format of the image corresponding to the parameters is one of
     the block-compressed formats then for the purposes of the above
     calculations the granularity must be scaled up by the compressed texel
     block dimensions.

**NOTE**
While it is not required that copies are optimal, there may be a performance
cost for copies not aligned to `optimalImageTransferGranularity`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_QUEUE_FAMILY_OPTIMAL_IMAGE_TRANSFER_GRANULARITY_PROPERTIES_KHR`

### Structure Chaining
Extends the structure::
  * `VkQueueFamilyProperties2`

## See Also

reflink:VK_KHR_maintenance11, `VkExtent3D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md).
