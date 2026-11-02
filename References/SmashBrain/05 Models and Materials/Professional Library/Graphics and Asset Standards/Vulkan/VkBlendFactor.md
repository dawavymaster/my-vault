---
title: "VkBlendFactor"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkBlendFactor

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBlendFactor - Framebuffer blending factors

## C Specification

The source and destination color and alpha blending factors are selected
from the enum:

```c
typedef enum VkBlendFactor {
    VK_BLEND_FACTOR_ZERO = 0,
    VK_BLEND_FACTOR_ONE = 1,
    VK_BLEND_FACTOR_SRC_COLOR = 2,
    VK_BLEND_FACTOR_ONE_MINUS_SRC_COLOR = 3,
    VK_BLEND_FACTOR_DST_COLOR = 4,
    VK_BLEND_FACTOR_ONE_MINUS_DST_COLOR = 5,
    VK_BLEND_FACTOR_SRC_ALPHA = 6,
    VK_BLEND_FACTOR_ONE_MINUS_SRC_ALPHA = 7,
    VK_BLEND_FACTOR_DST_ALPHA = 8,
    VK_BLEND_FACTOR_ONE_MINUS_DST_ALPHA = 9,
    VK_BLEND_FACTOR_CONSTANT_COLOR = 10,
    VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_COLOR = 11,
    VK_BLEND_FACTOR_CONSTANT_ALPHA = 12,
    VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_ALPHA = 13,
    VK_BLEND_FACTOR_SRC_ALPHA_SATURATE = 14,
    VK_BLEND_FACTOR_SRC1_COLOR = 15,
    VK_BLEND_FACTOR_ONE_MINUS_SRC1_COLOR = 16,
    VK_BLEND_FACTOR_SRC1_ALPHA = 17,
    VK_BLEND_FACTOR_ONE_MINUS_SRC1_ALPHA = 18,
} VkBlendFactor;
```

## Description

The semantics of the enum values are described in the table below:

### Blend Factors
```text
|`VkBlendFactor`                            | RGB Blend Factors $(S~r~,S~g~,S~b~)$ or $(D~r~,D~g~,D~b~)$ | Alpha Blend Factor ($S~a~$ or $D~a~$)
|`VK_BLEND_FACTOR_ZERO`                     | $(0,0,0)$                              | $0$
|`VK_BLEND_FACTOR_ONE`                      | $(1,1,1)$                              | $1$
|`VK_BLEND_FACTOR_SRC_COLOR`                | $(R~s0~,G~s0~,B~s0~)$                  | $A~s0~$
|`VK_BLEND_FACTOR_ONE_MINUS_SRC_COLOR`      | $(1-R~s0~,1-G~s0~,1-B~s0~)$            | $1-A~s0~$
|`VK_BLEND_FACTOR_DST_COLOR`                | $(R~d~,G~d~,B~d~)$                     | $A~d~$
|`VK_BLEND_FACTOR_ONE_MINUS_DST_COLOR`      | $(1-R~d~,1-G~d~,1-B~d~)$               | $1-A~d~$
|`VK_BLEND_FACTOR_SRC_ALPHA`                | $(A~s0~,A~s0~,A~s0~)$                  | $A~s0~$
|`VK_BLEND_FACTOR_ONE_MINUS_SRC_ALPHA`      | $(1-A~s0~,1-A~s0~,1-A~s0~)$            | $1-A~s0~$
|`VK_BLEND_FACTOR_DST_ALPHA`                | $(A~d~,A~d~,A~d~)$                     | $A~d~$
|`VK_BLEND_FACTOR_ONE_MINUS_DST_ALPHA`      | $(1-A~d~,1-A~d~,1-A~d~)$               | $1-A~d~$
|`VK_BLEND_FACTOR_CONSTANT_COLOR`           | $(R~c~,G~c~,B~c~)$                     | $A~c~$
|`VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_COLOR` | $(1-R~c~,1-G~c~,1-B~c~)$               | $1-A~c~$
|`VK_BLEND_FACTOR_CONSTANT_ALPHA`           | $(A~c~,A~c~,A~c~)$                     | $A~c~$
|`VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_ALPHA` | $(1-A~c~,1-A~c~,1-A~c~)$               | $1-A~c~$
|`VK_BLEND_FACTOR_SRC_ALPHA_SATURATE`       | $(f,f,f)$; $f = min(A~s0~,1-A~d~)$ | $1$
|`VK_BLEND_FACTOR_SRC1_COLOR`               | $(R~s1~,G~s1~,B~s1~)$                  | $A~s1~$
|`VK_BLEND_FACTOR_ONE_MINUS_SRC1_COLOR`     | $(1-R~s1~,1-G~s1~,1-B~s1~)$            | $1-A~s1~$
|`VK_BLEND_FACTOR_SRC1_ALPHA`               | $(A~s1~,A~s1~,A~s1~)$                  | $A~s1~$
|`VK_BLEND_FACTOR_ONE_MINUS_SRC1_ALPHA`     | $(1-A~s1~,1-A~s1~,1-A~s1~)$            | $1-A~s1~$
```

In this table, the following conventions are used:

  * $R~s0~,G~s0~,B~s0~$ and $A~s0~$ represent the first source color
    R, G, B, and A components, respectively, for the fragment output
    location corresponding to the color attachment being blended.
  * $R~s1~,G~s1~,B~s1~$ and $A~s1~$ represent the second source
    color R, G, B, and A components, respectively, used in dual source
    blending modes, for the fragment output location corresponding to the
    color attachment being blended.
  * $R~d~,G~d~,B~d~$ and $A~d~$ represent the R, G, B, and A
    components of the destination color.
    That is, the color currently in the corresponding color attachment for
    this fragment/sample.
  * $R~c~,G~c~,B~c~$ and $A~c~$ represent the blend constant R, G,
    B, and A components, respectively.

## See Also

reflink:VK_VERSION_1_0, [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md), [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBlendFactor).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md), [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md).
