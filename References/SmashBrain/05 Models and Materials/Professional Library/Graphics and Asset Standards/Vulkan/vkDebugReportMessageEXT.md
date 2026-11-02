---
title: "vkDebugReportMessageEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkDebugReportMessageEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDebugReportMessageEXT - Inject a message into a debug stream

## C Specification

To inject its own messages into the debug stream, call:

```c
void vkDebugReportMessageEXT(
    VkInstance                                  instance,
    VkDebugReportFlagsEXT                       flags,
    VkDebugReportObjectTypeEXT                  objectType,
    uint64_t                                    object,
    size_t                                      location,
    int32_t                                     messageCode,
    const char*                                 pLayerPrefix,
    const char*                                 pMessage);
```

## Parameters

  * `instance` is the debug stream's `VkInstance`.
  * `flags` specifies the [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md) classification
    of this event/message.
  * `objectType` is a `VkDebugReportObjectTypeEXT` specifying the
    type of object being used or created at the time the event was
    triggered.
  * `object` is the object where the issue was detected.
    `object` can be dlink:VK_NULL_HANDLE if there is no object
    associated with the event.
  * `location` is an application-defined value.
  * `messageCode` is an application-defined value.
  * `pLayerPrefix` is the abbreviation of the component making this
    event/message.
  * `pMessage` is a null-terminated UTF-8 string detailing the trigger
    conditions.

## Description

The call will propagate through the layers and generate callback(s) as
indicated by the message's flags.
The parameters are passed on to the callback in addition to the
`pUserData` value that was defined at the time the callback was
registered.

### Valid Usage
  * 
    `object` must be a Vulkan object or dlink:VK_NULL_HANDLE
  * 
    If `objectType` is not `VK_DEBUG_REPORT_OBJECT_TYPE_UNKNOWN_EXT`
    and `object` is not dlink:VK_NULL_HANDLE, `object` must be a
    Vulkan object of the corresponding type associated with `objectType`
    as defined in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debug-report-object-types](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debug-report-object-types)

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `flags` must be a valid combination of [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md) values
*  `objectType` must be a valid `VkDebugReportObjectTypeEXT` value
*  `pLayerPrefix` must be a null-terminated UTF-8 string
*  `pMessage` must be a null-terminated UTF-8 string

## See Also

reflink:VK_EXT_debug_report, tlink:VkDebugReportFlagsEXT, `VkDebugReportObjectTypeEXT`, `VkInstance`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDebugReportMessageEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md).
