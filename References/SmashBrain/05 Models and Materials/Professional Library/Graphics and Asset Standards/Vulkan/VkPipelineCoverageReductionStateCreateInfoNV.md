---
title: "VkPipelineCoverageReductionStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCoverageReductionStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCoverageReductionStateCreateInfoNV - Structure specifying parameters controlling coverage reduction

## C Specification

The `VkPipelineCoverageReductionStateCreateInfoNV` structure is defined
as:

```c
typedef struct VkPipelineCoverageReductionStateCreateInfoNV {
    VkStructureType                                  sType;
    const void*                                      pNext;
    VkPipelineCoverageReductionStateCreateFlagsNV    flags;
    VkCoverageReductionModeNV                        coverageReductionMode;
} VkPipelineCoverageReductionStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `coverageReductionMode` is a `VkCoverageReductionModeNV` value
    controlling how color sample coverage is generated from pixel coverage.

## Description

If this structure is not included in the `pNext` chain, or if the
extension is not enabled, the default coverage reduction mode is inferred as
follows:

  * If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    then it is as if the `coverageReductionMode` is
    `VK_COVERAGE_REDUCTION_MODE_MERGE_NV`.
  * If the ``VK_AMD_mixed_attachment_samples`` extension is enabled,
    then it is as if the `coverageReductionMode` is
    `VK_COVERAGE_REDUCTION_MODE_TRUNCATE_NV`.
  * If both ``VK_NV_framebuffer_mixed_samples`` and
    ``VK_AMD_mixed_attachment_samples`` are enabled, then the default
    coverage reduction mode is implementation-dependent.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_COVERAGE_REDUCTION_STATE_CREATE_INFO_NV`
*  `flags` must be `0`
*  `coverageReductionMode` must be a valid `VkCoverageReductionModeNV` value

### Structure Chaining
Extends the structure::
  * [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)

## See Also

reflink:VK_NV_coverage_reduction_mode, `VkCoverageReductionModeNV`, tlink:VkPipelineCoverageReductionStateCreateFlagsNV, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCoverageReductionStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkStructureType](VkStructureType.md).
