---
title: "VkColorBlendEquationEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkColorBlendEquationEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkColorBlendEquationEXT - Structure specifying the color blend factors and operations for an attachment

## C Specification

The `VkColorBlendEquationEXT` structure is defined as:

```c
typedef struct VkColorBlendEquationEXT {
    VkBlendFactor    srcColorBlendFactor;
    VkBlendFactor    dstColorBlendFactor;
    VkBlendOp        colorBlendOp;
    VkBlendFactor    srcAlphaBlendFactor;
    VkBlendFactor    dstAlphaBlendFactor;
    VkBlendOp        alphaBlendOp;
} VkColorBlendEquationEXT;
```

## Members

  * `srcColorBlendFactor` selects which blend factor is used to
    determine the source factors $(S~r~,S~g~,S~b~)$.
  * `dstColorBlendFactor` selects which blend factor is used to
    determine the destination factors $(D~r~,D~g~,D~b~)$.
  * `colorBlendOp` selects which blend operation is used to calculate
    the RGB values to write to the color attachment.
  * `srcAlphaBlendFactor` selects which blend factor is used to
    determine the source factor $S~a~$.
  * `dstAlphaBlendFactor` selects which blend factor is used to
    determine the destination factor $D~a~$.
  * `alphaBlendOp` selects which blend operation is used to calculate
    the alpha values to write to the color attachment.

## Description

### Valid Usage
  * 
    If the [`dualSrcBlend`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dualSrcBlend) feature is not
    enabled, `srcColorBlendFactor` must not be
    `VK_BLEND_FACTOR_SRC1_COLOR`,
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_COLOR`,
    `VK_BLEND_FACTOR_SRC1_ALPHA`, or
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_ALPHA`
  * 
    If the [`dualSrcBlend`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dualSrcBlend) feature is not
    enabled, `dstColorBlendFactor` must not be
    `VK_BLEND_FACTOR_SRC1_COLOR`,
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_COLOR`,
    `VK_BLEND_FACTOR_SRC1_ALPHA`, or
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_ALPHA`
  * 
    If the [`dualSrcBlend`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dualSrcBlend) feature is not
    enabled, `srcAlphaBlendFactor` must not be
    `VK_BLEND_FACTOR_SRC1_COLOR`,
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_COLOR`,
    `VK_BLEND_FACTOR_SRC1_ALPHA`, or
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_ALPHA`
  * 
    If the [`dualSrcBlend`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dualSrcBlend) feature is not
    enabled, `dstAlphaBlendFactor` must not be
    `VK_BLEND_FACTOR_SRC1_COLOR`,
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_COLOR`,
    `VK_BLEND_FACTOR_SRC1_ALPHA`, or
    `VK_BLEND_FACTOR_ONE_MINUS_SRC1_ALPHA`
  * 
    `colorBlendOp` and `alphaBlendOp` must not be
    `VK_BLEND_OP_ZERO_EXT`, `VK_BLEND_OP_SRC_EXT`,
    `VK_BLEND_OP_DST_EXT`, `VK_BLEND_OP_SRC_OVER_EXT`,
    `VK_BLEND_OP_DST_OVER_EXT`, `VK_BLEND_OP_SRC_IN_EXT`,
    `VK_BLEND_OP_DST_IN_EXT`, `VK_BLEND_OP_SRC_OUT_EXT`,
    `VK_BLEND_OP_DST_OUT_EXT`, `VK_BLEND_OP_SRC_ATOP_EXT`,
    `VK_BLEND_OP_DST_ATOP_EXT`, `VK_BLEND_OP_XOR_EXT`,
    `VK_BLEND_OP_MULTIPLY_EXT`, `VK_BLEND_OP_SCREEN_EXT`,
    `VK_BLEND_OP_OVERLAY_EXT`, `VK_BLEND_OP_DARKEN_EXT`,
    `VK_BLEND_OP_LIGHTEN_EXT`, `VK_BLEND_OP_COLORDODGE_EXT`,
    `VK_BLEND_OP_COLORBURN_EXT`, `VK_BLEND_OP_HARDLIGHT_EXT`,
    `VK_BLEND_OP_SOFTLIGHT_EXT`, `VK_BLEND_OP_DIFFERENCE_EXT`,
    `VK_BLEND_OP_EXCLUSION_EXT`, `VK_BLEND_OP_INVERT_EXT`,
    `VK_BLEND_OP_INVERT_RGB_EXT`, `VK_BLEND_OP_LINEARDODGE_EXT`,
    `VK_BLEND_OP_LINEARBURN_EXT`, `VK_BLEND_OP_VIVIDLIGHT_EXT`,
    `VK_BLEND_OP_LINEARLIGHT_EXT`, `VK_BLEND_OP_PINLIGHT_EXT`,
    `VK_BLEND_OP_HARDMIX_EXT`, `VK_BLEND_OP_HSL_HUE_EXT`,
    `VK_BLEND_OP_HSL_SATURATION_EXT`, `VK_BLEND_OP_HSL_COLOR_EXT`,
    `VK_BLEND_OP_HSL_LUMINOSITY_EXT`, `VK_BLEND_OP_PLUS_EXT`,
    `VK_BLEND_OP_PLUS_CLAMPED_EXT`,
    `VK_BLEND_OP_PLUS_CLAMPED_ALPHA_EXT`,
    `VK_BLEND_OP_PLUS_DARKER_EXT`, `VK_BLEND_OP_MINUS_EXT`,
    `VK_BLEND_OP_MINUS_CLAMPED_EXT`, `VK_BLEND_OP_CONTRAST_EXT`,
    `VK_BLEND_OP_INVERT_OVG_EXT`, `VK_BLEND_OP_RED_EXT`,
    `VK_BLEND_OP_GREEN_EXT`, or `VK_BLEND_OP_BLUE_EXT`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`constantAlphaColorBlendFactors`
    is `VK_FALSE`, `srcColorBlendFactor` must not be
    `VK_BLEND_FACTOR_CONSTANT_ALPHA` or
    `VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_ALPHA`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`constantAlphaColorBlendFactors`
    is `VK_FALSE`, `dstColorBlendFactor` must not be
    `VK_BLEND_FACTOR_CONSTANT_ALPHA` or
    `VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_ALPHA`

### Valid Usage (Implicit)
*  `srcColorBlendFactor` must be a valid [VkBlendFactor](VkBlendFactor.md) value
*  `dstColorBlendFactor` must be a valid [VkBlendFactor](VkBlendFactor.md) value
*  `colorBlendOp` must be a valid [VkBlendOp](VkBlendOp.md) value
*  `srcAlphaBlendFactor` must be a valid [VkBlendFactor](VkBlendFactor.md) value
*  `dstAlphaBlendFactor` must be a valid [VkBlendFactor](VkBlendFactor.md) value
*  `alphaBlendOp` must be a valid [VkBlendOp](VkBlendOp.md) value

## See Also

reflink:VK_EXT_extended_dynamic_state3, reflink:VK_EXT_shader_object, [VkBlendFactor](VkBlendFactor.md), [VkBlendOp](VkBlendOp.md), [vkCmdSetColorBlendEquationEXT](vkCmdSetColorBlendEquationEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkColorBlendEquationEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlendFactor](VkBlendFactor.md), [VkBlendOp](VkBlendOp.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [vkCmdSetColorBlendEquationEXT](vkCmdSetColorBlendEquationEXT.md).
