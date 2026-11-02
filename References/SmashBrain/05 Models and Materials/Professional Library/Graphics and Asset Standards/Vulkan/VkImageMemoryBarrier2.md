---
title: "VkImageMemoryBarrier2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkImageMemoryBarrier2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageMemoryBarrier2 - Structure specifying an image memory barrier

## C Specification

The `VkImageMemoryBarrier2` structure is defined as:

```c
typedef struct VkImageMemoryBarrier2 {
    VkStructureType            sType;
    const void*                pNext;
    VkPipelineStageFlags2      srcStageMask;
    VkAccessFlags2             srcAccessMask;
    VkPipelineStageFlags2      dstStageMask;
    VkAccessFlags2             dstAccessMask;
    VkImageLayout              oldLayout;
    VkImageLayout              newLayout;
    uint32_t                   srcQueueFamilyIndex;
    uint32_t                   dstQueueFamilyIndex;
    VkImage                    image;
    VkImageSubresourceRange    subresourceRange;
} VkImageMemoryBarrier2;
```

```c
typedef VkImageMemoryBarrier2 VkImageMemoryBarrier2KHR;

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
  * `oldLayout` is the old layout in an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).
  * `newLayout` is the new layout in an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).
  * `srcQueueFamilyIndex` is the source queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `dstQueueFamilyIndex` is the destination queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `image` is a handle to the image affected by this barrier.
  * `subresourceRange` describes the [image
    subresource range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views) within `image` that is affected by this barrier.

## Description

This structure defines a [memory
dependency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-memory) limited to an image subresource range, and can define a
[queue family ownership transfer
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) and [image layout
transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions) for that subresource range.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) and
[access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) described by
this structure include only operations and memory accesses specified by the
source stage mask and the source access mask.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
and [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) described
by this structure include only operations and memory accesses specified by
the destination stage mask and the destination access mask.

Both [access scopes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) are
limited to only memory accesses to `image` in the subresource range
defined by `subresourceRange`.

If `image` was created with `VK_SHARING_MODE_EXCLUSIVE`, and
`srcQueueFamilyIndex` is not equal to `dstQueueFamilyIndex`, this
memory barrier defines a [queue family
ownership transfer operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
When executed on a queue in the family identified by
`srcQueueFamilyIndex`, this barrier defines a
[queue family release operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release)
for the specified image subresource range, and
if `VkDependencyInfoKHR`::`dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the second synchronization scope does not apply to this operation.
When executed on a queue in the family identified by
`dstQueueFamilyIndex`, this barrier defines a
[queue family acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire)
for the specified image subresource range, and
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

If `oldLayout` is not equal to `newLayout`, then the memory barrier
defines an [image layout
transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions) for the specified image subresource range.
If this memory barrier defines a [queue
family ownership transfer operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers), the layout transition is only
executed once between the queues.

If `srcQueueFamilyIndex` and `dstQueueFamilyIndex` are equal and
`oldLayout` and `newLayout` are also equal, the layout values are
ignored and the image contents are preserved regardless of the values of
`oldLayout`, `newLayout`, and the current layout of the image.

