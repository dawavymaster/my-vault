---
title: "vkCopyAccelerationStructureToMemoryKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCopyAccelerationStructureToMemoryKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCopyAccelerationStructureToMemoryKHR - Serialize an acceleration structure on the host

## C Specification

To copy an acceleration structure to host accessible memory, call:

WARNING: This functionality is superseded by vkCmdCopyAccelerationStructureToMemoryKHR. See Legacy Functionality for more information.

```c
VkResult vkCopyAccelerationStructureToMemoryKHR(
    VkDevice                                    device,
    VkDeferredOperationKHR                      deferredOperation,
    const VkCopyAccelerationStructureToMemoryInfoKHR* pInfo);
```

## Parameters

  * `device` is the device which owns `pInfo`->src.
  * `deferredOperation` is an optional `VkDeferredOperationKHR` to
    [request deferral](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#deferred-host-operations-requesting) for this
    command.
  * `pInfo` is a pointer to a
    `VkCopyAccelerationStructureToMemoryInfoKHR` structure defining the
    copy operation.

## Description

This command fulfills the same task as
[vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md) but is executed by the host.

This command produces the same results as
[vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md), but writes its result
directly to a host pointer, and is executed on the host rather than the
device.
The output may not necessarily be bit-for-bit identical, but it can be
equally used by either [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md) or
[vkCopyMemoryToAccelerationStructureKHR](vkCopyMemoryToAccelerationStructureKHR.md).

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructureHostCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructureHostCommands)
    feature must be enabled

  * 
    Any previous deferred operation that was associated with
    `deferredOperation` must be complete
  * 
    `pInfo`->src must be bound to host-visible device memory
  * 
    `pInfo`->dst.hostAddress must be a valid host pointer
  * 
    `pInfo`->dst.hostAddress must be aligned to 16 bytes
  * 
    `pInfo`->src must not be bound to memory that was allocated with
    multiple instances
  * 
    `pInfo`->src must have been created with
    [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `deferredOperation` is not dlink:VK_NULL_HANDLE, `deferredOperation` must be a valid `VkDeferredOperationKHR` handle
*  `pInfo` must be a valid pointer to a valid `VkCopyAccelerationStructureToMemoryInfoKHR` structure
*  If `deferredOperation` is a valid handle, it must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_OPERATION_DEFERRED_KHR`
* `VK_OPERATION_NOT_DEFERRED_KHR`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_acceleration_structure, `VkCopyAccelerationStructureToMemoryInfoKHR`, `VkDeferredOperationKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCopyAccelerationStructureToMemoryKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkResult](VkResult.md), [vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkCopyMemoryToAccelerationStructureKHR](vkCopyMemoryToAccelerationStructureKHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md).
