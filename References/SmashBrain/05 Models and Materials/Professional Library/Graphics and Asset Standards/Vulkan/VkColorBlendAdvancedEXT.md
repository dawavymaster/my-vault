---
title: "VkColorBlendAdvancedEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkColorBlendAdvancedEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkColorBlendAdvancedEXT - Structure specifying the advanced blend operation parameters for an attachment

## C Specification

The `VkColorBlendAdvancedEXT` structure is defined as:

```c
typedef struct VkColorBlendAdvancedEXT {
    VkBlendOp            advancedBlendOp;
    VkBool32             srcPremultiplied;
    VkBool32             dstPremultiplied;
    VkBlendOverlapEXT    blendOverlap;
    VkBool32             clampResults;
} VkColorBlendAdvancedEXT;
```

## Members

  * `advancedBlendOp` selects which blend operation is used to calculate
    the RGB values to write to the color attachment.
  * `srcPremultiplied` specifies whether the source color of the blend
    operation is treated as premultiplied.
  * `dstPremultiplied` specifies whether the destination color of the
    blend operation is treated as premultiplied.
  * `blendOverlap` is a [VkBlendOverlapEXT](VkBlendOverlapEXT.md) value specifying how the
    source and destination sample's coverage is correlated.
  * `clampResults` specifies that results must be clamped to the [0,1]
    range before writing to the attachment, which is useful when the
    attachment format is not normalized fixed-point.

## Description

### Valid Usage
  * 
    If the [non-premultiplied
    source color](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-advancedBlendNonPremultipliedSrcColor) property is not supported, `srcPremultiplied` must
    be `VK_TRUE`
  * 
    If the [non-premultiplied
    destination color](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-advancedBlendNonPremultipliedDstColor) property is not supported, `dstPremultiplied`
    must be `VK_TRUE`
  * 
    If the [correlated overlap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-advancedBlendCorrelatedOverlap)
    property is not supported, `blendOverlap` must be
    `VK_BLEND_OVERLAP_UNCORRELATED_EXT`

### Valid Usage (Implicit)
*  `advancedBlendOp` must be a valid [VkBlendOp](VkBlendOp.md) value
*  `blendOverlap` must be a valid [VkBlendOverlapEXT](VkBlendOverlapEXT.md) value

## See Also

reflink:VK_EXT_extended_dynamic_state3, reflink:VK_EXT_shader_object, [VkBlendOp](VkBlendOp.md), [VkBlendOverlapEXT](VkBlendOverlapEXT.md), `VkBool32`, [vkCmdSetColorBlendAdvancedEXT](vkCmdSetColorBlendAdvancedEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkColorBlendAdvancedEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlendOp](VkBlendOp.md), [VkBlendOverlapEXT](VkBlendOverlapEXT.md), [vkCmdSetColorBlendAdvancedEXT](vkCmdSetColorBlendAdvancedEXT.md).
