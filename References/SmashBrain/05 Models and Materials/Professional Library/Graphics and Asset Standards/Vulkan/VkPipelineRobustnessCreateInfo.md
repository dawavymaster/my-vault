---
title: "VkPipelineRobustnessCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRobustnessCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineRobustnessCreateInfo - Structure controlling the robustness of a newly created pipeline shader stage

## C Specification

The `VkPipelineRobustnessCreateInfo` structure is defined as:

```c
typedef struct VkPipelineRobustnessCreateInfo {
    VkStructureType                       sType;
    const void*                           pNext;
    VkPipelineRobustnessBufferBehavior    storageBuffers;
    VkPipelineRobustnessBufferBehavior    uniformBuffers;
    VkPipelineRobustnessBufferBehavior    vertexInputs;
    VkPipelineRobustnessImageBehavior     images;
} VkPipelineRobustnessCreateInfo;
```

```c
typedef VkPipelineRobustnessCreateInfo VkPipelineRobustnessCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `storageBuffers` sets the behavior of out of bounds accesses made to
    resources bound as:
    * `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`
    * `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`
    * `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`
  * `uniformBuffers` describes the behavior of out of bounds accesses
    made to resources bound as:
    * `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`
    * `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`
    * `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`
    * `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
  * `vertexInputs` describes the behavior of out of bounds accesses made
    to vertex input attributes
  * `images` describes the behavior of out of bounds accesses made to
    resources bound as:
    * `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`
    * `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`

## Description

Resources bound as `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` will have the
robustness behavior that covers its active descriptor type.

The scope of the effect of `VkPipelineRobustnessCreateInfo` depends on
which structure's `pNext` chain it is included in.

  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md),
[VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md),
    [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md): +
    The robustness behavior described by
    `VkPipelineRobustnessCreateInfo` applies to all accesses through
    this pipeline
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md): +
    The robustness behavior described by
    `VkPipelineRobustnessCreateInfo` applies to all accesses emanating
    from the shader code of this shader stage

If `VkPipelineRobustnessCreateInfo` is specified for both a pipeline and
a pipeline stage, the `VkPipelineRobustnessCreateInfo` specified for the
pipeline stage will take precedence.

When `VkPipelineRobustnessCreateInfo` is specified for a pipeline, it
only affects the subset of the pipeline that is specified by the create
info, as opposed to subsets linked from pipeline libraries.
For [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), that subset is specified by
[VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags`.
For [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), that subset is specified by the
specific stages in [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages`.

### Valid Usage
  * 
    If the [`pipelineRobustness`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineRobustness) feature
    is not enabled, `storageBuffers` must be
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_DEVICE_DEFAULT`
  * 
    If the [`pipelineRobustness`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineRobustness) feature
    is not enabled, `uniformBuffers` must be
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_DEVICE_DEFAULT`
  * 
    If the [`pipelineRobustness`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineRobustness) feature
    is not enabled, `vertexInputs` must be
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_DEVICE_DEFAULT`
  * 
    If the [`pipelineRobustness`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineRobustness) feature
    is not enabled, `images` must be
    `VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_DEVICE_DEFAULT`
  * 
    If the [`robustImageAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustImageAccess) feature
    is not supported, `images` must not be
    `VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_ROBUST_IMAGE_ACCESS`
  * 
    If the [`robustBufferAccess2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess2)
    feature is not supported, `storageBuffers` must not be
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2`
  * 
    If the [`robustBufferAccess2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess2)
    feature is not supported, `uniformBuffers` must not be
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2`
  * 
    If the [`robustBufferAccess2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess2)
    feature is not supported, `vertexInputs` must not be
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2`
  * 
    If the [`robustImageAccess2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustImageAccess2) feature
    is not supported, `images` must not be
    `VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_ROBUST_IMAGE_ACCESS_2`
  * 
    If `storageBuffers` is
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2`, and
    either the [`descriptorBindingStorageBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageBufferUpdateAfterBind) feature or the
    [`descriptorBindingStorageTexelBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageTexelBufferUpdateAfterBind) feature is
    enabled on the device, [`robustBufferAccessUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustBufferAccessUpdateAfterBind) must be `VK_TRUE`
  * 
    If `uniformBuffers` is
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2`, and
    either
    the [`descriptorBindingInlineUniformBlockUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingInlineUniformBlockUpdateAfterBind) feature,
    the [`descriptorBindingUniformBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingUniformBufferUpdateAfterBind) feature, or the
    [`descriptorBindingUniformTexelBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingUniformTexelBufferUpdateAfterBind) feature is
    enabled on the device, [`robustBufferAccessUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustBufferAccessUpdateAfterBind) must be `VK_TRUE`
  * 
    If `images` is
    `VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_ROBUST_IMAGE_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_ROBUST_IMAGE_ACCESS_2`, and
    either the [`descriptorBindingStorageImageUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageImageUpdateAfterBind) feature or the
    [`descriptorBindingSampledImageUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingSampledImageUpdateAfterBind) feature is enabled
    on the device, [`robustBufferAccessUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustBufferAccessUpdateAfterBind) must be `VK_TRUE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_ROBUSTNESS_CREATE_INFO`
*  `storageBuffers` must be a valid `VkPipelineRobustnessBufferBehavior` value
*  `uniformBuffers` must be a valid `VkPipelineRobustnessBufferBehavior` value
*  `vertexInputs` must be a valid `VkPipelineRobustnessBufferBehavior` value
*  `images` must be a valid `VkPipelineRobustnessImageBehavior` value

### Structure Chaining
Extends the structures::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)
  * [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)

## See Also

reflink:VK_EXT_pipeline_robustness, reflink:VK_VERSION_1_4, `VkPipelineRobustnessBufferBehavior`, `VkPipelineRobustnessImageBehavior`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRobustnessCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkStructureType](VkStructureType.md).
