---
title: "VkDeviceDeviceMemoryReportCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceDeviceMemoryReportCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceDeviceMemoryReportCreateInfoEXT - Register device memory report callbacks for a Vulkan device

## C Specification

To register callbacks for underlying device memory events of type
`VkDeviceMemoryReportEventTypeEXT`, add one or multiple
`VkDeviceDeviceMemoryReportCreateInfoEXT` structures to the `pNext`
chain of the [VkDeviceCreateInfo](VkDeviceCreateInfo.md) structure.

```c
typedef struct VkDeviceDeviceMemoryReportCreateInfoEXT {
    VkStructureType                        sType;
    const void*                            pNext;
    VkDeviceMemoryReportFlagsEXT           flags;
    PFN_vkDeviceMemoryReportCallbackEXT    pfnUserCallback;
    void*                                  pUserData;
} VkDeviceDeviceMemoryReportCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is 0 and reserved for future use.
  * `pfnUserCallback` is the application callback function to call.
  * `pUserData` is `NULL` or an application-defined user data pointer to
    be passed to the callback.

## Description

The callback may be called from multiple threads simultaneously.

The callback must be called only once by the implementation when a
`VkDeviceMemoryReportEventTypeEXT` event occurs.

**NOTE**
The callback could be called from a background thread other than the thread
calling the Vulkan commands.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_DEVICE_MEMORY_REPORT_CREATE_INFO_EXT`
*  `flags` must be `0`
*  `pfnUserCallback` must be a valid tlink:PFN_vkDeviceMemoryReportCallbackEXT value

### Structure Chaining
Extends the structure::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)

## See Also

tlink:PFN_vkDeviceMemoryReportCallbackEXT, reflink:VK_EXT_device_memory_report, tlink:VkDeviceMemoryReportFlagsEXT, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceDeviceMemoryReportCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkStructureType](VkStructureType.md).
