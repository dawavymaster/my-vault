---
title: "VkStencilOp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkStencilOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkStencilOp - Stencil comparison function

## C Specification

Possible values of the `failOp`, `passOp`, and `depthFailOp`
members of [VkStencilOpState](VkStencilOpState.md), specifying what happens to the stored
stencil value if this or certain subsequent tests fail or pass, are:

```c
typedef enum VkStencilOp {
    VK_STENCIL_OP_KEEP = 0,
    VK_STENCIL_OP_ZERO = 1,
    VK_STENCIL_OP_REPLACE = 2,
    VK_STENCIL_OP_INCREMENT_AND_CLAMP = 3,
    VK_STENCIL_OP_DECREMENT_AND_CLAMP = 4,
    VK_STENCIL_OP_INVERT = 5,
    VK_STENCIL_OP_INCREMENT_AND_WRAP = 6,
    VK_STENCIL_OP_DECREMENT_AND_WRAP = 7,
} VkStencilOp;
```

## Description

  * `VK_STENCIL_OP_KEEP` keeps the current value.
  * `VK_STENCIL_OP_ZERO` sets the value to 0.
  * `VK_STENCIL_OP_REPLACE` sets the value to `reference`.
  * `VK_STENCIL_OP_INCREMENT_AND_CLAMP` increments the current value and
    clamps to the maximum representable unsigned value.
  * `VK_STENCIL_OP_DECREMENT_AND_CLAMP` decrements the current value and
    clamps to 0.
  * `VK_STENCIL_OP_INVERT` bitwise-inverts the current value.
  * `VK_STENCIL_OP_INCREMENT_AND_WRAP` increments the current value and
    wraps to 0 when the maximum value would have been exceeded.
  * `VK_STENCIL_OP_DECREMENT_AND_WRAP` decrements the current value and
    wraps to the maximum possible value when the value would go below 0.

For purposes of increment and decrement, the stencil bits are considered as
an unsigned integer.

## See Also

reflink:VK_VERSION_1_0, [VkStencilOpState](VkStencilOpState.md), [vkCmdSetStencilOp](vkCmdSetStencilOp.md), [vkCmdSetStencilOp](vkCmdSetStencilOp.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkStencilOp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStencilOpState](VkStencilOpState.md), [vkCmdSetStencilOp](vkCmdSetStencilOp.md).
