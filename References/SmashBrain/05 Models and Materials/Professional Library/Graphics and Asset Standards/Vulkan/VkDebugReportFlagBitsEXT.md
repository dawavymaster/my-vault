---
title: "VkDebugReportFlagBitsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugReportFlagBitsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugReportFlagBitsEXT - Bitmask specifying events which cause a debug report callback

## C Specification

Bits which can be set in
[VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md)::`flags`, specifying events
which cause a debug report, are:

```c
typedef enum VkDebugReportFlagBitsEXT {
    VK_DEBUG_REPORT_INFORMATION_BIT_EXT = 0x00000001,
    VK_DEBUG_REPORT_WARNING_BIT_EXT = 0x00000002,
    VK_DEBUG_REPORT_PERFORMANCE_WARNING_BIT_EXT = 0x00000004,
    VK_DEBUG_REPORT_ERROR_BIT_EXT = 0x00000008,
    VK_DEBUG_REPORT_DEBUG_BIT_EXT = 0x00000010,
} VkDebugReportFlagBitsEXT;
```

## Description

  * `VK_DEBUG_REPORT_ERROR_BIT_EXT` specifies that the application has
    violated a valid usage condition of the specification.
  * `VK_DEBUG_REPORT_WARNING_BIT_EXT` specifies use of Vulkan that may
    expose an application bug.
    Such cases may not be immediately harmful, such as a fragment shader
    outputting to a location with no attachment.
    Other cases may point to behavior that is almost certainly bad when
    unintended such as using an image whose memory has not been filled.
    In general if you see a warning but you know that the behavior is
    intended/desired, then simply ignore the warning.
  * `VK_DEBUG_REPORT_PERFORMANCE_WARNING_BIT_EXT` specifies a
    potentially non-optimal use of Vulkan, e.g. using
    [vkCmdClearColorImage](vkCmdClearColorImage.md) when setting
    [VkAttachmentDescription](VkAttachmentDescription.md)::`loadOp` to
    `VK_ATTACHMENT_LOAD_OP_CLEAR` would have worked.
  * `VK_DEBUG_REPORT_INFORMATION_BIT_EXT` specifies an informational
    message such as resource details that may be handy when debugging an
    application.
  * `VK_DEBUG_REPORT_DEBUG_BIT_EXT` specifies diagnostic information
    from the implementation and layers.

## See Also

reflink:VK_EXT_debug_report, tlink:VkDebugReportFlagsEXT

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugReportFlagBitsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), [vkCmdClearColorImage](vkCmdClearColorImage.md).
