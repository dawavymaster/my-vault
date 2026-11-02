---
title: "VkMicromapCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkMicromapCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMicromapCreateInfoEXT - Structure specifying the parameters of a newly created micromap object

## C Specification

The `VkMicromapCreateInfoEXT` structure is defined as:

```c
typedef struct VkMicromapCreateInfoEXT {
    VkStructureType             sType;
    const void*                 pNext;
    VkMicromapCreateFlagsEXT    createFlags;
    VkBuffer                    buffer;
    VkDeviceSize                offset;
    VkDeviceSize                size;
    VkMicromapTypeEXT           type;
    VkDeviceAddress             deviceAddress;
} VkMicromapCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `createFlags` is a bitmask of `VkMicromapCreateFlagBitsEXT`
    specifying additional creation parameters of the micromap.
  * `buffer` is the buffer on which the micromap will be stored.
  * `offset` is an offset in bytes from the base address of the buffer
    at which the micromap will be stored, and must be a multiple of `256`.
  * `size` is the size required for the micromap.
  * `type` is a `VkMicromapTypeEXT` value specifying the type of
    micromap that will be created.
  * `deviceAddress` is the device address requested for the micromap if
    the
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromapCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapCaptureReplayEXT)
    feature is being used.

## Description

If `deviceAddress` is zero, no specific address is requested.

If `deviceAddress` is not zero, `deviceAddress` must be an address
retrieved from an identically created micromap on the same implementation.
The micromap must also be placed on an identically created `buffer` and
at the same `offset`.

Applications should avoid creating micromaps with application-provided
addresses and implementation-provided addresses in the same process, to
reduce the likelihood of `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
errors.

**NOTE**
The expected usage for this is that a trace capture/replay tool will add the
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` flag and
`VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` to all buffers used as
storage for a micromap with
`VK_MICROMAP_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_EXT` included in
`createFlags`.
This also means that the tool will need to add
`VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` to memory allocations to allow
the `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` flag to be set where the
application may not have otherwise required it.
During capture the tool will save the queried opaque device addresses in the
trace.
During replay, the buffers will be created specifying the original address
so any address values stored in the trace data will remain valid.

Implementations are expected to separate such buffers in the GPU address
space so normal allocations will avoid using these addresses.
Applications and tools should avoid mixing application-provided and
implementation-provided addresses for buffers created with
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`, to avoid address
space allocation conflicts.

If the micromap will be the target of a build operation, the required size
for a micromap can be queried with [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md).

### Valid Usage
  * 
    If `deviceAddress` is not zero, `createFlags` must include
    `VK_MICROMAP_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_EXT`
  * 
    If `createFlags` includes
    `VK_MICROMAP_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_EXT`,
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromapCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapCaptureReplayEXT)
    must be `VK_TRUE`
  * 
    If `createFlags` includes
    `VK_MICROMAP_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_EXT` and
    `device` was created with multiple physical devices, the
    [`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDevice) feature must be enabled
  * 
    `buffer` must have been created with the
    `VK_BUFFER_USAGE_MICROMAP_STORAGE_BIT_EXT` usage flag set
  * 
    `buffer` must not have been created with
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    The sum of `offset` and `size` must be less than or equal to
    the size of `buffer`
  * 
    `offset` must be a multiple of `256` bytes

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MICROMAP_CREATE_INFO_EXT`
*  `pNext` must be `NULL`
*  If `createFlags` is not `0`, `createFlags` must be a valid combination of `VkMicromapCreateFlagBitsEXT` values
*  `buffer` must be a valid `VkBuffer` handle
*  `type` must be a valid `VkMicromapTypeEXT` value
*  If `deviceAddress` is not `0`, `deviceAddress` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_EXT_opacity_micromap, `VkBuffer`, `VkDeviceAddress`, `VkDeviceSize`, tlink:VkMicromapCreateFlagsEXT, `VkMicromapTypeEXT`, [VkStructureType](VkStructureType.md), [vkCreateMicromapEXT](vkCreateMicromapEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMicromapCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkStructureType](VkStructureType.md), [vkCreateMicromapEXT](vkCreateMicromapEXT.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md).
