---
title: "vkDestroyCommandPool"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkDestroyCommandPool

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyCommandPool - Destroy a command pool object

## C Specification

To destroy a command pool, call:

```c
void vkDestroyCommandPool(
    VkDevice                                    device,
    VkCommandPool                               commandPool,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device that destroys the command pool.
  * `commandPool` is the handle of the command pool to destroy.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

When a pool is destroyed, all command buffers allocated from the pool are
link:vkFreeCommandBuffers.html[freed^].

Any primary command buffer allocated from another `VkCommandPool` that
is in the [recording or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle) and
has a secondary command buffer allocated from `commandPool` recorded
into it, becomes [invalid](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

### Valid Usage
  * 
    All [VkCommandBuffer](VkCommandBuffer.md) objects allocated from `commandPool` must
    not be in the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `commandPool` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `commandPool`
    was created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `commandPool` is not dlink:VK_NULL_HANDLE, `commandPool` must be a valid `VkCommandPool` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `commandPool` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `commandPool` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkCommandPool`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyCommandPool).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkCommandBuffer](VkCommandBuffer.md), [vkFreeCommandBuffers](vkFreeCommandBuffers.md).
