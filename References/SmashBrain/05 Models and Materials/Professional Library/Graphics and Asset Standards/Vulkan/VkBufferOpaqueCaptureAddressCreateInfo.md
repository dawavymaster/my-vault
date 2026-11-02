---
title: "VkBufferOpaqueCaptureAddressCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferOpaqueCaptureAddressCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBufferOpaqueCaptureAddressCreateInfo - Request a specific address for a buffer

## C Specification

To request a specific device address for a buffer, add a
`VkBufferOpaqueCaptureAddressCreateInfo` structure to the `pNext`
chain of the [VkBufferCreateInfo](VkBufferCreateInfo.md) structure.
The `VkBufferOpaqueCaptureAddressCreateInfo` structure is defined as:

```c
typedef struct VkBufferOpaqueCaptureAddressCreateInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint64_t           opaqueCaptureAddress;
} VkBufferOpaqueCaptureAddressCreateInfo;
```

```c
typedef VkBufferOpaqueCaptureAddressCreateInfo VkBufferOpaqueCaptureAddressCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `opaqueCaptureAddress` is the opaque capture address requested for
    the buffer.

## Description

If `opaqueCaptureAddress` is zero, no specific address is requested.

If `opaqueCaptureAddress` is not zero, then it should be an address
retrieved from [vkGetBufferOpaqueCaptureAddress](vkGetBufferOpaqueCaptureAddress.md) for an identically
created buffer on the same implementation.

If this structure is not present, it is as if `opaqueCaptureAddress` is
zero.

Applications should avoid creating buffers with application-provided
addresses and implementation-provided addresses in the same process, to
reduce the likelihood of `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`
errors.

**NOTE**
The expected usage for this is that a trace capture/replay tool will add the
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` flag to all buffers
that use `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT`, and during capture
will save the queried opaque device addresses in the trace.
During replay, the buffers will be created specifying the original address
so any address values stored in the trace data will remain valid.

Implementations are expected to separate such buffers in the GPU address
space so normal allocations will avoid using these addresses.
Applications and tools should avoid mixing application-provided and
implementation-provided addresses for buffers created with
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`, to avoid address
space allocation conflicts.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_OPAQUE_CAPTURE_ADDRESS_CREATE_INFO`

### Structure Chaining
Extends the structure::
  * [VkBufferCreateInfo](VkBufferCreateInfo.md)

## See Also

reflink:VK_KHR_buffer_device_address, reflink:VK_VERSION_1_2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferOpaqueCaptureAddressCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkStructureType](VkStructureType.md), [vkGetBufferOpaqueCaptureAddress](vkGetBufferOpaqueCaptureAddress.md).
