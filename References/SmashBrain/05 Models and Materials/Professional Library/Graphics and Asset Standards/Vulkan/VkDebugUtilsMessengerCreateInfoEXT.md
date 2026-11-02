---
title: "VkDebugUtilsMessengerCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugUtilsMessengerCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugUtilsMessengerCreateInfoEXT - Structure specifying parameters of a newly created debug messenger

## C Specification

The definition of `VkDebugUtilsMessengerCreateInfoEXT` is:

```c
typedef struct VkDebugUtilsMessengerCreateInfoEXT {
    VkStructureType                         sType;
    const void*                             pNext;
    VkDebugUtilsMessengerCreateFlagsEXT     flags;
    VkDebugUtilsMessageSeverityFlagsEXT     messageSeverity;
    VkDebugUtilsMessageTypeFlagsEXT         messageType;
    PFN_vkDebugUtilsMessengerCallbackEXT    pfnUserCallback;
    void*                                   pUserData;
} VkDebugUtilsMessengerCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is `0` and is reserved for future use.
  * `messageSeverity` is a bitmask of
    [VkDebugUtilsMessageSeverityFlagBitsEXT](VkDebugUtilsMessageSeverityFlagBitsEXT.md) specifying which severity
    of event(s) will cause this callback to be called.
  * `messageType` is a bitmask of
    `VkDebugUtilsMessageTypeFlagBitsEXT` specifying which type of
    event(s) will cause this callback to be called.
  * `pfnUserCallback` is the application callback function to call.
  * `pUserData` is `NULL` or an application-defined user data pointer to
    be passed to the callback.

## Description

For each `VkDebugUtilsMessengerEXT` that is created the
`VkDebugUtilsMessengerCreateInfoEXT`::`messageSeverity` and
`VkDebugUtilsMessengerCreateInfoEXT`::`messageType` determine when
that `VkDebugUtilsMessengerCreateInfoEXT`::`pfnUserCallback` is
called.
The process to determine if the user's `pfnUserCallback` is triggered
when an event occurs is as follows:

  . The implementation will perform a bitwise AND of the event's
    [VkDebugUtilsMessageSeverityFlagBitsEXT](VkDebugUtilsMessageSeverityFlagBitsEXT.md) with the
    `messageSeverity` provided during creation of the
    `VkDebugUtilsMessengerEXT` object.
  .. If the value is 0, the message is skipped.
  . The implementation will perform a bitwise AND of the event's
    `VkDebugUtilsMessageTypeFlagBitsEXT` with the `messageType`
    provided during the creation of the `VkDebugUtilsMessengerEXT`
    object.
  .. If the value is 0, the message is skipped.
  . The callback will trigger a debug message for the current event.

The callback will come directly from the component that detected the event,
unless some other layer intercepts the calls for its own purposes (filter
them in a different way, log to a system error log, etc.).

An application can receive multiple callbacks if multiple
`VkDebugUtilsMessengerEXT` objects are created.
A callback will always be executed in the same thread as the originating
Vulkan call.

A callback can be called from multiple threads simultaneously (if the
application is making Vulkan calls from multiple threads).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEBUG_UTILS_MESSENGER_CREATE_INFO_EXT`
*  `flags` must be `0`
*  `messageSeverity` must be a valid combination of [VkDebugUtilsMessageSeverityFlagBitsEXT](VkDebugUtilsMessageSeverityFlagBitsEXT.md) values
*  `messageType` must be a valid combination of `VkDebugUtilsMessageTypeFlagBitsEXT` values
*  `pfnUserCallback` must be a valid tlink:PFN_vkDebugUtilsMessengerCallbackEXT value

### Structure Chaining
Extends the structure::
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)

## See Also

tlink:PFN_vkDebugUtilsMessengerCallbackEXT, reflink:VK_EXT_debug_utils, tlink:VkDebugUtilsMessageSeverityFlagsEXT, tlink:VkDebugUtilsMessageTypeFlagsEXT, tlink:VkDebugUtilsMessengerCreateFlagsEXT, [VkStructureType](VkStructureType.md), [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugUtilsMessengerCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugUtilsMessageSeverityFlagBitsEXT](VkDebugUtilsMessageSeverityFlagBitsEXT.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md).
