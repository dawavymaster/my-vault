---
title: "vkEnumeratePhysicalDeviceGroups"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkEnumeratePhysicalDeviceGroups

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkEnumeratePhysicalDeviceGroups - Enumerates groups of physical devices that can be used to create a single logical device

## C Specification

To retrieve a list of the device groups present in the system, call:

```c
VkResult vkEnumeratePhysicalDeviceGroups(
    VkInstance                                  instance,
    uint32_t*                                   pPhysicalDeviceGroupCount,
    VkPhysicalDeviceGroupProperties*            pPhysicalDeviceGroupProperties);
```

```c
VkResult vkEnumeratePhysicalDeviceGroupsKHR(
    VkInstance                                  instance,
    uint32_t*                                   pPhysicalDeviceGroupCount,
    VkPhysicalDeviceGroupProperties*            pPhysicalDeviceGroupProperties);
```

## Parameters

  * `instance` is a handle to a Vulkan instance previously created with
    [vkCreateInstance](vkCreateInstance.md).
  * `pPhysicalDeviceGroupCount` is a pointer to an integer related to
    the number of device groups available or queried, as described below.
  * `pPhysicalDeviceGroupProperties` is either `NULL` or a pointer to an
    array of [VkPhysicalDeviceGroupProperties](VkPhysicalDeviceGroupProperties.md) structures.

## Description

If `pPhysicalDeviceGroupProperties` is `NULL`, then the number of device
groups available is returned in `pPhysicalDeviceGroupCount`.
Otherwise, `pPhysicalDeviceGroupCount` must point to a variable set by
the application to the number of elements in the
`pPhysicalDeviceGroupProperties` array, and on return the variable is
overwritten with the number of structures actually written to
`pPhysicalDeviceGroupProperties`.
If `pPhysicalDeviceGroupCount` is less than the number of device groups
available, at most `pPhysicalDeviceGroupCount` structures will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available device groups were
returned.

Every physical device must be in exactly one device group.

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `pPhysicalDeviceGroupCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPhysicalDeviceGroupCount` is not `0`, and `pPhysicalDeviceGroupProperties` is not `NULL`, `pPhysicalDeviceGroupProperties` must be a valid pointer to an array of `pPhysicalDeviceGroupCount` [VkPhysicalDeviceGroupProperties](VkPhysicalDeviceGroupProperties.md) structures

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

reflink:VK_KHR_device_group_creation, reflink:VK_VERSION_1_1, `VkInstance`, [VkPhysicalDeviceGroupProperties](VkPhysicalDeviceGroupProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEnumeratePhysicalDeviceGroups).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceGroupProperties](VkPhysicalDeviceGroupProperties.md), [VkResult](VkResult.md), [vkCreateInstance](vkCreateInstance.md).
