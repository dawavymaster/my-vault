---
title: "VkFragmentShadingRateCombinerOpKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkFragmentShadingRateCombinerOpKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFragmentShadingRateCombinerOpKHR - Control how fragment shading rates are combined

## C Specification

The equation used for each combiner operation is defined by
`VkFragmentShadingRateCombinerOpKHR`:

```c
typedef enum VkFragmentShadingRateCombinerOpKHR {
    VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR = 0,
    VK_FRAGMENT_SHADING_RATE_COMBINER_OP_REPLACE_KHR = 1,
    VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MIN_KHR = 2,
    VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MAX_KHR = 3,
    VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MUL_KHR = 4,
} VkFragmentShadingRateCombinerOpKHR;
```

## Description

  * `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR` specifies a combiner
    operation of $combine(A~xy~,B~xy~) = A~xy~$.
  * `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_REPLACE_KHR` specifies a
    combiner operation of $combine(A~xy~,B~xy~) = B~xy~$.
  * `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MIN_KHR` specifies a combiner
    operation of $combine(A~xy~,B~xy~) = min(A~xy~,B~xy~)$.
  * `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MAX_KHR` specifies a combiner
    operation of $combine(A~xy~,B~xy~) = max(A~xy~,B~xy~)$.
  * `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MUL_KHR` specifies a combiner
    operation of $combine(A~xy~,B~xy~) = A~xy~*B~xy~$.

where $combine(A~xy~,B~xy~)$ is the combine operation, and $A~xy~$
and $B~xy~$ are the inputs to the operation.

If [`fragmentShadingRateStrictMultiplyCombiner`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-fragmentShadingRateStrictMultiplyCombiner) is `VK_FALSE`, using
`VK_FRAGMENT_SHADING_RATE_COMBINER_OP_MUL_KHR` with values of 1 for both
A and B in the same dimension results in the value 2 being produced for that
dimension.
See the definition of [`fragmentShadingRateStrictMultiplyCombiner`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-fragmentShadingRateStrictMultiplyCombiner) for more information.

These operations are performed in a component-wise fashion.

## See Also

reflink:VK_KHR_fragment_shading_rate, [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md), [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md), [vkCmdSetFragmentShadingRateEnumNV](vkCmdSetFragmentShadingRateEnumNV.md), [vkCmdSetFragmentShadingRateKHR](vkCmdSetFragmentShadingRateKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFragmentShadingRateCombinerOpKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md), [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md), [vkCmdSetFragmentShadingRateEnumNV](vkCmdSetFragmentShadingRateEnumNV.md), [vkCmdSetFragmentShadingRateKHR](vkCmdSetFragmentShadingRateKHR.md).
