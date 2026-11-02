---
title: "vkCmdBindIndexBuffer2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindIndexBuffer2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdBindIndexBuffer2 - Bind an index buffer to a command buffer

## C Specification

To bind an index buffer, along with its size, to a command buffer, call:

```c
void vkCmdBindIndexBuffer2(
    VkCommandBuffer                             commandBuffer,
    VkBuffer                                    buffer,
    VkDeviceSize                                offset,
    VkDeviceSize                                size,
    VkIndexType                                 indexType);
```

```c
void vkCmdBindIndexBuffer2KHR(
    VkCommandBuffer                             commandBuffer,
    VkBuffer                                    buffer,
    VkDeviceSize                                offset,
    VkDeviceSize                                size,
    VkIndexType                                 indexType);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `buffer` is the buffer being bound.
  * `offset` is the starting offset in bytes within `buffer` used in
    index buffer address calculations.
  * `size` is the size in bytes of index data bound from `buffer`.
  * `indexType` is a `VkIndexType` value specifying the size of the
    indices.

## Description

`buffer`, `offset`, and `size` specify the [bound index buffer range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#index-buffer-range), with a range of memory bound from
$[`base` {plus} `offset`, `base` {plus} `offset` {plus}
`size`)$, where `base` is the start of `buffer`.
If `size` is `VK_WHOLE_SIZE` then the range is from `offset` to
the end of the `buffer`.

If the [`maintenance6`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance6) feature is enabled,
`buffer` can be dlink:VK_NULL_HANDLE.
If `buffer` is dlink:VK_NULL_HANDLE and the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled, every index fetched results in a
value of zero.

### Valid Usage

  * 
    `offset` must be less than the size of `buffer`
  * 
    The sum of `offset` and the base address of the range of
    `VkDeviceMemory` object that is backing `buffer` must be a
    multiple of the size of the type indicated by `indexType`
  * 
    `buffer` must have been created with the
    `VK_BUFFER_USAGE_INDEX_BUFFER_BIT` usage flag set
  * 
    If `buffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `indexType` must not be `VK_INDEX_TYPE_NONE_KHR`
  * 
    If `indexType` is `VK_INDEX_TYPE_UINT8`, the
    `indexTypeUint8` feature must be
    enabled
  * 
    {empty}
    If the `maintenance6` feature is not
    enabled,
    `buffer` must not be dlink:VK_NULL_HANDLE
  * 
    If `buffer` is dlink:VK_NULL_HANDLE, offset must be zero
  * 
    If `size` is not `VK_WHOLE_SIZE`, `size` must be a multiple
    of the size of the type indicated by `indexType`
  * 
    If `size` is not `VK_WHOLE_SIZE`, the sum of `offset` and
    `size` must be less than or equal to the size of `buffer`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `buffer` is not dlink:VK_NULL_HANDLE, `buffer` must be a valid `VkBuffer` handle
*  `indexType` must be a valid `VkIndexType` value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  Both of `buffer`, and `commandBuffer` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindIndexBuffer2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`, `VkIndexType`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindIndexBuffer2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md).
