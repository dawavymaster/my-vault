---
title: "vkGetAccelerationStructureDeviceAddressKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetAccelerationStructureDeviceAddressKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetAccelerationStructureDeviceAddressKHR - Query an address of an acceleration structure

## C Specification

To query the 64-bit device address for an acceleration structure, call:

```c
VkDeviceAddress vkGetAccelerationStructureDeviceAddressKHR(
    VkDevice                                    device,
    const VkAccelerationStructureDeviceAddressInfoKHR* pInfo);
```

## Parameters

  * `device` is the logical device that the acceleration structure was
    created on.
  * `pInfo` is a pointer to a
    `VkAccelerationStructureDeviceAddressInfoKHR` structure specifying
    the acceleration structure to retrieve an address for.

## Description

The 64-bit return value is an address of the acceleration structure, which
can be used for device and shader operations that involve acceleration
structures, such as
ray traversal and
acceleration structure building.

If the acceleration structure was created with
[vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md), the return value will be the same
address as `addressRange`.address.

If the acceleration structure was created with
[vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md) with a non-zero value of
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`deviceAddress`, the return
value will be the same address.

Otherwise, if the acceleration structure was created with a `type` of
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`, the returned address must
be consistent with the relative offset to other acceleration structures with
`type` `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR` allocated with
the same `VkBuffer`.
That is, the difference in returned addresses between the two must be the
same as the difference in offsets provided at acceleration structure
creation.

The returned address must be aligned to 256 bytes.

**NOTE**
For acceleration structures created with
[vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md), their device address may be
different from the buffer device address corresponding to the acceleration
structure's start offset in its storage buffer for acceleration structure
types other than `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructure)
    feature must be enabled
  * 
    If `device` was created with multiple physical devices, then the
    [`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDevice) feature must be enabled
  * 
    If the buffer on which `pInfo`->accelerationStructure was placed is
    non-sparse then it must be bound completely and contiguously to a
    single `VkDeviceMemory` object
  * 
    The buffer on which `pInfo`->accelerationStructure was placed must
    have been created with the
    `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` usage flag set

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkAccelerationStructureDeviceAddressInfoKHR` structure

## See Also

reflink:VK_KHR_acceleration_structure, `VkAccelerationStructureDeviceAddressInfoKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetAccelerationStructureDeviceAddressKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md).
