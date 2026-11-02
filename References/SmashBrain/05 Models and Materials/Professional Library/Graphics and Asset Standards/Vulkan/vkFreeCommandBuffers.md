---
title: "vkFreeCommandBuffers"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkFreeCommandBuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkFreeCommandBuffers - Free command buffers

## C Specification

To free command buffers, call:

```c
void vkFreeCommandBuffers(
    VkDevice                                    device,
    VkCommandPool                               commandPool,
    uint32_t                                    commandBufferCount,
    const VkCommandBuffer*                      pCommandBuffers);
```

## Parameters

  * `device` is the logical device that owns the command pool.
  * `commandPool` is the command pool from which the command buffers
    were allocated.
  * `commandBufferCount` is the length of the `pCommandBuffers`
    array.
  * `pCommandBuffers` is a pointer to an array of handles of command
    buffers to free.

## Description

Any primary command buffer that is in the [recording or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle) and has any element of `pCommandBuffers`
recorded into it, becomes [invalid](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

### Valid Usage
  * 
    All elements of `pCommandBuffers` must not be in the
    [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    `pCommandBuffers` must be a valid pointer to an array of
    `commandBufferCount` [VkCommandBuffer](VkCommandBuffer.md) handles, each element of
    which must either be a valid handle or `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `commandPool` must be a valid `VkCommandPool` handle
*  `commandBufferCount` must be greater than `0`
*  `commandPool` must have been created, allocated, or retrieved from `device`
*  Each element of `pCommandBuffers` that is a valid handle must have been created, allocated, or retrieved from `commandPool`

### {externsynctitle}
* {externsyncprefix} `commandPool` must be externally synchronized
* {externsyncprefix} each member of `pCommandBuffers` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkCommandPool`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkFreeCommandBuffers).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md).
