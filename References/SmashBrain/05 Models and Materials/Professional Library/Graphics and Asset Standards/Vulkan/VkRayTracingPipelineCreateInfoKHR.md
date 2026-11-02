---
title: "VkRayTracingPipelineCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkRayTracingPipelineCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRayTracingPipelineCreateInfoKHR - Structure specifying parameters of a newly created ray tracing pipeline

## C Specification

The `VkRayTracingPipelineCreateInfoKHR` structure is defined as:

```c
typedef struct VkRayTracingPipelineCreateInfoKHR {
    VkStructureType                                      sType;
    const void*                                          pNext;
    VkPipelineCreateFlags                                flags;
    uint32_t                                             stageCount;
    const VkPipelineShaderStageCreateInfo*               pStages;
    uint32_t                                             groupCount;
    const VkRayTracingShaderGroupCreateInfoKHR*          pGroups;
    uint32_t                                             maxPipelineRayRecursionDepth;
    const VkPipelineLibraryCreateInfoKHR*                pLibraryInfo;
    const VkRayTracingPipelineInterfaceCreateInfoKHR*    pLibraryInterface;
    const VkPipelineDynamicStateCreateInfo*              pDynamicState;
    VkPipelineLayout                                     layout;
    VkPipeline                                           basePipelineHandle;
    int32_t                                              basePipelineIndex;
} VkRayTracingPipelineCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md) specifying
    how the pipeline will be generated.
  * `stageCount` is the number of entries in the `pStages` array.
  * `pStages` is a pointer to an array of `stageCount`
    [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures describing the set of
    the shader stages to be included in the ray tracing pipeline.
  * `groupCount` is the number of entries in the `pGroups` array.
  * `pGroups` is a pointer to an array of `groupCount`
    [VkRayTracingShaderGroupCreateInfoKHR](VkRayTracingShaderGroupCreateInfoKHR.md) structures describing the set
    of the shader stages to be included in each shader group in the ray
    tracing pipeline.
  * `maxPipelineRayRecursionDepth` is the [maximum recursion depth](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-tracing-recursion-depth) of shaders executed by this pipeline.
  * `pLibraryInfo` is a pointer to a
    `VkPipelineLibraryCreateInfoKHR` structure defining pipeline
    libraries to include.
  * `pLibraryInterface` is a pointer to a
    [VkRayTracingPipelineInterfaceCreateInfoKHR](VkRayTracingPipelineInterfaceCreateInfoKHR.md) structure defining
    additional information when using pipeline libraries.
  * `pDynamicState` is a pointer to a
    [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md) structure, and is used to
    indicate which properties of the pipeline state object are dynamic and
    can be changed independently of the pipeline state.
    This can be `NULL`, which means no state in the pipeline is considered
    dynamic.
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

When `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR` is specified, this pipeline
defines a _pipeline library_ which cannot be bound as a ray tracing
pipeline directly.
Instead, pipeline libraries define common shaders and shader groups which
can be included in future pipeline creation.

If pipeline libraries are included in `pLibraryInfo`, shaders defined in
those libraries are treated as if they were defined as additional entries in
`pStages`, appended in the order they appear in the `pLibraries`
array and in the `pStages` array when those libraries were defined.

When referencing shader groups in order to obtain a shader group handle,
groups defined in those libraries are treated as if they were defined as
additional entries in `pGroups`, appended in the order they appear in
the `pLibraries` array and in the `pGroups` array when those
libraries were defined.
The shaders these groups reference are set when the pipeline library is
created, referencing those specified in the pipeline library, not in the
pipeline that includes it.

The default stack size for a pipeline if
`VK_DYNAMIC_STATE_RAY_TRACING_PIPELINE_STACK_SIZE_KHR` is not provided
is computed as described in [Ray Tracing
Pipeline Stack](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-tracing-pipeline-stack).

If the `pNext` chain includes a [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md)
structure, [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md)::`flags` from that
structure is used instead of `flags` from this structure.

If the `pNext` chain includes a
`VkRayTracingPipelineClusterAccelerationStructureCreateInfoNV`
structure, then that structure controls whether cluster acceleration
structures are allowed in this ray tracing pipeline.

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
    be a valid ray tracing `VkPipeline` handle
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
    The shader code for the entry points identified by `pStages`, and
    the rest of the state identified by this structure must adhere to the
    pipeline linking rules described in the Shader Interfaces
    chapter
  * 
    The number of resources in `layout` accessible to each shader stage
    that is used by the pipeline must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageResources`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT` nor
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`
  * 
    If `layout` is not dlink:VK_NULL_HANDLE, it must not have been
    created with `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`, the `stage` member of at
    least one element of `pStages`, including those implicitly added by
    `pLibraryInfo`, must be `VK_SHADER_STAGE_RAYGEN_BIT_KHR`
  * 
    `maxPipelineRayRecursionDepth` must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxRayRecursionDepth`
  * 
    If `flags` includes `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`,
    `pLibraryInterface` must not be `NULL`
  * 
    If `pLibraryInfo` is not `NULL` and its `libraryCount` member is
    greater than `0`, `pLibraryInterface` must not be `NULL`
  * 
    Each element of `pLibraryInfo`->pLibraries must have been created
    with the value of `maxPipelineRayRecursionDepth` equal to that in
    this pipeline
  * 
    If `pLibraryInfo` is not `NULL` and `layout` is not
    dlink:VK_NULL_HANDLE, each element of `pLibraryInfo`->pLibraries
    must have been created with a `layout` that is compatible with the
    `layout` in this pipeline
  * 
    If `pLibraryInfo` is not `NULL`, each element of its
    `pLibraries` member must have been created with values of the
    `maxPipelineRayPayloadSize` and `maxPipelineRayHitAttributeSize`
    members of `pLibraryInterface` equal to those in this pipeline
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`,
    each element of `pLibraryInfo`->pLibraries must have been created
    with the
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`
    bit set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_AABBS_BIT_KHR`, each element of
    `pLibraryInfo`->pLibraries must have been created with the
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_AABBS_BIT_KHR` bit set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR`, each
    element of `pLibraryInfo`->pLibraries must have been created with
    the `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR` bit set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR`,
    each element of `pLibraryInfo`->pLibraries must have been created
    with the
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR` bit
    set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`,
    each element of `pLibraryInfo`->pLibraries must have been created
    with the
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`
    bit set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_INTERSECTION_SHADERS_BIT_KHR`,
    each element of `pLibraryInfo`->pLibraries must have been created
    with the
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_INTERSECTION_SHADERS_BIT_KHR`
    bit set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`, each
    element of `pLibraryInfo`->pLibraries must have been created with
    the `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`
    bit set
  * 
    If the ``VK_KHR_pipeline_library`` extension is not enabled,
    `pLibraryInfo` and `pLibraryInterface` must be `NULL`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR`,
    for each element of `pGroups` with a `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR` or
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`, the
    `anyHitShader` of that element must not be
    `VK_SHADER_UNUSED_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`,
    for each element of `pGroups` with a `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR` or
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`, the
    `closestHitShader` of that element must not be
    `VK_SHADER_UNUSED_KHR`
  * 
    If the [`rayTraversalPrimitiveCulling`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rayTraversalPrimitiveCulling) feature is not enabled, `flags`
    must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_AABBS_BIT_KHR`
  * 
    If the [`rayTraversalPrimitiveCulling`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rayTraversalPrimitiveCulling) feature is not enabled, `flags`
    must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR`
  * 
    `flags` must not include both
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR` and
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_AABBS_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`,
    [`rayTracingPipelineShaderGroupHandleCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rayTracingPipelineShaderGroupHandleCaptureReplay) must be
    enabled
  * 
    If
    [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md)::`rayTracingPipelineShaderGroupHandleCaptureReplay`
    is `VK_TRUE` and the `pShaderGroupCaptureReplayHandle` member of
    any element of `pGroups` is not `NULL`, `flags` must include
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`
  * 
    If `pLibraryInfo` is `NULL` or its `libraryCount` is `0`,
    `stageCount` must not be `0`
  * 
    If `flags` does not include `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`
    and either `pLibraryInfo` is `NULL` or its `libraryCount` is
    `0`, `groupCount` must not be `0`
  * 
    Any element of the `pDynamicStates` member of `pDynamicState`
    must be `VK_DYNAMIC_STATE_RAY_TRACING_PIPELINE_STACK_SIZE_KHR`
  * 
    If
    [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md)::`pipelineStageCreationFeedbackCount`
    is not `0`, it must be equal to `stageCount`
  * 
    The `stage` value in all `pStages` elements must be one of
    `VK_SHADER_STAGE_RAYGEN_BIT_KHR`,
    `VK_SHADER_STAGE_ANY_HIT_BIT_KHR`,
    `VK_SHADER_STAGE_CLOSEST_HIT_BIT_KHR`,
    `VK_SHADER_STAGE_MISS_BIT_KHR`,
    `VK_SHADER_STAGE_INTERSECTION_BIT_KHR`, or
    `VK_SHADER_STAGE_CALLABLE_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR`, at least
    one of the following features must be enabled
    * [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    * [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR`, each
    element of `pLibraryInfo`->pLibraries must have been created with
    the `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR` bit
    set
  * 
    If the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature is not enabled or `flags` does not include
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR`,
    `flags` must not include
    `VK_PIPELINE_CREATE_2_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RAY_TRACING_DISPLACEMENT_MICROMAP_BIT_NV`, each
    element of `pLibraryInfo`->pLibraries must have been created with
    the `VK_PIPELINE_CREATE_RAY_TRACING_DISPLACEMENT_MICROMAP_BIT_NV`
    bit set
  * 
    If the `pNext` chain includes a
    [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md) structure, `flags` must not
    include both
    `VK_PIPELINE_CREATE_2_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR` and
    `VK_PIPELINE_CREATE_2_DISALLOW_OPACITY_MICROMAP_BIT_ARM`
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` includes
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, all libraries linked
    to this pipeline must also have that flag set
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not
    include `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, all
    libraries linked to this pipeline must also not have that flag set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, all libraries linked
    to this pipeline must also have that flag set
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, all libraries linked
    to this pipeline must also not have that flag set
  * 
    {empty}
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not
    include `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    `layout` must not be dlink:VK_NULL_HANDLE

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RAY_TRACING_PIPELINE_CREATE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), `VkRayTracingPipelineClusterAccelerationStructureCreateInfoNV`, or [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `stageCount` is not `0`, `pStages` must be a valid pointer to an array of `stageCount` valid [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures
*  If `groupCount` is not `0`, `pGroups` must be a valid pointer to an array of `groupCount` valid [VkRayTracingShaderGroupCreateInfoKHR](VkRayTracingShaderGroupCreateInfoKHR.md) structures
*  If `pLibraryInfo` is not `NULL`, `pLibraryInfo` must be a valid pointer to a valid `VkPipelineLibraryCreateInfoKHR` structure
*  If `pLibraryInterface` is not `NULL`, `pLibraryInterface` must be a valid pointer to a valid [VkRayTracingPipelineInterfaceCreateInfoKHR](VkRayTracingPipelineInterfaceCreateInfoKHR.md) structure
*  If `pDynamicState` is not `NULL`, `pDynamicState` must be a valid pointer to a valid [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md) structure
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  Both of `basePipelineHandle`, and `layout` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structure::
  * `VkPipelineCreateInfoKHR`

## See Also

reflink:VK_KHR_ray_tracing_pipeline, `VkPipeline`, tlink:VkPipelineCreateFlags, [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineLayout](VkPipelineLayout.md), `VkPipelineLibraryCreateInfoKHR`, [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkRayTracingPipelineInterfaceCreateInfoKHR](VkRayTracingPipelineInterfaceCreateInfoKHR.md), [VkRayTracingShaderGroupCreateInfoKHR](VkRayTracingShaderGroupCreateInfoKHR.md), [VkStructureType](VkStructureType.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRayTracingPipelineCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md), [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md), [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkRayTracingPipelineInterfaceCreateInfoKHR](VkRayTracingPipelineInterfaceCreateInfoKHR.md), [VkRayTracingShaderGroupCreateInfoKHR](VkRayTracingShaderGroupCreateInfoKHR.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [VkStructureType](VkStructureType.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md).
