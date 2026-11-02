---
title: "VkBufferMemoryBarrier2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkBufferMemoryBarrier2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBufferMemoryBarrier2 - Structure specifying a buffer memory barrier

## C Specification

The `VkBufferMemoryBarrier2` structure is defined as:

```c
typedef struct VkBufferMemoryBarrier2 {
    VkStructureType          sType;
    const void*              pNext;
    VkPipelineStageFlags2    srcStageMask;
    VkAccessFlags2           srcAccessMask;
    VkPipelineStageFlags2    dstStageMask;
    VkAccessFlags2           dstAccessMask;
    uint32_t                 srcQueueFamilyIndex;
    uint32_t                 dstQueueFamilyIndex;
    VkBuffer                 buffer;
    VkDeviceSize             offset;
    VkDeviceSize             size;
} VkBufferMemoryBarrier2;
```

```c
typedef VkBufferMemoryBarrier2 VkBufferMemoryBarrier2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcStageMask` is a tlink:VkPipelineStageFlags2 mask of pipeline
    stages to be included in the [first synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes).
  * `srcAccessMask` is a tlink:VkAccessFlags2 mask of access flags to be
    included in the [first
    access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes).
  * `dstStageMask` is a tlink:VkPipelineStageFlags2 mask of pipeline
    stages to be included in the [second synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes).
  * `dstAccessMask` is a tlink:VkAccessFlags2 mask of access flags to be
    included in the [second
    access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes).
  * `srcQueueFamilyIndex` is the source queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `dstQueueFamilyIndex` is the destination queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `buffer` is a handle to the buffer whose backing memory is affected
    by the barrier.
  * `offset` is an offset in bytes into the backing memory for
    `buffer`; this is relative to the base offset as bound to the buffer
    (see [vkBindBufferMemory](vkBindBufferMemory.md)).
  * `size` is a size in bytes of the affected area of backing memory for
    `buffer`, or `VK_WHOLE_SIZE` to use the range from `offset`
    to the end of the buffer.

## Description

This structure defines a [memory
dependency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-memory) limited to a range of a buffer, and can define a
[queue family ownership transfer
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) for that range.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) and
[access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) described by
this structure include only operations and memory accesses specified by the
source stage mask and the source access mask.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
and [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) described
by this structure include only operations and memory accesses specified by
the destination stage mask and the destination access mask.

Both [access scopes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) are
limited to only memory accesses to `buffer` in the range defined by
`offset` and `size`.

