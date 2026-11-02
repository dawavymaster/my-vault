---
title: "vkCmdBeginRendering"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginRendering

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdBeginRendering - Begin a dynamic render pass instance

## C Specification

To begin a render pass instance, call:

```c
void vkCmdBeginRendering(
    VkCommandBuffer                             commandBuffer,
    const VkRenderingInfo*                      pRenderingInfo);
```

```c
void vkCmdBeginRenderingKHR(
    VkCommandBuffer                             commandBuffer,
    const VkRenderingInfo*                      pRenderingInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pRenderingInfo` is a pointer to a [VkRenderingInfo](VkRenderingInfo.md) structure
    specifying details of the render pass instance to begin.

## Description

After beginning a render pass instance, the command buffer is ready to
record [draw commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing).

If `pRenderingInfo`->flags includes `VK_RENDERING_RESUMING_BIT` then
this render pass is resumed from a render pass instance that has been
suspended earlier in [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

If there is an instance of [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md) included in the
`pNext` chain of [VkRenderingInfo](VkRenderingInfo.md), the structure is ignored.

### Valid Usage
  * 
    The [`dynamicRendering`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRendering) feature must
    be enabled
  * 
    If `commandBuffer` is a secondary command buffer,
    and the [`nestedCommandBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBuffer)
    feature is not enabled,
    `pRenderingInfo`->flags must not include
    `VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT`
  * 
    If `commandBuffer` is a secondary command buffer,
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT` must not have
    been set in [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`flags` when
    `commandBuffer` began
  * 
    If `pRenderingInfo`->pDepthAttachment is not `NULL` and
    `pRenderingInfo`->pDepthAttachment->imageView is not
    dlink:VK_NULL_HANDLE, when
    `pRenderingInfo`->pDepthAttachment->imageView is accessed it must
    be in the layout specified by
    `pRenderingInfo`->pDepthAttachment->imageLayout
  * 
    If `pRenderingInfo`->pDepthAttachment is not `NULL`,
    `pRenderingInfo`->pDepthAttachment->imageView is not
    dlink:VK_NULL_HANDLE,
    `pRenderingInfo`->pDepthAttachment->resolveMode is not
    `VK_RESOLVE_MODE_NONE`, and
    `pRenderingInfo`->pDepthAttachment->resolveImageView is not
    dlink:VK_NULL_HANDLE,
    `pRenderingInfo`->pDepthAttachment->resolveImageView must be in the
    layout specified by
    `pRenderingInfo`->pDepthAttachment->resolveImageLayout
  * 
    If `pRenderingInfo`->pStencilAttachment is not `NULL` and
    `pRenderingInfo`->pStencilAttachment->imageView is not
    dlink:VK_NULL_HANDLE, when
    `pRenderingInfo`->pStencilAttachment->imageView is accessed it must
    be in the layout specified by
    `pRenderingInfo`->pStencilAttachment->imageLayout
  * 
    If `pRenderingInfo`->pStencilAttachment is not `NULL`,
    `pRenderingInfo`->pStencilAttachment->imageView is not
    dlink:VK_NULL_HANDLE,
    `pRenderingInfo`->pStencilAttachment->resolveMode is not
    `VK_RESOLVE_MODE_NONE`, and
    `pRenderingInfo`->pStencilAttachment->resolveImageView is not
    dlink:VK_NULL_HANDLE,
    `pRenderingInfo`->pStencilAttachment->resolveImageView must be in
    the layout specified by
    `pRenderingInfo`->pStencilAttachment->resolveImageLayout
  * 
    For each element of `pRenderingInfo`->pColorAttachments, if
    `imageView` is not dlink:VK_NULL_HANDLE, when that image view is
    accessed it must be in the layout specified by the `imageLayout`
    member of that same element of `pRenderingInfo`->pColorAttachments
  * 
    For each element of `pRenderingInfo`->pColorAttachments, if
    either `resolveMode` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, or
    `imageView` is not dlink:VK_NULL_HANDLE and `resolveMode` is not
    `VK_RESOLVE_MODE_NONE`, and `resolveImageView` is not
    dlink:VK_NULL_HANDLE, `resolveImageView` must be in the layout
    specified by `resolveImageLayout`
  * 
    If `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` is included in
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`,
    `commandBuffer` must not have been recorded with
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT`
  * 
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags` must not
    include `VK_TILE_SHADING_RENDER_PASS_PER_TILE_EXECUTION_BIT_QCOM`
  * 
    If `pRenderingInfo`->flags contains
    `VK_RENDERING_LOCAL_READ_CONCURRENT_ACCESS_CONTROL_BIT_KHR`,
    [`maintenance10`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance10) must be enabled
  * 
    If `pRenderingInfo`->flags does not contain
    `VK_RENDERING_LOCAL_READ_CONCURRENT_ACCESS_CONTROL_BIT_KHR`,
    attachments must not specify
    `VK_RENDERING_ATTACHMENT_INPUT_ATTACHMENT_FEEDBACK_BIT_KHR`
  * 
    If [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md)::`imageView`
    is not equal to dlink:VK_NULL_HANDLE, when `imageView` is accessed
    it must be in the layout specified by
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md)::`imageLayout`
  * 
    If
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md)::`imageView`
    is not equal to dlink:VK_NULL_HANDLE, when `imageView` is accessed
    it must be in the layout specified by
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md)::`imageLayout`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pRenderingInfo` must be a valid pointer to a valid [VkRenderingInfo](VkRenderingInfo.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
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
Secondary|Outside|Outside|VK_QUEUE_GRAPHICS_BIT|Action + 
State
```

### Conditional Rendering
vkCmdBeginRendering is not affected by conditional rendering

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkRenderingInfo](VkRenderingInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginRendering).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md), [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md), [VkRenderingInfo](VkRenderingInfo.md), [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md).
