---
title: "VkBufferUsageFlagBits2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferUsageFlagBits2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBufferUsageFlagBits2 - Bitmask specifying allowed usage of a buffer

## C Specification

Bits which can be set in [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)::`usage`,
specifying usage behavior of a buffer, are:

```c
typedef VkFlags64 VkBufferUsageFlagBits2;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TRANSFER_SRC_BIT = 0x00000001ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TRANSFER_DST_BIT = 0x00000002ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_UNIFORM_TEXEL_BUFFER_BIT = 0x00000004ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_STORAGE_TEXEL_BUFFER_BIT = 0x00000008ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_UNIFORM_BUFFER_BIT = 0x00000010ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_STORAGE_BUFFER_BIT = 0x00000020ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_INDEX_BUFFER_BIT = 0x00000040ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_VERTEX_BUFFER_BIT = 0x00000080ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_INDIRECT_BUFFER_BIT = 0x00000100ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_SHADER_DEVICE_ADDRESS_BIT = 0x00020000ULL;
#ifdef VK_ENABLE_BETA_EXTENSIONS
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_EXECUTION_GRAPH_SCRATCH_BIT_AMDX = 0x02000000ULL;
#endif
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT = 0x10000000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_MICROMAP_BUILD_INPUT_READ_ONLY_BIT_EXT = 0x00800000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_MICROMAP_STORAGE_BIT_EXT = 0x01000000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TRANSFER_SRC_BIT_KHR = 0x00000001ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TRANSFER_DST_BIT_KHR = 0x00000002ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_UNIFORM_TEXEL_BUFFER_BIT_KHR = 0x00000004ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_STORAGE_TEXEL_BUFFER_BIT_KHR = 0x00000008ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_UNIFORM_BUFFER_BIT_KHR = 0x00000010ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_STORAGE_BUFFER_BIT_KHR = 0x00000020ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_INDEX_BUFFER_BIT_KHR = 0x00000040ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_VERTEX_BUFFER_BIT_KHR = 0x00000080ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_INDIRECT_BUFFER_BIT_KHR = 0x00000100ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_CONDITIONAL_RENDERING_BIT_EXT = 0x00000200ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_SHADER_BINDING_TABLE_BIT_KHR = 0x00000400ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_RAY_TRACING_BIT_NV = 0x00000400ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT = 0x00000800ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TRANSFORM_FEEDBACK_COUNTER_BUFFER_BIT_EXT = 0x00001000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_VIDEO_DECODE_SRC_BIT_KHR = 0x00002000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_VIDEO_DECODE_DST_BIT_KHR = 0x00004000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_VIDEO_ENCODE_DST_BIT_KHR = 0x00008000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_VIDEO_ENCODE_SRC_BIT_KHR = 0x00010000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_SHADER_DEVICE_ADDRESS_BIT_KHR = 0x00020000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_ACCELERATION_STRUCTURE_BUILD_INPUT_READ_ONLY_BIT_KHR = 0x00080000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_ACCELERATION_STRUCTURE_STORAGE_BIT_KHR = 0x00100000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT = 0x00200000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT = 0x00400000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT = 0x04000000ULL;
#ifdef VK_ENABLE_BETA_EXTENSIONS
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_COMPRESSED_DATA_DGF1_BIT_AMDX = 0x200000000ULL;
#endif
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_DATA_GRAPH_FOREIGN_DESCRIPTOR_BIT_ARM = 0x20000000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_TILE_MEMORY_BIT_QCOM = 0x08000000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_MEMORY_DECOMPRESSION_BIT_EXT = 0x100000000ULL;
static const VkBufferUsageFlagBits2 VK_BUFFER_USAGE_2_PREPROCESS_BUFFER_BIT_EXT = 0x80000000ULL;

```

```c
typedef VkBufferUsageFlagBits2 VkBufferUsageFlagBits2KHR;

```

