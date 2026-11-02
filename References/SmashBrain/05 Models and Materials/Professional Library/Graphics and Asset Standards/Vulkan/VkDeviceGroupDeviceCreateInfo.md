---
title: "VkDeviceGroupDeviceCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupDeviceCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceGroupDeviceCreateInfo - Create a logical device from multiple physical devices

## C Specification

A logical device can be created that connects to one or more physical
devices by adding a `VkDeviceGroupDeviceCreateInfo` structure to the
`pNext` chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md).
The `VkDeviceGroupDeviceCreateInfo` structure is defined as:

```c
typedef struct VkDeviceGroupDeviceCreateInfo {
    VkStructureType            sType;
    const void*                pNext;
    uint32_t                   physicalDeviceCount;
    const VkPhysicalDevice*    pPhysicalDevices;
} VkDeviceGroupDeviceCreateInfo;
```

```c
typedef VkDeviceGroupDeviceCreateInfo VkDeviceGroupDeviceCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `physicalDeviceCount` is the number of elements in the
    `pPhysicalDevices` array.
  * `pPhysicalDevices` is a pointer to an array of physical device
    handles belonging to the same device group.

## Description

The elements of the `pPhysicalDevices` array are an ordered list of the
physical devices that the logical device represents.
These must be a subset of a single device group, and need not be in the
same order as they were enumerated.
The order of the physical devices in the `pPhysicalDevices` array
determines the _device index_ of each physical device, with element $i$
being assigned a device index of $i$.
Certain commands and structures refer to one or more physical devices by
using device indices or _device masks_ formed using device indices.

A logical device created without using `VkDeviceGroupDeviceCreateInfo`,
or with `physicalDeviceCount` equal to zero, is equivalent to a
`physicalDeviceCount` of one and `pPhysicalDevices` pointing to the
`physicalDevice` parameter to [vkCreateDevice](vkCreateDevice.md).
In particular, the device index of that physical device is zero.

### Valid Usage
  * 
    Each element of `pPhysicalDevices` must be unique
  * 
    All elements of `pPhysicalDevices` must be in the same device group
    as enumerated by [vkEnumeratePhysicalDeviceGroups](vkEnumeratePhysicalDeviceGroups.md)
  * 
    If `physicalDeviceCount` is not `0`, the `physicalDevice`
    parameter of [vkCreateDevice](vkCreateDevice.md) must be an element of
    `pPhysicalDevices`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_DEVICE_CREATE_INFO`
*  If `physicalDeviceCount` is not `0`, `pPhysicalDevices` must be a valid pointer to an array of `physicalDeviceCount` valid [VkPhysicalDevice](VkPhysicalDevice.md) handles

### Structure Chaining
Extends the structure::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)

## See Also

reflink:VK_KHR_device_group_creation, reflink:VK_VERSION_1_1, [VkPhysicalDevice](VkPhysicalDevice.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupDeviceCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkStructureType](VkStructureType.md), [vkCreateDevice](vkCreateDevice.md), [vkEnumeratePhysicalDeviceGroups](vkEnumeratePhysicalDeviceGroups.md).
