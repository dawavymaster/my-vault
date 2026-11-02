---
title: "vkCmdPipelineBarrier2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkCmdPipelineBarrier2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdPipelineBarrier2 - Insert a memory dependency

## C Specification

To record a pipeline barrier, call:

```c
void vkCmdPipelineBarrier2(
    VkCommandBuffer                             commandBuffer,
    const VkDependencyInfo*                     pDependencyInfo);
```

```c
void vkCmdPipelineBarrier2KHR(
    VkCommandBuffer                             commandBuffer,
    const VkDependencyInfo*                     pDependencyInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `pDependencyInfo` is a pointer to a [VkDependencyInfo](VkDependencyInfo.md) structure
    defining the scopes of this operation.

## Description

When `vkCmdPipelineBarrier2` is submitted to a queue, it defines memory
dependencies between commands that were submitted to the same queue before
it, and those submitted to the same queue after it.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) and
[access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) of each memory
dependency defined by `pDependencyInfo` are applied to operations that
occurred earlier in [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
and [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) of each
memory dependency defined by `pDependencyInfo` are applied to operations
that occurred later in [submission
order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

If `vkCmdPipelineBarrier2` is recorded within a render pass instance,
the synchronization scopes are limited to a subset of operations within the
same subpass or render pass instance.

### Valid Usage

  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance using a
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
    If `vkCmdPipelineBarrier2` is called within a render pass instance using a
    `VkRenderPass` object, it must not include any buffer memory
    barriers
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance using a
    `VkRenderPass` object, the `image` member of any image memory
    barrier included in this command must be an attachment used in the
    current subpass both as an input attachment, and as either a color,
    color resolve,
    or depth/stencil attachment
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance, and the
    source stage masks of any memory barriers include
    framebuffer-space stages,
    destination stage masks of all memory barriers must only include
    framebuffer-space stages
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance, and the
    source stage masks of any memory barriers include
    framebuffer-space stages, then
    `dependencyFlags` must include `VK_DEPENDENCY_BY_REGION_BIT`
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance, the source
    and destination stage masks of any memory barriers must only include
    graphics pipeline stages
  * 
    If `vkCmdPipelineBarrier2` is called outside of a render pass instance, the
    dependency flags must not include `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    If `vkCmdPipelineBarrier2` is called inside a render pass instance, and there is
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
    `vkCmdPipelineBarrier2` must not be called within a render pass instance
    started with [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    If
    the `dynamicRenderingLocalRead` feature is not enabled, and
    `vkCmdPipelineBarrier2` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), there must be no buffer or image memory
    barriers specified by this command
  * 
    If
    the `dynamicRenderingLocalRead` feature is not enabled, and
    `vkCmdPipelineBarrier2` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), memory barriers specified by this command
    must only include `VK_ACCESS_2_COLOR_ATTACHMENT_READ_BIT`,
    `VK_ACCESS_2_COLOR_ATTACHMENT_WRITE_BIT`,
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_READ_BIT`, or
    `VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT` in their access
    masks
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and the `image` member of any image
    memory barrier is used as an attachment in the current render pass
    instance, it must be in the `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
    or `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance started with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), this command must only specify
    framebuffer-space stages in
    `srcStageMask` and `dstStageMask`

  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, the corresponding color
    attachment must be `VK_ATTACHMENT_UNUSED`
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, it must have been created
    with a non-zero [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat`
    value
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance, the
    `oldLayout` and `newLayout` members of any image memory barrier
    included in this command must be equal
  * 
    If `vkCmdPipelineBarrier2` is called within a render pass instance, the
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members of any
    memory barrier included in this command must be equal
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    The `srcStageMask` member of any element of the
    `pMemoryBarriers` member of `pDependencyInfo` must only include
    pipeline stages valid for the queue family that was used to create the
    command pool that `commandBuffer` was allocated from
  * 
    The `dstStageMask` member of any element of the
    `pMemoryBarriers` member of `pDependencyInfo` must only include
    pipeline stages valid for the queue family that was used to create the
    command pool that `commandBuffer` was allocated from
  * 
    If a buffer or image memory barrier does not specify an
    [acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire),
    or if it does but `pDependencyInfo`->dependencyFlags includes
    `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
    the respective `srcStageMask` member of the element of the
    `pBufferMemoryBarriers` or `pImageMemoryBarriers` members of
    `pDependencyInfo` must only include pipeline stages valid for the
    queue family that was used to create the command pool that
    `commandBuffer` was allocated from
  * 
    If a buffer or image memory barrier does not specify an
    [release operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release),
    or if it does but `pDependencyInfo`->dependencyFlags includes
    `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
    the respective `dstStageMask` member of the element of the
    `pBufferMemoryBarriers` or `pImageMemoryBarriers` members of
    `pDependencyInfo` must only include pipeline stages valid for the
    queue family that was used to create the command pool that
    `commandBuffer` was allocated from
  * 
    If a buffer or image memory barrier specifies a
    [queue family ownership transfer
    operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers), either the `srcQueueFamilyIndex` or
    `dstQueueFamilyIndex` member of the element of the
    `pBufferMemoryBarriers` or `pImageMemoryBarriers` members of
    `pDependencyInfo` and the queue family index that was used to create
    the command pool that `commandBuffer` was allocated from must be
    equal

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pDependencyInfo` must be a valid pointer to a valid [VkDependencyInfo](VkDependencyInfo.md) structure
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
vkCmdPipelineBarrier2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkDependencyInfo](VkDependencyInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdPipelineBarrier2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDependencyInfo](VkDependencyInfo.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [vkCmdBeginRendering](vkCmdBeginRendering.md).
