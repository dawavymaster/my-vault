---
title: "vkGetPhysicalDeviceCooperativeVectorPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceCooperativeVectorPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceCooperativeVectorPropertiesNV - Returns properties describing what cooperative vector types are supported

## C Specification

To enumerate the supported cooperative vector type combinations, call:

```c
VkResult vkGetPhysicalDeviceCooperativeVectorPropertiesNV(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pPropertyCount,
    VkCooperativeVectorPropertiesNV*            pProperties);
```

## Parameters

  * `physicalDevice` is the physical device.
  * `pPropertyCount` is a pointer to an integer related to the number of
    cooperative vector properties available or queried.
  * `pProperties` is either `NULL` or a pointer to an array of
    [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md) structures.

## Description

If `pProperties` is `NULL`, then the number of cooperative vector
properties available is returned in `pPropertyCount`.
Otherwise, `pPropertyCount` must point to a variable set by the user to
the number of elements in the `pProperties` array, and on return the
variable is overwritten with the number of structures actually written to
`pProperties`.
If `pPropertyCount` is less than the number of cooperative vector
properties available, at most `pPropertyCount` structures will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available cooperative vector
properties were returned.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertyCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertyCount` [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md) structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_cooperative_vector, [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md), [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceCooperativeVectorPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
