---
title: "VkBlendOverlapEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkBlendOverlapEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBlendOverlapEXT - Enumerant specifying the blend overlap parameter

## C Specification

The weighting functions $p~0~$, $p~1~$, and $p~2~$ are defined
in table [Advanced Blend Overlap
Modes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blend-advanced-overlap-modes).
In these functions, the A components of the source and destination colors
are taken to indicate the portion of the pixel covered by the fragment
(source) and the fragments previously accumulated in the pixel
(destination).
The functions $p~0~$, $p~1~$, and $p~2~$ approximate the
relative portion of the pixel covered by the intersection of the source and
destination, covered only by the source, and covered only by the
destination, respectively.

Possible values of
[VkPipelineColorBlendAdvancedStateCreateInfoEXT](VkPipelineColorBlendAdvancedStateCreateInfoEXT.md)::`blendOverlap`,
specifying the blend overlap functions, are:

```c
typedef enum VkBlendOverlapEXT {
    VK_BLEND_OVERLAP_UNCORRELATED_EXT = 0,
    VK_BLEND_OVERLAP_DISJOINT_EXT = 1,
    VK_BLEND_OVERLAP_CONJOINT_EXT = 2,
} VkBlendOverlapEXT;
```

## Description

  * `VK_BLEND_OVERLAP_UNCORRELATED_EXT` specifies that there is no
    correlation between the source and destination coverage.
  * `VK_BLEND_OVERLAP_CONJOINT_EXT` specifies that the source and
    destination coverage are considered to have maximal overlap.
  * `VK_BLEND_OVERLAP_DISJOINT_EXT` specifies that the source and
    destination coverage are considered to have minimal overlap.

### Advanced Blend Overlap Modes
```text
| Overlap Mode                              | Weighting Equations
| `VK_BLEND_OVERLAP_UNCORRELATED_EXT`  a|
                                              \begin{aligned}
                                                p_0(A_s,A_d) & = A_sA_d \\
                                                p_1(A_s,A_d) & = A_s(1-A_d) \\
                                                p_2(A_s,A_d) & = A_d(1-A_s) \\
                                              \end{aligned}

| `VK_BLEND_OVERLAP_CONJOINT_EXT`      a|
                                              \begin{aligned}
                                                p_0(A_s,A_d) & = min(A_s,A_d) \\
                                                p_1(A_s,A_d) & = max(A_s-A_d,0) \\
                                                p_2(A_s,A_d) & = max(A_d-A_s,0) \\
                                              \end{aligned}
| `VK_BLEND_OVERLAP_DISJOINT_EXT`      a|
                                              \begin{aligned}
                                                p_0(A_s,A_d) & = max(A_s+A_d-1,0) \\
                                                p_1(A_s,A_d) & = min(A_s,1-A_d) \\
                                                p_2(A_s,A_d) & = min(A_d,1-A_s) \\
                                              \end{aligned}
```

## See Also

reflink:VK_EXT_blend_operation_advanced, [VkColorBlendAdvancedEXT](VkColorBlendAdvancedEXT.md), [VkPipelineColorBlendAdvancedStateCreateInfoEXT](VkPipelineColorBlendAdvancedStateCreateInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBlendOverlapEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkColorBlendAdvancedEXT](VkColorBlendAdvancedEXT.md), [VkPipelineColorBlendAdvancedStateCreateInfoEXT](VkPipelineColorBlendAdvancedStateCreateInfoEXT.md).
