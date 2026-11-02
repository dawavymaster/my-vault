---
title: "vkCreateAccelerationStructureKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkCreateAccelerationStructureKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateAccelerationStructureKHR - Create a new acceleration structure object

## C Specification

To create an acceleration structure using a buffer, call:

WARNING: This functionality is superseded by vkCreateAccelerationStructure2KHR. See Legacy Functionality for more information.

```c
VkResult vkCreateAccelerationStructureKHR(
    VkDevice                                    device,
    const VkAccelerationStructureCreateInfoKHR* pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkAccelerationStructureKHR*                 pAccelerationStructure);
```

## Parameters

  * `device` is the logical device that creates the acceleration
    structure object.
  * `pCreateInfo` is a pointer to a
    [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md) structure containing
    parameters affecting creation of the acceleration structure.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pAccelerationStructure` is a pointer to a
    `VkAccelerationStructureKHR` handle in which the resulting
    acceleration structure object is returned.

## Description

Similar to other objects in Vulkan, the acceleration structure creation
merely creates an object with a specific "`shape`".
The type and quantity of geometry that can be built into an acceleration
structure is determined by the parameters of
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md).

The acceleration structure data is stored in the object referred to by
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`buffer`.
Once memory has been bound to that buffer, it must be populated by
acceleration structure build or acceleration structure copy commands such as
[vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md),
[vkBuildAccelerationStructuresKHR](vkBuildAccelerationStructuresKHR.md),
[vkCmdCopyAccelerationStructureKHR](vkCmdCopyAccelerationStructureKHR.md), and
`vkCopyAccelerationStructureKHR`.

**NOTE**
The expected usage for a trace capture/replay tool is that it will serialize
and later deserialize the acceleration structure data using acceleration
structure copy commands.
During capture the tool will use
[vkCopyAccelerationStructureToMemoryKHR](vkCopyAccelerationStructureToMemoryKHR.md) or
[vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md) with a `mode` of
`VK_COPY_ACCELERATION_STRUCTURE_MODE_SERIALIZE_KHR`, and
[vkCopyMemoryToAccelerationStructureKHR](vkCopyMemoryToAccelerationStructureKHR.md) or
[vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md) with a `mode` of
`VK_COPY_ACCELERATION_STRUCTURE_MODE_DESERIALIZE_KHR` during replay.

**NOTE**
Memory does not need to be bound to the underlying buffer when
`vkCreateAccelerationStructureKHR` is called.

### Valid Usage

  * 
    The [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructure`
    feature must be enabled
  * 
    If [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`deviceAddress` is
    not zero, the [`accelerationStructureCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructureCaptureReplay) feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pAccelerationStructure` must be a valid pointer to a `VkAccelerationStructureKHR` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_acceleration_structure, [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), `VkAccelerationStructureKHR`, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateAccelerationStructureKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkResult](VkResult.md), [vkBuildAccelerationStructuresKHR](vkBuildAccelerationStructuresKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), [vkCmdCopyAccelerationStructureKHR](vkCmdCopyAccelerationStructureKHR.md), [vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkCopyAccelerationStructureToMemoryKHR](vkCopyAccelerationStructureToMemoryKHR.md), [vkCopyMemoryToAccelerationStructureKHR](vkCopyMemoryToAccelerationStructureKHR.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md).
