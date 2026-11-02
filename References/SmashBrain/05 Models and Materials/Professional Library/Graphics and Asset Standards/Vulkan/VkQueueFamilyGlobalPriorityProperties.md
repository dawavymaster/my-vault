---
title: "VkQueueFamilyGlobalPriorityProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkQueueFamilyGlobalPriorityProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkQueueFamilyGlobalPriorityProperties - Return structure for queue family global priority information query

## C Specification

The `VkQueueFamilyGlobalPriorityProperties` structure is defined as:

```c
typedef struct VkQueueFamilyGlobalPriorityProperties {
    VkStructureType          sType;
    void*                    pNext;
    uint32_t                 priorityCount;
    VkQueueGlobalPriority    priorities[VK_MAX_GLOBAL_PRIORITY_SIZE];
} VkQueueFamilyGlobalPriorityProperties;
```

```c
typedef VkQueueFamilyGlobalPriorityProperties VkQueueFamilyGlobalPriorityPropertiesKHR;

```

```c
typedef VkQueueFamilyGlobalPriorityProperties VkQueueFamilyGlobalPriorityPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `priorityCount` is the number of supported global queue priorities
    in this queue family, and it must be greater than 0.
  * `priorities` is an array of `VK_MAX_GLOBAL_PRIORITY_SIZE`
    `VkQueueGlobalPriority` enums representing all supported global
    queue priorities in this queue family.
    The first `priorityCount` elements of the array will be valid.

## Description

If the `VkQueueFamilyGlobalPriorityProperties` structure is included in
the `pNext` chain of the `VkQueueFamilyProperties2` structure passed
to [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md), it is filled in with the
list of supported global queue priorities for the indicated family.

The valid elements of `priorities` must not contain any duplicate
values.

The valid elements of `priorities` must be a continuous sequence of
`VkQueueGlobalPriority` enums in ascending order.

**NOTE**
For example, returning `priorityCount` as 3 with supported
`priorities` as `VK_QUEUE_GLOBAL_PRIORITY_LOW`,
`VK_QUEUE_GLOBAL_PRIORITY_MEDIUM` and
`VK_QUEUE_GLOBAL_PRIORITY_REALTIME` is not allowed.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_QUEUE_FAMILY_GLOBAL_PRIORITY_PROPERTIES`

### Structure Chaining
Extends the structure::
  * `VkQueueFamilyProperties2`

## See Also

reflink:VK_EXT_global_priority_query, reflink:VK_KHR_global_priority, reflink:VK_VERSION_1_4, `VkQueueGlobalPriority`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueueFamilyGlobalPriorityProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md).
