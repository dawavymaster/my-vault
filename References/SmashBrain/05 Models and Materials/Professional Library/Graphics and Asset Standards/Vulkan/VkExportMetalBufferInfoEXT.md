---
title: "VkExportMetalBufferInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkExportMetalBufferInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExportMetalBufferInfoEXT - Structure that identifies a VkDeviceMemory object and corresponding Metal MTLBuffer object

## C Specification

To export the Metal `MTLBuffer` object underlying a `VkDeviceMemory`
object, include a `VkExportMetalBufferInfoEXT` structure in the
`pNext` chain of the `pMetalObjectsInfo` parameter of a
`vkExportMetalObjectsEXT` call.

The `VkExportMetalBufferInfoEXT` structure is defined as:

```c
typedef struct VkExportMetalBufferInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceMemory     memory;
    MTLBuffer_id       mtlBuffer;
} VkExportMetalBufferInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `memory` is a `VkDeviceMemory`.
  * `mtlBuffer` is the Metal `id<MTLBuffer>` object underlying the
    `VkDeviceMemory` object in `memory`.
    The implementation will return the `MTLBuffer` in this member, or it
    will return `NULL` if no `MTLBuffer` could be found underlying the
    `VkDeviceMemory` object.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_METAL_BUFFER_INFO_EXT`
*  `memory` must be a valid `VkDeviceMemory` handle

### Structure Chaining
Extends the structure::
  * `VkExportMetalObjectsInfoEXT`

## See Also

reflink:VK_EXT_metal_objects, `VkDeviceMemory`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportMetalBufferInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
