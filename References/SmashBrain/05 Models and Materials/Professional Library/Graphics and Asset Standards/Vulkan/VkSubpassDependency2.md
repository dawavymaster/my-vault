---
title: "VkSubpassDependency2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassDependency2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSubpassDependency2 - Structure specifying a subpass dependency

## C Specification

The `VkSubpassDependency2` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkSubpassDependency2 {
    VkStructureType         sType;
    const void*             pNext;
    uint32_t                srcSubpass;
    uint32_t                dstSubpass;
    VkPipelineStageFlags    srcStageMask;
    VkPipelineStageFlags    dstStageMask;
    VkAccessFlags           srcAccessMask;
    VkAccessFlags           dstAccessMask;
    VkDependencyFlags       dependencyFlags;
    int32_t                 viewOffset;
} VkSubpassDependency2;
```

```c
typedef VkSubpassDependency2 VkSubpassDependency2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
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
  * `viewOffset` controls which views in the source subpass the views in
    the destination subpass depend on.

## Description

Parameters defined by this structure with the same name as those in
[VkSubpassDependency](VkSubpassDependency.md) have the identical effect to those parameters.

`viewOffset` has the same effect for the described subpass dependency as
[VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pViewOffsets` has on each
corresponding subpass dependency.

If a [VkMemoryBarrier2](VkMemoryBarrier2.md) is included in the `pNext` chain,
`srcStageMask`, `dstStageMask`, `srcAccessMask`, and
`dstAccessMask` parameters are ignored.
The synchronization and access scopes instead are defined by the parameters
of [VkMemoryBarrier2](VkMemoryBarrier2.md).
If either `srcStageMask` or `dstStageMask` are set to
`VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`, it is equivalent to setting
`VK_PIPELINE_STAGE_ALL_GRAPHICS_BIT`.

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
    If `dependencyFlags` includes `VK_DEPENDENCY_VIEW_LOCAL_BIT`,
    `srcSubpass` must not be equal to `VK_SUBPASS_EXTERNAL`
  * 
    If `dependencyFlags` includes `VK_DEPENDENCY_VIEW_LOCAL_BIT`,
    `dstSubpass` must not be equal to `VK_SUBPASS_EXTERNAL`
  * 
    If `srcSubpass` equals `dstSubpass`, and `srcStageMask` and
    `dstStageMask` both include a
    [framebuffer-space stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions), then
    `dependencyFlags` must include `VK_DEPENDENCY_BY_REGION_BIT`
  * 
    If `viewOffset` is not equal to `0`, `srcSubpass` must not be
    equal to `dstSubpass`
  * 
    If `dependencyFlags` does not include
    `VK_DEPENDENCY_VIEW_LOCAL_BIT`, `viewOffset` must be `0`
  * 
    `dependencyFlags` must not include
    `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBPASS_DEPENDENCY_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkMemoryBarrier2](VkMemoryBarrier2.md) or [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `srcAccessMask` is not `0`, `srcAccessMask` must be a valid combination of `VkAccessFlagBits` values
*  If `dstAccessMask` is not `0`, `dstAccessMask` must be a valid combination of `VkAccessFlagBits` values
*  If `dependencyFlags` is not `0`, `dependencyFlags` must be a valid combination of [VkDependencyFlagBits](VkDependencyFlagBits.md) values

## See Also

reflink:VK_KHR_create_renderpass2, reflink:VK_VERSION_1_2, tlink:VkAccessFlags, tlink:VkDependencyFlags, tlink:VkPipelineStageFlags, [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassDependency2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDependencyFlagBits](VkDependencyFlagBits.md), [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md), [VkStructureType](VkStructureType.md), [VkSubpassDependency](VkSubpassDependency.md).
