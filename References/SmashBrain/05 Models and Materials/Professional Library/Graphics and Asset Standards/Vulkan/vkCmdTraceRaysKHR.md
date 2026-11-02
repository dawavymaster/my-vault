---
title: "vkCmdTraceRaysKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/raytracing.adoc"
license: "CC-BY-4.0"
---

# vkCmdTraceRaysKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/raytracing.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdTraceRaysKHR - Initialize a ray tracing dispatch

## C Specification

To dispatch ray tracing use:

```c
void vkCmdTraceRaysKHR(
    VkCommandBuffer                             commandBuffer,
    const VkStridedDeviceAddressRegionKHR*      pRaygenShaderBindingTable,
    const VkStridedDeviceAddressRegionKHR*      pMissShaderBindingTable,
    const VkStridedDeviceAddressRegionKHR*      pHitShaderBindingTable,
    const VkStridedDeviceAddressRegionKHR*      pCallableShaderBindingTable,
    uint32_t                                    width,
    uint32_t                                    height,
    uint32_t                                    depth);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pRaygenShaderBindingTable` is a
    `VkStridedDeviceAddressRegionKHR` that holds the shader binding
    table data for the ray generation shader stage.
  * `pMissShaderBindingTable` is a `VkStridedDeviceAddressRegionKHR`
    that holds the shader binding table data for the miss shader stage.
  * `pHitShaderBindingTable` is a `VkStridedDeviceAddressRegionKHR`
    that holds the shader binding table data for the hit shader stage.
  * `pCallableShaderBindingTable` is a
    `VkStridedDeviceAddressRegionKHR` that holds the shader binding
    table data for the callable shader stage.
  * `width` is the width of the ray trace query dimensions.
  * `height` is the height of the ray trace query dimensions.
  * `depth` is the depth of the ray trace query dimensions.

## Description

When the command is executed, a ray generation group of $`width`
{times} `height` {times} `depth`$ rays is assembled.

### Valid Usage

  * 
    If the `shaderObject` feature is not
    enabled, a
    valid pipeline must be bound to the pipeline bind point used by this
    command
  * 
    If a bound shader
, or data graph pipeline,
    was created with a pipeline layout and
    statically uses a set _n_, a descriptor set must have been bound to _n_
    at the same pipeline bind point, with layouts compatible for set _n_
    with the layout(s) used to create the shader, as described in
    `descriptors-compatibility`
  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    any resource accessed by bound shaders
