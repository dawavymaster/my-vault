---
title: "VkExportMetalObjectCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkExportMetalObjectCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExportMetalObjectCreateInfoEXT - Structure that identifies the Metal objects that can be exported from Vulkan objects

## C Specification

To export Metal objects from Vulkan objects, the application must first
indicate the intention to do so during the creation of the Vulkan object, by
including one or more `VkExportMetalObjectCreateInfoEXT` structures in
the `pNext` chain of the [VkInstanceCreateInfo](VkInstanceCreateInfo.md),
[VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md),
[VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkBufferViewCreateInfo](VkBufferViewCreateInfo.md),
`VkSemaphoreCreateInfo`, or `VkEventCreateInfo`, in the
corresponding Vulkan object creation command.

The `VkExportMetalObjectCreateInfoEXT` structure is defined as:

```c
typedef struct VkExportMetalObjectCreateInfoEXT {
    VkStructureType                       sType;
    const void*                           pNext;
    VkExportMetalObjectTypeFlagBitsEXT    exportObjectType;
} VkExportMetalObjectCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `exportObjectType` is a `VkExportMetalObjectTypeFlagBitsEXT`
    indicating the type of Metal object that the application may request to
    be exported from the Vulkan object.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_METAL_OBJECT_CREATE_INFO_EXT`
*  If `exportObjectType` is not `0`, `exportObjectType` must be a valid `VkExportMetalObjectTypeFlagBitsEXT` value

### Structure Chaining
Extends the structures::
  * [VkBufferViewCreateInfo](VkBufferViewCreateInfo.md)
  * `VkEventCreateInfo`
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)
  * `VkSemaphoreCreateInfo`

## See Also

reflink:VK_EXT_metal_objects, `VkExportMetalObjectTypeFlagBitsEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportMetalObjectCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferViewCreateInfo](VkBufferViewCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).
