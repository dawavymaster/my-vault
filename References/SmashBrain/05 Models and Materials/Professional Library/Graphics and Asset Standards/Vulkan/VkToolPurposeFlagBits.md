---
title: "VkToolPurposeFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkToolPurposeFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkToolPurposeFlagBits - Bitmask specifying the purposes of an active tool

## C Specification

Bits which can be set in
[VkPhysicalDeviceToolProperties](VkPhysicalDeviceToolProperties.md)::`purposes`, specifying the
purposes of an active tool, are:

```c
typedef enum VkToolPurposeFlagBits {
    VK_TOOL_PURPOSE_VALIDATION_BIT = 0x00000001,
    VK_TOOL_PURPOSE_PROFILING_BIT = 0x00000002,
    VK_TOOL_PURPOSE_TRACING_BIT = 0x00000004,
    VK_TOOL_PURPOSE_ADDITIONAL_FEATURES_BIT = 0x00000008,
    VK_TOOL_PURPOSE_MODIFYING_FEATURES_BIT = 0x00000010,
  // Provided by VK_EXT_debug_report with VK_EXT_tooling_info, VK_EXT_debug_utils with VK_EXT_tooling_info
    VK_TOOL_PURPOSE_DEBUG_REPORTING_BIT_EXT = 0x00000020,
  // Provided by VK_EXT_debug_marker with VK_EXT_tooling_info, VK_EXT_debug_utils with VK_EXT_tooling_info
    VK_TOOL_PURPOSE_DEBUG_MARKERS_BIT_EXT = 0x00000040,
  // Provided by VK_EXT_tooling_info
    VK_TOOL_PURPOSE_VALIDATION_BIT_EXT = VK_TOOL_PURPOSE_VALIDATION_BIT,
  // Provided by VK_EXT_tooling_info
    VK_TOOL_PURPOSE_PROFILING_BIT_EXT = VK_TOOL_PURPOSE_PROFILING_BIT,
  // Provided by VK_EXT_tooling_info
    VK_TOOL_PURPOSE_TRACING_BIT_EXT = VK_TOOL_PURPOSE_TRACING_BIT,
  // Provided by VK_EXT_tooling_info
    VK_TOOL_PURPOSE_ADDITIONAL_FEATURES_BIT_EXT = VK_TOOL_PURPOSE_ADDITIONAL_FEATURES_BIT,
  // Provided by VK_EXT_tooling_info
    VK_TOOL_PURPOSE_MODIFYING_FEATURES_BIT_EXT = VK_TOOL_PURPOSE_MODIFYING_FEATURES_BIT,
} VkToolPurposeFlagBits;
```

```c
typedef VkToolPurposeFlagBits VkToolPurposeFlagBitsEXT;

```

## Description

  * `VK_TOOL_PURPOSE_VALIDATION_BIT` specifies that the tool provides
    validation of API usage.
  * `VK_TOOL_PURPOSE_PROFILING_BIT` specifies that the tool provides
    profiling of API usage.
  * `VK_TOOL_PURPOSE_TRACING_BIT` specifies that the tool is capturing
    data about the application's API usage, including anything from simple
    logging to capturing data for later replay.
  * `VK_TOOL_PURPOSE_ADDITIONAL_FEATURES_BIT` specifies that the tool
    provides additional API features/extensions on top of the underlying
    implementation.
  * `VK_TOOL_PURPOSE_MODIFYING_FEATURES_BIT` specifies that the tool
    modifies the API features/limits/extensions presented to the
    application.
  * `VK_TOOL_PURPOSE_DEBUG_REPORTING_BIT_EXT` specifies that the tool
    reports additional information to the application via callbacks
    specified by
    [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md)
    or
    [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md)
  * `VK_TOOL_PURPOSE_DEBUG_MARKERS_BIT_EXT` specifies that the tool
    consumes
    [debug markers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-debug-markers)
    or
    [object debug annotation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-object-debug-annotation),
    [queue labels](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-queue-labels), or
    [command buffer labels](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-command-buffer-labels)

## See Also

reflink:VK_EXT_tooling_info, reflink:VK_VERSION_1_3, tlink:VkToolPurposeFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkToolPurposeFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceToolProperties](VkPhysicalDeviceToolProperties.md), [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md), [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md).
