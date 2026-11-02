---
title: "VkComputePipelineCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkComputePipelineCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkComputePipelineCreateInfo - Structure specifying parameters of a newly created compute pipeline

## C Specification

The `VkComputePipelineCreateInfo` structure is defined as:

```c
typedef struct VkComputePipelineCreateInfo {
    VkStructureType                    sType;
    const void*                        pNext;
    VkPipelineCreateFlags              flags;
    VkPipelineShaderStageCreateInfo    stage;
    VkPipelineLayout                   layout;
    VkPipeline                         basePipelineHandle;
    int32_t                            basePipelineIndex;
} VkComputePipelineCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md) specifying
    how the pipeline will be generated.
  * `stage` is a [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structure
    describing the compute shader.
  * `layout` is the description of binding locations used by both the
    pipeline and descriptor sets used with the pipeline.
    If
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is greater than or
    equal to Vulkan 1.3
or
    `VK_KHR_maintenance4` is enabled
    `layout` must not be accessed by the implementation outside of the
    duration of the command this structure is passed to.
  * `basePipelineHandle` is a pipeline to derive from.
  * `basePipelineIndex` is an index into the `pCreateInfos`
    parameter to use as a pipeline to derive from.

## Description

The parameters `basePipelineHandle` and `basePipelineIndex` are
described in more detail in [Pipeline
Derivatives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pipeline-derivatives).

If the `pNext` chain includes a [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md)
structure, [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md)::`flags` from that
structure is used instead of `flags` from this structure.

### Valid Usage

  * 
    {empty}
    If the `pNext` chain does not include a
    [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md) structure,
    `flags` must be a valid combination of
    [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md) values
  * 
    If `flags` contains the `VK_PIPELINE_CREATE_DERIVATIVE_BIT`
    flag, and `basePipelineIndex` is -1, `basePipelineHandle` must
    be a valid compute `VkPipeline` handle
  * 
    If `flags` contains the `VK_PIPELINE_CREATE_DERIVATIVE_BIT`
    flag, and `basePipelineHandle` is dlink:VK_NULL_HANDLE,
    `basePipelineIndex` must be a valid index into the calling
    command's `pCreateInfos` parameter
  * 
    If `flags` contains the `VK_PIPELINE_CREATE_DERIVATIVE_BIT`
    flag, `basePipelineIndex` must be -1 or `basePipelineHandle`
    must be dlink:VK_NULL_HANDLE
  * 
    If a push constant block is declared in a shader and `layout` is not
    dlink:VK_NULL_HANDLE, a push constant range in `layout` must match
    the shader stage
  * 
    If a push constant block is declared in a shader and `layout` is not
    dlink:VK_NULL_HANDLE, the block must be contained inside the push
    constant range in `layout` that matches the stage
  * 
    If a resource variable is declared in a shader
    and `layout` is not dlink:VK_NULL_HANDLE, the corresponding
    descriptor set in `layout` must match the shader stage
  * 
    If a resource variable is declared in a shader,
    `layout` is not dlink:VK_NULL_HANDLE,
    and the descriptor type is not `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`,
    the corresponding descriptor set in `layout` must match the
    descriptor type
  * 
    If a resource variable is declared in a shader
    as an array and `layout` is not dlink:VK_NULL_HANDLE, the
    corresponding descriptor binding used to create `layout` must have
    a `descriptorCount` that is greater than or equal to the length of
    the array
  * 
    If a resource variable is declared in a shader
    as an array of descriptors, then the descriptor type of that variable
    must not be `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
  * 
    If the shader64BitIndexing feature is
    not enabled, `flags` must not contain
    `VK_PIPELINE_CREATE_2_64_BIT_INDEXING_BIT_EXT`
  * 
    If the `pipelineCreationCacheControl` feature is not enabled, `flags`
    must not include
    `VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT` nor
    `VK_PIPELINE_CREATE_EARLY_RETURN_ON_FAILURE_BIT`
  * 
    If the `pipelineProtectedAccess` feature is not enabled, `flags`
    must not include `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT` nor
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`
  * 
    `flags` must not include both
    `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT` and
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` includes
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, `layout` must
    be dlink:VK_NULL_HANDLE
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` includes
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, all shader variables
    in the shader resource interface with a
    `DescriptorSet` and `Binding` decoration must have a mapping
    declared in
    [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md)::`pMappings`

  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_INTERSECTION_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_AABBS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_ALLOW_MOTION_BIT_NV`
  * 
    If the [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedComputePipelines`
    feature is not enabled,
    `flags` must not include
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`, then the `pNext`
    chain must include a pointer to a valid instance of
    [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md) specifying the address where
    the pipeline's metadata will be saved
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_2_INDIRECT_BINDABLE_BIT_EXT`, then the
    [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md)::`deviceGeneratedCommands`
    feature must be enabled
  * 
    The `stage` member of `stage` must be
    `VK_SHADER_STAGE_COMPUTE_BIT`
  * 
    The shader code for the entry point identified by `stage` and the
    rest of the state identified by this structure must adhere to the
    pipeline linking rules described in the [Shader Interfaces](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces)
    chapter
  * 
    If `layout` is not dlink:VK_NULL_HANDLE, the number of resources in
    `layout` accessible to the compute shader stage must be less than
    or equal to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageResources`
  * 
    If the [`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue) feature is not
    enabled,
    `flags` must not include `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`, the shader specified by
    `stage` must not declare the `ShaderEnqueueAMDX` capability
  * 
    If
    [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md)::`pipelineStageCreationFeedbackCount`
    is not `0`, it must be `1`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR`
  * 
    If the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature is not enabled, `flags` must not include
    `VK_PIPELINE_CREATE_2_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_DISPLACEMENT_MICROMAP_BIT_NV`
  * 
    If `layout` is not dlink:VK_NULL_HANDLE, it must not have been
    created with `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`
  * 
    {empty}
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not
    include `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    `layout` must not be dlink:VK_NULL_HANDLE

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), `VkPipelineCompilerControlCreateInfoAMD`, [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkSubpassShadingPipelineCreateInfoHUAWEI](VkSubpassShadingPipelineCreateInfoHUAWEI.md), or [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `stage` must be a valid [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structure
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  Both of `basePipelineHandle`, and `layout` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structure::
  * `VkPipelineCreateInfoKHR`

## See Also

reflink:VK_VERSION_1_0, `VkPipeline`, tlink:VkPipelineCreateFlags, [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkGetPipelineIndirectMemoryRequirementsNV](vkGetPipelineIndirectMemoryRequirementsNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkComputePipelineCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md), [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [VkStructureType](VkStructureType.md), [VkSubpassShadingPipelineCreateInfoHUAWEI](VkSubpassShadingPipelineCreateInfoHUAWEI.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md), [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkGetPipelineIndirectMemoryRequirementsNV](vkGetPipelineIndirectMemoryRequirementsNV.md).
