---
title: "VkImportMetalSharedEventInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportMetalSharedEventInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportMetalSharedEventInfoEXT - Structure that identifies a VkSemaphore or VkEvent object and corresponding Metal Shared Event object to use.

## C Specification

To import a Metal `id<MTLSharedEvent>` object to underlie a
[VkSemaphore](VkSemaphore.md) or [VkEvent](VkEvent.md) object, include a
`VkImportMetalSharedEventInfoEXT` structure in the `pNext` chain of
the `VkSemaphoreCreateInfo` or `VkEventCreateInfo` structure in a
[vkCreateSemaphore](vkCreateSemaphore.md) or [vkCreateEvent](vkCreateEvent.md) command, respectively.

The `VkImportMetalSharedEventInfoEXT` structure is defined as:

```c
typedef struct VkImportMetalSharedEventInfoEXT {
    VkStructureType      sType;
    const void*          pNext;
    MTLSharedEvent_id    mtlSharedEvent;
} VkImportMetalSharedEventInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `mtlSharedEvent` is the Metal `id<MTLSharedEvent>` object that is to
    underlie the [VkSemaphore](VkSemaphore.md) or [VkEvent](VkEvent.md).

## Description

If the `pNext` chain of the `VkSemaphoreCreateInfo` structure
includes both `VkImportMetalSharedEventInfoEXT` and
[VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md), the `signaledValue` property of the
imported `id<MTLSharedEvent>` object will be set to
[VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md)::`initialValue`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_METAL_SHARED_EVENT_INFO_EXT`

### Structure Chaining
Extends the structures::
  * `VkEventCreateInfo`
  * `VkSemaphoreCreateInfo`

## See Also

reflink:VK_EXT_metal_objects, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportMetalSharedEventInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkEvent](VkEvent.md), [VkSemaphore](VkSemaphore.md), [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateEvent](vkCreateEvent.md), [vkCreateSemaphore](vkCreateSemaphore.md).
