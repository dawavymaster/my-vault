---
title: "vkFreeMemory"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkFreeMemory

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkFreeMemory - Free device memory

## C Specification

To free a memory object, call:

```c
void vkFreeMemory(
    VkDevice                                    device,
    VkDeviceMemory                              memory,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `memory` is the `VkDeviceMemory` object to be freed.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

Before freeing a memory object, an application must ensure the memory
object is no longer in use by the device -- for example by command buffers
in the _pending state_.
Memory can be freed whilst still bound to resources, but those resources
must not be used afterwards.
Freeing a memory object releases the reference it held, if any, to its
payload.
If there are still any bound images or buffers, the memory object's payload
may not be immediately released by the implementation, but must be
released by the time all bound images and buffers have been destroyed.
Once all references to a payload are released, it is returned to the heap
from which it was allocated.

How memory objects are bound to Images and Buffers is described in detail in
the [Resource Memory Association](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-association) section.

If a memory object is mapped at the time it is freed, it is implicitly
unmapped.

**NOTE**
As described [below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-device-unmap-does-not-flush), host writes are
not implicitly flushed when the memory object is unmapped, but the
implementation must guarantee that writes that have not been flushed do not
affect any other memory.

### Valid Usage
  * 
    All submitted commands that refer to `memory` (via images or
    buffers) must have completed execution

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `memory` is not dlink:VK_NULL_HANDLE, `memory` must be a valid `VkDeviceMemory` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `memory` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `memory` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkDeviceMemory`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkFreeMemory).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md).
