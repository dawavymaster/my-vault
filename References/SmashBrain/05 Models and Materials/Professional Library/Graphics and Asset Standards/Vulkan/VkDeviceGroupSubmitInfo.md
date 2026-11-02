---
title: "VkDeviceGroupSubmitInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupSubmitInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceGroupSubmitInfo - Structure indicating which physical devices execute semaphore operations and command buffers

## C Specification

If the `pNext` chain of [VkSubmitInfo](VkSubmitInfo.md) includes a
`VkDeviceGroupSubmitInfo` structure, then that structure includes device
indices and masks specifying which physical devices execute semaphore
operations and command buffers.

The `VkDeviceGroupSubmitInfo` structure is defined as:

```c
typedef struct VkDeviceGroupSubmitInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           waitSemaphoreCount;
    const uint32_t*    pWaitSemaphoreDeviceIndices;
    uint32_t           commandBufferCount;
    const uint32_t*    pCommandBufferDeviceMasks;
    uint32_t           signalSemaphoreCount;
    const uint32_t*    pSignalSemaphoreDeviceIndices;
} VkDeviceGroupSubmitInfo;
```

```c
typedef VkDeviceGroupSubmitInfo VkDeviceGroupSubmitInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `waitSemaphoreCount` is the number of elements in the
    `pWaitSemaphoreDeviceIndices` array.
  * `pWaitSemaphoreDeviceIndices` is a pointer to an array of
    `waitSemaphoreCount` device indices indicating which physical device
    executes the semaphore wait operation in the corresponding element of
    [VkSubmitInfo](VkSubmitInfo.md)::`pWaitSemaphores`.
  * `commandBufferCount` is the number of elements in the
    `pCommandBufferDeviceMasks` array.
  * `pCommandBufferDeviceMasks` is a pointer to an array of
    `commandBufferCount` device masks indicating which physical devices
    execute the command buffer in the corresponding element of
    [VkSubmitInfo](VkSubmitInfo.md)::`pCommandBuffers`.
    A physical device executes the command buffer if the corresponding bit
    is set in the mask.
  * `signalSemaphoreCount` is the number of elements in the
    `pSignalSemaphoreDeviceIndices` array.
  * `pSignalSemaphoreDeviceIndices` is a pointer to an array of
    `signalSemaphoreCount` device indices indicating which physical
    device executes the semaphore signal operation in the corresponding
    element of [VkSubmitInfo](VkSubmitInfo.md)::`pSignalSemaphores`.

## Description

If this structure is not present, semaphore operations and command buffers
execute on device index zero.

### Valid Usage
  * 
    `waitSemaphoreCount` must equal
    [VkSubmitInfo](VkSubmitInfo.md)::`waitSemaphoreCount`
  * 
    `commandBufferCount` must equal
    [VkSubmitInfo](VkSubmitInfo.md)::`commandBufferCount`
  * 
    `signalSemaphoreCount` must equal
    [VkSubmitInfo](VkSubmitInfo.md)::`signalSemaphoreCount`
  * 
    All elements of `pWaitSemaphoreDeviceIndices` and
    `pSignalSemaphoreDeviceIndices` must be valid device indices
  * 
    All elements of `pCommandBufferDeviceMasks` must be valid device
    masks

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_SUBMIT_INFO`
*  If `waitSemaphoreCount` is not `0`, `pWaitSemaphoreDeviceIndices` must be a valid pointer to an array of `waitSemaphoreCount` `uint32_t` values
*  If `commandBufferCount` is not `0`, `pCommandBufferDeviceMasks` must be a valid pointer to an array of `commandBufferCount` `uint32_t` values
*  If `signalSemaphoreCount` is not `0`, `pSignalSemaphoreDeviceIndices` must be a valid pointer to an array of `signalSemaphoreCount` `uint32_t` values

### Structure Chaining
Extends the structure::
  * [VkSubmitInfo](VkSubmitInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupSubmitInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo](VkSubmitInfo.md).
