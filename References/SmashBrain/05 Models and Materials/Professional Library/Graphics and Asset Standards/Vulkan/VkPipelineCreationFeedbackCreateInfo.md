---
title: "VkPipelineCreationFeedbackCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCreationFeedbackCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineCreationFeedbackCreateInfo - Request for feedback about the creation of a pipeline

## C Specification

Feedback about the creation of a particular pipeline object can be obtained
by adding a `VkPipelineCreationFeedbackCreateInfo` structure to the
`pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md),
[VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md),
[VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md),
[VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md),
or [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md).
The `VkPipelineCreationFeedbackCreateInfo` structure is defined as:

```c
typedef struct VkPipelineCreationFeedbackCreateInfo {
    VkStructureType                sType;
    const void*                    pNext;
    VkPipelineCreationFeedback*    pPipelineCreationFeedback;
    uint32_t                       pipelineStageCreationFeedbackCount;
    VkPipelineCreationFeedback*    pPipelineStageCreationFeedbacks;
} VkPipelineCreationFeedbackCreateInfo;
```

```c
typedef VkPipelineCreationFeedbackCreateInfo VkPipelineCreationFeedbackCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pPipelineCreationFeedback` is a pointer to a
    `VkPipelineCreationFeedback` structure.
  * `pipelineStageCreationFeedbackCount` is the number of elements in
    `pPipelineStageCreationFeedbacks`.
  * `pPipelineStageCreationFeedbacks` is a pointer to an array of
    `pipelineStageCreationFeedbackCount`
    `VkPipelineCreationFeedback` structures.

## Description

An implementation should write pipeline creation feedback to
`pPipelineCreationFeedback` and may write pipeline stage creation
feedback to `pPipelineStageCreationFeedbacks`.
An implementation must set or clear the
`VK_PIPELINE_CREATION_FEEDBACK_VALID_BIT` in
`VkPipelineCreationFeedback`::`flags` for
`pPipelineCreationFeedback` and every element of
`pPipelineStageCreationFeedbacks`.

**NOTE**
One common scenario for an implementation to skip per-stage feedback is when
`VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT` is
set in `pPipelineCreationFeedback`.

When chained to
[VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md),
[VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md),
or
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), the `i` element of
`pPipelineStageCreationFeedbacks` corresponds to the `i` element of
[VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages`,
[VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages`,
or
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pStages`.
When chained to [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), the first element of
`pPipelineStageCreationFeedbacks` corresponds to
[VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)::`stage`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_CREATION_FEEDBACK_CREATE_INFO`
*  `pPipelineCreationFeedback` must be a valid pointer to a `VkPipelineCreationFeedback` structure
*  If `pipelineStageCreationFeedbackCount` is not `0`, `pPipelineStageCreationFeedbacks` must be a valid pointer to an array of `pipelineStageCreationFeedbackCount` `VkPipelineCreationFeedback` structures

### Structure Chaining
Extends the structures::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)
  * [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md)
  * [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)
  * [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)

## See Also

reflink:VK_EXT_pipeline_creation_feedback, reflink:VK_VERSION_1_3, [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), `VkPipelineCreationFeedback`, [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCreationFeedbackCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkStructureType](VkStructureType.md).
