---
title: "VkImageViewSampleWeightCreateInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewSampleWeightCreateInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageViewSampleWeightCreateInfoQCOM - Structure describing weight sampling parameters for image view

## C Specification

If the `pNext` chain includes a
`VkImageViewSampleWeightCreateInfoQCOM` structure, then that structure
includes a parameter specifying the parameters for weight image views used
in [weight image sampling](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage).

The `VkImageViewSampleWeightCreateInfoQCOM` structure is defined as:

```c
typedef struct VkImageViewSampleWeightCreateInfoQCOM {
    VkStructureType    sType;
    const void*        pNext;
    VkOffset2D         filterCenter;
    VkExtent2D         filterSize;
    uint32_t           numPhases;
} VkImageViewSampleWeightCreateInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `filterCenter` is a `VkOffset2D` describing the location of the
    weight filter origin.
  * `filterSize` is a `VkExtent2D` specifying weight filter
    dimensions.
  * `numPhases` is the number of sub-pixel filter phases.

## Description

The `filterCenter` specifies the origin or center of the filter kernel,
as described in [Weight Sampling
Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage-filteroperation).
The `numPhases` describes the number of sub-pixel filter phases as
described in [Weight Sampling Phases](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage-filterphases).

### Valid Usage
  * 
    `filterSize`.width must be less than or equal to
    [[VkPhysicalDeviceImageProcessingPropertiesQCOM](VkPhysicalDeviceImageProcessingPropertiesQCOM.md)::`maxWeightFilterDimension`.width](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-weightfilter-maxdimension)
  * 
    `filterSize`.height must be less than or equal to
    [[VkPhysicalDeviceImageProcessingPropertiesQCOM](VkPhysicalDeviceImageProcessingPropertiesQCOM.md)::`maxWeightFilterDimension`.height](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-weightfilter-maxdimension)
  * 
    `filterCenter`.x must be less than or equal to
    $(filterSize.width - 1)$
  * 
    `filterCenter`.y must be less than or equal to
    $(filterSize.height - 1)$
  * 
    `numPhases` must be a power of two squared value (i.e., 1, 4, 16,
    64, 256, etc.)
  * 
    `numPhases` must be less than or equal to
    [[VkPhysicalDeviceImageProcessingPropertiesQCOM](VkPhysicalDeviceImageProcessingPropertiesQCOM.md)::`maxWeightFilterPhases`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-weightfilter-phases)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_SAMPLE_WEIGHT_CREATE_INFO_QCOM`

### Structure Chaining
Extends the structure::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## See Also

reflink:VK_QCOM_image_processing, `VkExtent2D`, `VkOffset2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewSampleWeightCreateInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkPhysicalDeviceImageProcessingPropertiesQCOM](VkPhysicalDeviceImageProcessingPropertiesQCOM.md), [VkStructureType](VkStructureType.md).
