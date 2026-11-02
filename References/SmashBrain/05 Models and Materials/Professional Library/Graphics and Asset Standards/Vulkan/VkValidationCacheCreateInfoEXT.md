---
title: "VkValidationCacheCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkValidationCacheCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkValidationCacheCreateInfoEXT - Structure specifying parameters of a newly created validation cache

## C Specification

The `VkValidationCacheCreateInfoEXT` structure is defined as:

```c
typedef struct VkValidationCacheCreateInfoEXT {
    VkStructureType                    sType;
    const void*                        pNext;
    VkValidationCacheCreateFlagsEXT    flags;
    size_t                             initialDataSize;
    const void*                        pInitialData;
} VkValidationCacheCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `initialDataSize` is the number of bytes in `pInitialData`.
    If `initialDataSize` is zero, the validation cache will initially be
    empty.
  * `pInitialData` is a pointer to previously retrieved validation cache
    data.
    If the validation cache data is incompatible (as defined below) with the
    device, the validation cache will be initially empty.
    If `initialDataSize` is zero, `pInitialData` is ignored.

## Description

### Valid Usage
  * 
    If `initialDataSize` is not `0`, it must be equal to the size of
    `pInitialData`, as returned by [vkGetValidationCacheDataEXT](vkGetValidationCacheDataEXT.md)
    when `pInitialData` was originally retrieved
  * 
    If `initialDataSize` is not `0`, `pInitialData` must have been
    retrieved from a previous call to [vkGetValidationCacheDataEXT](vkGetValidationCacheDataEXT.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VALIDATION_CACHE_CREATE_INFO_EXT`
*  `pNext` must be `NULL`
*  `flags` must be `0`
*  If `initialDataSize` is not `0`, `pInitialData` must be a valid pointer to an array of `initialDataSize` bytes

## See Also

reflink:VK_EXT_validation_cache, [VkStructureType](VkStructureType.md), tlink:VkValidationCacheCreateFlagsEXT, [vkCreateValidationCacheEXT](vkCreateValidationCacheEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkValidationCacheCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkCreateValidationCacheEXT](vkCreateValidationCacheEXT.md), [vkGetValidationCacheDataEXT](vkGetValidationCacheDataEXT.md).
