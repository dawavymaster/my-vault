---
title: "VkDeviceQueueCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceQueueCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceQueueCreateInfo - Structure specifying parameters of a newly created device queue

## C Specification

The `VkDeviceQueueCreateInfo` structure is defined as:

```c
typedef struct VkDeviceQueueCreateInfo {
    VkStructureType             sType;
    const void*                 pNext;
    VkDeviceQueueCreateFlags    flags;
    uint32_t                    queueFamilyIndex;
    uint32_t                    queueCount;
    const float*                pQueuePriorities;
} VkDeviceQueueCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask indicating behavior of the queues.
  * `queueFamilyIndex` is an unsigned integer indicating the index of
    the queue family in which to create the queues on this device.
    This index corresponds to the index of an element of the
    `pQueueFamilyProperties` array that was returned by
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md).
  * `queueCount` is an unsigned integer specifying the number of queues
    to create in the queue family indicated by `queueFamilyIndex`, and
    with the behavior specified by `flags`.
  * `pQueuePriorities` is a pointer to an array of `queueCount`
    normalized floating-point values, specifying priorities of work that
    will be submitted to each created queue.
    See [Queue Priority](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-priority) for more information.

## Description

Some queue families support functionality which requires a device feature or
extension to be enabled, as indicated by the
[VkQueueFamilyProperties](VkQueueFamilyProperties.md)::`queueFlags` member.
Applications may create such queues and submit [queue submission commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission) to them without enabling the corresponding
feature or extension, but must not utilize the specific functionality that
they did not enable.

For example, [sparse memory management operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory) can be
performed on queues from queue families exposing the
`VK_QUEUE_SPARSE_BINDING_BIT` bit, provided the
[sparseBinding](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseBinding) feature is enabled.
If a queue family supports both the `VK_QUEUE_SPARSE_BINDING_BIT` and
`VK_QUEUE_TRANSFER_BIT` bits, applications may create a queue from this
family and issue transfer operations without enabling the
[sparseBinding](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseBinding) feature.

### Valid Usage
  * 
    `queueFamilyIndex` must be less than
    `pQueueFamilyPropertyCount` returned by
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md)
  * 
    `queueCount` must be less than or equal to the `queueCount`
    member of the [VkQueueFamilyProperties](VkQueueFamilyProperties.md) structure, as returned by
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md) in the
    `pQueueFamilyProperties`[queueFamilyIndex]
  * 
    Each element of `pQueuePriorities` must be between `0.0` and `1.0`
    inclusive
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is
    not enabled, the `VK_DEVICE_QUEUE_CREATE_PROTECTED_BIT` bit of
    `flags` must not be set
  * 
    If `flags` includes `VK_DEVICE_QUEUE_CREATE_PROTECTED_BIT`,
    `queueFamilyIndex` must be the index of a queue family that
    includes the `VK_QUEUE_PROTECTED_BIT` capability
  * 
    If the `pNext` chain includes a
    [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md) structure then
    `VkPhysicalDeviceSchedulingControlsPropertiesARM`::`schedulingControlsFlags`
    must contain
    `VK_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_SHADER_CORE_COUNT_ARM`
  * 
    If the [`internallySynchronizedQueues`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-internallySynchronizedQueues) feature is not enabled, `flags`
    must not include
    `VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkDeviceQueueGlobalPriorityCreateInfo` or [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkDeviceQueueCreateFlagBits` values
*  `pQueuePriorities` must be a valid pointer to an array of `queueCount` `float` values
*  `queueCount` must be greater than `0`

## See Also

reflink:VK_VERSION_1_0, [VkDeviceCreateInfo](VkDeviceCreateInfo.md), tlink:VkDeviceQueueCreateFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceQueueCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md).
