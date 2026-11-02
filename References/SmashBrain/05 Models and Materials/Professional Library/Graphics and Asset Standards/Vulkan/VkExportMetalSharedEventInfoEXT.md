---
title: "VkExportMetalSharedEventInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkExportMetalSharedEventInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExportMetalSharedEventInfoEXT - Structure that identifies a VkSemaphore or VkEvent object and corresponding Metal MTLSharedEvent object

## C Specification

To export the Metal `MTLSharedEvent` object underlying a
[VkSemaphore](VkSemaphore.md) or [VkEvent](VkEvent.md) object, include a
`VkExportMetalSharedEventInfoEXT` structure in the `pNext` chain of
the `pMetalObjectsInfo` parameter of a `vkExportMetalObjectsEXT`
call.

The `VkExportMetalSharedEventInfoEXT` structure is defined as:

```c
typedef struct VkExportMetalSharedEventInfoEXT {
    VkStructureType      sType;
    const void*          pNext;
    VkSemaphore          semaphore;
    VkEvent              event;
    MTLSharedEvent_id    mtlSharedEvent;
} VkExportMetalSharedEventInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `semaphore` is dlink:VK_NULL_HANDLE or a [VkSemaphore](VkSemaphore.md).
  * `event` is dlink:VK_NULL_HANDLE or a [VkEvent](VkEvent.md).
  * `mtlSharedEvent` is the Metal `id<MTLSharedEvent>` object underlying
    the [VkSemaphore](VkSemaphore.md) or [VkEvent](VkEvent.md) object in `semaphore` or
    `event`, respectively.
    The implementation will return the `MTLSharedEvent` in this member,
    or it will return `NULL` if no `MTLSharedEvent` could be found
    underlying the [VkSemaphore](VkSemaphore.md) or [VkEvent](VkEvent.md) object.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_METAL_SHARED_EVENT_INFO_EXT`
*  If `semaphore` is not dlink:VK_NULL_HANDLE, `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `event` is not dlink:VK_NULL_HANDLE, `event` must be a valid [VkEvent](VkEvent.md) handle
*  Both of `event`, and `semaphore` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structure::
  * `VkExportMetalObjectsInfoEXT`

## See Also

reflink:VK_EXT_metal_objects, [VkEvent](VkEvent.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportMetalSharedEventInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkEvent](VkEvent.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md).