If `image` is a 3D image created with
`VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` and the
[`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is enabled, the
`baseArrayLayer` and `layerCount` members of `subresourceRange`
specify the subset of slices of the 3D image affected by the memory barrier,
including the layout transition.
Any slices of a 3D image not included in `subresourceRange` are not
affected by the memory barrier and remain in their existing layout.

**NOTE**
Enabling the [`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature modifies
the behavior of image barriers targeting 3D images created with
`VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT`.
Previously, a `layerCount` equal to 1 would cover the entire 3D image,
but this has a different meaning when the `maintenance9` feature is
enabled.
Linking this behavioral change solely to the `maintenance9` feature
caused an unintended break in forward-compatibility.
Validation layers are expected to flag a warning for the scenario where the
`maintenance9` feature is not enabled, and the application uses
`layerCount` equal to 1 on this kind of 3D image.
`layerCount` can be set to `VK_REMAINING_ARRAY_LAYERS` instead,
which has the same semantics with or without the extension.
This validation check should make it feasible for software to avoid any
breaking changes should the `maintenance9` feature be enabled in the
future, either explicitly by the application or by a layer outside the
control of the application.

If `image` has a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and the
image is _disjoint_, then including `VK_IMAGE_ASPECT_COLOR_BIT` in the
`aspectMask` member of `subresourceRange` is equivalent to including
`VK_IMAGE_ASPECT_PLANE_0_BIT`, `VK_IMAGE_ASPECT_PLANE_1_BIT`, and
(for three-plane formats only) `VK_IMAGE_ASPECT_PLANE_2_BIT`.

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
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` must be
    `VK_IMAGE_LAYOUT_UNDEFINED` or the current layout of the image
    subresources affected by the barrier
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `newLayout` must not be
    `VK_IMAGE_LAYOUT_UNDEFINED` or
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT` or
    `VK_IMAGE_LAYOUT_PREINITIALIZED`
  * 
    If `image` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `srcQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family
  * 
    If `image` was created with a sharing mode of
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
    `subresourceRange`.baseMipLevel must be less than the
    `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If `subresourceRange`.levelCount is not
    `VK_REMAINING_MIP_LEVELS`, $`subresourceRange`.baseMipLevel
    {plus} `subresourceRange`.levelCount$ must be less than or equal to
    the `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when
    `image` was created
  * 
    If `image` is not a 3D image or was created without
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set, or the
    `maintenance9` feature is not enabled,
    `subresourceRange`.baseArrayLayer must be less than the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If the `maintenance9` feature is enabled
    and `image` is a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set,
    `subresourceRange`.baseArrayLayer must be less than the depth
    computed from `baseMipLevel` and `extent`.depth specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created, according to the
    formula defined in Image Mip Level     Sizing
  * 
    If the `maintenance9` feature is enabled
    and `image` is a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set and either
    `subresourceRange`.baseArrayLayer is not equal to 0 or
    `subresourceRange`.layerCount is not equal to
    `VK_REMAINING_ARRAY_LAYERS`, `subresourceRange`.levelCount must
    be 1
  * 
    If
    `image` is not a 3D image or was created without
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set, or the
    `maintenance9` feature is not enabled,
    and
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`subresourceRange`.baseArrayLayer {plus}
    `subresourceRange`.layerCount$ must be less than or equal to the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If the `maintenance9` feature is enabled,
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, and `image` is a 3D image created
    with `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set,
    $`subresourceRange`.baseArrayLayer {plus}
    `subresourceRange`.layerCount$ must be less than or equal to the
    depth computed from `baseMipLevel` and `extent`.depth specified
    in [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created, according to
    the formula defined in Image Mip     Level Sizing
  * 
    If `image` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    If `image` has a color format
    that is single-plane,
    then the `aspectMask` member of `subresourceRange` must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `image` has a color format and is not _disjoint_, then the
    `aspectMask` member of `subresourceRange` must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `image` has a multi-planar format and
    the image is _disjoint_, then the `aspectMask` member of
    `subresourceRange` must include at least one
    multi-planar aspect mask bit or
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `image` has a depth/stencil format with both depth and stencil
    and the `separateDepthStencilLayouts` feature is not enabled,
    then the `aspectMask` member of `subresourceRange` must include
    both `VK_IMAGE_ASPECT_DEPTH_BIT` and
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `image` has a depth/stencil format with both depth and stencil
    and the `separateDepthStencilLayouts` feature is enabled, then the
    `aspectMask` member of `subresourceRange` must include either
    or both `VK_IMAGE_ASPECT_DEPTH_BIT` and
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `image` has a depth-only format then the `aspectMask` member
    of `subresourceRange` must be `VK_IMAGE_ASPECT_DEPTH_BIT`
  * 
    If `image` has a stencil-only format then the `aspectMask`
    member of `subresourceRange` must be
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the `aspectMask` member of `subresourceRange` includes
    `VK_IMAGE_ASPECT_DEPTH_BIT`, `oldLayout` and `newLayout`
    must not be one of `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `aspectMask` member of `subresourceRange` includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`, `oldLayout` and `newLayout`
    must not be one of `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    `subresourceRange`.aspectMask must be valid for the `format`
    the `image` was created with

  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL` then `image` must
    have been created with the `VK_IMAGE_USAGE_SAMPLED_BIT` or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` then `image` must have
    been created with the `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag
    set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL` then `image` must have
    been created with the `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag
    set
  * 
    If the zeroInitializeDeviceMemory feature is not enabled, `oldLayout`
    must not be `VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`
  * 
    If `oldLayout` is `VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`, then
    all subresources must be included in the barrier
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` then `image` must
    have been created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL` then `image` must
    have been created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If the `synchronization2` feature is
    not enabled, `oldLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `newLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL`, `image` must have been
    created with the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL`, `image` must have been
    created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage flag
    set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_SRC_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DST_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` then
    `image` must have been created with either the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set, and
    the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_SAMPLED_BIT` usage flags set, and the
    `VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` usage flag set
  * 
    If the `attachmentFeedbackLoopLayout` feature is not enabled,
    `newLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT`
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier2-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ` then `image` must have
    been created with either the `VK_IMAGE_USAGE_STORAGE_BIT` usage flag
    set, or with both the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage
    flag and either of the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled,
    `oldLayout` must not be `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled,
    `newLayout` must not be `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`

  * 
    If either `srcStageMask` or `dstStageMask` includes
    `VK_PIPELINE_STAGE_2_HOST_BIT`, `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` must be equal
  * 
    If `srcStageMask` includes `VK_PIPELINE_STAGE_2_HOST_BIT`, and
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` define a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) or
    `oldLayout` and `newLayout` define an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions),
    `oldLayout` must be one of `VK_IMAGE_LAYOUT_PREINITIALIZED`,
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`,
    `VK_IMAGE_LAYOUT_UNDEFINED`, or `VK_IMAGE_LAYOUT_GENERAL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), or [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
*  If `srcAccessMask` is not `0`, `srcAccessMask` must be a valid combination of `VkAccessFlagBits2` values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
*  If `dstAccessMask` is not `0`, `dstAccessMask` must be a valid combination of `VkAccessFlagBits2` values
*  `oldLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `newLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `image` must be a valid `VkImage` handle
*  `subresourceRange` must be a valid [VkImageSubresourceRange](VkImageSubresourceRange.md) structure

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, tlink:VkAccessFlags2, [VkDependencyInfo](VkDependencyInfo.md), `VkImage`, [VkImageLayout](VkImageLayout.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), tlink:VkPipelineStageFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageMemoryBarrier2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkDependencyInfo](VkDependencyInfo.md), [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md), [VkStructureType](VkStructureType.md).
