---
title: "vkWriteSamplerDescriptorsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# vkWriteSamplerDescriptorsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWriteSamplerDescriptorsEXT - Write sampler descriptors to memory

## C Specification

To write sampler descriptors to memory, call:

```c
VkResult vkWriteSamplerDescriptorsEXT(
    VkDevice                                    device,
    uint32_t                                    samplerCount,
    const VkSamplerCreateInfo*                  pSamplers,
    const VkHostAddressRangeEXT*                pDescriptors);
```

## Parameters

  * `device` is the logical device that the descriptors are for.
  * `samplerCount` is the number of elements in `pSamplers` and
    `pDescriptors`.
  * `pSamplers` is a pointer to an array of [VkSamplerCreateInfo](VkSamplerCreateInfo.md)
    structures defining properties of the sampler descriptors that will be
    written.
  * `pDescriptors` is a pointer to an array of
    `VkHostAddressRangeEXT` structures defining the host address ranges
    that will be written to for each descriptor.

## Description

Each descriptor will be written to `pDescriptors`[i].`address` where
$i$ is the index of its create info in `pSamplers`.

Descriptors written using a fully identical [VkSamplerCreateInfo](VkSamplerCreateInfo.md)
structure on the same `VkDevice` will always return the same bit
pattern.
If the [descriptorHeapCaptureReplay](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeapCaptureReplay)
feature is enabled, descriptors written using a fully identical
[VkSamplerCreateInfo](VkSamplerCreateInfo.md) structure on a `VkDevice` created from the
same [VkPhysicalDevice](VkPhysicalDevice.md) with identical parameters will always return the
same bit pattern.

**NOTE**
YC~B~C~R~ samplers must be embedded in a shader by using
[VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), they cannot be
specified here.

### Valid Usage
  * 
    The [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature must be
    enabled
  * 
    The `size` member of each element of `pDescriptors` must be
    greater than or equal to the value returned by
    [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md) with a `descriptorType`
    equal to `VK_DESCRIPTOR_TYPE_SAMPLER`
  * 
    Elements of `pSamplers` must not include
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structures in their `pNext`
    chains
  * 
    If the `borderColor` of any element of `pSamplers` is
    `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`,
    [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md) must be included in
    the `pNext` chain of that element
  * 
    If the `borderColor` of any element of `pSamplers` is
    `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`,
    [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md)::`index` must be
    a value less than [`maxCustomBorderColorSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxCustomBorderColorSamplers)
  * 
    If there is a [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md) structure in the
    `pNext` chain of any element of `pSamplers`, its
    `objectType` must be `VK_OBJECT_TYPE_UNKNOWN`
  * 
    Each element of `pDescriptors` must specify a unique,
    non-overlapping address range

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pSamplers` must be a valid pointer to an array of `samplerCount` valid [VkSamplerCreateInfo](VkSamplerCreateInfo.md) structures
*  `pDescriptors` must be a valid pointer to an array of `samplerCount` valid `VkHostAddressRangeEXT` structures
*  `samplerCount` must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_descriptor_heap, `VkDevice`, `VkHostAddressRangeEXT`, [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWriteSamplerDescriptorsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md).
