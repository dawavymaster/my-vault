---
title: "VkPipelineCreationFeedbackFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCreationFeedbackFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineCreationFeedbackFlagBits - Bitmask specifying pipeline or pipeline stage creation feedback

## C Specification

Possible values of the `flags` member of
`VkPipelineCreationFeedback` are:

```c
typedef enum VkPipelineCreationFeedbackFlagBits {
    VK_PIPELINE_CREATION_FEEDBACK_VALID_BIT = 0x00000001,
    VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT = 0x00000002,
    VK_PIPELINE_CREATION_FEEDBACK_BASE_PIPELINE_ACCELERATION_BIT = 0x00000004,
  // Provided by VK_EXT_pipeline_creation_feedback
    VK_PIPELINE_CREATION_FEEDBACK_VALID_BIT_EXT = VK_PIPELINE_CREATION_FEEDBACK_VALID_BIT,
  // Provided by VK_EXT_pipeline_creation_feedback
    VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT_EXT = VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT,
  // Provided by VK_EXT_pipeline_creation_feedback
    VK_PIPELINE_CREATION_FEEDBACK_BASE_PIPELINE_ACCELERATION_BIT_EXT = VK_PIPELINE_CREATION_FEEDBACK_BASE_PIPELINE_ACCELERATION_BIT,
} VkPipelineCreationFeedbackFlagBits;
```

```c
typedef VkPipelineCreationFeedbackFlagBits VkPipelineCreationFeedbackFlagBitsEXT;

```

## Description

  * `VK_PIPELINE_CREATION_FEEDBACK_VALID_BIT` specifies that the
    feedback information is valid.
  * `VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT`
    specifies that a readily usable pipeline or pipeline stage was found in
    the `pipelineCache` specified by the application in the pipeline
    creation command.
An implementation should set the
`VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT` bit
if it was able to avoid the large majority of pipeline or pipeline stage
creation work by using the `pipelineCache` parameter of
[vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md),
[vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md),
[vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md),
[vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md),
or [vkCreateComputePipelines](vkCreateComputePipelines.md).
When an implementation sets this bit for the entire pipeline, it may leave
it unset for any stage.
**NOTE**
Implementations are encouraged to provide a meaningful signal to
applications using this bit.
The intention is to communicate to the application that the pipeline or
pipeline stage was created "`as fast as it gets`" using the pipeline cache
provided by the application.
If an implementation uses an internal cache, it is discouraged from setting
this bit as the feedback would be unactionable.

  * `VK_PIPELINE_CREATION_FEEDBACK_BASE_PIPELINE_ACCELERATION_BIT`
    specifies that the base pipeline specified by the
    `basePipelineHandle` or `basePipelineIndex` member of the
    stext:Vk*PipelineCreateInfo structure was used to accelerate the
    creation of the pipeline.
An implementation should set the
`VK_PIPELINE_CREATION_FEEDBACK_BASE_PIPELINE_ACCELERATION_BIT` bit if it
was able to avoid a significant amount of work by using the base pipeline.
**NOTE**
While "`significant amount of work`" is subjective, implementations are
encouraged to provide a meaningful signal to applications using this bit.
For example, a 1% reduction in duration may not warrant setting this bit,
while a 50% reduction would.

## See Also

reflink:VK_EXT_pipeline_creation_feedback, reflink:VK_VERSION_1_3, `VkPipelineCreationFeedback`, [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), tlink:VkPipelineCreationFeedbackFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCreationFeedbackFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md), [vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md).
