---
title: "VkPhysicalDeviceGroupProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceGroupProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceGroupProperties - Structure specifying physical device group properties

## C Specification

The `VkPhysicalDeviceGroupProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceGroupProperties {
    VkStructureType     sType;
    void*               pNext;
    uint32_t            physicalDeviceCount;
    VkPhysicalDevice    physicalDevices[VK_MAX_DEVICE_GROUP_SIZE];
    VkBool32            subsetAllocation;
} VkPhysicalDeviceGroupProperties;
```

```c
typedef VkPhysicalDeviceGroupProperties VkPhysicalDeviceGroupPropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `physicalDeviceCount` is the number of physical devices in the
    group.
  * `physicalDevices` is an array of `VK_MAX_DEVICE_GROUP_SIZE`
    [VkPhysicalDevice](VkPhysicalDevice.md) handles representing all physical devices in the
    group.
    The first `physicalDeviceCount` elements of the array will be valid.
  * `subsetAllocation` specifies whether logical devices created from
    the group support allocating device memory on a subset of devices, via
    the `deviceMask` member of the [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md).
    If this is `VK_FALSE`, then all device memory allocations are made
    across all physical devices in the group.
    If `physicalDeviceCount` is `1`, then `subsetAllocation` must
    be `VK_FALSE`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GROUP_PROPERTIES`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_device_group_creation, reflink:VK_VERSION_1_1, `VkBool32`, [VkPhysicalDevice](VkPhysicalDevice.md), [VkStructureType](VkStructureType.md), [vkEnumeratePhysicalDeviceGroups](vkEnumeratePhysicalDeviceGroups.md), [vkEnumeratePhysicalDeviceGroups](vkEnumeratePhysicalDeviceGroups.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceGroupProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkStructureType](VkStructureType.md), [vkEnumeratePhysicalDeviceGroups](vkEnumeratePhysicalDeviceGroups.md).
