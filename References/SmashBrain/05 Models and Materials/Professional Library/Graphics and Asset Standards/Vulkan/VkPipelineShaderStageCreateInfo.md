---
title: "VkPipelineShaderStageCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineShaderStageCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineShaderStageCreateInfo - Structure specifying parameters of a newly created pipeline shader stage

## C Specification

The `VkPipelineShaderStageCreateInfo` structure is defined as:

```c
typedef struct VkPipelineShaderStageCreateInfo {
    VkStructureType                     sType;
    const void*                         pNext;
    VkPipelineShaderStageCreateFlags    flags;
    VkShaderStageFlagBits               stage;
    VkShaderModule                      module;
    const char*                         pName;
    const VkSpecializationInfo*         pSpecializationInfo;
} VkPipelineShaderStageCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkPipelineShaderStageCreateFlagBits](VkPipelineShaderStageCreateFlagBits.md)
    specifying how the pipeline shader stage will be generated.
  * `stage` is a [VkShaderStageFlagBits](VkShaderStageFlagBits.md) value specifying a single
    pipeline stage.
  * `module` is
    optionally
    a `VkShaderModule` object containing the shader code for this stage.
    The implementation must not access this object outside of the duration
    of the command this structure is passed to.
  * `pName` is a pointer to a null-terminated UTF-8 string specifying
    the entry point name of the shader for this stage.
  * `pSpecializationInfo` is a pointer to a `VkSpecializationInfo`
    structure, as described in
    [Specialization Constants](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-specialization-constants), or
    `NULL`.

## Description

If `module` is not dlink:VK_NULL_HANDLE, the shader code used by the
pipeline is defined by `module`.
If `module` is dlink:VK_NULL_HANDLE, the shader code is defined by the
chained [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) if present.

If the [`shaderModuleIdentifier`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderModuleIdentifier)
feature is enabled, applications can omit shader code for `stage` and
instead provide a module identifier.
This is done by including a
[VkPipelineShaderStageModuleIdentifierCreateInfoEXT](VkPipelineShaderStageModuleIdentifierCreateInfoEXT.md) structure with
`identifierSize` not equal to 0 in the `pNext` chain.
A shader stage created in this way is equivalent to one created using a
shader module with the same identifier.
The identifier allows an implementation to look up a pipeline without
consuming a valid SPIR-V module.
If a pipeline is not found, pipeline compilation is not possible and the
implementation must fail as specified by
`VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT`.

When an identifier is used in lieu of a shader module, implementations may
fail pipeline compilation with `VK_PIPELINE_COMPILE_REQUIRED` for any
reason.

**NOTE**
The rationale for the relaxed requirement on implementations to return a
pipeline with [VkPipelineShaderStageModuleIdentifierCreateInfoEXT](VkPipelineShaderStageModuleIdentifierCreateInfoEXT.md) is
that layers or tools may intercept pipeline creation calls and require the
full SPIR-V context to operate correctly.
ICDs are not expected to fail pipeline compilation if the pipeline exists in
a cache somewhere.

Applications can use identifiers when creating pipelines with
`VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`.
When creating such pipelines, `VK_SUCCESS` may be returned, but
subsequently fail when referencing the pipeline in a
`VkPipelineLibraryCreateInfoKHR` struct.
Applications must allow pipeline compilation to fail during link steps with
`VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT` as it may
not be possible to determine if a pipeline can be created from identifiers
until the link step.

### Valid Usage

  * 
    If the `descriptorHeap` feature is not
    enabled,
    [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md)::`mappingCount`
    must be 0
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_DATA_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_RESOURCE_HEAP_DATA_EXT`, the mapped
    resource in the shader must be a variable with a structure type
    decorated with `Block` in the `Uniform` {StorageClass}
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_DATA_EXT`, the mapped structure
    must not be larger than
    `maxPushDataSize` minus the
    `pushDataOffset` used in the mapping
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT`, or
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`, and there
    is a variable in the shader that matches the mapping, the `stage`
    must be a ray tracing stage
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT`, the sum of
    mapped structure size and `shaderRecordDataOffset` used in the
    mapping must not be larger than
    `maxShaderGroupStride`
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`, or
    `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, the mapped
    resource in the shader must be one of:
    * A variable with a structure type decorated with `Block` in the
     `Uniform` {StorageClass}
    * A variable with a structure type decorated with `BufferBlock` in the
     `Uniform` {StorageClass}
    * A variable with a structure type decorated with `Block` in the
     `StorageBuffer` {StorageClass}
    * A `OpTypeAccelerationStructureKHR` variable
    * A `OpTypeAccelerationStructureNV` variable
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, the
    `OpArrayLength`
