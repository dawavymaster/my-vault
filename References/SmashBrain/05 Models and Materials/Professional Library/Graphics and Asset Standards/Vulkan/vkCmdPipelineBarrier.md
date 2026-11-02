---
title: "vkCmdPipelineBarrier"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkCmdPipelineBarrier

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdPipelineBarrier - Insert a memory dependency

## C Specification

To record a pipeline barrier, call:

WARNING: This functionality is superseded by vkCmdPipelineBarrier2. See Legacy Functionality for more information.

```c
void vkCmdPipelineBarrier(
    VkCommandBuffer                             commandBuffer,
    VkPipelineStageFlags                        srcStageMask,
    VkPipelineStageFlags                        dstStageMask,
    VkDependencyFlags                           dependencyFlags,
    uint32_t                                    memoryBarrierCount,
    const VkMemoryBarrier*                      pMemoryBarriers,
    uint32_t                                    bufferMemoryBarrierCount,
    const VkBufferMemoryBarrier*                pBufferMemoryBarriers,
    uint32_t                                    imageMemoryBarrierCount,
    const VkImageMemoryBarrier*                 pImageMemoryBarriers);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `srcStageMask` is a bitmask of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md)
    specifying the [source stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks).
  * `dstStageMask` is a bitmask of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md)
    specifying the [destination
    stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks).
  * `dependencyFlags` is a bitmask of [VkDependencyFlagBits](VkDependencyFlagBits.md)
    specifying how execution and memory dependencies are formed.
  * `memoryBarrierCount` is the length of the `pMemoryBarriers`
    array.
  * `pMemoryBarriers` is a pointer to an array of [VkMemoryBarrier](VkMemoryBarrier.md)
    structures.
  * `bufferMemoryBarrierCount` is the length of the
    `pBufferMemoryBarriers` array.
  * `pBufferMemoryBarriers` is a pointer to an array of
    [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md) structures.
  * `imageMemoryBarrierCount` is the length of the
    `pImageMemoryBarriers` array.
  * `pImageMemoryBarriers` is a pointer to an array of
    [VkImageMemoryBarrier](VkImageMemoryBarrier.md) structures.

## Description

`vkCmdPipelineBarrier` operates almost identically to
[vkCmdPipelineBarrier2](vkCmdPipelineBarrier2.md), except that the scopes and barriers are defined
as direct parameters rather than being defined by a [VkDependencyInfo](VkDependencyInfo.md).

When `vkCmdPipelineBarrier` is submitted to a queue, it defines a memory
dependency between commands that were submitted to the same queue before it,
and those submitted to the same queue after it.

If `vkCmdPipelineBarrier` was recorded outside a render pass instance,
the first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
If `vkCmdPipelineBarrier` was recorded inside a render pass instance,
the first synchronization scope includes only commands that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) within the same
subpass.
In either case, the first synchronization scope is limited to operations on
the pipeline stages determined by the
`srcStageMask`.

If `vkCmdPipelineBarrier` was recorded outside a render pass instance,
the second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands that occur later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
If `vkCmdPipelineBarrier` was recorded inside a render pass instance,
the second synchronization scope includes only commands that occur later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) within the same
subpass.
In either case, the second synchronization scope is limited to operations on
the pipeline stages determined by the
[destination stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) specified
by `dstStageMask`.

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to accesses in the pipeline stages determined by the
`srcStageMask`.
Within that, the first access scope only includes the first access scopes
defined by elements of the `pMemoryBarriers`,
`pBufferMemoryBarriers` and `pImageMemoryBarriers` arrays, which
each define a set of [memory barriers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-memory-barriers).
If no memory barriers are specified, then the first access scope includes no
accesses.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to accesses in the pipeline stages determined by the
[destination stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) specified
by `dstStageMask`.
Within that, the second access scope only includes the second access scopes
defined by elements of the `pMemoryBarriers`,
`pBufferMemoryBarriers` and `pImageMemoryBarriers` arrays, which
each define a set of [memory barriers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-memory-barriers).
If no memory barriers are specified, then the second access scope includes
no accesses.

If `dependencyFlags` includes `VK_DEPENDENCY_BY_REGION_BIT`, then
any dependency between [framebuffer-space](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions) pipeline stages is
[framebuffer-local](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions) - otherwise it is
[framebuffer-global](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions).

### Valid Usage

  * 
    If the `geometryShader` feature is not
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    or the `attachmentFragmentShadingRate` features are enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `srcStageMask` must not be `0`
  * 
    If neither the `VK_NV_ray_tracing` extension or the
    `rayTracingPipeline` feature are
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`

  * 
    If
    the `rayQuery` feature is not enabled and
    a memory barrier `srcAccessMask` includes
    `VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`,
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`, or
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`

  * 
    If the `geometryShader` feature is not
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    or the `attachmentFragmentShadingRate` features are enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `dstStageMask` must not be `0`
  * 
    If neither the `VK_NV_ray_tracing` extension or the
    `rayTracingPipeline` feature are
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`

  * 
    If
    the `rayQuery` feature is not enabled and
    a memory barrier `dstAccessMask` includes
    `VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`,
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`, or
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`

  * 
    The `srcAccessMask` member of each element of `pMemoryBarriers`
    must only include access flags that are supported by one or more of the
    pipeline stages in `srcStageMask`, as specified in the
    table of supported access     types
  * 
    The `dstAccessMask` member of each element of `pMemoryBarriers`
    must only include access flags that are supported by one or more of the
    pipeline stages in `dstStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pBufferMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `srcQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `srcAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `srcStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pBufferMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `dstQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `dstAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `dstStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pImageMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `srcQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `srcAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `srcStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pImageMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `dstQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `dstAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `dstStageMask`, as specified in the
    table of supported access     types

  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, the corresponding color
    attachment must be `VK_ATTACHMENT_UNUSED`
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, it must have been created
    with a non-zero [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat`
    value
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance, the
    `oldLayout` and `newLayout` members of any image memory barrier
    included in this command must be equal
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance, the
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members of any
    memory barrier included in this command must be equal

  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance using a
    `VkRenderPass` object, the render pass must have been created with
    at least one subpass dependency that expresses a dependency from the
    current subpass to itself, does not include
    `VK_DEPENDENCY_BY_REGION_BIT` if this command does not,
    does not include `VK_DEPENDENCY_VIEW_LOCAL_BIT` if this command does
    not,
    and has synchronization scopes
    and access scopes that
    are all supersets of the scopes defined in this command
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance using a
    `VkRenderPass` object, it must not include any buffer memory
    barriers
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance using a
    `VkRenderPass` object, the `image` member of any image memory
    barrier included in this command must be an attachment used in the
    current subpass both as an input attachment, and as either a color,
    color resolve,
    or depth/stencil attachment
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance, and the
    source stage masks of any memory barriers include
    framebuffer-space stages,
    destination stage masks of all memory barriers must only include
    framebuffer-space stages
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance, and the
    source stage masks of any memory barriers include
    framebuffer-space stages, then
    `dependencyFlags` must include `VK_DEPENDENCY_BY_REGION_BIT`
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance, the source
    and destination stage masks of any memory barriers must only include
    graphics pipeline stages
  * 
    If `vkCmdPipelineBarrier` is called outside of a render pass instance, the
    dependency flags must not include `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    If `vkCmdPipelineBarrier` is called inside a render pass instance, and there is
    more than one view in the current subpass, dependency flags must
    include `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    {empty}
    If
    none of the `shaderTileImageColorReadAccess`,
    `shaderTileImageStencilReadAccess`, or
    `shaderTileImageDepthReadAccess` features are enabled,
