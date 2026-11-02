---
title: "vkMapMemory2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkMapMemory2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkMapMemory2 - Map a memory object into application address space

## C Specification

To retrieve a host virtual address pointer to a region of a mappable memory
object, call:

```c
VkResult vkMapMemory2(
    VkDevice                                    device,
    const VkMemoryMapInfo*                      pMemoryMapInfo,
    void**                                      ppData);
```

```c
VkResult vkMapMemory2KHR(
    VkDevice                                    device,
    const VkMemoryMapInfo*                      pMemoryMapInfo,
    void**                                      ppData);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `pMemoryMapInfo` is a pointer to a [VkMemoryMapInfo](VkMemoryMapInfo.md) structure
    describing parameters of the map.
  * `ppData` is a pointer to a `void *` variable in which is returned a
    host-accessible pointer to the beginning of the mapped range.
    This pointer minus [VkMemoryMapInfo](VkMemoryMapInfo.md)::`offset` must be aligned
    to at least [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minMemoryMapAlignment`.

## Description

This function behaves identically to [vkMapMemory](vkMapMemory.md) except that it gets
its parameters via an extensible structure pointer rather than directly as
function arguments.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pMemoryMapInfo` must be a valid pointer to a valid [VkMemoryMapInfo](VkMemoryMapInfo.md) structure
*  `ppData` must be a valid pointer to a pointer value

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_MEMORY_MAP_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_map_memory2, reflink:VK_VERSION_1_4, `VkDevice`, [VkMemoryMapInfo](VkMemoryMapInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkMapMemory2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryMapInfo](VkMemoryMapInfo.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkResult](VkResult.md), [vkMapMemory](vkMapMemory.md).
