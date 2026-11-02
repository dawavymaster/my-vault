---
title: "vkGetPhysicalDeviceFeatures2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceFeatures2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetPhysicalDeviceFeatures2 - Reports capabilities of a physical device

## C Specification

To query supported features defined by the core or extensions, call:

```c
void vkGetPhysicalDeviceFeatures2(
    VkPhysicalDevice                            physicalDevice,
    VkPhysicalDeviceFeatures2*                  pFeatures);
```

```c
void vkGetPhysicalDeviceFeatures2KHR(
    VkPhysicalDevice                            physicalDevice,
    VkPhysicalDeviceFeatures2*                  pFeatures);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    supported features.
  * `pFeatures` is a pointer to a [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)
    structure in which the physical device features are returned.

## Description

Each structure in `pFeatures` and its `pNext` chain contains members
corresponding to fine-grained features.
Each structure in `pFeatures` and its `pNext` chain contains
`VkBool32` members corresponding to fine-grained features.
Each such member is returned with a `VK_TRUE` value indicating that
feature is supported on this physical device, or a `VK_FALSE` value
indicating it is unsupported.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pFeatures` must be a valid pointer to a [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceFeatures2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md).