and
    the `dynamicRenderingLocalRead` feature is not enabled,
    `vkCmdPipelineBarrier` must not be called within a render pass instance
    started with [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    If
    the `dynamicRenderingLocalRead` feature is not enabled, and
    `vkCmdPipelineBarrier` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), there must be no buffer or image memory
    barriers specified by this command
  * 
    If
    the `dynamicRenderingLocalRead` feature is not enabled, and
    `vkCmdPipelineBarrier` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), memory barriers specified by this command
    must only include `VK_ACCESS_2_COLOR_ATTACHMENT_READ_BIT`,
    `VK_ACCESS_2_COLOR_ATTACHMENT_WRITE_BIT`,
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_READ_BIT`, or
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT` in their access
    masks
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and the `image` member of any image
    memory barrier is used as an attachment in the current render pass
    instance, it must be in the `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
    or `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If `vkCmdPipelineBarrier` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), this command must only specify
    framebuffer-space stages in
    `srcStageMask` and `dstStageMask`
  * 
    If called within a render pass instance using a `VkRenderPass`
    object, the `oldLayout` member of any image memory barrier included
    in this command must be equal to the layout that the corresponding
    attachment uses during the subpass
  * 
    If called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the `oldLayout` member of any image
    memory barrier included in this command must be equal to the layout
    that the corresponding attachment uses during the render pass instance
  * 
    Any pipeline stage included in `srcStageMask` must be supported by
    the capabilities of the queue family specified by the
    `queueFamilyIndex` member of the [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)
    structure that was used to create the `VkCommandPool` that
    `commandBuffer` was allocated from, as specified in the
    [table of supported pipeline
    stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-supported)
  * 
    Any pipeline stage included in `dstStageMask` must be supported by
    the capabilities of the queue family specified by the
    `queueFamilyIndex` member of the [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)
    structure that was used to create the `VkCommandPool` that
    `commandBuffer` was allocated from, as specified in the
    [table of supported pipeline
    stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-supported)
  * 
    If either `srcStageMask` or `dstStageMask` includes
    `VK_PIPELINE_STAGE_HOST_BIT`, for each element of
    `pImageMemoryBarriers`, `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` must be equal
  * 
    If either `srcStageMask` or `dstStageMask` includes
    `VK_PIPELINE_STAGE_HOST_BIT`, for each element of
    `pBufferMemoryBarriers`, `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` must be equal
  * 
    If a buffer or image memory barrier specifies a
    [queue family ownership transfer
    operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers), either the `srcQueueFamilyIndex` or
    `dstQueueFamilyIndex` member and the queue family index that was
    used to create the command pool that `commandBuffer` was allocated
    from must be equal
  * 
    If the [`maintenance8`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance8) feature is not
    enabled, `dependencyFlags` must not include
    `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `dependencyFlags` is not `0`, `dependencyFlags` must be a valid combination of [VkDependencyFlagBits](VkDependencyFlagBits.md) values
*  If `memoryBarrierCount` is not `0`, `pMemoryBarriers` must be a valid pointer to an array of `memoryBarrierCount` valid [VkMemoryBarrier](VkMemoryBarrier.md) structures
*  If `bufferMemoryBarrierCount` is not `0`, `pBufferMemoryBarriers` must be a valid pointer to an array of `bufferMemoryBarrierCount` valid [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md) structures
*  If `imageMemoryBarrierCount` is not `0`, `pImageMemoryBarriers` must be a valid pointer to an array of `imageMemoryBarrierCount` valid [VkImageMemoryBarrier](VkImageMemoryBarrier.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, `VK_QUEUE_TRANSFER_BIT`, `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must not be called between suspended render pass instances

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Both|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT + 
VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Synchronization
```

### Conditional Rendering
vkCmdPipelineBarrier is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md), [VkCommandBuffer](VkCommandBuffer.md), tlink:VkDependencyFlags, [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkMemoryBarrier](VkMemoryBarrier.md), tlink:VkPipelineStageFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdPipelineBarrier).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkDependencyFlagBits](VkDependencyFlagBits.md), [VkDependencyInfo](VkDependencyInfo.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkMemoryBarrier](VkMemoryBarrier.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdPipelineBarrier2](vkCmdPipelineBarrier2.md).
