---
title: "vkCmdDrawMultiIndexedEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# vkCmdDrawMultiIndexedEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdDrawMultiIndexedEXT - Draw primitives

## C Specification

To record an ordered sequence of indexed draws which have no state changes
between them, call:

```c
void vkCmdDrawMultiIndexedEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    drawCount,
    const VkMultiDrawIndexedInfoEXT*            pIndexInfo,
    uint32_t                                    instanceCount,
    uint32_t                                    firstInstance,
    uint32_t                                    stride,
    const int32_t*                              pVertexOffset);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `drawCount` is the number of draws to execute, and can be zero.
  * `pIndexInfo` is a pointer to an array of
    `VkMultiDrawIndexedInfoEXT` with index information to be drawn.
  * `instanceCount` is the number of instances per draw.
  * `firstInstance` is the instance ID of the first instance in each
    draw.
  * `stride` is the byte stride between consecutive elements of
    `pIndexInfo`.
  * `pVertexOffset` is `NULL` or a pointer to the value added to the
    vertex index before indexing into the vertex buffer.
    When specified, `VkMultiDrawIndexedInfoEXT`::`offset` is
    ignored.

## Description

The number of draws recorded is `drawCount`, with each draw reading,
sequentially, a `firstIndex` and an `indexCount` from
`pIndexInfo`.
For each recorded draw, primitives are assembled as for
[vkCmdDrawIndexed](vkCmdDrawIndexed.md), and drawn `instanceCount` times with
`instanceIndex` starting with `firstInstance` and sequentially for
each instance.
If `pVertexOffset` is `NULL`, a `vertexOffset` is also read from
`pIndexInfo`, otherwise the value from dereferencing `pVertexOffset`
is used.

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
    The current render pass must be compatible
    with the `renderPass` member of the
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) structure specified when creating the
    `VkPipeline` bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
  * 
    The subpass index of the current render pass must be equal to the
    `subpass` member of the [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) structure
    specified when creating the `VkPipeline` bound to
    `VK_PIPELINE_BIND_POINT_GRAPHICS`
  * 
    If any shader executed by this pipeline accesses an `OpTypeImage`
    variable with a `Dim` operand of `SubpassData`, it must be
    decorated with an `InputAttachmentIndex` that corresponds to a valid
    input attachment in the current subpass
  * 
    Input attachment views accessed in a subpass must be created with the
    same [VkFormat](VkFormat.md) as the corresponding subpass definition, and be
    created with a `VkImageView` that is compatible with the attachment
    referenced by the subpass'
    `pInputAttachments`[`InputAttachmentIndex`] in the bound
    `VkFramebuffer` as specified by
    Fragment Input Attachment     Compatibility
  * 
    Input attachment views accessed in a dynamic render pass with a
    `InputAttachmentIndex` referenced by
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md), or no
    `InputAttachmentIndex` if
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pDepthInputAttachmentIndex`
    or
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pStencilInputAttachmentIndex`
    are `NULL`, must be created with a `VkImageView` that is compatible
    with the corresponding color, depth, or stencil attachment in
    [VkRenderingInfo](VkRenderingInfo.md)
  * 
    Input attachment views accessed in a dynamic render pass via a shader
    object must have an `InputAttachmentIndex` if both
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pDepthInputAttachmentIndex`
    and
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pStencilInputAttachmentIndex`
    are non-`NULL`
  * 
    If an input attachment view accessed in a dynamic render pass via a
    shader object has an `InputAttachmentIndex`, the
    `InputAttachmentIndex` must match an index in
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)
  * 
    Memory backing image subresources used as attachments in the current
    render pass must not be written in any way other than as an attachment
    by this command
  * 
    If a color attachment is written by any prior command in this subpass or
    by the load, store, or resolve operations for this subpass,
    and feedback loop is not enabled for
    `VK_IMAGE_ASPECT_COLOR_BIT` on that attachment,
    it must not be accessed in any way other than as an attachment by this
    command
  * 
    If a depth attachment is written by any prior command in this subpass or
    by the load, store, or resolve operations for this subpass,
    and feedback loop is not enabled for
    `VK_IMAGE_ASPECT_DEPTH_BIT` on that attachment,
    it must not be accessed in any way other than as an attachment by this
    command
  * 
    If a stencil attachment is written by any prior command in this subpass
    or by the load, store, or resolve operations for this subpass,
    and feedback loop is not enabled for
    `VK_IMAGE_ASPECT_STENCIL_BIT` on that attachment,
    it must not be accessed in any way other than as an attachment by this
    command
  * 
    If a color attachment is read in this command in any way other than as
    an attachment, or has been read by any prior command in this subpass as
    a non-attachment,
    and feedback loop is not enabled for
    `VK_IMAGE_ASPECT_COLOR_BIT` on that attachment,
    the color attachment must not be written to by this command
  * 
    If a depth attachment is read in this command in any way other than as
    an attachment, or has been read by any prior command in this subpass as
    a non-attachment,
    and feedback loop is not enabled for
    `VK_IMAGE_ASPECT_DEPTH_BIT` on that attachment,
    the depth attachment must not be written to by this command
  * 
    If a stencil attachment is read in this command in any way other than as
    an attachment, or has been read by any prior command in this subpass as
    a non-attachment,
    and feedback loop is not enabled for
    `VK_IMAGE_ASPECT_STENCIL_BIT` on that attachment,
    the stencil attachment must not be written to by this command
  * 
    If an attachment is written by any prior command in this subpass or by
    the load, store, or resolve operations for this subpass, it must not be
    accessed in any way other than as an attachment, storage image, or
    sampled image by this command
  * 
    If the current render pass instance uses a depth/stencil attachment with
    a read-only layout for the depth aspect, depth     writes must be disabled
  * 
    If the current render pass instance uses a depth/stencil attachment with
    a read-only layout for the stencil aspect, both front and back
    `writeMask` are not zero, and stencil test is enabled,
    all stencil ops must be `VK_STENCIL_OP_KEEP`
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VIEWPORT` dynamic state enabled then
    [vkCmdSetViewport](vkCmdSetViewport.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SCISSOR` dynamic state enabled then
    [vkCmdSetScissor](vkCmdSetScissor.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_LINE_WIDTH` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    effective rasterization input     topology is in the line topology class, then [vkCmdSetLineWidth](vkCmdSetLineWidth.md)
    must have been called and not subsequently invalidated in the current command buffer prior to this drawing
    command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_BIAS` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of `depthBiasEnable`
    is `VK_TRUE`, then [vkCmdSetDepthBias](vkCmdSetDepthBias.md)
    or `vkCmdSetDepthBias2EXT`
    must have been called and not subsequently invalidated in the current command buffer prior to this drawing
    command
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_BLEND_CONSTANTS` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and an active color
    attachment current value of
    `blendEnable` is `VK_TRUE` with a blend equation where any
    [VkBlendFactor](VkBlendFactor.md) member is `VK_BLEND_FACTOR_CONSTANT_COLOR`,
    `VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_COLOR`,
    `VK_BLEND_FACTOR_CONSTANT_ALPHA`, or
    `VK_BLEND_FACTOR_ONE_MINUS_CONSTANT_ALPHA`, then
    [vkCmdSetBlendConstants](vkCmdSetBlendConstants.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `depthBoundsTestEnable` is `VK_TRUE`, then
    [vkCmdSetDepthBounds](vkCmdSetDepthBounds.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_STENCIL_COMPARE_MASK` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `stencilTestEnable` is `VK_TRUE`, then
    [vkCmdSetStencilCompareMask](vkCmdSetStencilCompareMask.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_STENCIL_WRITE_MASK` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `stencilTestEnable` is `VK_TRUE`, then
    [vkCmdSetStencilWriteMask](vkCmdSetStencilWriteMask.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_STENCIL_REFERENCE` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `stencilTestEnable` is `VK_TRUE`, then
    [vkCmdSetStencilReference](vkCmdSetStencilReference.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the draw is recorded in a render pass instance with multiview
    enabled, the maximum instance index must be less than or equal to
    [VkPhysicalDeviceMultiviewProperties](VkPhysicalDeviceMultiviewProperties.md)::`maxMultiviewInstanceIndex`
  * 
    If the bound graphics pipeline was created with
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md)::`sampleLocationsEnable`
    set to `VK_TRUE`, then the active depth attachment must have been
    created with the
    `VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT` bit set
  * 
    If the ``VK_EXT_sample_locations`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetSampleLocationsEnableEXT](vkCmdSetSampleLocationsEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_EXT_sample_locations`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `sampleLocationsEnable` is `VK_TRUE`, then
    [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_CULL_MODE` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetCullMode](vkCmdSetCullMode.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_FRONT_FACE` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetFrontFace](vkCmdSetFrontFace.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_TEST_ENABLE` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetDepthTestEnable](vkCmdSetDepthTestEnable.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of `depthTestEnable`
    is `VK_TRUE`, then [vkCmdSetDepthWriteEnable](vkCmdSetDepthWriteEnable.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_COMPARE_OP` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of `depthTestEnable`
    is `VK_TRUE`, then [vkCmdSetDepthCompareOp](vkCmdSetDepthCompareOp.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If the `depthBounds` feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS_TEST_ENABLE` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetDepthBoundsTestEnable](vkCmdSetDepthBoundsTestEnable.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_STENCIL_TEST_ENABLE` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetStencilTestEnable](vkCmdSetStencilTestEnable.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_STENCIL_OP` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `stencilTestEnable` is `VK_TRUE`, then [vkCmdSetStencilOp](vkCmdSetStencilOp.md)
    must have been called and not subsequently invalidated in the current command buffer prior to this drawing
    command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic state enabled,
    and the state is not inherited,
    then [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` dynamic state enabled,
    and the state is not inherited,
    then [vkCmdSetScissorWithCount](vkCmdSetScissorWithCount.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with both the
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` and
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic states enabled,
    and the state is not inherited,
    then the `viewportCount` parameter of
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md) must match the `scissorCount`
    parameter of [vkCmdSetScissorWithCount](vkCmdSetScissorWithCount.md)
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic state enabled, but
    not the `VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_NV` dynamic state
    enabled, then the bound graphics pipeline must have been created with
    [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md)::`viewportCount`
    greater than or equal to the `viewportCount` parameter in the last
    call to [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the ``VK_NV_clip_space_w_scaling`` extension is enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` and
    `VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_NV` dynamic state enabled, the
    current value of
    `viewportWScalingEnable` is `VK_TRUE`, then
    [vkCmdSetViewportWScalingNV](vkCmdSetViewportWScalingNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_clip_space_w_scaling`` extension is enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` and
    `VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_NV` dynamic state enabled, the
    current value of
    `viewportWScalingEnable` is `VK_TRUE`, then the
    `viewportCount` parameter in the last call to
    [vkCmdSetViewportWScalingNV](vkCmdSetViewportWScalingNV.md) must be greater than or equal to the
    `viewportCount` parameter in the last call to
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic state enabled, but
    not the `VK_DYNAMIC_STATE_VIEWPORT_SHADING_RATE_PALETTE_NV` dynamic
    state enabled, then the bound graphics pipeline must have been created
    with
    [VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md)::`viewportCount`
    greater than or equal to the `viewportCount` parameter in the last
    call to [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the `shadingRateImage` feature is
    enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_COARSE_SAMPLE_ORDER_NV` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetCoarseSampleOrderNV](vkCmdSetCoarseSampleOrderNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `shadingRateImage` feature is
    enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` and
    `VK_DYNAMIC_STATE_VIEWPORT_SHADING_RATE_PALETTE_NV` dynamic state
    enabled, the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `shadingRateImageEnable` is `VK_TRUE`, then
    [vkCmdSetViewportShadingRatePaletteNV](vkCmdSetViewportShadingRatePaletteNV.md) must have been called and
    not subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `shadingRateImage` feature is
    enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` and
    `VK_DYNAMIC_STATE_VIEWPORT_SHADING_RATE_PALETTE_NV` dynamic state
    enabled, the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `shadingRateImageEnable` is `VK_TRUE`, then the
    `viewportCount` parameter in the last call to
    [vkCmdSetViewportShadingRatePaletteNV](vkCmdSetViewportShadingRatePaletteNV.md) must be greater than or
    equal to the `viewportCount` parameter in the last call to
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic state enabled,
    VK_DYNAMIC_STATE_VIEWPORT_SWIZZLE_NV not enabled, and a
    [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md) structure chained from
    [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), then the bound graphics
    pipeline must have been created with
    [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md)::`viewportCount`
    greater than or equal to the `viewportCount` parameter in the last
    call to [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic state enabled and a
    [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md) structure
    chained from [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), then the bound
    graphics pipeline must have been created with
    [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md)::`exclusiveScissorCount`
    greater than or equal to the `viewportCount` parameter in the last
    call to [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the `exclusiveScissor` feature is
    enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_ENABLE_NV` dynamic state
    enabled, then [vkCmdSetExclusiveScissorEnableNV](vkCmdSetExclusiveScissorEnableNV.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If the `exclusiveScissor` feature is
    enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_NV` dynamic state enabled, and
    the most recent call to [vkCmdSetExclusiveScissorEnableNV](vkCmdSetExclusiveScissorEnableNV.md) in the
    current command buffer set any element of `pExclusiveScissorEnables`
    to `VK_TRUE`, then [vkCmdSetExclusiveScissorNV](vkCmdSetExclusiveScissorNV.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` dynamic state enabled,
    then [vkCmdSetRasterizerDiscardEnable](vkCmdSetRasterizerDiscardEnable.md) must have been called and
    not subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_BIAS_ENABLE` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetDepthBiasEnable](vkCmdSetDepthBiasEnable.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_LOGIC_OP_EXT` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of `logicOpEnable` is
    `VK_TRUE`, then [vkCmdSetLogicOpEXT](vkCmdSetLogicOpEXT.md) must have been called and
    not subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `primitiveFragmentShadingRateWithMultipleViewports` limit is not
    supported, the bound graphics pipeline was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` dynamic state enabled, and
    any of the shader stages of the bound graphics pipeline write to the
    `PrimitiveShadingRateKHR` built-in, then
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md) must have been called in the current
    command buffer prior to this drawing command, and the
    `viewportCount` parameter of [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md) must
    be `1`
  * 
    If the `primitiveFragmentShadingRateWithMultipleViewports` limit is not
    supported, and any shader object bound to a graphics stage writes to the
    `PrimitiveShadingRateKHR` built-in, then
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md) must have been called in the current
    command buffer prior to this drawing command, and the
    `viewportCount` parameter of [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md) must
    be `1`
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then for each color
    attachment, if the corresponding image view's
    format features do not contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BLEND_BIT`, then the
    corresponding current value of
    `blendEnable` must be `VK_FALSE`
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound, the current     value of `rasterizerDiscardEnable` is `VK_FALSE`,
    and none of the following is enabled:
    * the ``VK_AMD_mixed_attachment_samples`` extension
    * the ``VK_NV_framebuffer_mixed_samples`` extension
    * the `multisampledRenderToSingleSampled` feature

then the current value of
`rasterizationSamples` must be the same as the current color and/or
depth/stencil attachments
  * 
    If a shader object is bound to any graphics stage, the current render
    pass instance must have been begun with [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the bound graphics pipeline must have been
    created with a [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` equal
    to [VkRenderingInfo](VkRenderingInfo.md)::`viewMask`
  * 
    If
    the `dynamicRenderingUnusedAttachments` feature is not enabled and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the bound graphics pipeline must have been
    created with a
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount` equal to
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount`
  * 
    If
    the `dynamicRenderingUnusedAttachments` feature is not enabled, and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` greater than `0`, then
    each element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array
    with an `imageView` not equal to dlink:VK_NULL_HANDLE must have
    been created with a [VkFormat](VkFormat.md) equal to the corresponding element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` used
    to create the bound graphics pipeline
  * 
    If
    the `dynamicRenderingUnusedAttachments` feature is not enabled, and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` greater than `0`, then
    each element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array
    with an `imageView` equal to dlink:VK_NULL_HANDLE must have the
    corresponding element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` used
    to create the bound pipeline equal to `VK_FORMAT_UNDEFINED`
  * 
    If the `dynamicRenderingUnusedAttachments` feature is enabled, and the
    current render pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md)
    and [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` greater than `0`,
    then each element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`
    array with an `imageView` not equal to dlink:VK_NULL_HANDLE must
    have been created with a [VkFormat](VkFormat.md) equal to the corresponding
    element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` used
    to create the bound graphics pipeline, or the corresponding element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats`, if
    it exists, must be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), with a
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` equal to `1`,
    there is no shader object bound to any graphics stage,
    and a color attachment with a resolve mode of
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, each
    element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array with
    a `resolveImageView` not equal to dlink:VK_NULL_HANDLE must have
    been created with an image created with a
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` value equal to the
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` value used to create
    the bound graphics pipeline
  * 
    If
    there is no shader object bound to any graphics stage,
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and a
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` equal to `1`, and a
    color attachment with a resolve mode of
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, each
    element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array with
    a `imageView` not equal to dlink:VK_NULL_HANDLE must have been
    created with an image created with a
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` value equal to the
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` value used to create
    the bound graphics pipeline
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT` dynamic state enabled, the
    current render pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
    and it includes a color attachment that uses the
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` resolve
    mode, then the last call to [vkCmdSetColorBlendEnableEXT](vkCmdSetColorBlendEnableEXT.md) must have
    set the blend enable to `VK_FALSE` prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` dynamic state enabled,
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and it includes a color attachment that uses
    the `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` resolve
    mode, then the last call to `vkCmdSetRasterizationSamplesEXT` must
    have set `rasterizationSamples` to `VK_SAMPLE_COUNT_1_BIT` prior
    to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` dynamic state enabled,
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and it includes a color attachment that uses
    the `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` resolve
    mode, then the last call to [vkCmdSetFragmentShadingRateKHR](vkCmdSetFragmentShadingRateKHR.md) must
    have set `pFragmentSize`->width to `1` prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` dynamic state enabled,
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and it includes a color attachment that uses
    the `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID` resolve
    mode, then the last call to [vkCmdSetFragmentShadingRateKHR](vkCmdSetFragmentShadingRateKHR.md) must
    have set `pFragmentSize`->height to `1` prior to this drawing
    command
  * 
    If the `colorWriteEnable` feature is
    enabled,
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COLOR_WRITE_ENABLE_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetColorWriteEnableEXT](vkCmdSetColorWriteEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `colorWriteEnable` feature is
    enabled,
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COLOR_WRITE_ENABLE_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then the
    `attachmentCount` parameter of the most recent call to
    [vkCmdSetColorWriteEnableEXT](vkCmdSetColorWriteEnableEXT.md) in the current command buffer must be
    greater than or equal to the number of active color attachments
  * 
    If the ``VK_EXT_discard_rectangles`` extension is enabled, a
    graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT` dynamic state enabled and
    the `pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) included a
    [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md) structure, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `discardRectangleEnable` is `VK_TRUE`, then
    [vkCmdSetDiscardRectangleEXT](vkCmdSetDiscardRectangleEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command for each discard rectangle
    in
    [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md)::`discardRectangleCount`
  * 
    If the ``VK_EXT_discard_rectangles`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT` dynamic state enabled and
    the `pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) did not
    include a [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md) structure,
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `discardRectangleEnable` is `VK_TRUE`, then
    [vkCmdSetDiscardRectangleEXT](vkCmdSetDiscardRectangleEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command for each discard rectangle
    in
    `VkPhysicalDeviceDiscardRectanglePropertiesEXT`::`maxDiscardRectangles`
  * 
    If the ``VK_EXT_discard_rectangles`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_ENABLE_EXT` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetDiscardRectangleEnableEXT](vkCmdSetDiscardRectangleEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_EXT_discard_rectangles`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_MODE_EXT` dynamic state enabled,
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `discardRectangleEnable` is `VK_TRUE`, then
    [vkCmdSetDiscardRectangleModeEXT](vkCmdSetDiscardRectangleModeEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView was
    dlink:VK_NULL_HANDLE, the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` used to
    create the bound graphics pipeline must be equal to
    `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` used to
    create the bound graphics pipeline must be equal to the [VkFormat](VkFormat.md)
    used to create [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the
    `dynamicRenderingUnusedAttachments` feature is enabled,
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, and the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` used to
    create the bound graphics pipeline was not equal to the [VkFormat](VkFormat.md)
    used to create [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView,
    the value of the format must be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView was
    dlink:VK_NULL_HANDLE, the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` used
    to create the bound graphics pipeline must be equal to
    `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` used
    to create the bound graphics pipeline must be equal to the
    [VkFormat](VkFormat.md) used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the
    `dynamicRenderingUnusedAttachments` feature is enabled,
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, and the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` used
    to create the bound graphics pipeline was not equal to the
    [VkFormat](VkFormat.md) used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView, the value of
    the format must be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md)::`imageView`
    was not dlink:VK_NULL_HANDLE, the bound graphics pipeline must have
    been created with
    `VK_PIPELINE_CREATE_RENDERING_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the
    `dynamicRenderingLocalRead`
    feature is enabled, the
    `VK_RENDERING_LOCAL_READ_CONCURRENT_ACCESS_CONTROL_BIT_KHR` flag is
    specified, and an attachment is being used as a feedback loop as
    specified by
    `VK_RENDERING_ATTACHMENT_INPUT_ATTACHMENT_FEEDBACK_BIT_KHR`,
    `VkRenderingAttachmentFlagsInfoKHR`::`flags` for that attachment
    must include
    `VK_RENDERING_ATTACHMENT_INPUT_ATTACHMENT_FEEDBACK_BIT_KHR`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md)::`imageView`
    was not dlink:VK_NULL_HANDLE, the bound graphics pipeline must have
    been created with
    `VK_PIPELINE_CREATE_RENDERING_FRAGMENT_DENSITY_MAP_ATTACHMENT_BIT_EXT`
  * 
    If the current render pass instance was created with
    `VK_RENDERING_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE` or
    `VK_RENDER_PASS_CREATE_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE`, and
    the bound graphics pipeline was created with
    `VK_PIPELINE_CREATE_2_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE`, then
    the current render pass instance must have a `layers` value less
    than or equal to
    `VkPipelineFragmentDensityMapLayeredCreateInfoVALVE`::`maxFragmentDensityMapLayers`
  * 
    If the bound pipeline was created with a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, and the current render
    pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md) with a
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` parameter greater than
    `0`, then each element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array with a
    `imageView` not equal to dlink:VK_NULL_HANDLE must have been
    created with a sample count equal to the corresponding element of the
    `pColorAttachmentSamples` member of
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` used to create the bound graphics
    pipeline
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the bound pipeline was created with a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, and
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, the value of the
    `depthStencilAttachmentSamples` member of
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` used to create the bound graphics
    pipeline must be equal to the sample count used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the bound pipeline was created with a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, and
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, the value of the
    `depthStencilAttachmentSamples` member of
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` used to create the bound graphics
    pipeline must be equal to the sample count used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView
  * 
    If
    the bound pipeline was created without a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md)
or
    `VkAttachmentSampleCountInfoNV`
    structure, and
    the `multisampledRenderToSingleSampled` feature is not enabled, and
[vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render pass instance, and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) with a
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` parameter greater than
    `0`, then each element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array with a
    `imageView` not equal to dlink:VK_NULL_HANDLE must have been
    created with a sample count equal to the value of
    `rasterizationSamples` for the bound graphics pipeline
  * 
    If
    the bound pipeline was created without a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md)
or
    `VkAttachmentSampleCountInfoNV`
    structure, and
    the `multisampledRenderToSingleSampled` feature is not enabled, and
[vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render pass instance, and
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, the value of `rasterizationSamples` for the
    bound graphics pipeline must be equal to the sample count used to
    create [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView
  * 
    If
    the bound pipeline was created without a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md)
or
    `VkAttachmentSampleCountInfoNV`
    structure, and
    the `multisampledRenderToSingleSampled` feature is not enabled, and
[vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render pass instance, and
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, the value of `rasterizationSamples` for the
    bound graphics pipeline must be equal to the sample count used to
    create [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView
  * 
    If this command is called inside a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and the `pNext` chain of
    [VkRenderingInfo](VkRenderingInfo.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with
    `multisampledRenderToSingleSampledEnable` equal to `VK_TRUE`,
    then the value of `rasterizationSamples` for the bound graphics
    pipeline must be equal to
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md)::`rasterizationSamples`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the bound pipeline must have been created
    with a [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`renderPass` equal to
    dlink:VK_NULL_HANDLE
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render
    pass instance,
    there is a graphics pipeline bound with a fragment shader that
    statically writes to a color attachment, the color write mask is not
    zero, color writes are enabled, and the corresponding element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`->imageView was not
    dlink:VK_NULL_HANDLE, then the corresponding element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` used
    to create the pipeline must not be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, there is a graphics pipeline bound
    with a fragment shader that statically writes to a color attachment, the
    color write mask is not zero, color writes are enabled, and the
    corresponding element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`->resolveImageView was not
    dlink:VK_NULL_HANDLE, then the corresponding element of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`pColorAttachmentFormats` used
    to create the pipeline must not be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render
    pass instance,
    there is a graphics pipeline bound, depth test is enabled, and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, then the
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` used to
    create the pipeline must not be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, there is a graphics pipeline
    bound, depth test is enabled, and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView was not
    dlink:VK_NULL_HANDLE, then the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`depthAttachmentFormat` used to
    create the pipeline must not be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md),
    [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render
    pass instance,
    there is a graphics pipeline bound, stencil test is enabled and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView was not
    dlink:VK_NULL_HANDLE, then the
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` used
    to create the pipeline must not be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, there is a graphics pipeline
    bound, stencil test is enabled and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView was
    not dlink:VK_NULL_HANDLE, then the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`stencilAttachmentFormat` used
    to create the pipeline must not be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with a
    [vkCmdBeginRendering](vkCmdBeginRendering.md) call in `commandBuffer`, its
    [VkRenderingInfo](VkRenderingInfo.md)::`flags` parameter must not have
    `VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT` set
    unless `VK_RENDERING_CONTENTS_INLINE_BIT_KHR` is also set
  * 
    If the `primitivesGeneratedQueryWithRasterizerDiscard` feature is not
    enabled and the `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT` query is
    active, rasterization discard must not be enabled
  * 
    If the `primitivesGeneratedQueryWithNonZeroStreams` feature is not
    enabled and the `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT` query is
    active, the bound graphics pipeline must not have been created with a
    non-zero value in
    [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md)::`rasterizationStream`
  * 
    If the `depthClamp` feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_CLAMP_ENABLE_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetDepthClampEnableEXT](vkCmdSetDepthClampEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_POLYGON_MODE_EXT` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetPolygonModeEXT](vkCmdSetPolygonModeEXT.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    `vkCmdSetRasterizationSamplesEXT` must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT` dynamic state enabled, and the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetSampleMaskEXT](vkCmdSetSampleMaskEXT.md) must have been called and not subsequently
    invalidated in the current command buffer
    prior to this drawing command
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT` dynamic state
    enabled, and `alphaToCoverageEnable` was `VK_TRUE` in the last
    call to [vkCmdSetAlphaToCoverageEnableEXT](vkCmdSetAlphaToCoverageEnableEXT.md), then the
    Fragment Output Interface must contain a
    variable for the alpha `Component` word in `Location` 0 at
    `Index` 0
  * 
    If a shader object is bound to any graphics stage, and the most recent
    call to [vkCmdSetAlphaToCoverageEnableEXT](vkCmdSetAlphaToCoverageEnableEXT.md) in the current command
    buffer set `alphaToCoverageEnable` to `VK_TRUE`, then the
    Fragment Output Interface must contain a
    variable for the alpha `Component` word in `Location` 0 at
    `Index` 0
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetAlphaToCoverageEnableEXT](vkCmdSetAlphaToCoverageEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `alphaToOne` feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetAlphaToOneEnableEXT](vkCmdSetAlphaToOneEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `logicOp` feature is enabled,
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_LOGIC_OP_ENABLE_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetLogicOpEnableEXT](vkCmdSetLogicOpEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and there are color
    attachments bound, then [vkCmdSetColorBlendEnableEXT](vkCmdSetColorBlendEnableEXT.md) must have
    been called and not subsequently invalidated
    in the current command buffer prior to this drawing command
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT` dynamic state enabled, the
    current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and there are color
    attachments bound, then [vkCmdSetColorWriteMaskEXT](vkCmdSetColorWriteMaskEXT.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If the `geometryStreams` feature is
    enabled, and
    a shader object is bound to the `VK_SHADER_STAGE_GEOMETRY_BIT` stage
    or
    a graphics pipeline is bound which was created with both a
    `VK_SHADER_STAGE_GEOMETRY_BIT` stage and the
    `VK_DYNAMIC_STATE_RASTERIZATION_STREAM_EXT` dynamic state enabled,
    then [vkCmdSetRasterizationStreamEXT](vkCmdSetRasterizationStreamEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_EXT_conservative_rasterization`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_CONSERVATIVE_RASTERIZATION_MODE_EXT` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetConservativeRasterizationModeEXT](vkCmdSetConservativeRasterizationModeEXT.md) must have been called
    and not subsequently invalidated in the
    current command buffer prior to this drawing command
  * 
    If the ``VK_EXT_conservative_rasterization`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_EXTRA_PRIMITIVE_OVERESTIMATION_SIZE_EXT` dynamic
    state enabled, the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `conservativeRasterizationMode` is
    `VK_CONSERVATIVE_RASTERIZATION_MODE_OVERESTIMATE_EXT`, then
    [vkCmdSetExtraPrimitiveOverestimationSizeEXT](vkCmdSetExtraPrimitiveOverestimationSizeEXT.md) must have been called
    and not subsequently invalidated in the
    current command buffer prior to this drawing command
  * 
    If the ``VK_EXT_conservative_rasterization`` extension is enabled,
    `conservativePointAndLineRasterization` is not supported,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound, the current     value of `rasterizerDiscardEnable` is `VK_FALSE`, and the
    effective rasterization input     topology is in the line or point topology class, then the
    current value of
    `conservativeRasterizationMode` must be
    `VK_CONSERVATIVE_RASTERIZATION_MODE_DISABLED_EXT`
  * 
    If the `depthClipEnable` feature is
    enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_CLIP_ENABLE_EXT` dynamic state enabled, then
    [vkCmdSetDepthClipEnableEXT](vkCmdSetDepthClipEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_EXT_provoking_vertex`` extension is enabled,
    a shader object is bound to the `VK_SHADER_STAGE_VERTEX_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_PROVOKING_VERTEX_MODE_EXT` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetProvokingVertexModeEXT](vkCmdSetProvokingVertexModeEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If any of the `stippledRectangularLines`, `stippledBresenhamLines` or `stippledSmoothLines` features are enabled, and
    a shader object is bound to any graphics stage
or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT` dynamic state
    enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    effective rasterization input     topology is in the line topology class, then
    [vkCmdSetLineRasterizationModeEXT](vkCmdSetLineRasterizationModeEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If any of the `stippledRectangularLines`, `stippledBresenhamLines` or `stippledSmoothLines` features are enabled, and
    a shader object is bound to any graphics stage
or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    effective rasterization input     topology is in the line topology class, then
    [vkCmdSetLineStippleEnableEXT](vkCmdSetLineStippleEnableEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If any of the `stippledRectangularLines`, `stippledBresenhamLines` or `stippledSmoothLines` features are enabled and
    a shader object is bound to any graphics stage, or
    a bound graphics pipeline state was created with the
`VK_DYNAMIC_STATE_LINE_STIPPLE`
    dynamic state enabled, the current     value of `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `stippledLineEnable` is `VK_TRUE`, then
[vkCmdSetLineStipple](vkCmdSetLineStipple.md)
    must have been called and not subsequently invalidated in the current command buffer prior to this drawing
    command
  * 
    If
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT` dynamic state
    enabled, the effective     rasterization input topology is in the line topology class, and the
    current `lineRasterizationMode` is
    `VK_LINE_RASTERIZATION_MODE_BRESENHAM` or
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR_SMOOTH`, then the current
    `alphaToCoverageEnable`, `alphaToOneEnable` and
    `sampleShadingEnable` states must all be `VK_FALSE`
  * 
    If the `depthClipControl` feature is
    enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_CLIP_NEGATIVE_ONE_TO_ONE_EXT` dynamic state
    enabled, then [vkCmdSetDepthClipNegativeOneToOneEXT](vkCmdSetDepthClipNegativeOneToOneEXT.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If the `depthClampControl` feature
    is enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_CLAMP_RANGE_EXT` dynamic state enabled, and
    the current value of
    `depthClampEnable` is `VK_TRUE`, then
    [vkCmdSetDepthClampRangeEXT](vkCmdSetDepthClampRangeEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_clip_space_w_scaling`` extension is enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_ENABLE_NV` dynamic state
    enabled, then [vkCmdSetViewportWScalingEnableNV](vkCmdSetViewportWScalingEnableNV.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If the ``VK_NV_viewport_swizzle`` extension is enabled, and
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_SWIZZLE_NV` dynamic state enabled, then
    [vkCmdSetViewportSwizzleNV](vkCmdSetViewportSwizzleNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_fragment_coverage_to_color`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_ENABLE_NV` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetCoverageToColorEnableNV](vkCmdSetCoverageToColorEnableNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_fragment_coverage_to_color`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_LOCATION_NV` dynamic state
    enabled, the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `coverageToColorEnable` is `VK_TRUE`, then
    [vkCmdSetCoverageToColorLocationNV](vkCmdSetCoverageToColorLocationNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_MODE_NV` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetCoverageModulationModeNV](vkCmdSetCoverageModulationModeNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_ENABLE_NV` dynamic state
    enabled, the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `coverageModulationMode` is any value other than
    `VK_COVERAGE_MODULATION_MODE_NONE_NV`, then
    [vkCmdSetCoverageModulationTableEnableNV](vkCmdSetCoverageModulationTableEnableNV.md) must have been called and
    not subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_NV` dynamic state
    enabled, the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and the
    current value of
    `coverageModulationTableEnable` is `VK_TRUE`, then
    [vkCmdSetCoverageModulationTableNV](vkCmdSetCoverageModulationTableNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `shadingRateImage` feature is
    enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_SHADING_RATE_IMAGE_ENABLE_NV` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetShadingRateImageEnableNV](vkCmdSetShadingRateImageEnableNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `pipelineFragmentShadingRate` feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetFragmentShadingRateKHR](vkCmdSetFragmentShadingRateKHR.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the `representativeFragmentTest` feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_REPRESENTATIVE_FRAGMENT_TEST_ENABLE_NV` dynamic
    state enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetRepresentativeFragmentTestEnableNV](vkCmdSetRepresentativeFragmentTestEnableNV.md) must have been called
    and not subsequently invalidated in the
    current command buffer prior to this drawing command
  * 
    If the `coverageReductionMode`
    feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_REDUCTION_MODE_NV` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetCoverageReductionModeNV](vkCmdSetCoverageReductionModeNV.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state enabled, and the
    current subpass does not use any color and/or depth/stencil attachments,
    then the `rasterizationSamples` in the last call to
    `vkCmdSetRasterizationSamplesEXT` must follow the rules for a
    zero-attachment subpass
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT` state enabled and the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state disabled, then
    the `samples` parameter in the last call to
    [vkCmdSetSampleMaskEXT](vkCmdSetSampleMaskEXT.md) must be greater than or equal to the
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`rasterizationSamples`
    parameter used to create the bound graphics pipeline
  * 
    If
    a shader object is bound to any graphics stage or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT` state and
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` states enabled, then
    the `samples` parameter in the last call to
    [vkCmdSetSampleMaskEXT](vkCmdSetSampleMaskEXT.md) must be greater than or equal to the
    `rasterizationSamples` parameter in the last call to
    `vkCmdSetRasterizationSamplesEXT`
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state enabled,
    or a shader object is bound to any graphics stage,
    and the current render pass instance includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with
    `multisampledRenderToSingleSampledEnable` equal to `VK_TRUE`,
    then the `rasterizationSamples` in the last call to
    `vkCmdSetRasterizationSamplesEXT` must be the same as the
    `rasterizationSamples` member of that structure
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then the last call to
    [vkCmdSetColorBlendEnableEXT](vkCmdSetColorBlendEnableEXT.md) in the current command buffer prior to
    this drawing command must have set a value for all active color
    attachments
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT` dynamic state enabled, and
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then the last call to
    [vkCmdSetColorWriteMaskEXT](vkCmdSetColorWriteMaskEXT.md) in the current command buffer prior to
    this drawing command must have set a value for all active color
    attachments
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT` and
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT` dynamic states enabled,
    the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, and an active color
    attachment current value of
    `blendEnable` is `VK_TRUE`, then the number of active color
    attachments must not exceed `advancedBlendMaxColorAttachments`
  * 
    If a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`
    , but not the `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT`
    dynamic state enabled, and the current     value of `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetColorBlendEquationEXT](vkCmdSetColorBlendEquationEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command for all active color
    attachments with the `blendEnable` current value of `VK_TRUE`
  * 
    If a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT`, but not the
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetColorBlendAdvancedEXT](vkCmdSetColorBlendAdvancedEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command for all active color
    attachments with the `blendEnable` current value of `VK_TRUE`
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT` and
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT` dynamic state enabled,
    and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    either [vkCmdSetColorBlendAdvancedEXT](vkCmdSetColorBlendAdvancedEXT.md) or
    [vkCmdSetColorBlendEquationEXT](vkCmdSetColorBlendEquationEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command for all active color
    attachments with the `blendEnable` current value of `VK_TRUE`
  * 
    If the `primitivesGeneratedQueryWithNonZeroStreams` feature is not
    enabled and the `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT` query is
    active,
    a shader object is bound to the `VK_SHADER_STAGE_GEOMETRY_BIT` stage
    or
    a graphics pipeline is bound which was created with
    `VK_DYNAMIC_STATE_RASTERIZATION_STREAM_EXT` state enabled, the last
    call to [vkCmdSetRasterizationStreamEXT](vkCmdSetRasterizationStreamEXT.md) must have set the
    `rasterizationStream` to zero
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state enabled and the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state disabled, and the
    current value of
    `sampleLocationsEnable` is `VK_TRUE`, then the
    `sampleLocationsPerPixel` member of `pSampleLocationsInfo` in
    the last call to [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md) must equal the
    `rasterizationSamples` member of the
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure the bound graphics
    pipeline has been created with
  * 
    If
    a shader object is bound to any graphics stage or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state enabled and the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state enabled, and the
    current value of
    `sampleLocationsEnable` is `VK_TRUE`, then the
    `sampleLocationsPerPixel` member of `pSampleLocationsInfo` in
    the last call to [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md) must equal the
    `rasterizationSamples` parameter of the last call to
    `vkCmdSetRasterizationSamplesEXT`
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT`
    stage, or
    the bound graphics pipeline was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` state enabled, and
    `sampleLocationsEnable` was `VK_TRUE` in the last call to
    [vkCmdSetSampleLocationsEnableEXT](vkCmdSetSampleLocationsEnableEXT.md), then the current active depth
    attachment must have been created with the
    `VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT` bit set
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT`
    stage, or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state enabled and the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` state enabled, and if
    `sampleLocationsEnable` was `VK_TRUE` in the last call to
    [vkCmdSetSampleLocationsEnableEXT](vkCmdSetSampleLocationsEnableEXT.md), then the
    `sampleLocationsInfo`.sampleLocationGridSize.width in the last call
    to [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md) must evenly divide
    `VkMultisamplePropertiesEXT`::`maxSampleLocationGridSize`.width
    as returned by `vkGetPhysicalDeviceMultisamplePropertiesEXT` with a
    `samples` parameter equaling `rasterizationSamples`
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT`
    stage, or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state enabled and the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` state enabled, and if
    `sampleLocationsEnable` was `VK_TRUE` in the last call to
    [vkCmdSetSampleLocationsEnableEXT](vkCmdSetSampleLocationsEnableEXT.md), then the
    `sampleLocationsInfo`.sampleLocationGridSize.height in the last call
    to [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md) must evenly divide
    `VkMultisamplePropertiesEXT`::`maxSampleLocationGridSize`.height
    as returned by `vkGetPhysicalDeviceMultisamplePropertiesEXT` with a
    `samples` parameter equaling `rasterizationSamples`
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT`
    stage, or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` state enabled, and if
    `sampleLocationsEnable` was `VK_TRUE` in the last call to
    [vkCmdSetSampleLocationsEnableEXT](vkCmdSetSampleLocationsEnableEXT.md), the fragment shader code must
    not statically use the extended instruction `InterpolateAtSample`
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state disabled and the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state enabled, and the
    current value of
    `sampleLocationsEnable` is `VK_TRUE`, then
    `sampleLocationsInfo`.sampleLocationGridSize.width must evenly
    divide
    `VkMultisamplePropertiesEXT`::`maxSampleLocationGridSize`.width
    as returned by `vkGetPhysicalDeviceMultisamplePropertiesEXT` with a
    `samples` parameter equaling the value of `rasterizationSamples`
    in the last call to `vkCmdSetRasterizationSamplesEXT`
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state disabled and the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state enabled, and the
    current value of
    `sampleLocationsEnable` is `VK_TRUE`, then
    `sampleLocationsInfo`.sampleLocationGridSize.height must evenly
    divide
    `VkMultisamplePropertiesEXT`::`maxSampleLocationGridSize`.height
    as returned by `vkGetPhysicalDeviceMultisamplePropertiesEXT` with a
    `samples` parameter equaling the value of `rasterizationSamples`
    in the last call to `vkCmdSetRasterizationSamplesEXT`
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` state disabled and the
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` state enabled, and the
    current value of
    `sampleLocationsEnable` is `VK_TRUE`, then
    `sampleLocationsInfo`.sampleLocationsPerPixel must equal
    `rasterizationSamples` in the last call to
    `vkCmdSetRasterizationSamplesEXT`
  * 
    If
    a shader object is bound to any graphics stage or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_ENABLE_NV` state
    enabled, and the last call to
    [vkCmdSetCoverageModulationTableEnableNV](vkCmdSetCoverageModulationTableEnableNV.md) set
    `coverageModulationTableEnable` to `VK_TRUE`, then the
    `coverageModulationTableCount` parameter in the last call to
    [vkCmdSetCoverageModulationTableNV](vkCmdSetCoverageModulationTableNV.md) must equal the current
    `rasterizationSamples` divided by the number of color samples in the
    current active color attachment
  * 
    If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    and if the current subpass has a depth/stencil attachment and depth
    test, stencil test, or depth bounds test are enabled in the bound
    pipeline, then the current `rasterizationSamples` must be the same
    as the sample count of the depth/stencil attachment
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_ENABLE_NV` state enabled and the
    last call to [vkCmdSetCoverageToColorEnableNV](vkCmdSetCoverageToColorEnableNV.md) set the
    `coverageToColorEnable` to `VK_TRUE`, then there must be an
    active color attachment at the location selected by the last call to
    [vkCmdSetCoverageToColorLocationNV](vkCmdSetCoverageToColorLocationNV.md) `coverageToColorLocation`,
    with a [VkFormat](VkFormat.md) of `VK_FORMAT_R8_UINT`,
    `VK_FORMAT_R8_SINT`, `VK_FORMAT_R16_UINT`,
    `VK_FORMAT_R16_SINT`, `VK_FORMAT_R32_UINT`, or
    `VK_FORMAT_R32_SINT`
  * 
    If the ``VK_NV_fragment_coverage_to_color`` extension is enabled,
    and a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT`
    stage, and the most recent call to [vkCmdSetRasterizerDiscardEnable](vkCmdSetRasterizerDiscardEnable.md)
    in the current command buffer set `rasterizerDiscardEnable` to
    `VK_FALSE`, and the last call to
    [vkCmdSetCoverageToColorEnableNV](vkCmdSetCoverageToColorEnableNV.md) set the
    `coverageToColorEnable` to `VK_TRUE`, then there must be an
    active color attachment at the location selected by the last call to
    [vkCmdSetCoverageToColorLocationNV](vkCmdSetCoverageToColorLocationNV.md) `coverageToColorLocation`,
    with a [VkFormat](VkFormat.md) of `VK_FORMAT_R8_UINT`,
    `VK_FORMAT_R8_SINT`, `VK_FORMAT_R16_UINT`,
    `VK_FORMAT_R16_SINT`, `VK_FORMAT_R32_UINT`, or
    `VK_FORMAT_R32_SINT`
  * 
    If the `coverageReductionMode`
    feature is enabled,
    a shader object is bound to any graphics stage or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_COVERAGE_REDUCTION_MODE_NV` or
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT` dynamic states enabled,
    then the current values of
    `coverageReductionMode`, `rasterizationSamples`, the sample
    counts for the color and depth/stencil attachments (if the subpass has
    them) must be a valid combination returned by
    [vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV](vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV.md)
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` and
    `VK_DYNAMIC_STATE_VIEWPORT_SWIZZLE_NV` dynamic states enabled then
    the `viewportCount` parameter in the last call to
    [vkCmdSetViewportSwizzleNV](vkCmdSetViewportSwizzleNV.md) must be greater than or equal to the
    `viewportCount` parameter in the last call to
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the ``VK_NV_viewport_swizzle`` extension is enabled, and a
    shader object is bound to any graphics stage, then the
    `viewportCount` parameter in the last call to
    [vkCmdSetViewportSwizzleNV](vkCmdSetViewportSwizzleNV.md) must be greater than or equal to the
    `viewportCount` parameter in the last call to
    [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)
  * 
    If the ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    and the `coverageReductionMode`
    feature is not enabled, or the current     value of `coverageReductionMode` is not
    `VK_COVERAGE_REDUCTION_MODE_TRUNCATE_NV`,
    and the current value of
    `rasterizationSamples` is greater than the sample count of the color
    attachment, then sample shading must be
    disabled
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT` or
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT` dynamic states
    enabled, and if the current `stippledLineEnable` state is
    `VK_TRUE` and the current `lineRasterizationMode` state is
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR`, then the
    `stippledRectangularLines`
    feature must be enabled
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT` or
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT` dynamic states
    enabled, and if the current `stippledLineEnable` state is
    `VK_TRUE` and the current `lineRasterizationMode` state is
    `VK_LINE_RASTERIZATION_MODE_BRESENHAM`, then the
    `stippledBresenhamLines`
    feature must be enabled
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT` or
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT` dynamic states
    enabled, and if the current `stippledLineEnable` state is
    `VK_TRUE` and the current `lineRasterizationMode` state is
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR_SMOOTH`, then the
    `stippledSmoothLines` feature
    must be enabled
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT` or
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT` dynamic states
    enabled, and if the current `stippledLineEnable` state is
    `VK_TRUE` and the current `lineRasterizationMode` state is
    `VK_LINE_RASTERIZATION_MODE_DEFAULT`, then the
    `stippledRectangularLines`
    feature must be enabled and
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`strictLines` must be `VK_TRUE`
  * 
    If the bound pipeline was created with the
    [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)::`stage` member of an element
    of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pStages` set to
    `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` or
    `VK_SHADER_STAGE_GEOMETRY_BIT`, then Mesh     Shader Queries must not be active
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_ATTACHMENT_FEEDBACK_LOOP_ENABLE_EXT` dynamic state
    enabled, and the current value of
    `rasterizerDiscardEnable` is `VK_FALSE`, then
    [vkCmdSetAttachmentFeedbackLoopEnableEXT](vkCmdSetAttachmentFeedbackLoopEnableEXT.md) must have been called and
    not subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If dynamic state was inherited from
    [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), it must be set
    in the current command buffer prior to this drawing command
  * 
    For each shader object bound to a graphics stage, except for the shader
    object bound to the last graphics stage in the logical pipeline, it
    must have been created with a `nextStage` including the
    corresponding bit to the shader object bound to the following graphics
    stage in the logical pipeline
  * 
    If there is no bound graphics pipeline, [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must
    have been called in the current command buffer with `pStages` with
    an element of `VK_SHADER_STAGE_VERTEX_BIT`
  * 
    If there is no bound graphics pipeline, and the
    `tessellationShader` feature is
    enabled, [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must have been called in the current
    command buffer with `pStages` with an element of
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`
  * 
    If there is no bound graphics pipeline, and the
    `tessellationShader` feature is
    enabled, [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must have been called in the current
    command buffer with `pStages` with an element of
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`
  * 
    If there is no bound graphics pipeline, and the
    `geometryShader` feature is enabled,
    [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must have been called in the current command
    buffer with `pStages` with an element of
    `VK_SHADER_STAGE_GEOMETRY_BIT`
  * 
    If there is no bound graphics pipeline, [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must
    have been called in the current command buffer with `pStages` with
    an element of `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    If there is no bound graphics pipeline, and the `taskShader` feature is enabled, [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must
    have been called in the current command buffer with `pStages` with
    an element of `VK_SHADER_STAGE_TASK_BIT_EXT`
  * 
    If there is no bound graphics pipeline, and the `meshShader` feature is enabled, [vkCmdBindShadersEXT](vkCmdBindShadersEXT.md) must
    have been called in the current command buffer with `pStages` with
    an element of `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    If there is no bound graphics pipeline, and at least one of the
    `taskShader` and `meshShader` features is enabled, one of the
    `VK_SHADER_STAGE_VERTEX_BIT` or `VK_SHADER_STAGE_MESH_BIT_EXT`
    stages must have a valid `VkShaderEXT` bound, and the other must
    have no `VkShaderEXT` bound
  * 
    If there is no bound graphics pipeline, and a valid `VkShaderEXT` is
    bound to the `VK_SHADER_STAGE_VERTEX_BIT` stage, there must be no
    `VkShaderEXT` bound to either the `VK_SHADER_STAGE_TASK_BIT_EXT`
    stage or the `VK_SHADER_STAGE_MESH_BIT_EXT` stage
  * 
    If any graphics shader is bound which was created with the
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` flag, then all shaders created
    with the `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` flag in the same
    [vkCreateShadersEXT](vkCreateShadersEXT.md) call must also be bound
  * 
    If any graphics shader is bound which was created with the
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` flag, any stages in between
    stages whose shaders which did not create a shader with the
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` flag as part of the same
    [vkCreateShadersEXT](vkCreateShadersEXT.md) call must not have any `VkShaderEXT` bound
  * 
    All bound graphics shader objects must have been created with identical
    or identically defined push constant
    ranges
  * 
    All bound graphics shader objects must have either been created with
    the `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT` flag set, or with
    identical or identically defined arrays
    of descriptor set layouts
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and a
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` equal to `1`, a color
    attachment with a resolve mode of
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, and a
    fragment shader is bound, it must not declare the `DepthReplacing`
    or `StencilRefReplacingEXT` execution modes
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE` dynamic state enabled, and the
    fragment shader declares the `EarlyFragmentTests` execution mode and
    uses `OpDepthAttachmentReadEXT`, the `depthWriteEnable` parameter
    in the last call to [vkCmdSetDepthWriteEnable](vkCmdSetDepthWriteEnable.md) must be
    `VK_FALSE`
  * 
    If
    a shader object is bound to the `VK_SHADER_STAGE_FRAGMENT_BIT` stage
    or
    a graphics pipeline is bound which was created with the
    `VK_DYNAMIC_STATE_STENCIL_WRITE_MASK` dynamic state enabled, and the
    fragment shader declares the `EarlyFragmentTests` execution mode and
    uses `OpStencilAttachmentReadEXT`, the `writeMask` parameter in
    the last call to [vkCmdSetStencilWriteMask](vkCmdSetStencilWriteMask.md) must be `0`
  * 
    If
    a shader object is bound to any graphics stage
or
    the bound graphics pipeline was created with
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT`,
    and the format of any color attachment is
    `VK_FORMAT_E5B9G9R9_UFLOAT_PACK32`, the corresponding element of the
    `pColorWriteMasks` parameter of [vkCmdSetColorWriteMaskEXT](vkCmdSetColorWriteMaskEXT.md)
    must either include all of `VK_COLOR_COMPONENT_R_BIT`,
    `VK_COLOR_COMPONENT_G_BIT`, `VK_COLOR_COMPONENT_B_BIT`, and
    `VK_COLOR_COMPONENT_A_BIT`, or none of them
  * 
    If blending is enabled for any attachment where
    either the source or destination blend factors for that attachment
    use the secondary color input, the maximum value of
    `Location` for any output attachment statically     used in the `Fragment` {ExecutionModel} executed by this command
    must be less than `maxFragmentDualSrcAttachments`
  * 
    If the current render pass was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
    there is no shader object bound to any graphics stage,
    the value of each element of
    [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md)::`pColorAttachmentLocations`
    in the bound pipeline must match the value for the corresponding
    locations set currently in the current render pass instance
  * 
    If the current render pass was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
    and there is no shader object bound to any graphics stage,
    for each element of
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pColorAttachmentInputIndices`
    in the bound pipeline, if either `pColorAttachmentInputIndices`[i]
    or the value for the corresponding index set currently in the current
    render pass instance is statically used in the
    bound pipeline in an `InputAttachmentIndex` decoration, the two
    values must match
  * 
    If the current render pass was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
    and there is no shader object bound to any graphics stage,
    if either the value of
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pDepthInputAttachmentIndex`
    in the bound pipeline or the corresponding value set currently in the
    current render pass instance is statically used in
    the bound pipeline in an `InputAttachmentIndex` decoration, the two
    values must match
  * 
    If the current render pass was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
    and there is no shader object bound to any graphics stage,
    if either the value of
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`pStencilInputAttachmentIndex`
    in the bound pipeline or the corresponding value set currently in the
    current render pass instance is statically used in
    the bound pipeline in an `InputAttachmentIndex` decoration, the two
    values must match
  * 
    If the current render pass was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md) with
    the `VK_RENDERING_ENABLE_LEGACY_DITHERING_BIT_EXT` flag, the bound
    graphics pipeline must have been created with
    `VK_PIPELINE_CREATE_2_ENABLE_LEGACY_DITHERING_BIT_EXT`
  * 
    If the bound graphics pipeline was created with
    `VK_PIPELINE_CREATE_2_ENABLE_LEGACY_DITHERING_BIT_EXT`, the current
    render pass must have begun with [vkCmdBeginRendering](vkCmdBeginRendering.md) with the
    `VK_RENDERING_ENABLE_LEGACY_DITHERING_BIT_EXT` flag
  * 
    If the per-tile execution model
    is enabled, the
    tileShadingPerTileDraw feature must
    be enabled
  * 
    If a shader object is bound to any graphics stage, _multiview_
    functionality must not be enabled in the current render pass
  * 
    If the `multiviewPerViewViewports` feature is enabled, then the index of
    the most significant bit in the current render pass instance
    `viewMask` must be less than the current value of `viewportCount`
  * 
    If the `multiviewPerViewViewports` feature is enabled, then the index of
    the most significant bit in the current render pass instance
    `viewMask` must be less than the current value of `scissorCount`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) with [VkRenderingInfo](VkRenderingInfo.md)::`flags` which
    includes `VK_RENDERING_FRAGMENT_REGION_BIT_EXT`, and if
    sample shading is enabled (explicitly or
    implicitly), then the minimum fraction for sample shading must equal
    0.0
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and contains a custom resolve,
and the `dynamicRenderingUnusedAttachments` feature is not enabled,
    the graphics pipeline bound must have been created with a
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and does not contain a custom resolve,
and the `dynamicRenderingUnusedAttachments` feature is not enabled,
    the graphics pipeline bound must not have been created with a
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, the graphics pipeline bound must
    have been created with
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` as `VK_TRUE`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and contains a custom resolve, and
    [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not been recorded in the render
    pass instance, the graphics pipeline bound must have been created with
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` as
    `VK_FALSE`
  * 
    If
    the `dynamicRenderingUnusedAttachments` feature is not enabled and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and contains a custom resolve, the bound
    graphics pipeline must have been created with a
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`colorAttachmentCount` equal to
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount`
  * 
    If
    the `dynamicRenderingUnusedAttachments` feature is not enabled, and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve, and
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` greater than `0`, then
    each element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array
    with an `resolveImageView` not equal to dlink:VK_NULL_HANDLE must
    have been created with a [VkFormat](VkFormat.md) equal to the corresponding
    element of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`pColorAttachmentFormats` used
    to create the bound graphics pipeline
  * 
    If
    the `dynamicRenderingUnusedAttachments` feature is not enabled, and
    the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve, and
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` greater than `0`, then
    each element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array
    with an `resolveImageView` equal to dlink:VK_NULL_HANDLE must have
    the corresponding element of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`pColorAttachmentFormats` used
    to create the bound pipeline equal to `VK_FORMAT_UNDEFINED`
  * 
    If the `dynamicRenderingUnusedAttachments` feature is enabled, the
    current render pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
    it contains a custom resolve, and
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` greater than `0`, then
    each element of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array
    with an `resolveImageView` not equal to dlink:VK_NULL_HANDLE must
    have been created with a [VkFormat](VkFormat.md) equal to the corresponding
    element of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`pColorAttachmentFormats` used
    to create the bound graphics pipeline, or the corresponding element of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`pColorAttachmentFormats`, if it
    exists, must be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve,
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView was
    dlink:VK_NULL_HANDLE, the value of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`depthAttachmentFormat` used to
    create the bound graphics pipeline must be equal to
    `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve,
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView was
    not dlink:VK_NULL_HANDLE, the value of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`depthAttachmentFormat` used to
    create the bound graphics pipeline must be equal to the [VkFormat](VkFormat.md)
    used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve, the
    `dynamicRenderingUnusedAttachments` feature is enabled,
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView was not
    dlink:VK_NULL_HANDLE, and the value of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`depthAttachmentFormat` used to
    create the bound graphics pipeline was not equal to the [VkFormat](VkFormat.md)
    used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView, the
    value of the format must be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve,
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
    was dlink:VK_NULL_HANDLE, the value of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`stencilAttachmentFormat` used
    to create the bound graphics pipeline must be equal to
    `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve,
    the
    `dynamicRenderingUnusedAttachments`
    feature is not enabled,
    and [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
    was not dlink:VK_NULL_HANDLE, the value of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`stencilAttachmentFormat` used
    to create the bound graphics pipeline must be equal to the
    [VkFormat](VkFormat.md) used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), it contains a custom resolve, the
    `dynamicRenderingUnusedAttachments` feature is enabled,
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView was
    not dlink:VK_NULL_HANDLE, and the value of
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`stencilAttachmentFormat` used
    to create the bound graphics pipeline was not equal to the
    [VkFormat](VkFormat.md) used to create
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView, the
    value of the format must be `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) with a
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` parameter greater than
    `0` and [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been recorded in the render
    pass instance, then for each element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` array with a
    `resolveImageView` not equal to dlink:VK_NULL_HANDLE, the
    `resolveImageView` must have been created with a sample count equal
    to the value of `rasterizationSamples` for the bound graphics
    pipeline
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, and
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView was not
    dlink:VK_NULL_HANDLE, the value of `rasterizationSamples` for the
    bound graphics pipeline must be equal to the sample count used to
    create [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, and
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView was
    not dlink:VK_NULL_HANDLE, the value of `rasterizationSamples` for
    the bound graphics pipeline must be equal to the sample count used to
    create [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
  * 
    If a shader object is bound to the fragment stage, the current render
    pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md), a fragment
    density map attachment is active, and [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md)
    has been called, then the fragment shader object bound must have been
    created with [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` as
    `VK_TRUE`
  * 
    If a shader object is bound to the fragment stage, the current render
    pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md) and contains a
    custom resolve, a fragment density map attachment is active, and
    [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been called, then the
    fragment shader object bound must have been created with
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` as
    `VK_FALSE`
  * 
    If there are any shader objects bound that were created with `flags`
    that includes the `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR` bit,
    then all bound shader objects must have been created with the
    `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR` bit
  * 
    If there are any shader objects bound that were created with `flags`
    that includes the `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR` bit,
    with a `setLayoutCount` not equal to 0, and with `pSetLayouts`
    not equal to `NULL`, then the pipeline layout of the bound descriptor
    sets must have been created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` set
  * 
    If there are any shader objects bound that were created with `flags`
    that includes the `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR` bit,
    with a `pushConstantRangeCount` not equal to 0, and with
    `pPushConstantRanges` not equal to `NULL`, then the pipeline layout
    of the bound push constants must have been created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` set
  * 
    If there are any shader objects bound that were created with `flags`
    that includes the `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR` bit,
    and any of the descriptor set layouts used to create the pipeline layout
    of the bound descriptor sets were created with any binding's
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)::`stageFlags` set with
    `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` or
    `VK_SHADER_STAGE_GEOMETRY_BIT`, then there must be no binding with
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)::`stageFlags` set with
    `VK_SHADER_STAGE_TASK_BIT_EXT` or `VK_SHADER_STAGE_MESH_BIT_EXT`

  * 
    If `commandBuffer` is a protected command buffer and
    `protectedNoFault` is not supported,
    any resource written to by the `VkPipeline` object bound to the
    pipeline bind point used by this command must not be an unprotected
    resource
  * 
    If `commandBuffer` is a protected command buffer and
    `protectedNoFault` is not supported,
    pipeline stages other than the framebuffer-space and compute stages in
    the `VkPipeline` object bound to the pipeline bind point used by
    this command must not write to any resource
  * 
    If any of the shader stages of the `VkPipeline` bound to the
    pipeline bind point used by this command uses the
    `RayQueryKHR`
    capability, then `commandBuffer` must not be a protected command
    buffer

  * 
    All vertex input bindings accessed via vertex input variables declared
    in the vertex shader entry point's interface must have either valid or
    dlink:VK_NULL_HANDLE buffers bound
  * 
    If the `nullDescriptor` feature is not
    enabled, all vertex input bindings accessed via vertex input variables
    declared in the vertex shader entry point's interface must not be
    dlink:VK_NULL_HANDLE
  * 
    If the `robustBufferAccess` feature
    is not enabled,
    and that pipeline was created without enabling
    `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS` for
    `vertexInputs`,
    then for a given vertex buffer binding, any attribute data fetched must
    be entirely contained within the corresponding vertex buffer binding, as
    described in `fxvertex-input`
  * 
    For each vertex attribute accessed by this command, if its
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format`
    or [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`format`
    is a packed format,
    and the `legacyVertexAttributes` feature is not enabled,
    the value of `attribAddress`, calculated as described in
    Vertex Input Calculation, must
    be a multiple of the size of the `format`
  * 
    For each vertex attribute accessed by this command, if its
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format`
    or [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`format`
    is not a packed format,
    and either the `legacyVertexAttributes` feature is not enabled or `format`
    has 64-bit components,
    the value of `attribAddress`, calculated as described in
    Vertex Input Calculation, must
    be a multiple of the component size of the `format`
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY` dynamic state enabled
    then [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY` dynamic state enabled
    and the `dynamicPrimitiveTopologyUnrestricted` is `VK_FALSE`,
    then the `primitiveTopology` parameter of
    [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md) must be of the same
    topology class as the pipeline
    [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md)::`topology` state
  * 
    If a `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` stage is bound, then
    the current value of
    `primitiveTopology` must be `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`
    prior to this drawing command
  * 
    If [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md) set `primitiveTopology` to
    `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST` prior to this drawing command,
    then a `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` stage must be
    bound
  * 
    If [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md) set `primitiveTopology` to
    `VK_PRIMITIVE_TOPOLOGY_POINT_LIST` prior to this drawing command,
    the `maintenance5` feature is not
    enabled,
    both a `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` and
    `VK_SHADER_STAGE_GEOMETRY_BIT` stage are not bound, then the
    `Vertex` {ExecutionModel} must have a `PointSize` decorated
    variable that is statically written to
  * 
    If the bound graphics pipeline was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE` dynamic state
    enabled,
    but without the `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state
    enabled,
    then [vkCmdBindVertexBuffers2](vkCmdBindVertexBuffers2.md) with a non-`NULL` `pStrides`
    parameter
    or [vkCmdBindVertexBuffers3KHR](vkCmdBindVertexBuffers3KHR.md) with `setStride` set to
    `VK_TRUE`
    must have been called and not subsequently invalidated in the current command buffer prior to this draw command
  * 
    If the bound graphics pipeline was created without the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE` dynamic state
    enabled,
    without the `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state
    enabled,
    and [vkCmdBindVertexBuffers3KHR](vkCmdBindVertexBuffers3KHR.md) was called and not subsequently
    invalidated in the current command buffer
    prior to this draw command, the value of `setStride` in each of its
    `pBindInfos` elements must have been `VK_FALSE`
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
    then [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this draw command
  * 
    If
    the `vertexAttributeRobustness` feature is not enabled, and
    the `maintenance9` feature is not
    enabled, and
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
    then all variables with the `Input` storage class decorated with
    `Location` in the `Vertex` {ExecutionModel} `OpEntryPoint`
    must contain a location in
    [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`location`
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
    and either the `legacyVertexAttributes` feature is not enabled or the SPIR-V Type
    associated with a given `Input` variable of the corresponding
    `Location` in the `Vertex` {ExecutionModel} `OpEntryPoint` is
    64-bit,
    then the numeric type associated with all `Input` variables of the
    corresponding `Location` in the `Vertex` {ExecutionModel}
    `OpEntryPoint` must be the same as
    [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`format`
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
    and [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`format` has a
    64-bit component, then the scalar width associated with all `Input`
    variables of the corresponding `Location` in the `Vertex`
    {ExecutionModel} `OpEntryPoint` must be 64-bit
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
    and the scalar width associated with a `Location` decorated
    `Input` variable in the `Vertex` {ExecutionModel}
    `OpEntryPoint` is 64-bit, then the corresponding
    [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`format` must have a
    64-bit component
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
    and [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`format` has a
    64-bit component, then all `Input` variables at the corresponding
    `Location` in the `Vertex` {ExecutionModel} `OpEntryPoint`
    must not use components that are not present in the format
  * 
    If
    there is a shader object bound to the
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` stage
or
    the bound graphics pipeline state was created with both a
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` stage and the
    `VK_DYNAMIC_STATE_PATCH_CONTROL_POINTS_EXT` dynamic state enabled,
    and the current value of
    `primitiveTopology` is `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`, then
    [vkCmdSetPatchControlPointsEXT](vkCmdSetPatchControlPointsEXT.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE` dynamic state enabled
    then [vkCmdSetPrimitiveRestartEnable](vkCmdSetPrimitiveRestartEnable.md) must have been called and not
    subsequently invalidated in the current
    command buffer prior to this drawing command
  * 
    If
    the `primitiveTopologyListRestart` feature is not enabled,
    the input assembly is
    `VK_PRIMITIVE_TOPOLOGY_POINT_LIST`,
    `VK_PRIMITIVE_TOPOLOGY_LINE_LIST`,
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST`,
    `VK_PRIMITIVE_TOPOLOGY_LINE_LIST_WITH_ADJACENCY`, or
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST_WITH_ADJACENCY`,
    there is a shader object bound to the `VK_SHADER_STAGE_VERTEX_BIT`
    stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE` dynamic state enabled,
    then [vkCmdSetPrimitiveRestartEnable](vkCmdSetPrimitiveRestartEnable.md) must be `VK_FALSE`
  * 
    If
    the `primitiveTopologyPatchListRestart` feature is not enabled,
    the input assembly is
    `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`,
    there is a shader object bound to the
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` stage
or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE` dynamic state enabled
    then [vkCmdSetPrimitiveRestartEnable](vkCmdSetPrimitiveRestartEnable.md) must be `VK_FALSE`
  * 
    The bound graphics pipeline must not have been created with the
    [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)::`stage` member of any element
    of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pStages` set to
    `VK_SHADER_STAGE_TASK_BIT_EXT` or `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    There must be no shader object bound to either of the
    `VK_SHADER_STAGE_TASK_BIT_EXT` or `VK_SHADER_STAGE_MESH_BIT_EXT`
    stages
  * 
    If
    a shader object is bound to the
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` stage or
    a graphics pipeline is bound which was created with both a
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` stage and the
    `VK_DYNAMIC_STATE_TESSELLATION_DOMAIN_ORIGIN_EXT` dynamic state
    enabled, then [vkCmdSetTessellationDomainOriginEXT](vkCmdSetTessellationDomainOriginEXT.md) must have been
    called and not subsequently invalidated in
    the current command buffer prior to this drawing command
  * 
    If a shader is bound to both the
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` stages, and if both
    stages contain an `OpExecutionMode` instruction specifying the type
    of subdivision, they must be the same
  * 
    If a shader is bound to both the
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` stages, and if both
    stages contain an `OpExecutionMode` instruction specifying the
    orientation of triangles, they must be the same
  * 
    If a shader is bound to both the
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` stages, and if both
    stages contain an `OpExecutionMode` instruction specifying the
    segment spacing, they must be the same
  * 
    If a shader is bound to both the
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT` stages, and if both
    stages contain an `OpExecutionMode` instruction specifying the output
    patch size, they must be the same

  * 
    {empty}
    If the `maintenance6` feature is not
    enabled, a
    valid index buffer must be bound
  * 
    If the primitive restart index for this draw operation was set with
    [vkCmdSetPrimitiveRestartIndexEXT](vkCmdSetPrimitiveRestartIndexEXT.md), then `primitiveRestartIndex`
    must not be greater than the maximum representable value for the bound
    `VkIndexType`

  * 
    If the bound graphics pipeline state was created with
    [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md) in the `pNext`
    chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pVertexInputState`,
    any member of
    [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md)::`pVertexBindingDivisors`
    has a value other than `1` in `divisor`, and
    [VkPhysicalDeviceVertexAttributeDivisorProperties](VkPhysicalDeviceVertexAttributeDivisorProperties.md)::`supportsNonZeroFirstInstance`
    is `VK_FALSE`, then `firstInstance` must be `0`
  * 
    If
    shader objects are used for drawing or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled, any
    member of the `pVertexBindingDescriptions` parameter to the
    [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) call that sets this dynamic state has a
    value other than `1` in `divisor`, and
    [VkPhysicalDeviceVertexAttributeDivisorProperties](VkPhysicalDeviceVertexAttributeDivisorProperties.md)::`supportsNonZeroFirstInstance`
    is `VK_FALSE`, then `firstInstance` must be `0`

  * 
    If the `robustBufferAccess2`
    feature is not enabled, $(`indexSize` {times} (`firstIndex`
    {plus} `indexCount`))$ must be less than or equal to the size of
    the bound index buffer range, with `indexSize`
    being based on the type specified by `indexType`, and the other
    parameters sourced from this command
  * 
    The [`multiDraw`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiDraw) feature must be enabled
  * 
    `drawCount` must be less than
    `VkPhysicalDeviceMultiDrawPropertiesEXT`::`maxMultiDrawCount`
  * 
    If `drawCount` is greater than zero, `pIndexInfo` must be a
    valid pointer to memory containing one or more valid instances of
    `VkMultiDrawIndexedInfoEXT` structures
  * 
    If `drawCount` is greater than `1`, `stride` must be a multiple
    of `4` and must be greater than or equal to
    `sizeof`(`VkMultiDrawIndexedInfoEXT`)

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `pVertexOffset` is not `NULL`, `pVertexOffset` must be a valid pointer to a valid `int32_t` value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Inside|Outside|VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdDrawMultiIndexedEXT is affected by conditional rendering

## See Also

reflink:VK_EXT_multi_draw, [VkCommandBuffer](VkCommandBuffer.md), `VkMultiDrawIndexedInfoEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdDrawMultiIndexedEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkBlendFactor](VkBlendFactor.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFilterCubicImageViewImageFormatPropertiesEXT](VkFilterCubicImageViewImageFormatPropertiesEXT.md), [VkFormat](VkFormat.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceMultiviewProperties](VkPhysicalDeviceMultiviewProperties.md), [VkPhysicalDeviceVertexAttributeDivisorProperties](VkPhysicalDeviceVertexAttributeDivisorProperties.md), [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md), [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md), [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md), [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md), [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md), [VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md), [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md).
