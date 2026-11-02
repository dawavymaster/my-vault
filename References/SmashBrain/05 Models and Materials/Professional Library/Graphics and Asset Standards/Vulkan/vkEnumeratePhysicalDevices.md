---
title: "vkEnumeratePhysicalDevices"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkEnumeratePhysicalDevices

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkEnumeratePhysicalDevices - Enumerates the physical devices accessible to a Vulkan instance

## C Specification

To retrieve a list of physical device objects representing the physical
devices installed in the system, call:

```c
VkResult vkEnumeratePhysicalDevices(
    VkInstance                                  instance,
    uint32_t*                                   pPhysicalDeviceCount,
    VkPhysicalDevice*                           pPhysicalDevices);
```

## Parameters

  * `instance` is a handle to a Vulkan instance previously created with
    [vkCreateInstance](vkCreateInstance.md).
  * `pPhysicalDeviceCount` is a pointer to an integer related to the
    number of physical devices available or queried, as described below.
  * `pPhysicalDevices` is either `NULL` or a pointer to an array of
    [VkPhysicalDevice](VkPhysicalDevice.md) handles.

## Description

If `pPhysicalDevices` is `NULL`, then the number of physical devices
available is returned in `pPhysicalDeviceCount`.
Otherwise, `pPhysicalDeviceCount` must point to a variable set by the
application to the number of elements in the `pPhysicalDevices` array,
and on return the variable is overwritten with the number of handles
actually written to `pPhysicalDevices`.
If `pPhysicalDeviceCount` is less than the number of physical devices
available, at most `pPhysicalDeviceCount` structures will be written,
and `VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the available physical devices were returned.

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `pPhysicalDeviceCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPhysicalDeviceCount` is not `0`, and `pPhysicalDevices` is not `NULL`, `pPhysicalDevices` must be a valid pointer to an array of `pPhysicalDeviceCount` [VkPhysicalDevice](VkPhysicalDevice.md) handles

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkInstance`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEnumeratePhysicalDevices).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkCreateInstance](vkCreateInstance.md).
