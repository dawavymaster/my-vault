---
title: "VkSamplerYcbcrConversionImageFormatProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkSamplerYcbcrConversionImageFormatProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSamplerYcbcrConversionImageFormatProperties - Structure specifying combined image sampler descriptor count for multi-planar images

## C Specification

To determine the number of [descriptors](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors) required to support
an image format for sampled images with [{YCbCr}
conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion), add `VkSamplerYcbcrConversionImageFormatProperties` to the
`pNext` chain of the [VkImageFormatProperties2](VkImageFormatProperties2.md) structure in a call
to [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).

The `VkSamplerYcbcrConversionImageFormatProperties` structure is defined
as:

```c
typedef struct VkSamplerYcbcrConversionImageFormatProperties {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           combinedImageSamplerDescriptorCount;
} VkSamplerYcbcrConversionImageFormatProperties;
```

```c
typedef VkSamplerYcbcrConversionImageFormatProperties VkSamplerYcbcrConversionImageFormatPropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `combinedImageSamplerDescriptorCount` is the number of
    [descriptors](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors) that the implementation uses to access a
    sampled image with [{YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion).

## Description

`combinedImageSamplerDescriptorCount` is a number between 1 and the
number of planes in the format.

The size an image descriptor with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
structure consumes in the resource heap is multiplied by the
`combinedImageSamplerDescriptorCount` of its format.
These images are sampled with embedded samplers and therefore do not consume
space in the sampler heap.

For
descriptor buffers or
descriptor sets, each combined image sampler descriptor binding with a
layout that includes at least one immutable {YCbCr} conversion sampler will
internally use a number of descriptors equal to the maximum
`combinedImageSamplerDescriptorCount` of the formats of all the
immutable {YCbCr} conversion samplers in that binding.

This expanded number of descriptors will be consumed from the descriptor
pool when a descriptor set is allocated, and counts towards the
`maxDescriptorSetSamplers`, `maxDescriptorSetSampledImages`,
`maxPerStageDescriptorSamplers`, and
`maxPerStageDescriptorSampledImages` limits.

**NOTE**
All descriptors in a binding use the same expanded number of descriptors to
allow implementations to use a uniform stride for dynamic indexing.

For example, consider a descriptor set layout binding with two immutable
{YCbCr} samplers with formats that have
`VkSamplerYcbcrConversionImageFormatProperties`::`combinedImageSamplerDescriptorCount`
values of `2` and `3` respectively.
The maximum `combinedImageSamplerDescriptorCount` for this binding
layout is therefore `3`.

If there are `3` descriptors in a descriptor set binding with this layout,
including one descriptor without an immutable {YCbCr} sampler, the binding
will consume `9` combined image sampler descriptors from the descriptor
pool.

For descriptor heaps, the application explicitly maps the descriptor binding
to a heap offset with [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md) and should
make similar calculations as it must offset each element in the binding
correctly.

Instead of querying all the potential formats that an application might use,
it can use
[VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md)::`maxCombinedImageSamplerDescriptorCount`
property to determine the maximum `combinedImageSamplerDescriptorCount`
for all formats the implementation supports.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_YCBCR_CONVERSION_IMAGE_FORMAT_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkImageFormatProperties2](VkImageFormatProperties2.md)

## See Also

reflink:VK_KHR_sampler_ycbcr_conversion, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerYcbcrConversionImageFormatProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