If `buffer` was created with `VK_SHARING_MODE_EXCLUSIVE`, and
`srcQueueFamilyIndex` is not equal to `dstQueueFamilyIndex`, this
memory barrier defines a [queue family
ownership transfer operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
When executed on a queue in the family identified by
`srcQueueFamilyIndex`, this barrier defines a
[queue family release operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release)
for the specified buffer range, and
if `VkDependencyInfoKHR`::`dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the second synchronization scope does not apply to this operation.
When executed on a queue in the family identified by
`dstQueueFamilyIndex`, this barrier defines a
[queue family acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire)
for the specified buffer range, and
if `VkDependencyInfoKHR`::`dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the first synchronization scope does not apply to this operation.

A [queue family ownership transfer
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) is also defined if the values are not equal, and either is one
of the special queue family values reserved for external memory ownership
transfers, as described in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
A [queue family release
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release) is defined when `dstQueueFamilyIndex` is one of those
values, and a [queue family
acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire) is defined when `srcQueueFamilyIndex` is one of
those values.

### Valid Usage

  * 
    If the `geometryShader` feature is not
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    nor the `attachmentFragmentShadingRate` features are enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `subpassShading` feature is not
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`
  * 
    If the `invocationMask` feature is not
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If neither the `VK_NV_ray_tracing` extension nor the
    `rayTracingPipeline` feature are
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If the `rayTracingMaintenance1`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
  * 
    If the
    [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`

  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_INDIRECT_COMMAND_READ_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_DRAW_INDIRECT_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_COPY_INDIRECT_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_INDEX_READ_BIT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_INDEX_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_VERTEX_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_VERTEX_ATTRIBUTE_READ_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_VERTEX_ATTRIBUTE_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_VERTEX_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_INPUT_ATTACHMENT_READ_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT`,
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_UNIFORM_READ_BIT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADER_SAMPLED_READ_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADER_STORAGE_READ_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADER_STORAGE_WRITE_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_SHADER_READ_BIT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`,
    or one of the etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_SHADER_WRITE_BIT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_COLOR_ATTACHMENT_READ_BIT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_COLOR_ATTACHMENT_WRITE_BIT`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_READ_BIT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_EARLY_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_LATE_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_EARLY_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_LATE_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_TRANSFER_READ_BIT`,
    `srcStageMask` must include `VK_PIPELINE_STAGE_2_COPY_BIT`,
    `VK_PIPELINE_STAGE_2_BLIT_BIT`,
    `VK_PIPELINE_STAGE_2_RESOLVE_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_TRANSFER_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_CONVERT_COOPERATIVE_VECTOR_MATRIX_BIT_NV`,
    or `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_TRANSFER_WRITE_BIT`,
    `srcStageMask` must include `VK_PIPELINE_STAGE_2_COPY_BIT`,
    `VK_PIPELINE_STAGE_2_BLIT_BIT`,
    `VK_PIPELINE_STAGE_2_RESOLVE_BIT`,
    `VK_PIPELINE_STAGE_2_CLEAR_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_TRANSFER_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_CONVERT_COOPERATIVE_VECTOR_MATRIX_BIT_NV`,
    or `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_HOST_READ_BIT`,
    `srcStageMask` must include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    If `srcAccessMask` includes `VK_ACCESS_2_HOST_WRITE_BIT`,
    `srcStageMask` must include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_CONDITIONAL_RENDERING_READ_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_FRAGMENT_DENSITY_MAP_READ_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_TRANSFORM_FEEDBACK_WRITE_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_TRANSFORM_FEEDBACK_COUNTER_READ_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_DRAW_INDIRECT_BIT`,
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_TRANSFORM_FEEDBACK_COUNTER_WRITE_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADING_RATE_IMAGE_READ_BIT_NV`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_SHADING_RATE_IMAGE_BIT_NV`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_INVOCATION_MASK_READ_BIT_HUAWEI`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_COMMAND_PREPROCESS_READ_BIT_NV`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_COMMAND_PREPROCESS_BIT_NV` or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_COMMAND_PREPROCESS_WRITE_BIT_NV`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_COMMAND_PREPROCESS_BIT_NV` or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_COLOR_ATTACHMENT_READ_NONCOHERENT_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_ACCELERATION_STRUCTURE_READ_BIT_KHR`,
    and the `rayQuery` feature is enabled,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`,
    one of the etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_ACCELERATION_STRUCTURE_READ_BIT_KHR`, and the
    `rayQuery` feature is not enabled,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADER_BINDING_TABLE_READ_BIT_KHR`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT` or
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_VIDEO_DECODE_READ_BIT_KHR`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_VIDEO_DECODE_BIT_KHR`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_VIDEO_DECODE_WRITE_BIT_KHR`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_VIDEO_DECODE_BIT_KHR`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_VIDEO_ENCODE_READ_BIT_KHR`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_VIDEO_ENCODE_BIT_KHR`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_VIDEO_ENCODE_WRITE_BIT_KHR`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_VIDEO_ENCODE_BIT_KHR`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_OPTICAL_FLOW_READ_BIT_NV`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_OPTICAL_FLOW_BIT_NV`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_OPTICAL_FLOW_WRITE_BIT_NV`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_OPTICAL_FLOW_BIT_NV`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_MICROMAP_WRITE_BIT_EXT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_MICROMAP_READ_BIT_EXT`, `srcStageMask` must
    include `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT` or
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_DESCRIPTOR_BUFFER_READ_BIT_EXT`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADER_TILE_ATTACHMENT_READ_BIT_QCOM`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SHADER_TILE_ATTACHMENT_WRITE_BIT_QCOM`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_MEMORY_DECOMPRESSION_READ_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_MEMORY_DECOMPRESSION_BIT_EXT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_MEMORY_DECOMPRESSION_WRITE_BIT_EXT`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_2_MEMORY_DECOMPRESSION_BIT_EXT`
  * 
    If `srcAccessMask` includes
    `VK_ACCESS_2_SAMPLER_HEAP_READ_BIT_EXT` or
    `VK_ACCESS_2_RESOURCE_HEAP_READ_BIT_EXT`, `srcStageMask`
    must include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages

  * 
    If the `geometryShader` feature is not
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    nor the `attachmentFragmentShadingRate` features are enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `subpassShading` feature is not
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`
  * 
    If the `invocationMask` feature is not
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If neither the `VK_NV_ray_tracing` extension nor the
    `rayTracingPipeline` feature are
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If the `rayTracingMaintenance1`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
  * 
    If the
    [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`

  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_INDIRECT_COMMAND_READ_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_DRAW_INDIRECT_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_COPY_INDIRECT_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_INDEX_READ_BIT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_INDEX_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_VERTEX_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_VERTEX_ATTRIBUTE_READ_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_VERTEX_ATTRIBUTE_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_VERTEX_INPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_INPUT_ATTACHMENT_READ_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT`,
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_UNIFORM_READ_BIT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADER_SAMPLED_READ_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADER_STORAGE_READ_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADER_STORAGE_WRITE_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_SHADER_READ_BIT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`,
    or one of the etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_SHADER_WRITE_BIT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_COLOR_ATTACHMENT_READ_BIT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_COLOR_ATTACHMENT_WRITE_BIT`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_READ_BIT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_EARLY_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_LATE_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_EARLY_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_LATE_FRAGMENT_TESTS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_TRANSFER_READ_BIT`,
    `dstStageMask` must include `VK_PIPELINE_STAGE_2_COPY_BIT`,
    `VK_PIPELINE_STAGE_2_BLIT_BIT`,
    `VK_PIPELINE_STAGE_2_RESOLVE_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_TRANSFER_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_CONVERT_COOPERATIVE_VECTOR_MATRIX_BIT_NV`,
    or `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_TRANSFER_WRITE_BIT`,
    `dstStageMask` must include `VK_PIPELINE_STAGE_2_COPY_BIT`,
    `VK_PIPELINE_STAGE_2_BLIT_BIT`,
    `VK_PIPELINE_STAGE_2_RESOLVE_BIT`,
    `VK_PIPELINE_STAGE_2_CLEAR_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_TRANSFER_BIT`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_CONVERT_COOPERATIVE_VECTOR_MATRIX_BIT_NV`,
    or `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_HOST_READ_BIT`,
    `dstStageMask` must include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    If `dstAccessMask` includes `VK_ACCESS_2_HOST_WRITE_BIT`,
    `dstStageMask` must include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_CONDITIONAL_RENDERING_READ_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_FRAGMENT_DENSITY_MAP_READ_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_TRANSFORM_FEEDBACK_WRITE_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_TRANSFORM_FEEDBACK_COUNTER_READ_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_DRAW_INDIRECT_BIT`,
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_TRANSFORM_FEEDBACK_COUNTER_WRITE_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADING_RATE_IMAGE_READ_BIT_NV`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_SHADING_RATE_IMAGE_BIT_NV`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_INVOCATION_MASK_READ_BIT_HUAWEI`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_COMMAND_PREPROCESS_READ_BIT_NV`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_COMMAND_PREPROCESS_BIT_NV` or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_COMMAND_PREPROCESS_WRITE_BIT_NV`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_COMMAND_PREPROCESS_BIT_NV` or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_COLOR_ATTACHMENT_READ_NONCOHERENT_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_ACCELERATION_STRUCTURE_READ_BIT_KHR`,
    and the `rayQuery` feature is enabled,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`,
    one of the etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_ACCELERATION_STRUCTURE_READ_BIT_KHR`, and the
    `rayQuery` feature is not enabled,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`,
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`, or
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADER_BINDING_TABLE_READ_BIT_KHR`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT` or
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_VIDEO_DECODE_READ_BIT_KHR`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_VIDEO_DECODE_BIT_KHR`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_VIDEO_DECODE_WRITE_BIT_KHR`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_VIDEO_DECODE_BIT_KHR`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_VIDEO_ENCODE_READ_BIT_KHR`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_VIDEO_ENCODE_BIT_KHR`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_VIDEO_ENCODE_WRITE_BIT_KHR`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_VIDEO_ENCODE_BIT_KHR`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_OPTICAL_FLOW_READ_BIT_NV`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_OPTICAL_FLOW_BIT_NV`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_OPTICAL_FLOW_WRITE_BIT_NV`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_OPTICAL_FLOW_BIT_NV`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_MICROMAP_WRITE_BIT_EXT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_MICROMAP_READ_BIT_EXT`, `dstStageMask` must
    include `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT` or
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_DESCRIPTOR_BUFFER_READ_BIT_EXT`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADER_TILE_ATTACHMENT_READ_BIT_QCOM`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SHADER_TILE_ATTACHMENT_WRITE_BIT_QCOM`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_MEMORY_DECOMPRESSION_READ_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_MEMORY_DECOMPRESSION_BIT_EXT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_MEMORY_DECOMPRESSION_WRITE_BIT_EXT`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_2_MEMORY_DECOMPRESSION_BIT_EXT`
  * 
    If `dstAccessMask` includes
    `VK_ACCESS_2_SAMPLER_HEAP_READ_BIT_EXT` or
    `VK_ACCESS_2_RESOURCE_HEAP_READ_BIT_EXT`, `dstStageMask`
    must include `VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT`,
    `VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`, or one of the
    etext:VK_PIPELINE_STAGE_*_SHADER_BIT stages

  * 
    `offset` must be less than the size of `buffer`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    greater than `0`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    less than or equal to the size of `buffer` minus `offset`
  * 
    If `buffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    If `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `srcQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family
  * 
    If `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `dstQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family

  * 
    {empty}
If
    the `VK_KHR_external_memory` extension is not enabled,
and
    the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
    the `VkInstance` is not greater than or equal to Version 1.1,
    `srcQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    {empty}
If
    the `VK_KHR_external_memory` extension is not enabled,
and
    the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
    the `VkInstance` is not greater than or equal to Version 1.1,
    `dstQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    If the `VK_EXT_queue_family_foreign` extension is not enabled,
    `srcQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_FOREIGN_EXT`
  * 
    If the `VK_EXT_queue_family_foreign` extension is not enabled,
    `dstQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_FOREIGN_EXT`
  * 
    If either `srcStageMask` or `dstStageMask` includes
    `VK_PIPELINE_STAGE_2_HOST_BIT`, `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` must be equal

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_MEMORY_BARRIER_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md) or [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
*  If `srcAccessMask` is not `0`, `srcAccessMask` must be a valid combination of `VkAccessFlagBits2` values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
*  If `dstAccessMask` is not `0`, `dstAccessMask` must be a valid combination of `VkAccessFlagBits2` values
*  `buffer` must be a valid `VkBuffer` handle

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, tlink:VkAccessFlags2, `VkBuffer`, [VkDependencyInfo](VkDependencyInfo.md), `VkDeviceSize`, tlink:VkPipelineStageFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferMemoryBarrier2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkDependencyInfo](VkDependencyInfo.md), [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkStructureType](VkStructureType.md), [vkBindBufferMemory](vkBindBufferMemory.md).
