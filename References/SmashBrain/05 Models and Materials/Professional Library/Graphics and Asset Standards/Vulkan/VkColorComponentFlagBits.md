---
title: "VkColorComponentFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkColorComponentFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkColorComponentFlagBits - Bitmask controlling which components are written to the framebuffer

## C Specification

Bits which can be set in
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`colorWriteMask`, determining
whether the final color values $R, G, B$ and $A$ are written to the
framebuffer attachment, are:

```c
typedef enum VkColorComponentFlagBits {
    VK_COLOR_COMPONENT_R_BIT = 0x00000001,
    VK_COLOR_COMPONENT_G_BIT = 0x00000002,
    VK_COLOR_COMPONENT_B_BIT = 0x00000004,
    VK_COLOR_COMPONENT_A_BIT = 0x00000008,
} VkColorComponentFlagBits;
```

## Description

  * `VK_COLOR_COMPONENT_R_BIT` specifies that the $R$ value is
    written to the color attachment for the appropriate sample.
    Otherwise, the value in memory is unmodified.
  * `VK_COLOR_COMPONENT_G_BIT` specifies that the $G$ value is
    written to the color attachment for the appropriate sample.
    Otherwise, the value in memory is unmodified.
  * `VK_COLOR_COMPONENT_B_BIT` specifies that the $B$ value is
    written to the color attachment for the appropriate sample.
    Otherwise, the value in memory is unmodified.
  * `VK_COLOR_COMPONENT_A_BIT` specifies that the $A$ value is
    written to the color attachment for the appropriate sample.
    Otherwise, the value in memory is unmodified.

The color write mask operation is applied regardless of whether blending is
enabled.

The color write mask operation is applied only if
[Color Write Enable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-color-write-enable) is enabled for the
respective attachment.
Otherwise the color write mask is ignored and writes to all components of
the attachment are disabled.

## See Also

reflink:VK_VERSION_1_0, tlink:VkColorComponentFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkColorComponentFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md).
