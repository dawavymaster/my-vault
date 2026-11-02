---
title: "VkDebugUtilsObjectTagInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugUtilsObjectTagInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugUtilsObjectTagInfoEXT - Specify parameters of a tag to attach to an object

## C Specification

The `VkDebugUtilsObjectTagInfoEXT` structure is defined as:

```c
typedef struct VkDebugUtilsObjectTagInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkObjectType       objectType;
    uint64_t           objectHandle;
    uint64_t           tagName;
    size_t             tagSize;
    const void*        pTag;
} VkDebugUtilsObjectTagInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `objectType` is a `VkObjectType` specifying the type of the
    object to be tagged.
  * `objectHandle` is the object to be tagged.
  * `tagName` is a numerical identifier of the tag.
  * `tagSize` is the number of bytes of data to attach to the object.
  * `pTag` is a pointer to an array of `tagSize` bytes containing
    the data to be associated with the object.

## Description

The `tagName` parameter gives a name or identifier to the type of data
being tagged.
This can be used by debugging layers to easily filter for only data that can
be used by that implementation.

### Valid Usage
  * 
    `objectType` must not be `VK_OBJECT_TYPE_UNKNOWN`
  * 
    `objectHandle` must be a valid Vulkan handle of the type associated
    with `objectType` as defined in the [`VkObjectType` and Vulkan Handle Relationship](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-object-types) table

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEBUG_UTILS_OBJECT_TAG_INFO_EXT`
*  `pNext` must be `NULL`
*  `objectType` must be a valid `VkObjectType` value
*  `pTag` must be a valid pointer to an array of `tagSize` bytes
*  `tagSize` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `objectHandle` must be externally synchronized

## See Also

reflink:VK_EXT_debug_utils, `VkObjectType`, [VkStructureType](VkStructureType.md), `vkSetDebugUtilsObjectTagEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugUtilsObjectTagInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
