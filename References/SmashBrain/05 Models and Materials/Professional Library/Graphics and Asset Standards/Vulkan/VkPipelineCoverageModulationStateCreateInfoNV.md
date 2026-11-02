---
title: "VkPipelineCoverageModulationStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCoverageModulationStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCoverageModulationStateCreateInfoNV - Structure specifying parameters controlling coverage modulation

## C Specification

As part of coverage reduction, fragment color values can also be modulated
(multiplied) by a value that is a function of the fraction of covered
rasterization samples associated with that color sample.

Pipeline state controlling coverage modulation is specified through the
members of the `VkPipelineCoverageModulationStateCreateInfoNV`
structure.

The `VkPipelineCoverageModulationStateCreateInfoNV` structure is defined
as:

```c
typedef struct VkPipelineCoverageModulationStateCreateInfoNV {
    VkStructureType                                   sType;
    const void*                                       pNext;
    VkPipelineCoverageModulationStateCreateFlagsNV    flags;
    VkCoverageModulationModeNV                        coverageModulationMode;
    VkBool32                                          coverageModulationTableEnable;
    uint32_t                                          coverageModulationTableCount;
    const float*                                      pCoverageModulationTable;
} VkPipelineCoverageModulationStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `coverageModulationMode` is a `VkCoverageModulationModeNV` value
    controlling which color components are modulated.
  * `coverageModulationTableEnable` controls whether the modulation
    factor is looked up from a table in `pCoverageModulationTable`.
  * `coverageModulationTableCount` is the number of elements in
    `pCoverageModulationTable`.
  * `pCoverageModulationTable` is a table of modulation factors
    containing a value for each number of covered samples.

## Description

If `coverageModulationTableEnable` is `VK_FALSE`, then for each
color sample the associated bits of the pixel coverage are counted and
divided by the number of associated bits to produce a modulation factor
$R$ in the range $(0,1]$ (a value of zero would have been killed due
to a color coverage of 0).
Specifically:

  * $N$ = value of `rasterizationSamples`
  * $M$ = value of [VkAttachmentDescription](VkAttachmentDescription.md)::`samples` for any
    color attachments
  * $R = popcount(associated coverage bits) / (N / M)$

If `coverageModulationTableEnable` is `VK_TRUE`, the value $R$
is computed using a programmable lookup table.
The lookup table has $N / M$ elements, and the element of the table is
selected by:

  * $R = `pCoverageModulationTable`[popcount(associated coverage
    bits)-1]$

Note that the table does not have an entry for $popcount(associated
coverage bits) = 0$, because such samples would have been killed.

The values of `pCoverageModulationTable` may be rounded to an
implementation-dependent precision, which is at least as fine as $1 /
N$, and clamped to $[0,1]$.

For each color attachment with a floating-point or normalized color format,
each fragment output color value is replicated to $M$ values which can
each be modulated (multiplied) by that color sample's associated value of
$R$.
Which components are modulated is controlled by
`coverageModulationMode`.

If this structure is not included in the `pNext` chain, it is as if
`coverageModulationMode` is `VK_COVERAGE_MODULATION_MODE_NONE_NV`.

If the [coverage reduction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-coverage-reduction) is
`VK_COVERAGE_REDUCTION_MODE_TRUNCATE_NV`, each color sample is
associated with only a single coverage sample.
In this case, it is as if `coverageModulationMode` is
`VK_COVERAGE_MODULATION_MODE_NONE_NV`.

### Valid Usage
  * 
    If `coverageModulationTableEnable` is `VK_TRUE`,
    `coverageModulationTableCount` must be equal to the number of
    rasterization samples divided by the number of color samples in the
    subpass

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_COVERAGE_MODULATION_STATE_CREATE_INFO_NV`
*  `flags` must be `0`
*  `coverageModulationMode` must be a valid `VkCoverageModulationModeNV` value

### Structure Chaining
Extends the structure::
  * [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)

## See Also

reflink:VK_NV_framebuffer_mixed_samples, `VkBool32`, `VkCoverageModulationModeNV`, tlink:VkPipelineCoverageModulationStateCreateFlagsNV, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCoverageModulationStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkStructureType](VkStructureType.md).