or `OpUntypedArrayLengthKHR`
    instruction must not be used on that resource
  * 
    If the `pNext` chain specifies a descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_CONSTANT_OFFSET_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, or
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    and the mapped resource declaration is an array, the
    `pEmbeddedSampler` member of the corresponding mapping structure
    must be `NULL`

  * 
    If the [`geometryShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-geometryShader) feature is not
    enabled, `stage` must not be `VK_SHADER_STAGE_GEOMETRY_BIT`
  * 
    If the [`tessellationShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tessellationShader) feature
    is not enabled, `stage` must not be
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` or
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`
  * 
    If the [`meshShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-meshShader) feature is not enabled,
    `stage` must not be `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    If the [`taskShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-taskShader) feature is not enabled,
    `stage` must not be `VK_SHADER_STAGE_TASK_BIT_EXT`

  * 
    If the [`clustercullingShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clustercullingShader)
    feature is not enabled, `stage` must not be
    `VK_SHADER_STAGE_CLUSTER_CULLING_BIT_HUAWEI`
  * 
    `stage` must not be `VK_SHADER_STAGE_ALL_GRAPHICS`, or
    `VK_SHADER_STAGE_ALL`
  * 
    `pName` must be the name of an `OpEntryPoint` in `module`
    with an execution model that matches `stage`
  * 
    If the identified entry point includes any variable in its interface
    that is declared with the `SampleMask` `BuiltIn` decoration, that
    variable must not have an array size greater than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxSampleMaskWords`
  * 
    If `stage` is `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` or
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, and the identified
    entry point has an `OpExecutionMode` instruction specifying a patch
    size with `OutputVertices`, the patch size must be greater than `0`
    and less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxTessellationPatchSize`
  * 
    If `stage` is `VK_SHADER_STAGE_GEOMETRY_BIT`, the identified
    entry point must have an `OpExecutionMode` instruction specifying a
    maximum output vertex count that is greater than `0` and less than or
    equal to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxGeometryOutputVertices`
  * 
    If `stage` is `VK_SHADER_STAGE_GEOMETRY_BIT`, the identified
    entry point must have an `OpExecutionMode` instruction specifying an
    invocation count that is greater than `0` and less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxGeometryShaderInvocations`
  * 
    If `stage` is either `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, or
    `VK_SHADER_STAGE_GEOMETRY_BIT`, and the identified entry point
    writes to `Layer` for any primitive, it must write the same value to
    `Layer` for all vertices of a given primitive
  * 
    If `stage` is either `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, or
    `VK_SHADER_STAGE_GEOMETRY_BIT`, and the identified entry point
    writes to `ViewportIndex` for any primitive, it must write the same
    value to `ViewportIndex` for all vertices of a given primitive
  * 
    If `stage` is `VK_SHADER_STAGE_FRAGMENT_BIT`, and the identified
    entry point writes to `FragDepth` in any execution path, all
    execution paths that are not exclusive to helper invocations must
    either discard the fragment, or write or initialize the value of
    `FragDepth`
  * 
    If `stage` is `VK_SHADER_STAGE_FRAGMENT_BIT`, and the identified
    entry point writes to `FragStencilRefEXT` in any execution path, all
    execution paths that are not exclusive to helper invocations must
    either discard the fragment, or write or initialize the value of
    `FragStencilRefEXT`
  * 
    If `flags` has the
    `VK_PIPELINE_SHADER_STAGE_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT`
    flag set, the [`subgroupSizeControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroupSizeControl) feature must be enabled
  * 
    If `flags` has the
    `VK_PIPELINE_SHADER_STAGE_CREATE_REQUIRE_FULL_SUBGROUPS_BIT` flag
    set, the [`computeFullSubgroups`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-computeFullSubgroups)
    feature must be enabled
  * 
    If `flags` includes
    `VK_PIPELINE_SHADER_STAGE_CREATE_REQUIRE_FULL_SUBGROUPS_BIT`,
    `stage` must be
    one of `VK_SHADER_STAGE_MESH_BIT_EXT`,
    `VK_SHADER_STAGE_TASK_BIT_EXT`, or
    `VK_SHADER_STAGE_COMPUTE_BIT`
  * 
    If a [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md) structure
    is included in the `pNext` chain, `flags` must not have the
    `VK_PIPELINE_SHADER_STAGE_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT`
    flag set
  * 
    If a [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md) structure
    is included in the `pNext` chain, the
    [`subgroupSizeControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroupSizeControl) feature
    must be enabled, and `stage` must be a valid bit specified in
    [`requiredSubgroupSizeStages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-requiredSubgroupSizeStages)
  * 
    If a [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md) structure
    is included in the `pNext` chain and `stage` is
    `VK_SHADER_STAGE_COMPUTE_BIT`,
`VK_SHADER_STAGE_MESH_BIT_EXT`, or `VK_SHADER_STAGE_TASK_BIT_EXT`,
    the local workgroup size of the shader must be less than or equal to
    the product of
    [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md)::`requiredSubgroupSize`
    and [`maxComputeWorkgroupSubgroups`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxComputeWorkgroupSubgroups)
  * 
    If a [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md) structure
    is included in the `pNext` chain, and `flags` has the
    `VK_PIPELINE_SHADER_STAGE_CREATE_REQUIRE_FULL_SUBGROUPS_BIT` flag
    set, the local workgroup size in the X dimension of the pipeline must
    be a multiple of
    [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md)::`requiredSubgroupSize`
  * 
    If `flags` has both the
    `VK_PIPELINE_SHADER_STAGE_CREATE_REQUIRE_FULL_SUBGROUPS_BIT` and
    `VK_PIPELINE_SHADER_STAGE_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT`
    flags set, the local workgroup size in the X dimension of the pipeline
    must be a multiple of [`maxSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSubgroupSize)
  * 
    If `flags` has the
    `VK_PIPELINE_SHADER_STAGE_CREATE_REQUIRE_FULL_SUBGROUPS_BIT` flag
    set and `flags` does not have the
    `VK_PIPELINE_SHADER_STAGE_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT`
    flag set and no
    [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md) structure is
    included in the `pNext` chain, the local workgroup size in the X
    dimension of the pipeline must be a multiple of [`subgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subgroupSize)
  * 
    If `module` uses the `OpTypeCooperativeMatrixKHR` instruction
    with a `Scope` equal to `Subgroup`, then the local workgroup size
    in the X dimension of the pipeline must be a multiple of the
    [effective subgroup size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-builtin-variables-sgs)
  * 
    If `module` uses the `OpTypeCooperativeMatrixKHR` instruction
    with a `Scope` equal to `Workgroup`, then the local workgroup size
    in the X dimension of the pipeline must be a multiple of the
    [effective subgroup size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-builtin-variables-sgs) and the
    total local workgroup size must be a power of two multiple of the
    [effective subgroup size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-builtin-variables-sgs) and must
    be less than or equal to
    [cooperativeMatrixWorkgroupScopeMaxWorkgroupSize](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-cooperativeMatrixWorkgroupScopeMaxWorkgroupSize)

  * 
    If a shader module identifier is not specified for this `stage`,
    `module` must be a valid `VkShaderModule`
    , or the `pNext` chain of the parent stext:Vk*CreateInfo structure
    must set [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` to a value
    greater than `0`,
    if none of the following features are enabled:
    * [`graphicsPipelineLibrary`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-graphicsPipelineLibrary)
    * [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5)

  * 
    If a shader module identifier is not specified for this `stage`,
    `module` must be a valid `VkShaderModule`, or
    there must be a valid [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structure in the
    `pNext` chain
    , or the `pNext` chain of the parent stext:Vk*CreateInfo structure
    must set [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` to a value
    greater than `0`,

  * 
    If a shader module identifier is specified for this `stage`, the
    `pNext` chain must not include a [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)
    structure
  * 
    If a shader module identifier is specified for this `stage`,
    `module` must be dlink:VK_NULL_HANDLE
  * 
    If a shader module identifier is not specified, the
    shader code used by the pipeline must be valid as described by the
    [Khronos SPIR-V Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#spirv-spec) after applying the
    specializations provided in `pSpecializationInfo`, if any, and then
    converting all specialization constants into fixed constants

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkPipelineShaderStageModuleIdentifierCreateInfoEXT](VkPipelineShaderStageModuleIdentifierCreateInfoEXT.md), [VkPipelineShaderStageNodeCreateInfoAMDX](VkPipelineShaderStageNodeCreateInfoAMDX.md), [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkShaderModuleValidationCacheCreateInfoEXT](VkShaderModuleValidationCacheCreateInfoEXT.md), or [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkPipelineShaderStageCreateFlagBits](VkPipelineShaderStageCreateFlagBits.md) values
*  `stage` must be a valid [VkShaderStageFlagBits](VkShaderStageFlagBits.md) value
*  If `module` is not dlink:VK_NULL_HANDLE, `module` must be a valid `VkShaderModule` handle
*  `pName` must be a null-terminated UTF-8 string
*  If `pSpecializationInfo` is not `NULL`, `pSpecializationInfo` must be a valid pointer to a valid `VkSpecializationInfo` structure

## See Also

reflink:VK_VERSION_1_0, [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md), tlink:VkPipelineShaderStageCreateFlags, [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), `VkShaderModule`, [VkShaderStageFlagBits](VkShaderStageFlagBits.md), `VkSpecializationInfo`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineShaderStageCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkPipelineShaderStageCreateFlagBits](VkPipelineShaderStageCreateFlagBits.md), [VkPipelineShaderStageModuleIdentifierCreateInfoEXT](VkPipelineShaderStageModuleIdentifierCreateInfoEXT.md), [VkPipelineShaderStageNodeCreateInfoAMDX](VkPipelineShaderStageNodeCreateInfoAMDX.md), [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkShaderModuleValidationCacheCreateInfoEXT](VkShaderModuleValidationCacheCreateInfoEXT.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md).
