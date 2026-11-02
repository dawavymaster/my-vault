---
title: "VkMicromapBuildSizesInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkMicromapBuildSizesInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMicromapBuildSizesInfoEXT - Structure specifying build sizes for a micromap

## C Specification

The `VkMicromapBuildSizesInfoEXT` structure describes the required build
sizes for a micromap and scratch buffers and is defined as:

```c
typedef struct VkMicromapBuildSizesInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceSize       micromapSize;
    VkDeviceSize       buildScratchSize;
    VkBool32           discardable;
} VkMicromapBuildSizesInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `micromapSize` is the size in bytes required in a
    `VkMicromapEXT` for a build or update operation.
  * `buildScratchSize` is the size in bytes required in a scratch buffer
    for a build operation.
  * `discardable` indicates whether or not the micromap object may be
    destroyed after an acceleration structure build or update.
    A false value means that acceleration structures built with this
    micromap may contain references to the data contained therein, and the
    application must not destroy the micromap until ray traversal has
    concluded.
    A true value means that the information in the micromap will be copied
    by value into the acceleration structure, and the micromap can be
    destroyed after the acceleration structure build concludes.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MICROMAP_BUILD_SIZES_INFO_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_opacity_micromap, `VkBool32`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMicromapBuildSizesInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md).
