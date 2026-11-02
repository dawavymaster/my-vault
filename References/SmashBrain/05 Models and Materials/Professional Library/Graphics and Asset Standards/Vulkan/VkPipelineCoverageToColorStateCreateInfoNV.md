---
title: "VkPipelineCoverageToColorStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCoverageToColorStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCoverageToColorStateCreateInfoNV - Structure specifying whether fragment coverage replaces a color

## C Specification

The `VkPipelineCoverageToColorStateCreateInfoNV` structure is defined
as:

```c
typedef struct VkPipelineCoverageToColorStateCreateInfoNV {
    VkStructureType                                sType;
    const void*                                    pNext;
    VkPipelineCoverageToColorStateCreateFlagsNV    flags;
    VkBool32                                       coverageToColorEnable;
    uint32_t                                       coverageToColorLocation;
} VkPipelineCoverageToColorStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `coverageToColorEnable` controls whether the fragment coverage value
    replaces a fragment color output.
  * `coverageToColorLocation` controls which fragment shader color
    output value is replaced.

## Description

If the `pNext` chain of [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)
includes a `VkPipelineCoverageToColorStateCreateInfoNV` structure, then
that structure controls whether the fragment coverage is substituted for a
fragment color output and, if so, which output is replaced.

If `coverageToColorEnable` is `VK_TRUE`, the
[coverage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling-coverage-mask) replaces the first
component of the color value corresponding to the fragment shader output
location with `Location` equal to `coverageToColorLocation` and
`Index` equal to zero.
If the color attachment format has fewer bits than the coverage mask, the
low bits of the sample coverage mask are taken without any clamping.
If the color attachment format has more bits than the coverage mask, the
high bits of the sample coverage mask are filled with zeros.

If `coverageToColorEnable` is `VK_FALSE`, these operations are
skipped.
If this structure is not included in the `pNext` chain, it is as if
`coverageToColorEnable` is `VK_FALSE`.

### Valid Usage
  * 
    If `coverageToColorEnable` is `VK_TRUE`, then the render pass
    subpass indicated by
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`renderPass` and
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`subpass` must have a color
    attachment at the location selected by `coverageToColorLocation`,
    with a [VkFormat](VkFormat.md) of `VK_FORMAT_R8_UINT`,
    `VK_FORMAT_R8_SINT`, `VK_FORMAT_R16_UINT`,
    `VK_FORMAT_R16_SINT`, `VK_FORMAT_R32_UINT`, or
    `VK_FORMAT_R32_SINT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_COVERAGE_TO_COLOR_STATE_CREATE_INFO_NV`
*  `flags` must be `0`

### Structure Chaining
Extends the structure::
  * [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)

## See Also

reflink:VK_NV_fragment_coverage_to_color, `VkBool32`, tlink:VkPipelineCoverageToColorStateCreateFlagsNV, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCoverageToColorStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkStructureType](VkStructureType.md).
