---
title: "VkDebugMarkerObjectNameInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugMarkerObjectNameInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugMarkerObjectNameInfoEXT - Specify parameters of a name to give to an object

## C Specification

The `VkDebugMarkerObjectNameInfoEXT` structure is defined as:

```c
typedef struct VkDebugMarkerObjectNameInfoEXT {
    VkStructureType               sType;
    const void*                   pNext;
    VkDebugReportObjectTypeEXT    objectType;
    uint64_t                      object;
    const char*                   pObjectName;
} VkDebugMarkerObjectNameInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `objectType` is a `VkDebugReportObjectTypeEXT` specifying the
    type of the object to be named.
  * `object` is the object to be named.
  * `pObjectName` is a null-terminated UTF-8 string specifying the name
    to apply to `object`.

## Description

Applications may change the name associated with an object simply by
calling `vkDebugMarkerSetObjectNameEXT` again with a new string.
To remove a previously set name, `pObjectName` should be an empty
string.

### Valid Usage
  * 
    `objectType` must not be
    `VK_DEBUG_REPORT_OBJECT_TYPE_UNKNOWN_EXT`
  * 
    `object` must not be dlink:VK_NULL_HANDLE
  * 
    `object` must be a Vulkan object of the type associated with
    `objectType` as defined in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debug-report-object-types](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debug-report-object-types)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEBUG_MARKER_OBJECT_NAME_INFO_EXT`
*  `pNext` must be `NULL`
*  `objectType` must be a valid `VkDebugReportObjectTypeEXT` value
*  `pObjectName` must be a null-terminated UTF-8 string

### {externsynctitle}
* {externsyncprefix} `object` must be externally synchronized

## See Also

reflink:VK_EXT_debug_marker, `VkDebugReportObjectTypeEXT`, [VkStructureType](VkStructureType.md), `vkDebugMarkerSetObjectNameEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugMarkerObjectNameInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
