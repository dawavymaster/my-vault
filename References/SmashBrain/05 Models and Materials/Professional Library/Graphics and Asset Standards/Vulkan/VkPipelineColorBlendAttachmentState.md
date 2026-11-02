---
title: "VkPipelineColorBlendAttachmentState"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkPipelineColorBlendAttachmentState

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineColorBlendAttachmentState - Structure specifying a pipeline color blend attachment state

## C Specification

The `VkPipelineColorBlendAttachmentState` structure is defined as:

```c
typedef struct VkPipelineColorBlendAttachmentState {
    VkBool32                 blendEnable;
    VkBlendFactor            srcColorBlendFactor;
    VkBlendFactor            dstColorBlendFactor;
    VkBlendOp                colorBlendOp;
    VkBlendFactor            srcAlphaBlendFactor;
    VkBlendFactor            dstAlphaBlendFactor;
    VkBlendOp                alphaBlendOp;
    VkColorComponentFlags    colorWriteMask;
} VkPipelineColorBlendAttachmentState;
```

## Members

  * `blendEnable` controls whether blending is enabled for the
    corresponding color attachment.
    If blending is not enabled, the source fragment's color for that
    attachment is passed through unmodified.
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
  * `colorWriteMask` is a bitmask of [VkColorComponentFlagBits](VkColorComponentFlagBits.md)
    specifying which of the R, G, B, and/or A components are enabled for
    writing, as described for the [Color Write
    Mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-color-write-mask).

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
    If either of `colorBlendOp` or `alphaBlendOp` is an
    [advanced blend operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blend-advanced), then
    `colorBlendOp` must equal `alphaBlendOp`
  * 
    If
    [VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT](VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT.md)::`advancedBlendIndependentBlend`
    is `VK_FALSE` and `colorBlendOp` is an
    [advanced blend operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blend-advanced), then
    `colorBlendOp` must be the same for all attachments
  * 
    If
    [VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT](VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT.md)::`advancedBlendIndependentBlend`
    is `VK_FALSE` and `alphaBlendOp` is an
    [advanced blend operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blend-advanced), then
    `alphaBlendOp` must be the same for all attachments
  * 
    If
    [VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT](VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT.md)::`advancedBlendAllOperations`
    is `VK_FALSE`, then `colorBlendOp` must not be
    `VK_BLEND_OP_ZERO_EXT`, `VK_BLEND_OP_SRC_EXT`,
    `VK_BLEND_OP_DST_EXT`, `VK_BLEND_OP_SRC_OVER_EXT`,
    `VK_BLEND_OP_DST_OVER_EXT`, `VK_BLEND_OP_SRC_IN_EXT`,
    `VK_BLEND_OP_DST_IN_EXT`, `VK_BLEND_OP_SRC_OUT_EXT`,
    `VK_BLEND_OP_DST_OUT_EXT`, `VK_BLEND_OP_SRC_ATOP_EXT`,
    `VK_BLEND_OP_DST_ATOP_EXT`, `VK_BLEND_OP_XOR_EXT`,
    `VK_BLEND_OP_INVERT_EXT`, `VK_BLEND_OP_INVERT_RGB_EXT`,
    `VK_BLEND_OP_LINEARDODGE_EXT`, `VK_BLEND_OP_LINEARBURN_EXT`,
    `VK_BLEND_OP_VIVIDLIGHT_EXT`, `VK_BLEND_OP_LINEARLIGHT_EXT`,
    `VK_BLEND_OP_PINLIGHT_EXT`, `VK_BLEND_OP_HARDMIX_EXT`,
    `VK_BLEND_OP_PLUS_EXT`, `VK_BLEND_OP_PLUS_CLAMPED_EXT`,
    `VK_BLEND_OP_PLUS_CLAMPED_ALPHA_EXT`,
    `VK_BLEND_OP_PLUS_DARKER_EXT`, `VK_BLEND_OP_MINUS_EXT`,
    `VK_BLEND_OP_MINUS_CLAMPED_EXT`, `VK_BLEND_OP_CONTRAST_EXT`,
    `VK_BLEND_OP_INVERT_OVG_EXT`, `VK_BLEND_OP_RED_EXT`,
    `VK_BLEND_OP_GREEN_EXT`, or `VK_BLEND_OP_BLUE_EXT`
  * 
    If `colorBlendOp` or `alphaBlendOp` is an
    [advanced blend operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blend-advanced), then
    `colorAttachmentCount` of the subpass this pipeline is compiled
    against must be less than or equal to
    [VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT](VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT.md)::`advancedBlendMaxColorAttachments`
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
*  If `colorWriteMask` is not `0`, `colorWriteMask` must be a valid combination of [VkColorComponentFlagBits](VkColorComponentFlagBits.md) values

## See Also

reflink:VK_VERSION_1_0, [VkBlendFactor](VkBlendFactor.md), [VkBlendOp](VkBlendOp.md), `VkBool32`, tlink:VkColorComponentFlags, [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineColorBlendAttachmentState).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlendFactor](VkBlendFactor.md), [VkBlendOp](VkBlendOp.md), [VkColorComponentFlagBits](VkColorComponentFlagBits.md), [VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT](VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md).
