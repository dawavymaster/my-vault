---
title: "vkGetSwapchainTimeDomainPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetSwapchainTimeDomainPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetSwapchainTimeDomainPropertiesEXT - Obtain the time domains supported by the PE for the swapchain

## C Specification

The implementation maintains an internal monotonically increasing counter
which updates when the presentation engine's list of supported time domains
for a swapchain is modified.

To query the time domains supported by the presentation engine for a given
swapchain, call:

```c
VkResult vkGetSwapchainTimeDomainPropertiesEXT(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    VkSwapchainTimeDomainPropertiesEXT*         pSwapchainTimeDomainProperties,
    uint64_t*                                   pTimeDomainsCounter);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the swapchain to obtain time domain properties for.
  * `pSwapchainTimeDomainProperties` is a pointer to an instance of the
    [VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md) structure.
  * `pTimeDomainsCounter` is `NULL` or a pointer to a 64-bit unsigned
    integer set by the implementation to the current value of the
    swapchain's internal time domain properties counter.

## Description

If upon return
[VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md)::`timeDomainCount` is smaller
than the number of time domains supported for the given `swapchain`,
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS` to indicate
that not all the available values were returned.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `pSwapchainTimeDomainProperties` must be a valid pointer to a [VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md) structure
*  If `pTimeDomainsCounter` is not `NULL`, `pTimeDomainsCounter` must be a valid pointer to a `uint64_t` value
*  `swapchain` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_present_timing, `VkDevice`, [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetSwapchainTimeDomainPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md).
