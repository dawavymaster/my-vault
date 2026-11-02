---
title: "VkMemoryAllocateFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryAllocateFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkMemoryAllocateFlagBits - Bitmask specifying flags for a device memory allocation

## C Specification

Bits which can be set in [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md)::`flags`,
controlling device memory allocation, are:

```c
typedef enum VkMemoryAllocateFlagBits {
    VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT = 0x00000001,
  // Provided by VK_VERSION_1_2
    VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT = 0x00000002,
  // Provided by VK_VERSION_1_2
    VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT = 0x00000004,
  // Provided by VK_EXT_zero_initialize_device_memory
    VK_MEMORY_ALLOCATE_ZERO_INITIALIZE_BIT_EXT = 0x00000008,
  // Provided by VK_KHR_device_group
    VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT_KHR = VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT,
  // Provided by VK_KHR_buffer_device_address
    VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT_KHR = VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT,
  // Provided by VK_KHR_buffer_device_address
    VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR = VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT,
} VkMemoryAllocateFlagBits;
```

```c
typedef VkMemoryAllocateFlagBits VkMemoryAllocateFlagBitsKHR;

```

## Description

  * `VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT` specifies that memory will be
    allocated for the devices in
    [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md)::`deviceMask`.
  * `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` specifies that the memory
    can be attached to a buffer object created with the
    `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` usage flag set.
  * `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` specifies
    that the memory's address can be saved and reused on a subsequent run
    (e.g. for trace capture and replay), see
    [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md) for more detail.
    If this bit is set, `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` must
    also be set.
  * `VK_MEMORY_ALLOCATE_ZERO_INITIALIZE_BIT_EXT` specifies that the
    memory will be zeroed automatically by the implementation before the
    application is able to access it.

**NOTE**
Setting `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` is not expected to
reduce performance on any known implementation.
Applications should feel free to set it on every allocation, to help avoid
needing to know in advance whether a device address will be needed for any
buffer bound to the memory.
Some development and/or debugging tools, such as a capture/replay layer,
might have overhead for memory allocated with this bit, as they might need
to track the device addresses of those allocations.
However, this is not expected to be significant enough to be a reason for
applications to avoid setting the bit unconditionally.

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, tlink:VkMemoryAllocateFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryAllocateFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md), [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md).
