---
title: "VkPipelineStageFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkPipelineStageFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineStageFlagBits - Bitmask specifying pipeline stages

## C Specification

Bits which can be set in a tlink:VkPipelineStageFlags mask, specifying
stages of execution, are:

WARNING: This functionality is superseded by VkPipelineStageFlagBits2. See Legacy Functionality for more information.

```c
typedef enum VkPipelineStageFlagBits {
    VK_PIPELINE_STAGE_TOP_OF_PIPE_BIT = 0x00000001,
    VK_PIPELINE_STAGE_DRAW_INDIRECT_BIT = 0x00000002,
    VK_PIPELINE_STAGE_VERTEX_INPUT_BIT = 0x00000004,
    VK_PIPELINE_STAGE_VERTEX_SHADER_BIT = 0x00000008,
    VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT = 0x00000010,
    VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT = 0x00000020,
    VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT = 0x00000040,
    VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT = 0x00000080,
    VK_PIPELINE_STAGE_EARLY_FRAGMENT_TESTS_BIT = 0x00000100,
    VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT = 0x00000200,
    VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT = 0x00000400,
    VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT = 0x00000800,
    VK_PIPELINE_STAGE_TRANSFER_BIT = 0x00001000,
    VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT = 0x00002000,
    VK_PIPELINE_STAGE_HOST_BIT = 0x00004000,
    VK_PIPELINE_STAGE_ALL_GRAPHICS_BIT = 0x00008000,
    VK_PIPELINE_STAGE_ALL_COMMANDS_BIT = 0x00010000,
  // Provided by VK_VERSION_1_3
    VK_PIPELINE_STAGE_NONE = 0,
  // Provided by VK_EXT_transform_feedback
    VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT = 0x01000000,
  // Provided by VK_EXT_conditional_rendering
    VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT = 0x00040000,
  // Provided by VK_KHR_acceleration_structure
    VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR = 0x02000000,
  // Provided by VK_KHR_ray_tracing_pipeline
    VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR = 0x00200000,
  // Provided by VK_EXT_fragment_density_map
    VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT = 0x00800000,
  // Provided by VK_KHR_fragment_shading_rate
    VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR = 0x00400000,
  // Provided by VK_EXT_mesh_shader
    VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT = 0x00080000,
  // Provided by VK_EXT_mesh_shader
    VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT = 0x00100000,
  // Provided by VK_EXT_device_generated_commands
    VK_PIPELINE_STAGE_COMMAND_PREPROCESS_BIT_EXT = 0x00020000,
  // Provided by VK_NV_shading_rate_image
    VK_PIPELINE_STAGE_SHADING_RATE_IMAGE_BIT_NV = VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR,
  // Provided by VK_NV_ray_tracing
    VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_NV = VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR,
  // Provided by VK_NV_ray_tracing
    VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_NV = VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR,
  // Provided by VK_NV_mesh_shader
    VK_PIPELINE_STAGE_TASK_SHADER_BIT_NV = VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT,
  // Provided by VK_NV_mesh_shader
    VK_PIPELINE_STAGE_MESH_SHADER_BIT_NV = VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT,
  // Provided by VK_NV_device_generated_commands
    VK_PIPELINE_STAGE_COMMAND_PREPROCESS_BIT_NV = VK_PIPELINE_STAGE_COMMAND_PREPROCESS_BIT_EXT,
  // Provided by VK_KHR_synchronization2
    VK_PIPELINE_STAGE_NONE_KHR = VK_PIPELINE_STAGE_NONE,
} VkPipelineStageFlagBits;
```

## Description

These values all have the same meaning as the equivalently named values for
tlink:VkPipelineStageFlags2.

  * `VK_PIPELINE_STAGE_NONE` specifies no stages of execution.
  * `VK_PIPELINE_STAGE_DRAW_INDIRECT_BIT` specifies the stage of the
    pipeline where stext:VkDrawIndirect* / stext:VkDispatchIndirect* /
    stext:VkTraceRaysIndirect* data structures are consumed.
    This stage also includes reading commands written by
    `vkCmdPreprocessGeneratedCommandsNV`.
    This stage also includes reading commands written by
    [vkCmdPreprocessGeneratedCommandsEXT](vkCmdPreprocessGeneratedCommandsEXT.md).
  * `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT` specifies the task shader
    stage.
  * `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT` specifies the mesh shader
    stage.
  * `VK_PIPELINE_STAGE_VERTEX_INPUT_BIT` specifies the stage of the
    pipeline where vertex and index buffers are consumed.
  * `VK_PIPELINE_STAGE_VERTEX_SHADER_BIT` specifies the vertex shader
    stage.
  * `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` specifies the
    tessellation control shader stage.
  * `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT` specifies the
    tessellation evaluation shader stage.
  * `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT` specifies the geometry
    shader stage.
  * `VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT` specifies the fragment
    shader stage.
  * `VK_PIPELINE_STAGE_EARLY_FRAGMENT_TESTS_BIT` specifies the stage of
    the pipeline where early fragment tests (depth and stencil tests before
    fragment shading) are performed.
    This stage also includes [render pass load
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations) for framebuffer attachments with a depth/stencil format.
  * `VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT` specifies the stage of
    the pipeline where late fragment tests (depth and stencil tests after
    fragment shading) are performed.
    This stage also includes [render pass
    store operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations) for framebuffer attachments with a depth/stencil
    format.
  * `VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT` specifies the stage
    of the pipeline after blending where the final color values are output
    from the pipeline.
    This stage includes [blending](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blending),
    [logic operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-logicop), render pass
    [load](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations) and [store](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations) operations for color attachments,
    [render pass multisample resolve
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations), and [vkCmdClearAttachments](vkCmdClearAttachments.md).
  * `VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT` specifies the execution of a
    compute shader.
  * 
    `VK_PIPELINE_STAGE_TRANSFER_BIT` specifies the following commands:
    * All [copy commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies), including [vkCmdCopyQueryPoolResults](vkCmdCopyQueryPoolResults.md)
    * [vkCmdBlitImage2](vkCmdBlitImage2.md) and [vkCmdBlitImage](vkCmdBlitImage.md)
    * `vkCmdResolveImage2` and [vkCmdResolveImage](vkCmdResolveImage.md)
    * All [clear commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears), with the exception of
     [vkCmdClearAttachments](vkCmdClearAttachments.md)
  * `VK_PIPELINE_STAGE_HOST_BIT` specifies a pseudo-stage indicating
    execution on the host of reads/writes of device memory.
    This stage is not invoked by any commands recorded in a command buffer.
  * `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR` specifies
    the execution of
    [vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md),
    [vkCmdCopyAccelerationStructureNV](vkCmdCopyAccelerationStructureNV.md),
    [vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md)
