---
title: "vkAllocateCommandBuffers"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkAllocateCommandBuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAllocateCommandBuffers - Allocate command buffers from an existing command pool

## C Specification

To allocate command buffers, call:

```c
VkResult vkAllocateCommandBuffers(
    VkDevice                                    device,
    const VkCommandBufferAllocateInfo*          pAllocateInfo,
    VkCommandBuffer*                            pCommandBuffers);
```

## Parameters

  * `device` is the logical device that owns the command pool.
  * `pAllocateInfo` is a pointer to a `VkCommandBufferAllocateInfo`
    structure describing parameters of the allocation.
    `commandPool` may be accessed any time one of the resulting command
    buffers is accessed.
  * `pCommandBuffers` is a pointer to an array of [VkCommandBuffer](VkCommandBuffer.md)
    handles in which the resulting command buffer objects are returned.
    The array must be at least the length specified by the
    `commandBufferCount` member of `pAllocateInfo`.
    Each allocated command buffer begins in the initial state.

## Description

`vkAllocateCommandBuffers` can be used to allocate multiple command
buffers.
If the allocation of any of those command buffers fails, the implementation
must free all successfully allocated command buffer objects from this
command, set all entries of the `pCommandBuffers` array to `NULL` and
return the error.

**NOTE**
Filling `pCommandBuffers` with `NULL` values on failure is an exception
to the default error behavior that output parameters will have undefined:
contents.

When command buffers are first allocated, they are in the
[initial state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pAllocateInfo` must be a valid pointer to a valid `VkCommandBufferAllocateInfo` structure
*  `pCommandBuffers` must be a valid pointer to an array of `pAllocateInfo`->commandBufferCount [VkCommandBuffer](VkCommandBuffer.md) handles
*  The device must have been created with at least `1` queue
*  `pAllocateInfo`->commandBufferCount must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkCommandBufferAllocateInfo`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAllocateCommandBuffers).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkResult](VkResult.md).