, or a bound data graph pipeline,
    must not be a protected resource
  * 
    Descriptors in each bound descriptor set, specified via
    [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), must be valid if they are accessed as
    described by descriptor validity by
    the `VkPipeline` bound to the pipeline bind point used by this
    command and the bound `VkPipeline` was not created with
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If the descriptors used by the `VkPipeline` bound to the pipeline
    bind point were specified via [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), the bound
    `VkPipeline` must have been created without
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    Descriptors in bound descriptor buffers, specified via
    [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md), must be valid if they are
    dynamically used by the `VkPipeline` bound to the pipeline bind
    point used by this command and the bound `VkPipeline` was created
    with `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If the descriptors used by the `VkPipeline` bound to the pipeline
    bind point were specified via [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md),
    the bound `VkPipeline` must have been created with
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If a descriptor is dynamically used with a `VkPipeline` created with
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`,
    or a `VkShaderEXT` created with a `VkDescriptorSetLayout` that
    was created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`,
    the descriptor memory must be resident
  * 
    If a `VkSampler` created with `magFilter` or `minFilter`
    equal to `VK_FILTER_LINEAR`,
    `reductionMode` equal to
    `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE`,
    and `compareEnable` equal to `VK_FALSE` is used to sample a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT`
  * 
    If a `VkSampler` created with `magFilter` or `minFilter`
    equal to `VK_FILTER_LINEAR` and `reductionMode` equal to either
    `VK_SAMPLER_REDUCTION_MODE_MIN` or
    `VK_SAMPLER_REDUCTION_MODE_MAX` is used to sample a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT`
  * 
    If a `VkSampler` created with `mipmapMode` equal to
    `VK_SAMPLER_MIPMAP_MODE_LINEAR`,
    `reductionMode` equal to
    `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE`,
    and `compareEnable` equal to `VK_FALSE` is used to sample a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT`
  * 
    If a `VkSampler` created with `mipmapMode` equal to
    `VK_SAMPLER_MIPMAP_MODE_LINEAR` and `reductionMode` equal to
    either `VK_SAMPLER_REDUCTION_MODE_MIN` or
    `VK_SAMPLER_REDUCTION_MODE_MAX` is used to sample a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT`
  * 
    If a `VkSampler` created with `unnormalizedCoordinates` equal to
    `VK_TRUE` is used to sample a `VkImageView` as a result of this
    command, then the image view's `levelCount` and `layerCount`
    must be 1
  * 
    If a `VkSampler` created with `unnormalizedCoordinates` equal to
    `VK_TRUE` is used to sample a `VkImageView` as a result of this
    command, then the image view's `viewType` must be
    `VK_IMAGE_VIEW_TYPE_1D` or `VK_IMAGE_VIEW_TYPE_2D`
  * 
    If a `VkSampler` created with `unnormalizedCoordinates` equal to
    `VK_TRUE` is used to sample a `VkImageView` as a result of this
    command, then the sampler must not be used with any of the SPIR-V
    `OpImageSample*` or `OpImageSparseSample*` instructions with
    `ImplicitLod`, `Dref` or `Proj` in their name
  * 
    If a `VkSampler` created with `unnormalizedCoordinates` equal to
    `VK_TRUE` is used to sample a `VkImageView` as a result of this
    command, then the sampler must not be used with any of the SPIR-V
    `OpImageSample*` or `OpImageSparseSample*` instructions that include a
    LOD bias or any offset values
  * 
    If a `VkImageView` is sampled with
    depth comparison, the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_DEPTH_COMPARISON_BIT`
  * 
    If a `VkImageView` is accessed using atomic operations as a result
    of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_STORAGE_IMAGE_ATOMIC_BIT`
  * 
    If a `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor is
    accessed using atomic operations as a result of this command, then the
    storage texel buffer's format     features must contain
    `VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_ATOMIC_BIT`
  * 
    If a `VkImageView` is sampled with `VK_FILTER_CUBIC_EXT` as a
    result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_CUBIC_BIT_EXT`
  * 
    If
    the `VK_EXT_filter_cubic` extension is not enabled and
    any `VkImageView` is sampled with `VK_FILTER_CUBIC_EXT` as a
    result of this command, it must not have a `VkImageViewType` of
    `VK_IMAGE_VIEW_TYPE_3D`, `VK_IMAGE_VIEW_TYPE_CUBE`, or
    `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY`
  * 
    Any `VkImageView` being sampled with `VK_FILTER_CUBIC_EXT` as a
    result of this command must have a `VkImageViewType` and format
    that supports cubic filtering, as specified by
    [VkFilterCubicImageViewImageFormatPropertiesEXT](VkFilterCubicImageViewImageFormatPropertiesEXT.md)::`filterCubic`
    returned by [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)
  * 
    Any `VkImageView` being sampled with `VK_FILTER_CUBIC_EXT` with
    a reduction mode of either `VK_SAMPLER_REDUCTION_MODE_MIN` or
    `VK_SAMPLER_REDUCTION_MODE_MAX` as a result of this command must
    have a `VkImageViewType` and format that supports cubic filtering
    together with minmax filtering, as specified by
    [VkFilterCubicImageViewImageFormatPropertiesEXT](VkFilterCubicImageViewImageFormatPropertiesEXT.md)::`filterCubicMinmax`
    returned by [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)
  * 
    If the `cubicRangeClamp` feature is
    not enabled, then any `VkImageView` being sampled as a result of
    this command must not have a
    `VkSamplerReductionModeCreateInfo`::`reductionMode` equal to
    `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE_RANGECLAMP_QCOM`
  * 
    Any `VkImageView` being sampled with a
    `VkSamplerReductionModeCreateInfo`::`reductionMode` equal to
    `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE_RANGECLAMP_QCOM` as a
    result of this command must sample with `VK_FILTER_CUBIC_EXT`
  * 
    If the `selectableCubicWeights`
    feature is not enabled, then any `VkImageView` being sampled with
    `VK_FILTER_CUBIC_EXT` as a result of this command must have
    `VkSamplerCubicWeightsCreateInfoQCOM`::`cubicWeights` equal to
    `VK_CUBIC_FILTER_WEIGHTS_CATMULL_ROM_QCOM`
  * 
    Any `VkImage` created with a [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`
    containing `VK_IMAGE_CREATE_CORNER_SAMPLED_BIT_NV` sampled as a
    result of this command must only be sampled using a
    `VkSamplerAddressMode` of
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`
  * 
    For any `VkImageView` being written as a storage image where the
    image format field of the `OpTypeImage` is `Unknown`, the view's
    format features must contain
    `VK_FORMAT_FEATURE_2_STORAGE_WRITE_WITHOUT_FORMAT_BIT`
  * 
    For any `VkImageView` being read as a storage image where the image
    format field of the `OpTypeImage` is `Unknown`, the view's
    format features must contain
    `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT`
  * 
    For any `VkBufferView` being written as a storage texel buffer where
    the image format field of the `OpTypeImage` is `Unknown`, the
    view's buffer features must contain
    `VK_FORMAT_FEATURE_2_STORAGE_WRITE_WITHOUT_FORMAT_BIT`
  * 
    For any `VkBufferView` being read as a storage texel buffer where
    the image format field of the `OpTypeImage` is `Unknown`, the
    view's buffer features must contain
    `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT`
  * 
    If a bound shader
    was created with a pipeline layout
 or specified push constant ranges
 and
    statically uses a push constant value, that value must have been set
    for the same pipeline bind point, with push constant ranges that are
    compatible with the push constant range
 used to create the shader
  * 
    For each array of resources that is used by a bound     shader, the indices used to access members of the array must be less
    than the descriptor count for the identified binding in the descriptor
    sets used by this command
  * 
    If an image descriptor is accessed by a shader, the [VkImageLayout](VkImageLayout.md)
    must match the subresource accessible from the `VkImageView` as
    defined by the image layout     matching rules
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    there
    must not have been any calls to dynamic state setting commands for any
    state specified statically in the `VkPipeline` object bound to the
    pipeline bind point used by this command, since that pipeline was bound
  * 
    If any stage of the `VkPipeline` object bound to the pipeline bind
    point used by this command accesses a uniform buffer,
    and that stage was created without enabling either
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2` for
    `uniformBuffers`,
    and the `robustBufferAccess`
    feature is not enabled, that stage must not access values outside of
    the range of the buffer as specified in the descriptor set bound to the
    same pipeline bind point
  * 
    If the `robustBufferAccess` feature
    is not enabled, and any `VkShaderEXT` bound to a stage corresponding
    to the pipeline bind point used by this command accesses a uniform
    buffer, it must not access values outside of the range of the buffer as
    specified in the descriptor set bound to the same pipeline bind point
  * 
    If any stage of the `VkPipeline` object bound to the pipeline bind
    point used by this command accesses a storage buffer,
    and that stage was created without enabling either
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2` for
    `storageBuffers`,
    and the `robustBufferAccess`
    feature is not enabled, that stage must not access values outside of
    the range of the buffer as specified in the descriptor set bound to the
    same pipeline bind point
  * 
    If the `robustBufferAccess` feature
    is not enabled, and any `VkShaderEXT` bound to a stage corresponding
    to the pipeline bind point used by this command accesses a storage
    buffer, it must not access values outside of the range of the buffer as
    specified in the descriptor set bound to the same pipeline bind point
  * 
    If a `VkImageView` is accessed as a result of this command, then the
    image view's `viewType` must match the `Dim` operand of the
    `OpTypeImage` as described in `spirvenv-image-dimensions`
  * 
    If a `VkImageView` or `VkBufferView` is accessed as a result of
    this command, then the numeric type of the
    view's `format` and the `Sampled` `Type` operand of the
    `OpTypeImage` must match
  * 
    If a `VkImageView`
    created with a format other than `VK_FORMAT_A8_UNORM`
    is accessed using `OpImageWrite` as a result of this command, then
    the `Type` of the `Texel` operand of that instruction must have
    at least as many components as the image view's format
  * 
    If a `VkImageView` created with the format `VK_FORMAT_A8_UNORM`
    is accessed using `OpImageWrite` as a result of this command, then
    the `Type` of the `Texel` operand of that instruction must have
    four components
  * 
    If a `VkBufferView` is accessed using `OpImageWrite` as a result
    of this command, then the `Type` of the `Texel` operand of that
    instruction must have at least as many components as the buffer view's
    format
  * 
    If a `VkImageView` with a [VkFormat](VkFormat.md) that has a 64-bit component
    width is accessed as a result of this command, the `SampledType` of
    the `OpTypeImage` operand of that instruction must have a `Width`
    of 64
  * 
    If a `VkImageView` with a [VkFormat](VkFormat.md) that has a component width
    less than 64-bit is accessed as a result of this command, the
    `SampledType` of the `OpTypeImage` operand of that instruction
    must have a `Width` of 32
  * 
    If a `VkBufferView` with a [VkFormat](VkFormat.md) that has a 64-bit
    component width is accessed as a result of this command, the
    `SampledType` of the `OpTypeImage` operand of that instruction
    must have a `Width` of 64
  * 
    If a `VkBufferView` with a [VkFormat](VkFormat.md) that has a component width
    less than 64-bit is accessed as a result of this command, the
    `SampledType` of the `OpTypeImage` operand of that instruction
    must have a `Width` of 32
  * 
    If the `sparseImageInt64Atomics` feature is not enabled, `VkImage`
    objects created with the `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT` flag
    must not be accessed by atomic instructions through an `OpTypeImage`
    with a `SampledType` with a `Width` of 64 by this command
  * 
    If the `sparseImageInt64Atomics` feature is not enabled, `VkBuffer`
    objects created with the `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`
    flag must not be accessed by atomic instructions through an
    `OpTypeImage` with a `SampledType` with a `Width` of 64 by this
    command
  * 
    If `OpImageSampleWeightedQCOM` is used to sample a `VkImageView`
    as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_WEIGHT_SAMPLED_IMAGE_BIT_QCOM`
  * 
    If `OpImageSampleWeightedQCOM` uses a `VkImageView` as a sample
    weight image as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_WEIGHT_IMAGE_BIT_QCOM`
  * 
    If `OpImageBoxFilterQCOM` is used to sample a `VkImageView` as a
    result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_BOX_FILTER_SAMPLED_BIT_QCOM`
  * 
    If `OpImageBlockMatchSSDQCOM` is used to read from a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM`
    or `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_SXD_BIT_QCOM`
  * 
    If `OpImageBlockMatchSADQCOM` is used to read from a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM`
    or `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_SXD_BIT_QCOM`
  * 
    If `OpImageBlockMatchSADQCOM` or OpImageBlockMatchSSDQCOM is used to
    read from a reference image as a result of this command,
    and the
    blockMatchExtendedClampToEdge
    feature is not enabled or the _input_ sampler was not created with both
    `addressModeU` and `addressModeV` equal to
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`
    then the specified reference coordinates must not fail
    integer texel coordinate     validation
  * 
    If `OpImageSampleWeightedQCOM`, `OpImageBoxFilterQCOM`,
    `OpImageBlockMatchWindowSSDQCOM`,
    `OpImageBlockMatchWindowSADQCOM`,
    `OpImageBlockMatchGatherSSDQCOM`,
    `OpImageBlockMatchGatherSADQCOM`,
    `OpImageBlockMatchSSDQCOM`, or `OpImageBlockMatchSADQCOM` uses a
    `VkSampler` as a result of this command, then the sampler must have
    been created with `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`
  * 
    If any command other than `OpImageSampleWeightedQCOM`,
    `OpImageBoxFilterQCOM`,
    `OpImageBlockMatchWindowSSDQCOM`,
    `OpImageBlockMatchWindowSADQCOM`,
    `OpImageBlockMatchGatherSSDQCOM`,
    `OpImageBlockMatchGatherSADQCOM`,
    `OpImageBlockMatchSSDQCOM`, or `OpImageBlockMatchSADQCOM` uses a
    `VkSampler` as a result of this command, then the sampler must not
    have been created with `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`
  * 
    If a `OpImageBlockMatchWindow`*QCOM or
    `OpImageBlockMatchGather`*QCOM instruction is used to read from a
    `VkImageView` as a result of this command, then the image view's
    format features must contain
    `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM`
  * 
    If a `OpImageBlockMatchWindow`*QCOM or
    `OpImageBlockMatchGather`*QCOM instruction is used to read from a
    `VkImageView` as a result of this command, then the image view's
    format must be a single-component format
  * 
    If a `OpImageBlockMatchWindow`*QCOM or
    `OpImageBlockMatchGather`*QCOM read from a reference image as a
    result of this command,
    and the
    blockMatchExtendedClampToEdge
    feature is not enabled or the _input_ sampler was not created with both
    `addressModeU` and `addressModeV` equal to
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`
    then the specified reference coordinates must not fail
    integer texel coordinate     validation
  * 
    If a `OpImageBlockMatchWindow`*QCOM or
    `OpImageBlockMatchGather`*QCOM instruction uses a `VkSampler` as
    a result of this command,
    and the
    `blockMatchExtendedClampToEdge`
    feature is not enabled,
    the _input_ sampler must not have been created with either
    `addressModeU` or `addressModeV` equal to
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`
  * 
    If a `OpImageBlockMatchWindow`*QCOM or
    `OpImageBlockMatchGather`*QCOM instruction uses a `VkSampler` as
    a result of this command, and the _input_ sampler was created with
    either `addressModeU` or `addressModeV` equal to
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`, then the sampler must have
    been created with both `addressModeU` and `addressModeV` equal
    to `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`
  * 
    Any shader invocation executed by this command must
    terminate
  * 
    If a descriptor with type equal to any of
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, or
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` is accessed as a result of
    this command, all image subresources identified by that descriptor must
    be in the image layout identified when the descriptor was written
  * 
    If an acceleration structure is accessed as a result of this command
    through an `OpRayQueryProceedKHR` operation
    , the ``VK_EXT_opacity_micromap`` extension is not enabled,
    and the acceleration structure is built using geometry with a
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) structure
    included in its `pNext` chain, the shader must have specified a
    `OpacityMicromapIdKHR` execution mode with its specialization
    constant operand equal to `VK_TRUE`
  * 
    If an acceleration structure is accessed as a result of this command and
    the acceleration structure was constructed through deserialization, all
    micromap arrays referenced by the acceleration structure that were not
    replaced by an acceleration structure update command must have been
    deserialized using the serialized data of the corresponding micromaps
    used to originally build the acceleration structure prior to the
    execution of this command on the device
  * 
    If an acceleration structure is accessed as a result of this command and
    the acceleration structure is built using geometry with an
    `indexBuffer` containing both `VkOpacityMicromapSpecialIndexKHR`
    values and indices into an associated micromap array, any
    `VkPipeline` bound to the pipeline bind point used by this command
    must not have been created with `flags` that includes
    `VK_PIPELINE_CREATE_2_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_KHR`
  * 
    If an acceleration structure is accessed as a result of this command and
    the acceleration structure is built using geometry with an
    `indexBuffer` containing both `VkOpacityMicromapSpecialIndexKHR`
    values and indices into an associated micromap array, any
    `VkShaderEXT` that accessed the descriptor must not have been
    created with `flags` that includes
    `VK_SHADER_CREATE_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_EXT`
  * 
    The `VkDeviceMemory` object allocated from a `VkMemoryHeap` with
    the `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property that is bound to
    a resource accessed as a result of this command must be the active
    bound tile memory object in
    `commandBuffer`
  * 
    If this command is recorded inside a tile     shading render pass instance, the stages corresponding to the pipeline
    bind point used by this command must only include
    `VK_SHADER_STAGE_VERTEX_BIT`, `VK_SHADER_STAGE_FRAGMENT_BIT`,
    and/or `VK_SHADER_STAGE_COMPUTE_BIT`
  * 
    If this command is recorded where
    per-tile execution model is
    enabled, there must be no access to any image while the image was being
    transitioned to the
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` layout
  * 
    If a `VK_DESCRIPTOR_TYPE_TENSOR_ARM` descriptor is accessed as a
    result of this command, then the underlying `VkTensorARM` object
    must have been created with the `VK_TENSOR_USAGE_SHADER_BIT_ARM`
    usage flag set
  * 
    If a `VK_DESCRIPTOR_TYPE_TENSOR_ARM` descriptor is accessed as a
    result of this command, then the `Rank` of the `OpTypeTensorARM`
    of the tensor resource variable must be equal to the
    `dimensionCount` provided via
    [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)::`pDescription` when creating the
    underlying `VkTensorARM` object
  * 
    If a `VK_DESCRIPTOR_TYPE_TENSOR_ARM` descriptor is accessed as a
    result of this command, then the element type of the
    `OpTypeTensorARM` of the tensor resource variable must be
    compatible with the [VkFormat](VkFormat.md) of the
    `VkTensorViewARM` used for the access
  * 
    If a `VK_DESCRIPTOR_TYPE_TENSOR_ARM` descriptor is accessed as a
    result of this command, using `OpTensorReadARM` or
    `OpTensorWriteARM`, and the underlying `VkTensorARM` object was
    created with a `VK_TENSOR_TILING_BRICK_16_WIDE_ARM`,
    `VK_TENSOR_TILING_BRICK_8_WIDE_ARM`,
    `VK_TENSOR_TILING_BRICK_4_WIDE_ARM`,
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM`, or
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM`
    [VkTensorTilingARM](VkTensorTilingARM.md), and the object read or written is an array,
    then the innermost coordinate provided to `OpTensorReadARM` or
    `OpTensorWriteARM` via the `Coordinates` operand must be a
    multiple of the largest power of 2 that is less than or equal to the
    number of components of the array
  * 
    If a `VK_DESCRIPTOR_TYPE_TENSOR_ARM` descriptor is accessed as a
    result of this command and the corresponding `VkTensorARM` object
    was created with a [VkTensorRollingBackingCreateInfoARM](VkTensorRollingBackingCreateInfoARM.md) structure
    in the `pNext` chain of [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), then the number
    of elements accessed with one `OpTensorReadARM` or
    `OpTensorWriteARM` must be less than or equal to the number of
    elements available from the starting coordinate in the rolling backing
    along the innermost dimension, defined as
    $`wraps`[`dimensionCount` - 1] - InnermostCoordinate %
    `wraps`[`dimensionCount` - 1]$ where InnermostCoordinate is the
    last component of the coordinates array provided via the
    `Coordinates` operand
  * 
    Descriptors dynamically accessed in bound descriptor heaps must be
    valid
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, and
    a shader accesses a `OpTypeStruct` decorated with `Block` or
    `BufferBlock` using that mapping, the calculated $offset$ for the
    resource heap must be a multiple of `bufferDescriptorAlignment`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, and
    a shader accesses an `OpTypeImage` or `OpTypeSampledImage` using
    that mapping, the calculated $offset$ for the resource heap must be
    a multiple of `imageDescriptorAlignment`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, and
    a shader accesses an `OpTypeSampler` or `OpTypeSampledImage` using
    that mapping, the calculated $offset$ for the sampler heap must be
    a multiple of `samplerDescriptorAlignment`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, and
    a shader accesses an `OpTypeTensorARM` using that mapping, the
    calculated $offset$ for the resource heap must be a multiple of
    `tensorDescriptorAlignment`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT` or
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, and a
    shader accesses a resource using that mapping, the value of the address
    at the expected location in push data must be a multiple of 4
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT` or
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, and a
    shader accesses a resource using that mapping, the value of the address
    at the expected location in push data must be a valid
    `VkDeviceAddress` backed by physical memory at every offset
    specified by each mapping
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`, and
    a shader accesses a resource using that mapping, the value of the
    address at the expected location in push data must be a valid
    `VkDeviceAddress`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`,
    and a shader accesses a resource using that mapping, the value of the
    address at the expected location in push data must be a multiple of 8
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`,
    and a shader accesses a resource using that mapping, the value of the
    address at the expected location in push data must be a valid
    `VkDeviceAddress` backed by physical memory at every offset
    specified by each mapping
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`,
    and a shader accesses a resource using that mapping, the value of the
    address pointed to by the address in push data must be a valid
    `VkDeviceAddress`
  * 
    For each descriptor heap that is statically used by
    a bound shader, either directly or via a
    descriptor mapping, a valid descriptor heap
    must be bound
  * 
    If a bound shader was created
    as a `VkShaderEXT` with the
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT` flag or
    as part of a pipeline with the
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT` flag, execution of
    this command must not result in any descriptor read accessing data
    outside of the user range of the respective heap bound by
    `vkCmdBind`*HeapEXT commands
  * 
    If any stage of the `VkPipeline` object bound to the pipeline bind
    point used by this command accesses a uniform buffer or uniform texel
    buffer through a descriptor in the bound resource heap,
    that stage was created without enabling either
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2` for
    `uniformBuffers`,
    the `robustBufferAccess2` feature
    is not enabled,
    and the `robustBufferAccess`
    feature is not enabled, that stage must not access values outside of
    the range of the descriptor specified via `VkDeviceAddressRangeKHR`
    when the descriptor was written
  * 
    If any stage of the `VkPipeline` object bound to the pipeline bind
    point used by this command accesses a storage buffer or storage texel
    buffer through a descriptor in the bound resource heap,
    that stage was created without enabling either
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` or
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2` for
    `storageBuffers`,
    the `robustBufferAccess2` feature
    is not enabled,
    and the `robustBufferAccess`
    feature is not enabled, that stage must not access values outside of
    the range of the descriptor specified by `VkDeviceAddressRangeKHR`
    when the descriptor was written
  * 
    If
    the `robustBufferAccess2` feature
    is not enabled,
    the `robustBufferAccess` feature is
    not enabled, and any `VkShaderEXT` bound to a stage corresponding to
    the pipeline bind point used by this command accesses a uniform buffer,
    uniform texel buffer, storage buffer, or storage texel buffer, that
    shader must not access values outside of the range of the buffer as
    specified by `VkDeviceAddressRangeKHR` when the descriptor was
    written
  * 
    If any bound shader uses an embedded sampler via a
    descriptor mapping, the value of
    `pBindInfo`->reservedRangeSize set for [vkCmdBindSamplerHeapEXT](vkCmdBindSamplerHeapEXT.md)
    must be greater than or equal to
    `minSamplerHeapReservedRangeWithEmbedded`
  * 
    If a bound shader was created
    as a `VkShaderEXT` with the
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT` flag or
    as part of a pipeline with the
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT` flag, and that shader
    statically uses a push constant value, that value must have been set by
    [vkCmdPushDataEXT](vkCmdPushDataEXT.md)
  * 
    If a bound shader was created with a
    descriptor mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_DATA_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_RESOURCE_HEAP_DATA_EXT`, or
    `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, and a shader
    accesses a resource using that mapping, the access must not be
    out of bounds
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`, or
    `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, and a shader
    accesses a resource using that mapping, the buffer from which the
    address in push data was queried must have been created with the
    `VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT` usage flag set
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, and a shader
    accesses a uniform buffer using that mapping, the address that the
    uniform buffer is mapped to must have been queried from a buffer
    created with the `VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT` usage flag set
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, or
    `VK_DESCRIPTOR_MAPPING_SOURCE_RESOURCE_HEAP_DATA_EXT` and a shader
    accesses a uniform buffer using that mapping, the address that the
    uniform buffer is mapped to must be aligned to
    `minUniformBufferOffsetAlignment`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, and a shader
    accesses a storage buffer using that mapping, the address that the
    storage buffer is mapped to must have been queried from a buffer
    created with the `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage flag set
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, and a shader
    accesses a storage buffer using that mapping, the address that the
    storage buffer is mapped to must be aligned to
    `minStorageBufferOffsetAlignment`
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, and a shader
    accesses an acceleration structure using that mapping, the address that
    the acceleration structure is mapped to must be an acceleration
    structure
    address retrieved from a `VkAccelerationStructureKHR` object via
    [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md)
or
    handle retrieved from a `VkAccelerationStructureNV` object via
    [vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md)
  * 
    If a shader uses a sampler descriptor to sample an image as a result of
    this command, and that sampler descriptor uses a custom border color
    with an index defined by
    [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md), the value of
    [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md)::`index` must
    have been registered before this command was recorded, and still be
    registered during the sampling operation, with an identically defined
    color
  * 
    If `protectedNoFault` is not supported,
    a pipeline is bound to the pipeline bind point used by this command,
    or a shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT`,
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`,
    or `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT`, the address
    that the resource is mapped to must have been queried from a buffer
    created without the `VK_BUFFER_CREATE_PROTECTED_BIT` create flag set
  * 
    If `protectedNoFault` is not supported,
    a pipeline is bound to the pipeline bind point used by this command,
    or a shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT` or
    `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`,
    the address of the indirect memory must have been queried from a buffer
    created without the `VK_BUFFER_CREATE_PROTECTED_BIT` create flag set
  * 
    Any shader group handle referenced by this call must have been queried
    from the bound ray tracing pipeline
  * 
    If the bound ray tracing pipeline state was created with the
    `VK_DYNAMIC_STATE_RAY_TRACING_PIPELINE_STACK_SIZE_KHR` dynamic state
    enabled then [vkCmdSetRayTracingPipelineStackSizeKHR](vkCmdSetRayTracingPipelineStackSizeKHR.md) must have
    been called in the current command buffer prior to this trace command
  * 
    If a pipeline is bound to the pipeline bind point used by this command,
    or shader is bound to a shader stage used by this command,
    and it was created with a descriptor     mapping using
    `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT`, the value
    of the address at the expected location in shader record data must be a
    valid address

  * 
    This command must not cause a shader call instruction to be executed
    from a shader invocation with a recursion     depth greater than the value of `maxPipelineRayRecursionDepth`
    used to create the bound ray tracing pipeline
  * 
    `commandBuffer` must not be a protected command buffer
  * 
    If a `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` descriptor is
    accessed as a result of this command,
    the access is not through an `OpRayQueryProceedKHR` operation,
    and the acceleration structure is built using geometry with a
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md)
or
    [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md)
    structure included in its `pNext` chain, the `VkPipeline` bound
    to the pipeline bind point used by this command must have been created
    with `flags` that includes
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR`

  * 
    The `size` member of `pRayGenShaderBindingTable` must be equal
    to its `stride` member

  * 
    `pRaygenShaderBindingTable`->deviceAddress must be a device address allocated to
    the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `pRaygenShaderBindingTable`->deviceAddress must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `pMissShaderBindingTable`->deviceAddress must be a device address allocated to
    the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `pMissShaderBindingTable`->deviceAddress must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `pMissShaderBindingTable`->stride must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleAlignment`
  * 
    `pMissShaderBindingTable`->stride must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxShaderGroupStride`
  * 
    `pHitShaderBindingTable`->deviceAddress must be a device address allocated to
    the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `pHitShaderBindingTable`->deviceAddress must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `pHitShaderBindingTable`->stride must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleAlignment`
  * 
    `pHitShaderBindingTable`->stride must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxShaderGroupStride`
  * 
    `pCallableShaderBindingTable`->deviceAddress must be a device address allocated
    to the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `pCallableShaderBindingTable`->deviceAddress must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `pCallableShaderBindingTable`->stride must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleAlignment`
  * 
    `pCallableShaderBindingTable`->stride must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxShaderGroupStride`
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`, the
    entries in the table identified by `pMissShaderBindingTable`->deviceAddress
    accessed as a result of this command in order to execute a miss shader
    must not be zero
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR`,
    entries in the table identified by `pHitShaderBindingTable`->deviceAddress
    accessed as a result of this command in order to execute an any-hit
    shader must not be zero
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`,
    entries in the table identified by `pHitShaderBindingTable`->deviceAddress
    accessed as a result of this command in order to execute a closest hit
    shader must not be zero
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_INTERSECTION_SHADERS_BIT_KHR`,
    entries in the table identified by `pHitShaderBindingTable`->deviceAddress
    accessed as a result of this command in order to execute an intersection
    shader must not be zero
  * 
    Any non-zero hit shader group entries in the table identified by
    `pHitShaderBindingTable`->deviceAddress accessed by this call from a geometry
    with a `geometryType` of `VK_GEOMETRY_TYPE_TRIANGLES_KHR` must
    have been created with
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR`
  * 
    Any non-zero hit shader group entries in the table identified by
    `pHitShaderBindingTable`->deviceAddress accessed by this call from a geometry
    with a `geometryType` of `VK_GEOMETRY_TYPE_AABBS_KHR` must have
    been created with
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`

  * 
    `width` must be less than or equal to
    $[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[0]
    {times} [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupSize`[0]$
  * 
    `height` must be less than or equal to
    $[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[1]
    {times} [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupSize`[1]$
  * 
    `depth` must be less than or equal to
    $[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[2]
    {times} [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupSize`[2]$
  * 
    $`width` {times} `height` {times} `depth`$ must be less
    than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxRayDispatchInvocationCount`

  * 
    If the traced geometry contains a cluster acceleration structure, then
    `VkRayTracingPipelineClusterAccelerationStructureCreateInfoNV`::`allowClusterAccelerationStructure`
    must have been set for that pipeline

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pRaygenShaderBindingTable` must be a valid pointer to a valid `VkStridedDeviceAddressRegionKHR` structure
*  `pMissShaderBindingTable` must be a valid pointer to a valid `VkStridedDeviceAddressRegionKHR` structure
*  `pHitShaderBindingTable` must be a valid pointer to a valid `VkStridedDeviceAddressRegionKHR` structure
*  `pCallableShaderBindingTable` must be a valid pointer to a valid `VkStridedDeviceAddressRegionKHR` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT|Action
```

### Conditional Rendering
vkCmdTraceRaysKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_ray_tracing_pipeline, [VkCommandBuffer](VkCommandBuffer.md), `VkStridedDeviceAddressRegionKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdTraceRaysKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkCommandBuffer](VkCommandBuffer.md), [VkFilterCubicImageViewImageFormatPropertiesEXT](VkFilterCubicImageViewImageFormatPropertiesEXT.md), [VkFormat](VkFormat.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md), [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorRollingBackingCreateInfoARM](VkTensorRollingBackingCreateInfoARM.md), [VkTensorTilingARM](VkTensorTilingARM.md), [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), [vkCmdBindSamplerHeapEXT](vkCmdBindSamplerHeapEXT.md), [vkCmdPushDataEXT](vkCmdPushDataEXT.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md), [vkCmdSetRayTracingPipelineStackSizeKHR](vkCmdSetRayTracingPipelineStackSizeKHR.md), [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md), [vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
