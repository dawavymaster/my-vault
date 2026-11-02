---
title: "VkPipelineCreateFlags2CreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCreateFlags2CreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineCreateFlags2CreateInfo - Extended pipeline create flags

## C Specification

The `VkPipelineCreateFlags2CreateInfo` structure is defined as:

```c
typedef struct VkPipelineCreateFlags2CreateInfo {
    VkStructureType           sType;
    const void*               pNext;
    VkPipelineCreateFlags2    flags;
} VkPipelineCreateFlags2CreateInfo;
```

```c
typedef VkPipelineCreateFlags2CreateInfo VkPipelineCreateFlags2CreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md) specifying
    how a pipeline will be generated.

## Description

If this structure is included in the `pNext` chain of a pipeline
creation structure, `flags` is used instead of the corresponding
`flags` value passed in that creation structure, allowing additional
creation flags to be specified.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_CREATE_FLAGS_2_CREATE_INFO`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md) values

### Structure Chaining
Extends the structures::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)
  * [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)

## See Also

reflink:VK_KHR_extended_flags, reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, tlink:VkPipelineCreateFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCreateFlags2CreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkStructureType](VkStructureType.md).
