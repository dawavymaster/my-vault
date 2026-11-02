---
title: "VkQueueFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkQueueFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueueFlagBits - Bitmask specifying capabilities of queues in a queue family

## C Specification

Bits which may be set in [VkQueueFamilyProperties](VkQueueFamilyProperties.md)::`queueFlags`,
indicating capabilities of queues in a queue family are:

```c
typedef enum VkQueueFlagBits {
    VK_QUEUE_GRAPHICS_BIT = 0x00000001,
    VK_QUEUE_COMPUTE_BIT = 0x00000002,
    VK_QUEUE_TRANSFER_BIT = 0x00000004,
    VK_QUEUE_SPARSE_BINDING_BIT = 0x00000008,
  // Provided by VK_VERSION_1_1
    VK_QUEUE_PROTECTED_BIT = 0x00000010,
  // Provided by VK_KHR_video_decode_queue
    VK_QUEUE_VIDEO_DECODE_BIT_KHR = 0x00000020,
  // Provided by VK_KHR_video_encode_queue
    VK_QUEUE_VIDEO_ENCODE_BIT_KHR = 0x00000040,
  // Provided by VK_NV_optical_flow
    VK_QUEUE_OPTICAL_FLOW_BIT_NV = 0x00000100,
  // Provided by VK_ARM_data_graph
    VK_QUEUE_DATA_GRAPH_BIT_ARM = 0x00000400,
} VkQueueFlagBits;
```

## Description

  * `VK_QUEUE_GRAPHICS_BIT` specifies that queues in this queue family
    support graphics operations.
  * `VK_QUEUE_COMPUTE_BIT` specifies that queues in this queue family
    support compute operations.
  * `VK_QUEUE_TRANSFER_BIT` specifies that queues in this queue family
    support transfer operations.
  * `VK_QUEUE_SPARSE_BINDING_BIT` specifies that queues in this queue
    family support sparse memory management operations (see
    [Sparse Resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory)).
    If any of the sparse resource features are supported, then at least one
    queue family must support this bit.
  * `VK_QUEUE_VIDEO_DECODE_BIT_KHR` specifies that queues in this queue
    family support [video decode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` specifies that queues in this queue
    family support [video encode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_QUEUE_OPTICAL_FLOW_BIT_NV` specifies that queues in this queue
    family support optical flow operations.
  * `VK_QUEUE_DATA_GRAPH_BIT_ARM` specifies that queues in this queue
    family support [data graph operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-operations).
  * `VK_QUEUE_PROTECTED_BIT` specifies that queues in this queue family
    support the `VK_DEVICE_QUEUE_CREATE_PROTECTED_BIT` bit (see
    [Protected Memory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-protected-memory)).
    If the physical device supports the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature, at least one of its queue families
    must support this bit.

At least one queue family of at least one physical device exposed by the
implementation must support at least one of the following sets of
operations:

  * graphics operations
  * compute operations
  * video encode operations
  * video decode operations

If an implementation exposes any queue family that supports graphics
operations, at least one queue family of at least one physical device
exposed by the implementation must support both graphics and compute
operations.

Furthermore, if the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory)
physical device feature is supported, then at least one queue family of at
least one physical device exposed by the implementation must support
graphics operations, compute operations, and protected memory operations.

**NOTE**
All commands that are allowed on a queue that supports transfer operations
are also allowed on a queue that supports either graphics or compute
operations.
Thus, if the capabilities of a queue family include
`VK_QUEUE_GRAPHICS_BIT` or `VK_QUEUE_COMPUTE_BIT`, then reporting
the `VK_QUEUE_TRANSFER_BIT` capability separately for that queue family
is optional:.

For further details see [Queues](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-queues).

## See Also

reflink:VK_VERSION_1_0, tlink:VkQueueFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueueFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md).
