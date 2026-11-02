---
title: "VkShaderCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkShaderCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkShaderCreateInfoEXT - Structure specifying parameters of a newly created shader

## C Specification

The `VkShaderCreateInfoEXT` structure is defined as:

```c
typedef struct VkShaderCreateInfoEXT {
    VkStructureType                 sType;
    const void*                     pNext;
    VkShaderCreateFlagsEXT          flags;
    VkShaderStageFlagBits           stage;
    VkShaderStageFlags              nextStage;
    VkShaderCodeTypeEXT             codeType;
    size_t                          codeSize;
    const void*                     pCode;
    const char*                     pName;
    uint32_t                        setLayoutCount;
    const VkDescriptorSetLayout*    pSetLayouts;
    uint32_t                        pushConstantRangeCount;
    const VkPushConstantRange*      pPushConstantRanges;
    const VkSpecializationInfo*     pSpecializationInfo;
} VkShaderCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkShaderCreateFlagBitsEXT](VkShaderCreateFlagBitsEXT.md) describing
    additional parameters of the shader.
  * `stage` is a [VkShaderStageFlagBits](VkShaderStageFlagBits.md) value specifying a single
    shader stage.
  * `nextStage` is a bitmask of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) specifying
    which stages can be used as a logically next bound stage when drawing
    with the shader bound.
    A value of zero indicates this shader stage must be the last one.
  * `codeType` is a `VkShaderCodeTypeEXT` value specifying the type
    of the shader code pointed to by `pCode`.
  * `codeSize` is the size in bytes of the shader code pointed to by
    `pCode`.
  * `pCode` is a pointer to the shader code to use to create the shader.
  * `pName` is a pointer to a null-terminated UTF-8 string specifying
    the entry point name of the shader for this stage.
  * `setLayoutCount` is the number of descriptor set layouts pointed to
    by `pSetLayouts`.
  * `pSetLayouts` is a pointer to an array of
    `VkDescriptorSetLayout` objects used by the shader stage.
    The implementation must not access these objects outside of the
    duration of the command this structure is passed to.
  * `pushConstantRangeCount` is the number of push constant ranges
    pointed to by `pPushConstantRanges`.
  * `pPushConstantRanges` is a pointer to an array of
    [VkPushConstantRange](VkPushConstantRange.md) structures used by the shader stage.
  * `pSpecializationInfo` is a pointer to a `VkSpecializationInfo`
    structure, as described in
    [Specialization Constants](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-specialization-constants), or
    `NULL`.

## Description

When determining [pipeline layout
compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility), compatibility is determined as if the shader was created
with a pipeline layout object that was created with identical values of
`setLayoutCount`, `pSetLayouts`, `pushConstantRangeCount`, and
`pPushConstantRanges`, and with
[VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`flags` set to 0.
If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, the
shader is not considered created with a pipeline layout.

When specifying descriptor heap mappings, only mappings corresponding to
bindings that are actually present in the SPIR-V shader affect compilation.
Mappings are ignored when `codeType` is
`VK_SHADER_CODE_TYPE_BINARY_EXT`.
The resulting compiled binary from two different SPIR-V shaders which would
have identical bit patterns must remain identical even if the mapping
entries vary in any of the following ways:

  * Different numbers of unused mapping structures
  * Different binding counts for unused bindings
  * Unused parameters in mapping structures (e.g. sampler offsets)
  * Ignored parameters in mapping structures
  * Different order of mapping structures, used or unused

NOTE: Calculating the same offset in a mapping via different parameter
values is not guaranteed to provide identical results.

### Valid Usage

  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `codeSize` must be a multiple of 4
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pCode` must point to valid SPIR-V code,
     formatted and packed as described by the Khronos SPIR-V      Specification
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pCode` must adhere to the validation rules
     described by the Validation Rules within a      Module section of the SPIR-V Environment appendix
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pCode` must declare the `Shader` capability
     for SPIR-V code
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pCode` must not declare any capability that is
     not supported by the API, as described by the
     Capabilities section of the SPIR-V      Environment appendix
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and `pCode` declares any of the capabilities
     listed in the SPIR-V Environment
     appendix, one of the corresponding requirements must be satisfied
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pCode` must not declare any SPIR-V extension
     that is not supported by the API, as described by the
     Extension section of the SPIR-V      Environment appendix
  * 
     If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and `pCode` declares any of the SPIR-V extensions
     listed in the SPIR-V Environment
     appendix, one of the corresponding requirements must be satisfied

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
    If `stage` is not `VK_SHADER_STAGE_TASK_BIT_EXT`,
    `VK_SHADER_STAGE_MESH_BIT_EXT`, `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`, or
    `VK_SHADER_STAGE_FRAGMENT_BIT`, `flags` must not include
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
  * 
    If `stage` is not `VK_SHADER_STAGE_FRAGMENT_BIT`, `flags`
    must not include
    `VK_SHADER_CREATE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_EXT`
  * 
    If the [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature is not enabled,
    `flags` must not include
    `VK_SHADER_CREATE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_EXT`
  * 
    If `stage` is not `VK_SHADER_STAGE_FRAGMENT_BIT`, `flags`
    must not include
    `VK_SHADER_CREATE_FRAGMENT_DENSITY_MAP_ATTACHMENT_BIT_EXT`
  * 
    If the [`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap) feature
    is not enabled, `flags` must not include
    `VK_SHADER_CREATE_FRAGMENT_DENSITY_MAP_ATTACHMENT_BIT_EXT`
  * 
    If `flags` includes
    `VK_SHADER_CREATE_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_EXT`,
    the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature must be enabled
  * 
    If `flags` includes
    `VK_SHADER_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT_EXT`, the
    [`subgroupSizeControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroupSizeControl) feature
    must be enabled
  * 
    If `flags` includes
    `VK_SHADER_CREATE_REQUIRE_FULL_SUBGROUPS_BIT_EXT`, the
    [`computeFullSubgroups`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-computeFullSubgroups) feature
    must be enabled
  * 
    If `flags` includes
    `VK_SHADER_CREATE_INDIRECT_BINDABLE_BIT_EXT`, then the
    [[VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md)::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommands)
    feature must be enabled
  * 
    If `flags` includes
    `VK_SHADER_CREATE_INDIRECT_BINDABLE_BIT_EXT`, then the identified
    entry point must not specify `Xfb` execution mode
  * 
    If `flags` includes
    `VK_SHADER_CREATE_REQUIRE_FULL_SUBGROUPS_BIT_EXT`, `stage` must
    be
    one of `VK_SHADER_STAGE_MESH_BIT_EXT`,
    `VK_SHADER_STAGE_TASK_BIT_EXT`, or
    `VK_SHADER_STAGE_COMPUTE_BIT`
  * 
    If `stage` is not `VK_SHADER_STAGE_COMPUTE_BIT`, `flags`
    must not include `VK_SHADER_CREATE_DISPATCH_BASE_BIT_EXT`
  * 
    If `stage` is not `VK_SHADER_STAGE_MESH_BIT_EXT`, `flags`
    must not include `VK_SHADER_CREATE_NO_TASK_SHADER_BIT_EXT`
  * 
    If `flags` includes both
    `VK_SHADER_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT_EXT` and
    `VK_SHADER_CREATE_REQUIRE_FULL_SUBGROUPS_BIT_EXT`, the local
    workgroup size in the X dimension of the shader must be a multiple of
    [`maxSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSubgroupSize)
  * 
    If `flags` includes
    `VK_SHADER_CREATE_REQUIRE_FULL_SUBGROUPS_BIT_EXT` but not
    `VK_SHADER_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT_EXT` and no
    `VkShaderRequiredSubgroupSizeCreateInfoEXT` structure is included in
    the `pNext` chain, the local workgroup size in the X dimension of
    the shader must be a multiple of
    [`subgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subgroupSize)
  * 
    `stage` must not be `VK_SHADER_STAGE_ALL_GRAPHICS` or
    `VK_SHADER_STAGE_ALL`
  * 
    If the [`tessellationShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tessellationShader) feature
    is not enabled, `stage` must not be
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` or
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`
  * 
    If the [`geometryShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-geometryShader) feature is not
    enabled, `stage` must not be `VK_SHADER_STAGE_GEOMETRY_BIT`
  * 
    If the [`taskShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-taskShader) feature is not enabled,
    `stage` must not be `VK_SHADER_STAGE_TASK_BIT_EXT`
  * 
    If the [`meshShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-meshShader) feature is not enabled,
    `stage` must not be `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    `stage` must not be
    `VK_SHADER_STAGE_SUBPASS_SHADING_BIT_HUAWEI`
  * 
    `stage` must not be
    `VK_SHADER_STAGE_CLUSTER_CULLING_BIT_HUAWEI`
  * 
    If `stage` is `VK_SHADER_STAGE_VERTEX_BIT`, `nextStage`
    must not include any bits other than
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`, and
    `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    If the [`tessellationShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tessellationShader) feature
    is not enabled, `nextStage` must not include
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` or
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`
  * 
    If the [`geometryShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-geometryShader) feature is not
    enabled, `nextStage` must not include
    `VK_SHADER_STAGE_GEOMETRY_BIT`
  * 
    If `stage` is `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `nextStage` must not include any bits other than
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`
  * 
    If `stage` is `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `nextStage` must not include any bits other than
    `VK_SHADER_STAGE_GEOMETRY_BIT` and
    `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    If `stage` is `VK_SHADER_STAGE_GEOMETRY_BIT`, `nextStage`
    must not include any bits other than `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    If `stage` is `VK_SHADER_STAGE_FRAGMENT_BIT` or
    `VK_SHADER_STAGE_COMPUTE_BIT`, `nextStage` must be 0
  * 
    If `stage` is `VK_SHADER_STAGE_TASK_BIT_EXT`, `nextStage`
    must not include any bits other than `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    If `stage` is `VK_SHADER_STAGE_MESH_BIT_EXT`, `nextStage`
    must not include any bits other than `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pName`
    must be the name of an `OpEntryPoint` in `pCode` with an
    execution model that matches `stage`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_BINARY_EXT`, `pCode`
    must be aligned to `16` bytes
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, `pCode`
    must be aligned to `4` bytes
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and the
    identified entry point includes any variable in its interface that is
    declared with the `SampleMask` `BuiltIn` decoration, that variable
    must not have an array size greater than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxSampleMaskWords`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` or
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, and the identified
    entry point has an `OpExecutionMode` instruction specifying a patch
    size with `OutputVertices`, the patch size must be greater than `0`
    and less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxTessellationPatchSize`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is `VK_SHADER_STAGE_GEOMETRY_BIT`, the identified entry
    point must have an `OpExecutionMode` instruction specifying a
    maximum output vertex count that is greater than `0` and less than or
    equal to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxGeometryOutputVertices`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is `VK_SHADER_STAGE_GEOMETRY_BIT`, the identified entry
    point must have an `OpExecutionMode` instruction specifying an
    invocation count that is greater than `0` and less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxGeometryShaderInvocations`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is a
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and the identified entry point writes to `Layer` for any
    primitive, it must write the same value to `Layer` for all vertices
    of a given primitive
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is a
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and the identified entry point writes to `ViewportIndex` for
    any primitive, it must write the same value to `ViewportIndex` for
    all vertices of a given primitive
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is `VK_SHADER_STAGE_FRAGMENT_BIT`, and the identified
    entry point writes to `FragDepth` in any execution path, all
    execution paths that are not exclusive to helper invocations must
    either discard the fragment, or write or initialize the value of
    `FragDepth`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, the shader
    code in `pCode` must be valid as described by the
    [Khronos SPIR-V Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#spirv-spec) after applying the
    specializations provided in `pSpecializationInfo`, if any, and then
    converting all specialization constants into fixed constants
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `pCode` must contain an `OpExecutionMode` instruction specifying
    the type of subdivision
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    `stage` is `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `pCode` must contain an `OpExecutionMode` instruction specifying
    the output patch size
  * 
    Any two elements of `pPushConstantRanges` must not include the same
    stage in `stageFlags`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`,
    `flags` does not include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
    and if a push constant block is declared in a shader, then an element of
    `pPushConstantRanges`->stageFlags must match `stage`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`,
    `flags` does not include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
    and if a push constant block is declared in a shader, the block must be
    contained inside the element of `pPushConstantRanges` that matches
    the stage
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`,
    `flags` does not include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
    and a [resource variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) is declared in a
    shader, the corresponding descriptor set in `pSetLayouts` must
    match the shader stage
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`,
    `flags` does not include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
    and a [resource variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) is declared in a
    shader,
    and the descriptor type is not `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`,
    the corresponding descriptor set in `pSetLayouts` must match the
    descriptor type
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`,
    `flags` does not include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
    and a [resource variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) is declared in a shader
    as an array, the corresponding descriptor set in `pSetLayouts` must
    match the descriptor count
  * 
    If `setLayoutCount` is not 0, pSetLayouts is not `NULL`,
    and `flags` does not include
    `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR`,
    then `pSetLayouts` must be a valid pointer to an array of
    `setLayoutCount` valid `VkDescriptorSetLayout` handles
  * 
    If `setLayoutCount` is not 0, pSetLayouts is not `NULL`, and
    `flags` includes `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR`,
    then `pSetLayouts` must be a valid pointer to an array of
    `setLayoutCount` `VkDescriptorSetLayout` or `VK_NULL_HANDLE`
    handles
  * 
    If `stage` is `VK_SHADER_STAGE_COMPUTE_BIT`, then `flags`
    must not include `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR`
  * 
    If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`,
    it must not include `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR`
  * 
    If `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`,
    `flags` does not include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
    and a [resource variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) is declared in a shader
    as an array of descriptors, then the descriptor type of that variable
    must not be `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
  * 
    If the [shader64BitIndexing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shader64BitIndexing) feature is
    not enabled, `flags` must not contain
    `VK_SHADER_CREATE_64_BIT_INDEXING_BIT_EXT`
  * 
    `setLayoutCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxBoundDescriptorSets`
  * 
    If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`,
    `setLayoutCount` must be 0
  * 
    If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`,
    `pSetLayouts` must be `NULL`
  * 
    If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`,
    `pushConstantRangeCount` must be 0
  * 
    If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`,
    `pPushConstantRanges` must be `NULL`
  * 
    If `flags` includes `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`,
    and `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, all shader
    variables in the [shader resource interface](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) with
    a `DescriptorSet` and `Binding` decoration must have a mapping
    declared in
    [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md)::`pMappings`
  * 
    `stage` must not contain `VK_SHADER_STAGE_RAYGEN_BIT_KHR`,
    `VK_SHADER_STAGE_ANY_HIT_BIT_KHR`,
    `VK_SHADER_STAGE_CLOSEST_HIT_BIT_KHR`,
    `VK_SHADER_STAGE_MISS_BIT_KHR`,
    `VK_SHADER_STAGE_INTERSECTION_BIT_KHR`, or
    `VK_SHADER_STAGE_CALLABLE_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), or [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkShaderCreateFlagBitsEXT](VkShaderCreateFlagBitsEXT.md) values
*  `stage` must be a valid [VkShaderStageFlagBits](VkShaderStageFlagBits.md) value
*  If `nextStage` is not `0`, `nextStage` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  `codeType` must be a valid `VkShaderCodeTypeEXT` value
*  `pCode` must be a valid pointer to an array of `codeSize` bytes
*  If `pName` is not `NULL`, `pName` must be a null-terminated UTF-8 string
*  If `pushConstantRangeCount` is not `0`, `pPushConstantRanges` must be a valid pointer to an array of `pushConstantRangeCount` valid [VkPushConstantRange](VkPushConstantRange.md) structures
*  If `pSpecializationInfo` is not `NULL`, `pSpecializationInfo` must be a valid pointer to a valid `VkSpecializationInfo` structure
*  `codeSize` must be greater than `0`

## See Also

reflink:VK_EXT_shader_object, `VkDescriptorSetLayout`, [VkPushConstantRange](VkPushConstantRange.md), `VkShaderCodeTypeEXT`, tlink:VkShaderCreateFlagsEXT, [VkShaderStageFlagBits](VkShaderStageFlagBits.md), tlink:VkShaderStageFlags, `VkSpecializationInfo`, [VkStructureType](VkStructureType.md), [vkCreateShadersEXT](vkCreateShadersEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkShaderCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md), [VkPushConstantRange](VkPushConstantRange.md), [VkShaderCreateFlagBitsEXT](VkShaderCreateFlagBitsEXT.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md), [vkCreateShadersEXT](vkCreateShadersEXT.md).
