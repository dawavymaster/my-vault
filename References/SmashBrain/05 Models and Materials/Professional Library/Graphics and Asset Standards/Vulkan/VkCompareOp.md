---
title: "VkCompareOp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkCompareOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCompareOp - Comparison operator for depth, stencil, and sampler operations

## C Specification

_Comparison operators_ compare a _reference_ and a _test_ value, and return
a true ("`passed`") or false ("`failed`") value depending on the comparison
operator chosen.
The supported operators are:

```c
typedef enum VkCompareOp {
    VK_COMPARE_OP_NEVER = 0,
    VK_COMPARE_OP_LESS = 1,
    VK_COMPARE_OP_EQUAL = 2,
    VK_COMPARE_OP_LESS_OR_EQUAL = 3,
    VK_COMPARE_OP_GREATER = 4,
    VK_COMPARE_OP_NOT_EQUAL = 5,
    VK_COMPARE_OP_GREATER_OR_EQUAL = 6,
    VK_COMPARE_OP_ALWAYS = 7,
} VkCompareOp;
```

## Description

  * `VK_COMPARE_OP_NEVER` specifies that the comparison always evaluates
    false.
  * `VK_COMPARE_OP_LESS` specifies that the comparison evaluates
    $_reference_ < _test_$.
  * `VK_COMPARE_OP_EQUAL` specifies that the comparison evaluates
    $_reference_ = _test_$.
  * `VK_COMPARE_OP_LESS_OR_EQUAL` specifies that the comparison
    evaluates $_reference_ {leq} _test_$.
  * `VK_COMPARE_OP_GREATER` specifies that the comparison evaluates
    $_reference_ > _test_$.
  * `VK_COMPARE_OP_NOT_EQUAL` specifies that the comparison evaluates
    $_reference_ {neq} _test_$.
  * `VK_COMPARE_OP_GREATER_OR_EQUAL` specifies that the comparison
    evaluates $_reference_ {geq} _test_$.
  * `VK_COMPARE_OP_ALWAYS` specifies that the comparison always
    evaluates true.

Comparison operators are used for:

  * The [Depth Compare Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-depth-compare-operation)
    operator for a sampler, specified by
    [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`compareOp`.
  * The stencil comparison operator for the [stencil
    test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-stencil), specified by
[vkCmdSetStencilOp](vkCmdSetStencilOp.md)::`compareOp` or
    [VkStencilOpState](VkStencilOpState.md)::`compareOp`.
  * The [Depth Comparison](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth-comparison) operator for the
    [depth test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth), specified by
[vkCmdSetDepthCompareOp](vkCmdSetDepthCompareOp.md)::`depthCompareOp` or
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md)::`depthCompareOp`.

Each such use describes how the _reference_ and _test_ values for that
comparison are determined.

## See Also

reflink:VK_VERSION_1_0, [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStencilOpState](VkStencilOpState.md), [vkCmdSetDepthCompareOp](vkCmdSetDepthCompareOp.md), [vkCmdSetDepthCompareOp](vkCmdSetDepthCompareOp.md), [vkCmdSetStencilOp](vkCmdSetStencilOp.md), [vkCmdSetStencilOp](vkCmdSetStencilOp.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCompareOp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStencilOpState](VkStencilOpState.md), [vkCmdSetDepthCompareOp](vkCmdSetDepthCompareOp.md), [vkCmdSetStencilOp](vkCmdSetStencilOp.md).
