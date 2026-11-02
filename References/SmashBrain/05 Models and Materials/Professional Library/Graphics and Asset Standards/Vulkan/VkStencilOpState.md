---
title: "VkStencilOpState"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkStencilOpState

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkStencilOpState - Structure specifying stencil operation state

## C Specification

The `VkStencilOpState` structure is defined as:

```c
typedef struct VkStencilOpState {
    VkStencilOp    failOp;
    VkStencilOp    passOp;
    VkStencilOp    depthFailOp;
    VkCompareOp    compareOp;
    uint32_t       compareMask;
    uint32_t       writeMask;
    uint32_t       reference;
} VkStencilOpState;
```

## Members

  * `failOp` is a [VkStencilOp](VkStencilOp.md) value specifying the action
    performed on samples that fail the stencil test.
  * `passOp` is a [VkStencilOp](VkStencilOp.md) value specifying the action
    performed on samples that pass both the depth and stencil tests.
  * `depthFailOp` is a [VkStencilOp](VkStencilOp.md) value specifying the action
    performed on samples that pass the stencil test and fail the depth test.
  * `compareOp` is a [VkCompareOp](VkCompareOp.md) value specifying the comparison
    operator used in the stencil test.
  * `compareMask` selects the bits of the unsigned integer stencil
    values participating in the stencil test.
  * `writeMask` selects the bits of the unsigned integer stencil values
    updated by the stencil test in the stencil framebuffer attachment.
  * `reference` is an integer stencil reference value that is used in
    the unsigned stencil comparison.

## Description

### Valid Usage (Implicit)
*  `failOp` must be a valid [VkStencilOp](VkStencilOp.md) value
*  `passOp` must be a valid [VkStencilOp](VkStencilOp.md) value
*  `depthFailOp` must be a valid [VkStencilOp](VkStencilOp.md) value
*  `compareOp` must be a valid [VkCompareOp](VkCompareOp.md) value

## See Also

reflink:VK_VERSION_1_0, [VkCompareOp](VkCompareOp.md), [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkStencilOp](VkStencilOp.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkStencilOpState).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCompareOp](VkCompareOp.md), [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkStencilOp](VkStencilOp.md).
