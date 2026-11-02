---
title: "vkCmdBeginRenderPass2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginRenderPass2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdBeginRenderPass2 - Begin a new render pass

## C Specification

To begin a render pass, call:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
void vkCmdBeginRenderPass2(
    VkCommandBuffer                             commandBuffer,
    const VkRenderPassBeginInfo*                pRenderPassBegin,
    const VkSubpassBeginInfo*                   pSubpassBeginInfo);
```

```c
void vkCmdBeginRenderPass2KHR(
    VkCommandBuffer                             commandBuffer,
    const VkRenderPassBeginInfo*                pRenderPassBegin,
    const VkSubpassBeginInfo*                   pSubpassBeginInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pRenderPassBegin` is a pointer to a [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
    structure specifying the render pass to begin an instance of, and the
    framebuffer the instance uses.
    After recording this command, the render pass and framebuffer may be
    accessed at any point that `commandBuffer` is in the recording or
    pending state until it is reset.
  * `pSubpassBeginInfo` is a pointer to a `VkSubpassBeginInfo`
    structure containing information about the subpass which is about to
    begin rendering.

## Description

After beginning a render pass instance, the command buffer is ready to
record the commands for the first subpass of that render pass.

### Valid Usage
  * 
    Both the `framebuffer` and `renderPass` members of
    `pRenderPassBegin` must have been created on the same
    `VkDevice` that `commandBuffer` was allocated on
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
    then the corresponding attachment image view of the framebuffer
    specified in the `framebuffer` member of `pRenderPassBegin`
    must have been created with the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` usage flag set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL` then the
    corresponding attachment image view of the framebuffer specified in the
    `framebuffer` member of `pRenderPassBegin` must have been
    created with the `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage
    flag set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL` then the corresponding
    attachment image view of the framebuffer specified in the
    `framebuffer` member of `pRenderPassBegin` must have been
    created with the `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage
    flag set
  * 
    If any of the `stencilInitialLayout` or `stencilFinalLayout`
    member of the [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structures or
    the `stencilLayout` member of the
    `VkAttachmentReferenceStencilLayout` structures specified when
    creating the render pass specified in the `renderPass` member of
    `pRenderPassBegin` is
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL` then the corresponding
    attachment image view of the framebuffer specified in the
    `framebuffer` member of `pRenderPassBegin` must have been
    created with the `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage
    flag set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`
    then the corresponding attachment image view of the framebuffer
    specified in the `framebuffer` member of `pRenderPassBegin`
    must have been created with the `VK_IMAGE_USAGE_SAMPLED_BIT` or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL`
    then the corresponding attachment image view of the framebuffer
    specified in the `framebuffer` member of `pRenderPassBegin`
    must have been created with the `VK_IMAGE_USAGE_TRANSFER_SRC_BIT`
    usage flag set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`
    then the corresponding attachment image view of the framebuffer
    specified in the `framebuffer` member of `pRenderPassBegin`
    must have been created with the `VK_IMAGE_USAGE_TRANSFER_DST_BIT`
    usage flag set
  * 
    If the `initialLayout` member of any of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is not `VK_IMAGE_LAYOUT_UNDEFINED`, then each
    such `initialLayout` must be equal to the current layout of the
    corresponding attachment image subresource of the framebuffer specified
    in the `framebuffer` member of `pRenderPassBegin`
  * 
    The `srcStageMask` members of any element of the `pDependencies`
    member of [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) used to create `renderPass`
    must be supported by the capabilities of the queue family identified by
    the `queueFamilyIndex` member of the [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)
    used to create the command pool which `commandBuffer` was allocated
    from
  * 
    The `dstStageMask` members of any element of the `pDependencies`
    member of [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) used to create `renderPass`
    must be supported by the capabilities of the queue family identified by
    the `queueFamilyIndex` member of the [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)
    used to create the command pool which `commandBuffer` was allocated
    from
  * 
    For any attachment in `framebuffer` that is used by `renderPass`
    and is bound to memory locations that are also bound to another
    attachment used by `renderPass`, and if at least one of those uses
    causes either attachment to be written to, both attachments must have
    had the `VK_ATTACHMENT_DESCRIPTION_MAY_ALIAS_BIT` set
  * 
    If any attachments specified in `framebuffer` are used by
    `renderPass` and are bound to overlapping memory locations, there
    must be only one that is used as a color attachment, depth/stencil, or
    resolve attachment in any subpass
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` then the
    corresponding attachment image view of the framebuffer specified in the
    `framebuffer` member of `pRenderPassBegin` must have been
    created with either the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set, and
    either the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_SAMPLED_BIT` usage flags set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` then the
    corresponding attachment image view of the framebuffer specified in the
    `framebuffer` member of `pRenderPassBegin` must have been
    created with the `VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT`
    usage flag set
  * 
    If any of the `initialLayout` or `finalLayout` member of the
    [VkAttachmentDescription](VkAttachmentDescription.md) structures or the `layout` member of
    the `VkAttachmentReference` structures specified when creating the
    render pass specified in the `renderPass` member of
    `pRenderPassBegin` is `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
    then the corresponding attachment image view of the framebuffer
    specified in the `framebuffer` member of `pRenderPassBegin`
    must have been created with either the `VK_IMAGE_USAGE_STORAGE_BIT`
    usage flag set, or both the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`
    and either of the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set
  * 
    If `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` was included in the
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags` used to create
    the `renderPass`, `commandBuffer` must not have been recorded
    with `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pRenderPassBegin` must be a valid pointer to a valid [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md) structure
*  `pSubpassBeginInfo` must be a valid pointer to a valid `VkSubpassBeginInfo` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Outside|Outside|VK_QUEUE_GRAPHICS_BIT|Action + 
State + 
Synchronization
```

### Conditional Rendering
vkCmdBeginRenderPass2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_create_renderpass2, reflink:VK_VERSION_1_2, [VkCommandBuffer](VkCommandBuffer.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), `VkSubpassBeginInfo`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginRenderPass2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md).
