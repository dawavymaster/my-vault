---
title: "VkPipelineMultisampleStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineMultisampleStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineMultisampleStateCreateInfo - Structure specifying parameters of a newly created pipeline multisample state

## C Specification

The `VkPipelineMultisampleStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineMultisampleStateCreateInfo {
    VkStructureType                          sType;
    const void*                              pNext;
    VkPipelineMultisampleStateCreateFlags    flags;
    VkSampleCountFlagBits                    rasterizationSamples;
    VkBool32                                 sampleShadingEnable;
    float                                    minSampleShading;
    const VkSampleMask*                      pSampleMask;
    VkBool32                                 alphaToCoverageEnable;
    VkBool32                                 alphaToOneEnable;
} VkPipelineMultisampleStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `rasterizationSamples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
    specifying the number of samples used in rasterization.
    This value is ignored for the purposes of setting the number of samples
    used in rasterization if the pipeline is created with the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` dynamic state set, but
    if `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT` dynamic state is not set, it
    is still used to define the size of the `pSampleMask` array as
    described below.
  * `sampleShadingEnable` can be used to enable
    [Sample Shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-sampleshading).
  * `minSampleShading` specifies a minimum fraction of sample shading if
    `sampleShadingEnable` is `VK_TRUE`.
  * `pSampleMask` is a pointer to an array of `VkSampleMask`
    values used in the [sample mask test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-samplemask).
  * `alphaToCoverageEnable` controls whether a temporary coverage value
    is generated based on the alpha component of the fragment's first color
    output as specified in the [Multisample Coverage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-covg)
    section.
  * `alphaToOneEnable` controls whether the alpha component of the
    fragment's first color output is replaced with one as described in
    [Multisample Coverage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-covg).

## Description

Each bit in the sample mask is associated with a unique
[sample index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling-coverage-mask) as defined for the
[coverage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling-coverage-mask).
Each bit $b$ for mask word $w$ in the sample mask corresponds to
sample index $i$, where $i = 32 {times} w {plus} b$.
`pSampleMask` has a length equal to ${lceil}
`rasterizationSamples` / 32 {rceil}$ words.

If `pSampleMask` is `NULL`, it is treated as if the mask has all bits
set to `1`.

### Valid Usage
  * 
    If the [`sampleRateShading`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sampleRateShading) feature
    is not enabled, `sampleShadingEnable` must be `VK_FALSE`
  * 
    If the [`alphaToOne`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-alphaToOne) feature is not enabled,
    `alphaToOneEnable` must be `VK_FALSE`
  * 
    `minSampleShading` must be in the range $[0,1]$
  * 
    If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    and the [`coverageReductionMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-coverageReductionMode)
    feature is not enabled, or the `pNext` chain does not contain
    [VkPipelineCoverageReductionStateCreateInfoNV](VkPipelineCoverageReductionStateCreateInfoNV.md), or
    [VkPipelineCoverageReductionStateCreateInfoNV](VkPipelineCoverageReductionStateCreateInfoNV.md)::`coverageReductionMode`
    is not set to `VK_COVERAGE_REDUCTION_MODE_TRUNCATE_NV`,
    and the subpass has any color attachments, and
    `rasterizationSamples` is greater than the number of color samples,
    then [sample shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-sampleshading) must not be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_MULTISAMPLE_STATE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkPipelineCoverageModulationStateCreateInfoNV](VkPipelineCoverageModulationStateCreateInfoNV.md), [VkPipelineCoverageReductionStateCreateInfoNV](VkPipelineCoverageReductionStateCreateInfoNV.md), [VkPipelineCoverageToColorStateCreateInfoNV](VkPipelineCoverageToColorStateCreateInfoNV.md), or [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  `rasterizationSamples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), tlink:VkPipelineMultisampleStateCreateFlags, [VkSampleCountFlagBits](VkSampleCountFlagBits.md), `VkSampleMask`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineMultisampleStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineCoverageModulationStateCreateInfoNV](VkPipelineCoverageModulationStateCreateInfoNV.md), [VkPipelineCoverageReductionStateCreateInfoNV](VkPipelineCoverageReductionStateCreateInfoNV.md), [VkPipelineCoverageToColorStateCreateInfoNV](VkPipelineCoverageToColorStateCreateInfoNV.md), [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md).