,
    [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md),
    [vkCmdBuildAccelerationStructuresIndirectKHR](vkCmdBuildAccelerationStructuresIndirectKHR.md),
    [vkCmdCopyAccelerationStructureKHR](vkCmdCopyAccelerationStructureKHR.md),
    [vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md),
    [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), and
    [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md).
  * `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR` specifies the
    execution of the ray tracing shader stages, via
[vkCmdTraceRaysNV](vkCmdTraceRaysNV.md)
,
[vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md), or [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md)
  * `VK_PIPELINE_STAGE_2_MEMORY_DECOMPRESSION_BIT_EXT` specifies the
    execution of decompression commands with `vkCmdDecompressMemoryEXT`
    and [vkCmdDecompressMemoryIndirectCountEXT](vkCmdDecompressMemoryIndirectCountEXT.md).
  * `VK_PIPELINE_STAGE_ALL_GRAPHICS_BIT` specifies the execution of all
    graphics pipeline stages, and is equivalent to the logical OR of:
    * `VK_PIPELINE_STAGE_DRAW_INDIRECT_BIT`
    * `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
    * `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
    * `VK_PIPELINE_STAGE_VERTEX_INPUT_BIT`
    * `VK_PIPELINE_STAGE_VERTEX_SHADER_BIT`
    * `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT`
    * `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
    * `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
    * `VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT`
    * `VK_PIPELINE_STAGE_EARLY_FRAGMENT_TESTS_BIT`
    * `VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT`
    * `VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT`
    * `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
    * `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
    * `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    * `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT` specifies all operations
    performed by all commands supported on the queue it is used with.
  * `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT` specifies the
    stage of the pipeline where the predicate of conditional rendering is
    consumed.
  * `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT` specifies the stage
    of the pipeline where vertex attribute output values are written to the
    transform feedback buffers.
  * `VK_PIPELINE_STAGE_COMMAND_PREPROCESS_BIT_NV` specifies the stage of
    the pipeline where device-side preprocessing for generated commands via
    `vkCmdPreprocessGeneratedCommandsNV` is handled.
  * `VK_PIPELINE_STAGE_COMMAND_PREPROCESS_BIT_EXT` specifies the stage
    of the pipeline where device-side preprocessing for generated commands
    via [vkCmdPreprocessGeneratedCommandsEXT](vkCmdPreprocessGeneratedCommandsEXT.md) is handled.
  * `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    specifies the stage of the pipeline where the
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment)
or
    [shading rate image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-shading-rate-image)
    is read to determine the fragment shading rate for portions of a
    rasterized primitive.
  * `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT` specifies the
    stage of the pipeline where the fragment density map is read to
    [generate the fragment areas](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragmentdensitymapops).
  * `VK_PIPELINE_STAGE_TOP_OF_PIPE_BIT` is equivalent to
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT` with tlink:VkAccessFlags set to
    `0` when specified in the second synchronization scope, but specifies no
    stage of execution when specified in the first scope.
  * `VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT` is equivalent to
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT` with tlink:VkAccessFlags set to
    `0` when specified in the first synchronization scope, but specifies no
    stage of execution when specified in the second scope.

## See Also

reflink:VK_VERSION_1_0, `VkCheckpointDataNV`, tlink:VkPipelineStageFlags, [vkCmdWriteBufferMarkerAMD](vkCmdWriteBufferMarkerAMD.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineStageFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdBlitImage](vkCmdBlitImage.md), [vkCmdBlitImage2](vkCmdBlitImage2.md), [vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md), [vkCmdBuildAccelerationStructuresIndirectKHR](vkCmdBuildAccelerationStructuresIndirectKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), [vkCmdClearAttachments](vkCmdClearAttachments.md), [vkCmdCopyAccelerationStructureKHR](vkCmdCopyAccelerationStructureKHR.md), [vkCmdCopyAccelerationStructureNV](vkCmdCopyAccelerationStructureNV.md), [vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkCmdCopyQueryPoolResults](vkCmdCopyQueryPoolResults.md), [vkCmdDecompressMemoryIndirectCountEXT](vkCmdDecompressMemoryIndirectCountEXT.md), [vkCmdPreprocessGeneratedCommandsEXT](vkCmdPreprocessGeneratedCommandsEXT.md), [vkCmdResolveImage](vkCmdResolveImage.md), [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md), [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md), [vkCmdTraceRaysNV](vkCmdTraceRaysNV.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md), [vkCmdWriteBufferMarkerAMD](vkCmdWriteBufferMarkerAMD.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md).
