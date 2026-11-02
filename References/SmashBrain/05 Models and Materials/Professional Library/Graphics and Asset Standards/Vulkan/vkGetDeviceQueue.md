---
title: "vkGetDeviceQueue"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceQueue

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeviceQueue - Get a queue handle from a device

## C Specification

To retrieve a handle to a `VkQueue` object, call:

```c
void vkGetDeviceQueue(
    VkDevice                                    device,
    uint32_t                                    queueFamilyIndex,
    uint32_t                                    queueIndex,
    VkQueue*                                    pQueue);
```

## Parameters

  * `device` is the logical device that owns the queue.
  * `queueFamilyIndex` is the index of the queue family to which the
    queue belongs.
  * `queueIndex` is the index within this queue family of the queue to
    retrieve.
  * `pQueue` is a pointer to a `VkQueue` object that will be filled
    with the handle for the requested queue.

## Description

`vkGetDeviceQueue` must only be used to get queues that were created
with the `flags` parameter of [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) set to zero.
To get queues that were created with a non-zero `flags` parameter use
`vkGetDeviceQueue2`.

### Valid Usage
  * 
    `queueFamilyIndex` must be one of the queue family indices
    specified when `device` was created, via the
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structure
  * 
    `queueIndex` must be less than the value of
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)::`queueCount` for the queue family
    indicated by `queueFamilyIndex` when `device` was created
  * 
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)::`flags` must have been zero when
    `device` was created

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pQueue` must be a valid pointer to a `VkQueue` handle

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkQueue`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceQueue).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md).
