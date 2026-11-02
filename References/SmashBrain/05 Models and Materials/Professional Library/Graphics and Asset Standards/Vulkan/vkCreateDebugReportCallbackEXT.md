---
title: "vkCreateDebugReportCallbackEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkCreateDebugReportCallbackEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateDebugReportCallbackEXT - Create a debug report callback object

## C Specification

Debug report callbacks give more detailed feedback on the application's use
of Vulkan when events of interest occur.

To register a debug report callback, an application uses
`vkCreateDebugReportCallbackEXT`.

```c
VkResult vkCreateDebugReportCallbackEXT(
    VkInstance                                  instance,
    const VkDebugReportCallbackCreateInfoEXT*   pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkDebugReportCallbackEXT*                   pCallback);
```

## Parameters

  * `instance` is the instance the callback will be logged on.
  * `pCreateInfo` is a pointer to a
    [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md) structure defining the
    conditions under which this callback will be called.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pCallback` is a pointer to a `VkDebugReportCallbackEXT` handle
    in which the created object is returned.

## Description

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pCallback` must be a valid pointer to a `VkDebugReportCallbackEXT` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_debug_report, [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), `VkDebugReportCallbackEXT`, `VkInstance`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateDebugReportCallbackEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), [VkResult](VkResult.md).
