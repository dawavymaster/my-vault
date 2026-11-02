---
title: "VkCommandPoolCreateFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandPoolCreateFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandPoolCreateFlagBits - Bitmask specifying usage behavior for a command pool

## C Specification

Bits which can be set in [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)::`flags`,
specifying usage behavior for a command pool, are:

```c
typedef enum VkCommandPoolCreateFlagBits {
    VK_COMMAND_POOL_CREATE_TRANSIENT_BIT = 0x00000001,
    VK_COMMAND_POOL_CREATE_RESET_COMMAND_BUFFER_BIT = 0x00000002,
  // Provided by VK_VERSION_1_1
    VK_COMMAND_POOL_CREATE_PROTECTED_BIT = 0x00000004,
} VkCommandPoolCreateFlagBits;
```

## Description

  * `VK_COMMAND_POOL_CREATE_TRANSIENT_BIT` specifies that command
    buffers allocated from the pool will be short-lived, meaning that they
    will be reset or freed in a relatively short timeframe.
    This flag may be used by the implementation to control memory
    allocation behavior within the pool.
  * `VK_COMMAND_POOL_CREATE_RESET_COMMAND_BUFFER_BIT` allows any command
    buffer allocated from a pool to be individually reset to the
    [initial state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle); either by calling
    [vkResetCommandBuffer](vkResetCommandBuffer.md), or via the implicit reset when calling
    `vkBeginCommandBuffer`.
    If this flag is not set on a pool, then [vkResetCommandBuffer](vkResetCommandBuffer.md) must
    not be called for any command buffer allocated from that pool.
  * `VK_COMMAND_POOL_CREATE_PROTECTED_BIT` specifies that command
    buffers allocated from the pool are protected command buffers.

## See Also

reflink:VK_VERSION_1_0, tlink:VkCommandPoolCreateFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandPoolCreateFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [vkResetCommandBuffer](vkResetCommandBuffer.md).