## Description

  * `VK_BUFFER_USAGE_2_TRANSFER_SRC_BIT` specifies that the buffer can
    be used as the source of a _transfer command_ (see the definition of
    [`VK_PIPELINE_STAGE_TRANSFER_BIT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-transfer)).
  * `VK_BUFFER_USAGE_2_TRANSFER_DST_BIT` specifies that the buffer can
    be used as the destination of a transfer command.
  * `VK_BUFFER_USAGE_2_UNIFORM_TEXEL_BUFFER_BIT` specifies that the
    buffer can be used to create a `VkBufferView` suitable for
    occupying a `VkDescriptorSet` slot of type
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`.
  * `VK_BUFFER_USAGE_2_STORAGE_TEXEL_BUFFER_BIT` specifies that the
    buffer can be used to create a `VkBufferView` suitable for
    occupying a `VkDescriptorSet` slot of type
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`.
  * `VK_BUFFER_USAGE_2_UNIFORM_BUFFER_BIT` specifies that the buffer
    can be used in a [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md) suitable for occupying a
    `VkDescriptorSet` slot either of type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` or
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`.
  * `VK_BUFFER_USAGE_2_STORAGE_BUFFER_BIT` specifies that the buffer
    can be used in a [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md) suitable for occupying a
    `VkDescriptorSet` slot either of type
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`.
  * `VK_BUFFER_USAGE_2_INDEX_BUFFER_BIT` specifies that the buffer is
    suitable for passing as the `buffer` parameter to
[vkCmdBindIndexBuffer2](vkCmdBindIndexBuffer2.md) and
    [vkCmdBindIndexBuffer](vkCmdBindIndexBuffer.md).
  * `VK_BUFFER_USAGE_2_VERTEX_BUFFER_BIT` specifies that the buffer is
    suitable for passing as an element of the `pBuffers` array to
    [vkCmdBindVertexBuffers](vkCmdBindVertexBuffers.md).
  * `VK_BUFFER_USAGE_2_INDIRECT_BUFFER_BIT` specifies that the buffer is
    suitable for passing as the `buffer` parameter to
    [vkCmdDrawIndirect](vkCmdDrawIndirect.md), [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md),
    [vkCmdDrawMeshTasksIndirectNV](vkCmdDrawMeshTasksIndirectNV.md),
    [vkCmdDrawMeshTasksIndirectCountNV](vkCmdDrawMeshTasksIndirectCountNV.md),
    [vkCmdDrawMeshTasksIndirectEXT](vkCmdDrawMeshTasksIndirectEXT.md),
    [vkCmdDrawMeshTasksIndirectCountEXT](vkCmdDrawMeshTasksIndirectCountEXT.md),
    [vkCmdDrawClusterIndirectHUAWEI](vkCmdDrawClusterIndirectHUAWEI.md),
    or [vkCmdDispatchIndirect](vkCmdDispatchIndirect.md).
    It is also suitable for passing as the `buffer` member of
    `VkIndirectCommandsStreamNV`, or `sequencesCountBuffer` or
    `sequencesIndexBuffer` or `preprocessedBuffer` member of
    [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md).
    It is also suitable for passing as the underlying buffer of either the
    `preprocessAddress` or `sequenceCountAddress` members of
    [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md).
  * `VK_BUFFER_USAGE_2_CONDITIONAL_RENDERING_BIT_EXT` specifies that the
    buffer is suitable for passing as the `buffer` parameter to
    `vkCmdBeginConditionalRenderingEXT`.
  * `VK_BUFFER_USAGE_2_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT` specifies that
    the buffer is suitable for using for binding as a transform feedback
    buffer with
    [vkCmdBindTransformFeedbackBuffers2EXT](vkCmdBindTransformFeedbackBuffers2EXT.md) or
    [vkCmdBindTransformFeedbackBuffersEXT](vkCmdBindTransformFeedbackBuffersEXT.md).
  * `VK_BUFFER_USAGE_2_TRANSFORM_FEEDBACK_COUNTER_BUFFER_BIT_EXT`
    specifies that the buffer is suitable for using as a counter buffer with
    [vkCmdBeginTransformFeedback2EXT](vkCmdBeginTransformFeedback2EXT.md),
    [vkCmdEndTransformFeedback2EXT](vkCmdEndTransformFeedback2EXT.md),
    [vkCmdBeginTransformFeedbackEXT](vkCmdBeginTransformFeedbackEXT.md), and
    [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md).
  * `VK_BUFFER_USAGE_2_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT` specifies that
    the buffer is suitable to contain sampler and combined image sampler
    descriptors when bound as a descriptor buffer.
    Buffers containing combined image sampler descriptors must also specify
    `VK_BUFFER_USAGE_2_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`.
  * `VK_BUFFER_USAGE_2_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` specifies
    that the buffer is suitable to contain resource descriptors when bound
    as a descriptor buffer.
  * `VK_BUFFER_USAGE_2_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`
    specifies that the buffer, when bound, can be used by the
    implementation to support push descriptors when using descriptor
    buffers.
  * `VK_BUFFER_USAGE_2_TILE_MEMORY_BIT_QCOM` specifies that the buffer
    can be bound to `VkDeviceMemory` allocated from a
    `VkMemoryHeap` with the `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM`
    property.
  * `VK_BUFFER_USAGE_2_RAY_TRACING_BIT_NV` specifies that the buffer is
    suitable for use in [vkCmdTraceRaysNV](vkCmdTraceRaysNV.md).
  * `VK_BUFFER_USAGE_2_SHADER_BINDING_TABLE_BIT_KHR` specifies that the
    buffer is suitable for use as a [Shader Binding
    Table](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shader-binding-table).
  * `VK_BUFFER_USAGE_2_ACCELERATION_STRUCTURE_BUILD_INPUT_READ_ONLY_BIT_KHR`
    specifies that the buffer is suitable for use as a read-only input to an
    [acceleration structure build](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-building).
  * `VK_BUFFER_USAGE_2_ACCELERATION_STRUCTURE_STORAGE_BIT_KHR` specifies
    that the buffer is suitable for storage space for a
    `VkAccelerationStructureKHR`.
  * `VK_BUFFER_USAGE_2_SHADER_DEVICE_ADDRESS_BIT` specifies that the
    buffer can be used to retrieve a buffer device address via
    [vkGetBufferDeviceAddress](vkGetBufferDeviceAddress.md) and use that address to access the
    buffer's memory from a shader.
  * `VK_BUFFER_USAGE_2_VIDEO_DECODE_SRC_BIT_KHR` specifies that the
    buffer can be used as the source video bitstream buffer in a
    [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_BUFFER_USAGE_2_VIDEO_DECODE_DST_BIT_KHR` is reserved for future
    use.
  * `VK_BUFFER_USAGE_2_VIDEO_ENCODE_DST_BIT_KHR` specifies that the
    buffer can be used as the destination video bitstream buffer in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_BUFFER_USAGE_2_VIDEO_ENCODE_SRC_BIT_KHR` is reserved for future
    use.
  * `VK_BUFFER_USAGE_2_EXECUTION_GRAPH_SCRATCH_BIT_AMDX` specifies that
    the buffer can be used as scratch memory for
    [execution graph dispatch](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#executiongraphs).
  * `VK_BUFFER_USAGE_2_PREPROCESS_BUFFER_BIT_EXT` specifies that the
    buffer can be used as a preprocess buffer for
    [Device-Generated Commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#device-generated-commands).
  * `VK_BUFFER_USAGE_2_MICROMAP_BUILD_INPUT_READ_ONLY_BIT_EXT` specifies
    that the buffer can be used as a [read-only
    `VkMicromapEXT` build input](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#micromap-building), which includes the `data` and
    `triangleArray` parameters.
  * `VK_BUFFER_USAGE_2_MICROMAP_STORAGE_BIT_EXT` specifies that the
    buffer can be used to [create `VkMicromapEXT`
    objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-micromaps).
  * `VK_BUFFER_USAGE_2_COMPRESSED_DATA_DGF1_BIT_AMDX` specifies that the
    buffer is suitable as storage space for [Dense
    Geometry Format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dense-geometry-format) data.
  * `VK_BUFFER_USAGE_2_DATA_GRAPH_FOREIGN_DESCRIPTOR_BIT_ARM` specifies
    that the buffer is suitable to contain resource descriptors when bound
    as a descriptor buffer in command buffers allocated from a command pool
    that can target foreign [data graph
    processing engines](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-processing-engines).
  * `VK_BUFFER_USAGE_2_MEMORY_DECOMPRESSION_BIT_EXT` specifies that the
    buffer can be used as a destination buffer in [memory decompression](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-decompression).
  * `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT` specifies that the
    buffer can be used as a [descriptor heap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptorheaps).

## See Also

reflink:VK_KHR_extended_flags, reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, tlink:VkBufferUsageFlags2

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferUsageFlagBits2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md), [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md), [vkCmdBeginTransformFeedback2EXT](vkCmdBeginTransformFeedback2EXT.md), [vkCmdBeginTransformFeedbackEXT](vkCmdBeginTransformFeedbackEXT.md), [vkCmdBindIndexBuffer](vkCmdBindIndexBuffer.md), [vkCmdBindIndexBuffer2](vkCmdBindIndexBuffer2.md), [vkCmdBindTransformFeedbackBuffers2EXT](vkCmdBindTransformFeedbackBuffers2EXT.md), [vkCmdBindTransformFeedbackBuffersEXT](vkCmdBindTransformFeedbackBuffersEXT.md), [vkCmdBindVertexBuffers](vkCmdBindVertexBuffers.md), [vkCmdDispatchIndirect](vkCmdDispatchIndirect.md), [vkCmdDrawClusterIndirectHUAWEI](vkCmdDrawClusterIndirectHUAWEI.md), [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md), [vkCmdDrawIndirect](vkCmdDrawIndirect.md), [vkCmdDrawMeshTasksIndirectCountEXT](vkCmdDrawMeshTasksIndirectCountEXT.md), [vkCmdDrawMeshTasksIndirectCountNV](vkCmdDrawMeshTasksIndirectCountNV.md), [vkCmdDrawMeshTasksIndirectEXT](vkCmdDrawMeshTasksIndirectEXT.md), [vkCmdDrawMeshTasksIndirectNV](vkCmdDrawMeshTasksIndirectNV.md), [vkCmdEndTransformFeedback2EXT](vkCmdEndTransformFeedback2EXT.md), [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md), [vkCmdTraceRaysNV](vkCmdTraceRaysNV.md), [vkGetBufferDeviceAddress](vkGetBufferDeviceAddress.md).
