---
title: "VkDebugReportCallbackCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugReportCallbackCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugReportCallbackCreateInfoEXT - Structure specifying parameters of a newly created debug report callback

## C Specification

The definition of `VkDebugReportCallbackCreateInfoEXT` is:

```c
typedef struct VkDebugReportCallbackCreateInfoEXT {
    VkStructureType                 sType;
    const void*                     pNext;
    VkDebugReportFlagsEXT           flags;
    PFN_vkDebugReportCallbackEXT    pfnCallback;
    void*                           pUserData;
} VkDebugReportCallbackCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md) specifying
    which event(s) will cause this callback to be called.
  * `pfnCallback` is the application callback function to call.
  * `pUserData` is `NULL` or an application-defined user data pointer to
    be passed to the callback.

## Description

For each `VkDebugReportCallbackEXT` that is created the
`VkDebugReportCallbackCreateInfoEXT`::`flags` determine when that
`VkDebugReportCallbackCreateInfoEXT`::`pfnCallback` is called.
When an event happens, the implementation will do a bitwise AND of the
event's [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md) flags to each
`VkDebugReportCallbackEXT` object's flags.
For each non-zero result the corresponding callback will be called.
The callback will come directly from the component that detected the event,
unless some other layer intercepts the calls for its own purposes (filter
them in a different way, log to a system error log, etc.).

An application may receive multiple callbacks if multiple
`VkDebugReportCallbackEXT` objects were created.
A callback will always be executed in the same thread as the originating
Vulkan call.

A callback may be called from multiple threads simultaneously (if the
application is making Vulkan calls from multiple threads).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEBUG_REPORT_CALLBACK_CREATE_INFO_EXT`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md) values
*  `pfnCallback` must be a valid tlink:PFN_vkDebugReportCallbackEXT value

### Structure Chaining
Extends the structure::
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)

## See Also

tlink:PFN_vkDebugReportCallbackEXT, reflink:VK_EXT_debug_report, tlink:VkDebugReportFlagsEXT, [VkStructureType](VkStructureType.md), [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugReportCallbackCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md).
