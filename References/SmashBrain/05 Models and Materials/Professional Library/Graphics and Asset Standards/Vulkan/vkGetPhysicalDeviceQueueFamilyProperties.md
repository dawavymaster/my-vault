---
title: "vkGetPhysicalDeviceQueueFamilyProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceQueueFamilyProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceQueueFamilyProperties - Reports properties of the queues of the specified physical device

## C Specification

To query properties of queues available on a physical device, call:

WARNING: This functionality is superseded by vkGetPhysicalDeviceQueueFamilyProperties2. See Legacy Functionality for more information.

```c
void vkGetPhysicalDeviceQueueFamilyProperties(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pQueueFamilyPropertyCount,
    VkQueueFamilyProperties*                    pQueueFamilyProperties);
```

## Parameters

  * `physicalDevice` is the handle to the physical device whose
    properties will be queried.
  * `pQueueFamilyPropertyCount` is a pointer to an integer related to
    the number of queue families available or queried, as described below.
  * `pQueueFamilyProperties` is either `NULL` or a pointer to an array
    of [VkQueueFamilyProperties](VkQueueFamilyProperties.md) structures.

## Description

If `pQueueFamilyProperties` is `NULL`, then the number of queue families
available is returned in `pQueueFamilyPropertyCount`.
Implementations must support at least one queue family.
Otherwise, `pQueueFamilyPropertyCount` must point to a variable set by
the application to the number of elements in the
`pQueueFamilyProperties` array, and on return the variable is
overwritten with the number of structures actually written to
`pQueueFamilyProperties`.
If `pQueueFamilyPropertyCount` is less than the number of queue families
available, at most `pQueueFamilyPropertyCount` structures will be
written.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pQueueFamilyPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pQueueFamilyPropertyCount` is not `0`, and `pQueueFamilyProperties` is not `NULL`, `pQueueFamilyProperties` must be a valid pointer to an array of `pQueueFamilyPropertyCount` [VkQueueFamilyProperties](VkQueueFamilyProperties.md) structures

## See Also

reflink:VK_VERSION_1_0, [VkPhysicalDevice](VkPhysicalDevice.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceQueueFamilyProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md), [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md).
