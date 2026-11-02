---
title: "VkD3D12FenceSubmitInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkD3D12FenceSubmitInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkD3D12FenceSubmitInfoKHR - Structure specifying values for Direct3D 12 fence-backed semaphores

## C Specification

To specify the values to use when waiting for and signaling semaphores whose
[current payload](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-importing) refers to a
Direct3D 12 fence, add a `VkD3D12FenceSubmitInfoKHR` structure to the
`pNext` chain of the [VkSubmitInfo](VkSubmitInfo.md) structure.
The `VkD3D12FenceSubmitInfoKHR` structure is defined as:

```c
typedef struct VkD3D12FenceSubmitInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           waitSemaphoreValuesCount;
    const uint64_t*    pWaitSemaphoreValues;
    uint32_t           signalSemaphoreValuesCount;
    const uint64_t*    pSignalSemaphoreValues;
} VkD3D12FenceSubmitInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `waitSemaphoreValuesCount` is the number of semaphore wait values
    specified in `pWaitSemaphoreValues`.
  * `pWaitSemaphoreValues` is a pointer to an array of
    `waitSemaphoreValuesCount` values for the corresponding semaphores
    in [VkSubmitInfo](VkSubmitInfo.md)::`pWaitSemaphores` to wait for.
  * `signalSemaphoreValuesCount` is the number of semaphore signal
    values specified in `pSignalSemaphoreValues`.
  * `pSignalSemaphoreValues` is a pointer to an array of
    `signalSemaphoreValuesCount` values for the corresponding semaphores
    in [VkSubmitInfo](VkSubmitInfo.md)::`pSignalSemaphores` to set when signaled.

## Description

If the semaphore in [VkSubmitInfo](VkSubmitInfo.md)::`pWaitSemaphores` or
[VkSubmitInfo](VkSubmitInfo.md)::`pSignalSemaphores` corresponding to an entry in
`pWaitSemaphoreValues` or `pSignalSemaphoreValues` respectively does
not currently have a [payload](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-payloads)
referring to a Direct3D 12 fence, the implementation must ignore the value
in the `pWaitSemaphoreValues` or `pSignalSemaphoreValues` entry.

**NOTE**
As the introduction of the external semaphore handle type
`VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_D3D12_FENCE_BIT` predates that of
timeline semaphores, support for importing semaphore payloads from external
handles of that type into semaphores created (implicitly or explicitly) with
a `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_BINARY` is preserved for
backwards compatibility.
However, applications should prefer importing such handle types into
semaphores created with a `VkSemaphoreType` of
`VK_SEMAPHORE_TYPE_TIMELINE`, and use the
[VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure instead of the
`VkD3D12FenceSubmitInfoKHR` structure to specify the values to use when
waiting for and signaling such semaphores.

### Valid Usage
  * 
    `waitSemaphoreValuesCount` must be the same value as
    [VkSubmitInfo](VkSubmitInfo.md)::`waitSemaphoreCount`, where this structure is in
    the `pNext` chain of a [VkSubmitInfo](VkSubmitInfo.md) structure
  * 
    `signalSemaphoreValuesCount` must be the same value as
    [VkSubmitInfo](VkSubmitInfo.md)::`signalSemaphoreCount`, where this structure is
    in the `pNext` chain of a [VkSubmitInfo](VkSubmitInfo.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_D3D12_FENCE_SUBMIT_INFO_KHR`
*  If `waitSemaphoreValuesCount` is not `0`, and `pWaitSemaphoreValues` is not `NULL`, `pWaitSemaphoreValues` must be a valid pointer to an array of `waitSemaphoreValuesCount` `uint64_t` values
*  If `signalSemaphoreValuesCount` is not `0`, and `pSignalSemaphoreValues` is not `NULL`, `pSignalSemaphoreValues` must be a valid pointer to an array of `signalSemaphoreValuesCount` `uint64_t` values

### Structure Chaining
Extends the structure::
  * [VkSubmitInfo](VkSubmitInfo.md)

## See Also

reflink:VK_KHR_external_semaphore_win32, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkD3D12FenceSubmitInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo](VkSubmitInfo.md), [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md).
