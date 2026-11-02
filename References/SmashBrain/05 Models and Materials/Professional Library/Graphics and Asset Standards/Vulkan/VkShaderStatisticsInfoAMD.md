---
title: "VkShaderStatisticsInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkShaderStatisticsInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkShaderStatisticsInfoAMD - Statistical information about a particular shader within a pipeline

## C Specification

The `VkShaderStatisticsInfoAMD` structure is defined as:

```c
typedef struct VkShaderStatisticsInfoAMD {
    VkShaderStageFlags          shaderStageMask;
    VkShaderResourceUsageAMD    resourceUsage;
    uint32_t                    numPhysicalVgprs;
    uint32_t                    numPhysicalSgprs;
    uint32_t                    numAvailableVgprs;
    uint32_t                    numAvailableSgprs;
    uint32_t                    computeWorkGroupSize[3];
} VkShaderStatisticsInfoAMD;
```

## Members

  * `shaderStageMask` is the combination of logical shader stages
    contained within this shader.
  * `resourceUsage` is a `VkShaderResourceUsageAMD` structure
    describing internal physical device resources used by this shader.
  * `numPhysicalVgprs` is the maximum number of vector instruction
    general-purpose registers (VGPRs) available to the physical device.
  * `numPhysicalSgprs` is the maximum number of scalar instruction
    general-purpose registers (SGPRs) available to the physical device.
  * `numAvailableVgprs` is the maximum limit of VGPRs made available to
    the shader compiler.
  * `numAvailableSgprs` is the maximum limit of SGPRs made available to
    the shader compiler.
  * `computeWorkGroupSize` is the local workgroup size of this shader in
    { X, Y, Z } dimensions.

## Description

Some implementations may merge multiple logical shader stages together in a
single shader.
In such cases, `shaderStageMask` will contain a bitmask of all of the
stages that are active within that shader.
Consequently, if specifying those stages as input to
[vkGetShaderInfoAMD](vkGetShaderInfoAMD.md), the same output information may be returned for
all such shader stage queries.

The number of available VGPRs and SGPRs (`numAvailableVgprs` and
`numAvailableSgprs` respectively) are the shader-addressable subset of
physical registers that is given as a limit to the compiler for register
assignment.
These values may further be limited by implementations due to performance
optimizations where register pressure is a bottleneck.

## See Also

reflink:VK_AMD_shader_info, `VkShaderResourceUsageAMD`, tlink:VkShaderStageFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkShaderStatisticsInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkGetShaderInfoAMD](vkGetShaderInfoAMD.md).
