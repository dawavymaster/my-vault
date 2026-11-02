---
title: "VkDeviceQueueInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceQueueInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceQueueInfo2 - Structure specifying the parameters used for device queue creation

## C Specification

The `VkDeviceQueueInfo2` structure is defined as:

```c
typedef struct VkDeviceQueueInfo2 {
    VkStructureType             sType;
    const void*                 pNext;
    VkDeviceQueueCreateFlags    flags;
    uint32_t                    queueFamilyIndex;
    uint32_t                    queueIndex;
} VkDeviceQueueInfo2;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
    The `pNext` chain of `VkDeviceQueueInfo2` can be used to
    provide additional device queue parameters to `vkGetDeviceQueue2`.
  * `flags` is a tlink:VkDeviceQueueCreateFlags value indicating the
    flags used to create the device queue.
  * `queueFamilyIndex` is the index of the queue family to which the
    queue belongs.
  * `queueIndex` is the index of the queue to retrieve from within the
    set of queues that share both the queue family and flags specified.

## Description

The queue returned by `vkGetDeviceQueue2` must have the same
`flags` value from this structure as that used at device creation time
in a [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structure.

**NOTE**
Normally, if you create both protected-capable and non-protected-capable
queues with the same family, they are treated as separate lists of queues
and `queueIndex` is relative to the start of the list of queues
specified by both `queueFamilyIndex` and `flags`.
However, for historical reasons, some implementations may exhibit different
behavior.
These divergent implementations instead concatenate the lists of queues and
treat `queueIndex` as relative to the start of the first list of queues
with the given `queueFamilyIndex`.
This only matters in cases where an application has created both
protected-capable and non-protected-capable queues from the same queue
family.

For such divergent implementations, the maximum value of `queueIndex` is
equal to the sum of [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)::`queueCount` minus
one, for all [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structures that share a common
`queueFamilyIndex`.

Such implementations will return `NULL` for either the protected or
unprotected queues when calling `vkGetDeviceQueue2` with `queueIndex` in
the range zero to [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)::`queueCount` minus one.
In cases where these implementations returned `NULL`, the corresponding
queues are instead located in the extended range described in the preceding
two paragraphs.

This behavior will not be observed on any driver that has passed Vulkan
conformance test suite version 1.3.3.0, or any subsequent version.
This information can be found by querying
[VkPhysicalDeviceDriverProperties](VkPhysicalDeviceDriverProperties.md)::`conformanceVersion`.

### Valid Usage
  * 
    `queueFamilyIndex` must be one of the queue family indices
    specified when `device` was created, via the
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structure
  * 
    `flags` must be equal to [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)::`flags`
    for a [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structure for the queue family
    indicated by `queueFamilyIndex` when `device` was created
  * 
    `queueIndex` must be less than
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)::`queueCount` for the corresponding
    queue family and flags indicated by `queueFamilyIndex` and
    `flags` when `device` was created

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_QUEUE_INFO_2`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkDeviceQueueCreateFlagBits` values

## See Also

reflink:VK_VERSION_1_1, tlink:VkDeviceQueueCreateFlags, [VkStructureType](VkStructureType.md), `vkGetDeviceQueue2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceQueueInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md), [VkPhysicalDeviceDriverProperties](VkPhysicalDeviceDriverProperties.md), [VkStructureType](VkStructureType.md).
