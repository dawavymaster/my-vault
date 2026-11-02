---
title: "PFN_vkDebugReportCallbackEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# PFN_vkDebugReportCallbackEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
PFN_vkDebugReportCallbackEXT - Application-defined debug report callback function

## C Specification

The prototype for the
[VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md)::`pfnCallback` function
implemented by the application is:

```c
typedef VkBool32 (*PFN_vkDebugReportCallbackEXT)(
    VkDebugReportFlagsEXT                       flags,
    VkDebugReportObjectTypeEXT                  objectType,
    uint64_t                                    object,
    size_t                                      location,
    int32_t                                     messageCode,
    const char*                                 pLayerPrefix,
    const char*                                 pMessage,
    void*                                       pUserData);

```

## Parameters

  * `flags` specifies the [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md) that triggered
    this callback.
  * `objectType` is a `VkDebugReportObjectTypeEXT` value specifying
    the type of object being used or created at the time the event was
    triggered.
  * `object` is the object where the issue was detected.
    If `objectType` is `VK_DEBUG_REPORT_OBJECT_TYPE_UNKNOWN_EXT`,
    `object` is undefined:.
  * `location` is a component (layer, driver, loader) defined value
    specifying the _location_ of the trigger.
    This is an optional: value.
  * `messageCode` is a layer-defined value indicating what test
    triggered this callback.
  * `pLayerPrefix` is a null-terminated UTF-8 string that is an
    abbreviation of the name of the component making the callback.
    `pLayerPrefix` is only valid for the duration of the callback.
  * `pMessage` is a null-terminated UTF-8 string detailing the trigger
    conditions.
    `pMessage` is only valid for the duration of the callback.
  * `pUserData` is the application-defined user data pointer, equal to
    the value of [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md)::`pUserData`
    specified when the `VkDebugReportCallbackEXT` object was created.

## Description

The callback must not call [vkDestroyDebugReportCallbackEXT](vkDestroyDebugReportCallbackEXT.md).

The callback returns a `VkBool32`, which is interpreted in a
layer-specified manner.
The application should always return `VK_FALSE`.
The `VK_TRUE` value is reserved for use in layer development.

`object` must be a Vulkan object or dlink:VK_NULL_HANDLE.
If `objectType` is not `VK_DEBUG_REPORT_OBJECT_TYPE_UNKNOWN_EXT` and
`object` is not dlink:VK_NULL_HANDLE, `object` must be a Vulkan
object of the corresponding type associated with `objectType` as defined
in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debug-report-object-types](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debug-report-object-types).

## See Also

reflink:VK_EXT_debug_report, `VkBool32`, [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), tlink:VkDebugReportFlagsEXT, `VkDebugReportObjectTypeEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#PFN_vkDebugReportCallbackEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), [VkDebugReportFlagBitsEXT](VkDebugReportFlagBitsEXT.md), [vkDestroyDebugReportCallbackEXT](vkDestroyDebugReportCallbackEXT.md).
