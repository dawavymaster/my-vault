---
title: "vkGetBufferDeviceAddress"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetBufferDeviceAddress

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetBufferDeviceAddress - Query an address of a buffer

## C Specification

To query a 64-bit buffer device address value which can be used to identify
a buffer to API commands or through which buffer memory can be accessed,
call:

```c
VkDeviceAddress vkGetBufferDeviceAddress(
    VkDevice                                    device,
    const VkBufferDeviceAddressInfo*            pInfo);
```

```c
VkDeviceAddress vkGetBufferDeviceAddressKHR(
    VkDevice                                    device,
    const VkBufferDeviceAddressInfo*            pInfo);
```

```c
VkDeviceAddress vkGetBufferDeviceAddressEXT(
    VkDevice                                    device,
    const VkBufferDeviceAddressInfo*            pInfo);
```

## Parameters

  * `device` is the logical device that the buffer was created on.
  * `pInfo` is a pointer to a `VkBufferDeviceAddressInfo` structure
    specifying the buffer to retrieve an address for.

## Description

The 64-bit return value, $`bufferBaseAddress`$, is an address of the
start of `pInfo`->buffer.
Addresses in the range $[`bufferBaseAddress`, `bufferBaseAddress`
{plus} [VkBufferCreateInfo](VkBufferCreateInfo.md)::`size`)$ can be used to access the
memory bound to this buffer on the device.

A value of zero is reserved as a "`null`" pointer and must not be returned
as a valid buffer device address.

If the buffer was created with a non-zero value of
[VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md)::`opaqueCaptureAddress` or
[VkBufferDeviceAddressCreateInfoEXT](VkBufferDeviceAddressCreateInfoEXT.md)::`deviceAddress`,
the return value will be the same address that was returned at capture time.

The returned address must satisfy alignment requirements if certain
conditions are met, outlined below.
The required alignment must be observed for either the returned address of
the buffer, or, if the buffer was created without
`VK_BUFFER_CREATE_SPARSE_BINDING_BIT`, the returned address of the
buffer minus [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md)::`memoryOffset` or equivalent
[vkBindBufferMemory](vkBindBufferMemory.md) offset.
The required alignment is the maximum of the following values:

  * The value of `VkMemoryRequirements`::`alignment` queried via
    `vkGetBufferMemoryRequirements` for `pInfo`->buffer
  * [`minStorageBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minStorageBufferOffsetAlignment)
    if `pInfo`->buffer was created with
`VK_BUFFER_USAGE_2_STORAGE_BUFFER_BIT`
  * [`minUniformBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minUniformBufferOffsetAlignment)
    if `pInfo`->buffer was created with
`VK_BUFFER_USAGE_2_UNIFORM_BUFFER_BIT`
  * [`minTexelBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minTexelBufferOffsetAlignment)
    if `pInfo`->buffer was created with
`VK_BUFFER_USAGE_2_STORAGE_TEXEL_BUFFER_BIT` or `VK_BUFFER_USAGE_2_UNIFORM_TEXEL_BUFFER_BIT`
  * [`resourceHeapAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-resourceHeapAlignment) if
    `pInfo`->buffer was created with
    `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT`
  * [`samplerHeapAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-samplerHeapAlignment) if
    `pInfo`->buffer was created with
    `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT`
  * [`descriptorBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-descriptorBufferOffsetAlignment)
    if `pInfo`->buffer was created with
    `VK_BUFFER_USAGE_2_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT` or
    `VK_BUFFER_USAGE_2_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`
  * [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    if `pInfo`->buffer was created without
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT` and the bound
    `VkDeviceMemory` was created with specified non-zero alignment of
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
  * [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    if `pInfo`->buffer was created with
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`, and the buffer was created
    with non-zero
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
  * 256, if `pInfo`->buffer was created with
    `VK_BUFFER_USAGE_2_ACCELERATION_STRUCTURE_STORAGE_BIT_KHR`, and
    ``VK_KHR_device_address_commands`` is supported

If multiple `VkBuffer` objects are bound to overlapping ranges of
`VkDeviceMemory`, implementations may return address ranges which
overlap.
In this case, it is ambiguous which `VkBuffer` is associated with any
given device address.
For purposes of valid usage, if multiple `VkBuffer` objects can be
attributed to a device address, a `VkBuffer` is selected such that valid
usage passes, if it exists.

### Valid Usage
  * 
    The [`bufferDeviceAddress`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddress) feature
    or the [[VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md)::`bufferDeviceAddress`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressEXT)
    feature
    must be enabled, and at least one of the following conditions must be
    met
    * `buffer` is sparse
    * `buffer` is bound completely and contiguously to a single
     `VkDeviceMemory` object
    * `buffer` was created with the
     `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` flag and the
     [[VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md)::`bufferDeviceAddress`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressEXT)
     feature is enabled on the device
  * 
    If `device` was created with multiple physical devices, then the
    [`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDevice)
    or [[VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md)::`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDeviceEXT)
    feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkBufferDeviceAddressInfo` structure

## See Also

reflink:VK_EXT_buffer_device_address, reflink:VK_KHR_buffer_device_address, reflink:VK_VERSION_1_2, `VkBufferDeviceAddressInfo`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetBufferDeviceAddress).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md), [VkBufferDeviceAddressCreateInfoEXT](VkBufferDeviceAddressCreateInfoEXT.md), [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md), [VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md), [vkBindBufferMemory](vkBindBufferMemory.md).
