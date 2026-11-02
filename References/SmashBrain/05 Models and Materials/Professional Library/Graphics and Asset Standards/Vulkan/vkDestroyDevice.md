---
title: "vkDestroyDevice"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkDestroyDevice

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyDevice - Destroy a logical device

## C Specification

To destroy a device, call:

```c
void vkDestroyDevice(
    VkDevice                                    device,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device to destroy.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

To ensure that no work is active on the device, `vkDeviceWaitIdle` can
be used to gate the destruction of the device.
Prior to destroying a device, an application is responsible for
destroying/freeing any Vulkan objects with explicit `vkDestroy`* or
`vkFree`* commands that were created using that device as the first
parameter of the corresponding `vkCreate`* or `vkAllocate`* command.

**NOTE**
The lifetime of each of these objects is bound by the lifetime of the
`VkDevice` object.
Therefore, to avoid resource leaks, it is critical that an application
explicitly free all of these resources prior to calling
`vkDestroyDevice`.

### Valid Usage
  * 
    All child objects created on `device` that can be destroyed or freed
    must have been destroyed or freed prior to destroying `device`
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `device` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `device` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  If `device` is not `NULL`, `device` must be a valid `VkDevice` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure

### {externsynctitle}
* {externsyncprefix} `device` must be externally synchronized
* {externsyncprefix} all `VkQueue` objects created from `device` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyDevice).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md).
