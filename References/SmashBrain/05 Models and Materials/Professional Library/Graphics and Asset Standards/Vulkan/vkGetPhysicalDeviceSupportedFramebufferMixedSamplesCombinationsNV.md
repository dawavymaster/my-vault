---
title: "vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV - Query supported sample count combinations

## C Specification

To query the set of mixed sample combinations of coverage reduction mode,
rasterization samples and color, depth, stencil attachment sample counts
that are supported by a physical device, call:

```c
VkResult vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pCombinationCount,
    VkFramebufferMixedSamplesCombinationNV*     pCombinations);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the set
    of combinations.
  * `pCombinationCount` is a pointer to an integer related to the number
    of combinations available or queried, as described below.
  * `pCombinations` is either `NULL` or a pointer to an array of
    [VkFramebufferMixedSamplesCombinationNV](VkFramebufferMixedSamplesCombinationNV.md) values, indicating the
    supported combinations of coverage reduction mode, rasterization
    samples, and color, depth, stencil attachment sample counts.

## Description

If `pCombinations` is `NULL`, then the number of supported combinations
for the given `physicalDevice` is returned in `pCombinationCount`.
Otherwise, `pCombinationCount` must point to a variable set by the
application to the number of elements in the `pCombinations` array, and
on return the variable is overwritten with the number of values actually
written to `pCombinations`.
If the value of `pCombinationCount` is less than the number of
combinations supported for the given `physicalDevice`, at most
`pCombinationCount` values will be written to `pCombinations`, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the supported values were returned.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pCombinationCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pCombinationCount` is not `0`, and `pCombinations` is not `NULL`, `pCombinations` must be a valid pointer to an array of `pCombinationCount` [VkFramebufferMixedSamplesCombinationNV](VkFramebufferMixedSamplesCombinationNV.md) structures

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

reflink:VK_NV_coverage_reduction_mode, [VkFramebufferMixedSamplesCombinationNV](VkFramebufferMixedSamplesCombinationNV.md), [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFramebufferMixedSamplesCombinationNV](VkFramebufferMixedSamplesCombinationNV.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
