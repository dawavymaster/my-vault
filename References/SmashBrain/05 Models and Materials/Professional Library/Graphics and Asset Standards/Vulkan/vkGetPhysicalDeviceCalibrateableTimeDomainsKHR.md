---
title: "vkGetPhysicalDeviceCalibrateableTimeDomainsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceCalibrateableTimeDomainsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetPhysicalDeviceCalibrateableTimeDomainsKHR - Query calibrateable time domains

## C Specification

To query the set of time domains for which a physical device supports
timestamp calibration, call:

```c
VkResult vkGetPhysicalDeviceCalibrateableTimeDomainsKHR(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pTimeDomainCount,
    VkTimeDomainKHR*                            pTimeDomains);
```

```c
VkResult vkGetPhysicalDeviceCalibrateableTimeDomainsEXT(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pTimeDomainCount,
    VkTimeDomainKHR*                            pTimeDomains);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the set
    of calibrateable time domains.
  * `pTimeDomainCount` is a pointer to an integer related to the number
    of calibrateable time domains available or queried, as described below.
  * `pTimeDomains` is either `NULL` or a pointer to an array of
    [VkTimeDomainKHR](VkTimeDomainKHR.md) values, indicating the supported calibrateable
    time domains.

## Description

If `pTimeDomains` is `NULL`, then the number of calibrateable time
domains supported for the given `physicalDevice` is returned in
`pTimeDomainCount`.
Otherwise, `pTimeDomainCount` must point to a variable set by the
application to the number of elements in the `pTimeDomains` array, and
on return the variable is overwritten with the number of values actually
written to `pTimeDomains`.
If the value of `pTimeDomainCount` is less than the number of
calibrateable time domains supported, at most `pTimeDomainCount` values
will be written to `pTimeDomains`, and `VK_INCOMPLETE` will be
returned instead of `VK_SUCCESS`, to indicate that not all the available
time domains were returned.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pTimeDomainCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pTimeDomainCount` is not `0`, and `pTimeDomains` is not `NULL`, `pTimeDomains` must be a valid pointer to an array of `pTimeDomainCount` [VkTimeDomainKHR](VkTimeDomainKHR.md) values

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

reflink:VK_EXT_calibrated_timestamps, reflink:VK_KHR_calibrated_timestamps, [VkPhysicalDevice](VkPhysicalDevice.md), [VkTimeDomainKHR](VkTimeDomainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceCalibrateableTimeDomainsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [VkTimeDomainKHR](VkTimeDomainKHR.md).
