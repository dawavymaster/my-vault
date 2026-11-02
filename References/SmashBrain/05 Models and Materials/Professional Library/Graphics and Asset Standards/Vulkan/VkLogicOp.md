---
title: "VkLogicOp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkLogicOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLogicOp - Framebuffer logical operations

## C Specification

Logical operations are controlled by the `logicOpEnable` and
`logicOp` members of [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md).
The `logicOpEnable` state can also be controlled by
[vkCmdSetLogicOpEnableEXT](vkCmdSetLogicOpEnableEXT.md) if the graphics pipeline is created with
`VK_DYNAMIC_STATE_LOGIC_OP_ENABLE_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
The `logicOp` state can also be controlled by [vkCmdSetLogicOpEXT](vkCmdSetLogicOpEXT.md)
if the graphics pipeline is created with `VK_DYNAMIC_STATE_LOGIC_OP_EXT`
set in [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
If `logicOpEnable` is `VK_TRUE`, then a logical operation selected
by `logicOp` is applied between each color attachment and the fragment's
corresponding output value, and blending of all attachments is treated as if
it were disabled.
Any attachments using color formats for which logical operations are not
supported simply pass through the color values unmodified.
The logical operation is applied independently for each of the red, green,
blue, and alpha components.
The `logicOp` is selected from the following operations:

```c
typedef enum VkLogicOp {
    VK_LOGIC_OP_CLEAR = 0,
    VK_LOGIC_OP_AND = 1,
    VK_LOGIC_OP_AND_REVERSE = 2,
    VK_LOGIC_OP_COPY = 3,
    VK_LOGIC_OP_AND_INVERTED = 4,
    VK_LOGIC_OP_NO_OP = 5,
    VK_LOGIC_OP_XOR = 6,
    VK_LOGIC_OP_OR = 7,
    VK_LOGIC_OP_NOR = 8,
    VK_LOGIC_OP_EQUIVALENT = 9,
    VK_LOGIC_OP_INVERT = 10,
    VK_LOGIC_OP_OR_REVERSE = 11,
    VK_LOGIC_OP_COPY_INVERTED = 12,
    VK_LOGIC_OP_OR_INVERTED = 13,
    VK_LOGIC_OP_NAND = 14,
    VK_LOGIC_OP_SET = 15,
} VkLogicOp;
```

## Description

<<<

The logical operations supported by Vulkan are summarized in the following
table in which

  * ${lnot}$ is bitwise invert,
  * ${land}$ is bitwise and,
  * ${lor}$ is bitwise or,
  * ${oplus}$ is bitwise exclusive or,
  * $s$ is the fragment's $R~s0~, G~s0~, B~s0~$ or $A~s0~$
    component value for the fragment output corresponding to the color
    attachment being updated, and
  * $d$ is the color attachment's $R, G, B$ or $A$ component
    value:

### Logical Operations
```text
|Mode                            | Operation
|`VK_LOGIC_OP_CLEAR`         | $0$
|`VK_LOGIC_OP_AND`           | $s {land} d$
|`VK_LOGIC_OP_AND_REVERSE`   | $s {land} {lnot} d$
|`VK_LOGIC_OP_COPY`          | $s$
|`VK_LOGIC_OP_AND_INVERTED`  | ${lnot} s {land} d$
|`VK_LOGIC_OP_NO_OP`         | $d$
|`VK_LOGIC_OP_XOR`           | $s {oplus} d$
|`VK_LOGIC_OP_OR`            | $s {lor} d$
|`VK_LOGIC_OP_NOR`           | ${lnot} (s {lor} d)$
|`VK_LOGIC_OP_EQUIVALENT`    | ${lnot} (s {oplus} d)$
|`VK_LOGIC_OP_INVERT`        | ${lnot} d$
|`VK_LOGIC_OP_OR_REVERSE`    | $s {lor} {lnot} d$
|`VK_LOGIC_OP_COPY_INVERTED` | ${lnot} s$
|`VK_LOGIC_OP_OR_INVERTED`   | ${lnot} s {lor} d$
|`VK_LOGIC_OP_NAND`          | ${lnot} (s {land} d)$
|`VK_LOGIC_OP_SET`           | all 1s
```

The result of the logical operation is then written to the color attachment
as controlled by the component write mask, described in
[Color Write Mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-color-write-mask).

## See Also

reflink:VK_VERSION_1_0, [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), [vkCmdSetLogicOpEXT](vkCmdSetLogicOpEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLogicOp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [vkCmdSetLogicOpEXT](vkCmdSetLogicOpEXT.md), [vkCmdSetLogicOpEnableEXT](vkCmdSetLogicOpEnableEXT.md).
