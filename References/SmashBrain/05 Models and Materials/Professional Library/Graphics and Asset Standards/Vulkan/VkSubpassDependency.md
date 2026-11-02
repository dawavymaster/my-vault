---
title: "VkSubpassDependency"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassDependency

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubpassDependency - Structure specifying a subpass dependency

## C Specification

The `VkSubpassDependency` structure is defined as:

WARNING: This functionality is superseded by VkSubpassDependency2. See Legacy Functionality for more information.

```c
typedef struct VkSubpassDependency {
    uint32_t                srcSubpass;
    uint32_t                dstSubpass;
    VkPipelineStageFlags    srcStageMask;
    VkPipelineStageFlags    dstStageMask;
    VkAccessFlags           srcAccessMask;
    VkAccessFlags           dstAccessMask;
    VkDependencyFlags       dependencyFlags;
} VkSubpassDependency;
```

## Members

  * `srcSubpass` is the subpass index of the first subpass in the
    dependency, or `VK_SUBPASS_EXTERNAL`.
  * `dstSubpass` is the subpass index of the second subpass in the
    dependency, or `VK_SUBPASS_EXTERNAL`.
  * `srcStageMask` is a bitmask of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md)
    specifying the [source stage
    mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks).
    If set to `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`, it is equivalent to
    setting it to `VK_PIPELINE_STAGE_ALL_GRAPHICS_BIT`.
  * `dstStageMask` is a bitmask of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md)
    specifying the [destination
    stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks).
    If set to `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`, it is equivalent to
    setting it to `VK_PIPELINE_STAGE_ALL_GRAPHICS_BIT`.
  * `srcAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `dstAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [destination access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `dependencyFlags` is a bitmask of [VkDependencyFlagBits](VkDependencyFlagBits.md).

## Description

If `srcSubpass` is equal to `dstSubpass` then the
`VkSubpassDependency` does not directly define a
[dependency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies).
Instead, it enables pipeline barriers to be used in a render pass instance
within the identified subpass, where the scopes of one pipeline barrier
must be a subset of those described by one subpass dependency.
Subpass dependencies specified in this way that include
[framebuffer-space stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions) in the
`srcStageMask` must only include
[framebuffer-space stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions) in
`dstStageMask`, and must include `VK_DEPENDENCY_BY_REGION_BIT`.
When a subpass dependency is specified in this way for a subpass that has
more than one view in its view mask, its `dependencyFlags` must include
`VK_DEPENDENCY_VIEW_LOCAL_BIT`.

If `srcSubpass` and `dstSubpass` are not equal, when a render pass
instance which includes a subpass dependency is submitted to a queue, it
defines a [dependency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) between the subpasses
identified by `srcSubpass` and `dstSubpass`.

If `srcSubpass` is equal to `VK_SUBPASS_EXTERNAL`, the first
[synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) includes
commands that occur earlier in [submission
order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) than the [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md) used to begin the render pass
instance.
Otherwise, the first set of commands includes all commands submitted as part
of the subpass instance identified by `srcSubpass` and any
[load](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations), [store](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations), or [multisample resolve](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations)
operations on attachments used in `srcSubpass`.
In either case, the first synchronization scope is limited to operations on
the pipeline stages determined by the
`srcStageMask`.

If `dstSubpass` is equal to `VK_SUBPASS_EXTERNAL`, the second
[synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) includes
commands that occur later in [submission
order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) than the `vkCmdEndRenderPass` used to end the render pass
instance.
Otherwise, the second set of commands includes all commands submitted as
part of the subpass instance identified by `dstSubpass` and any
[load](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations), [store](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations), and [multisample resolve](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations)
operations on attachments used in `dstSubpass`.
In either case, the second synchronization scope is limited to operations on
the pipeline stages determined by the
[destination stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) specified
by `dstStageMask`.

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to accesses in the pipeline stages determined by the
`srcStageMask`.
It is also limited to access types in the [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks) specified by `srcAccessMask`.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to accesses in the pipeline stages determined by the
[destination stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) specified
by `dstStageMask`.
It is also limited to access types in the [destination access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks) specified by `dstAccessMask`.

The [availability and
visibility operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) defined by a subpass dependency affect the execution
of [image layout transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-layout-transitions) within the
render pass.

**NOTE**
For non-attachment resources, the memory dependency expressed by subpass
dependency is nearly identical to that of a [VkMemoryBarrier](VkMemoryBarrier.md) (with
matching `srcAccessMask` and `dstAccessMask` parameters) submitted
as a part of a [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md) (with matching `srcStageMask`
and `dstStageMask` parameters).
The only difference being that its scopes are limited to the identified
subpasses rather than potentially affecting everything before and after.

For attachments however, subpass dependencies work more like a
[VkImageMemoryBarrier](VkImageMemoryBarrier.md) defined similarly to the [VkMemoryBarrier](VkMemoryBarrier.md)
above, the queue family indices set to `VK_QUEUE_FAMILY_IGNORED`, and
layouts as follows:

  * The equivalent to `oldLayout` is the attachment's layout according
    to the subpass description for `srcSubpass`.
  * The equivalent to `newLayout` is the attachment's layout according
    to the subpass description for `dstSubpass`.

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
    `srcSubpass` must be less than or equal to `dstSubpass`, unless
    one of them is `VK_SUBPASS_EXTERNAL`, to avoid cyclic dependencies
    and ensure a valid execution order
  * 
    `srcSubpass` and `dstSubpass` must not both be equal to
    `VK_SUBPASS_EXTERNAL`
  * 
    If `srcSubpass` is equal to `dstSubpass` and `srcStageMask`
    includes a [framebuffer-space
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions), `dstStageMask` must only contain
    link:https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions  * 
    Any access flag included in `srcAccessMask` must be supported by
    one of the pipeline stages in `srcStageMask`, as specified in the
    [table of supported access
    types](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types-supported)
  * 
    Any access flag included in `dstAccessMask` must be supported by
    one of the pipeline stages in `dstStageMask`, as specified in the
    [table of supported access
    types](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types-supported)
  * 
    If `srcSubpass` equals `dstSubpass`, and `srcStageMask` and
    `dstStageMask` both include a
    [framebuffer-space stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions), then
    `dependencyFlags` must include `VK_DEPENDENCY_BY_REGION_BIT`
  * 
    If `dependencyFlags` includes `VK_DEPENDENCY_VIEW_LOCAL_BIT`,
    `srcSubpass` must not be equal to `VK_SUBPASS_EXTERNAL`
  * 
    If `dependencyFlags` includes `VK_DEPENDENCY_VIEW_LOCAL_BIT`,
    `dstSubpass` must not be equal to `VK_SUBPASS_EXTERNAL`
  * 
    If `srcSubpass` equals `dstSubpass` and that subpass has more
    than one bit set in the view mask, then `dependencyFlags` must
    include `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    `dependencyFlags` must not include
    `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`

### Valid Usage (Implicit)
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `srcAccessMask` is not `0`, `srcAccessMask` must be a valid combination of `VkAccessFlagBits` values
*  If `dstAccessMask` is not `0`, `dstAccessMask` must be a valid combination of `VkAccessFlagBits` values
*  If `dependencyFlags` is not `0`, `dependencyFlags` must be a valid combination of [VkDependencyFlagBits](VkDependencyFlagBits.md) values

## See Also

reflink:VK_VERSION_1_0, tlink:VkAccessFlags, tlink:VkDependencyFlags, tlink:VkPipelineStageFlags, [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassDependency).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDependencyFlagBits](VkDependencyFlagBits.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkMemoryBarrier](VkMemoryBarrier.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkSubpassDependency2](VkSubpassDependency2.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md).
