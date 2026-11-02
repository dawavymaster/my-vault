---
title: "vkCmdExecuteCommands"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkCmdExecuteCommands

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdExecuteCommands - Execute a secondary command buffer from a primary command buffer

## C Specification

Secondary command buffers must not be directly submitted to a queue.
To record a secondary command buffer to execute as part of a primary command
buffer, call:

```c
void vkCmdExecuteCommands(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    commandBufferCount,
    const VkCommandBuffer*                      pCommandBuffers);
```

## Parameters

  * `commandBuffer` is a handle to a primary command buffer that the
    secondary command buffers are executed in.
  * `commandBufferCount` is the length of the `pCommandBuffers`
    array.
  * `pCommandBuffers` is a pointer to an array of
    `commandBufferCount` secondary command buffer handles, which are
    recorded to execute in the primary command buffer in the order they are
    listed in the array.

## Description

If any element of `pCommandBuffers` was not recorded with the
`VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT` flag, and it was recorded
into any other primary command buffer which is currently in the
[executable or recording state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle), that primary
command buffer becomes [invalid](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

If the [`nestedCommandBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBuffer) feature
is enabled it is valid usage for `vkCmdExecuteCommands` to also be
recorded to a [secondary command buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary).

### Valid Usage
  * 
    Each element of `pCommandBuffers` must have been allocated with a
    `level` of `VK_COMMAND_BUFFER_LEVEL_SECONDARY`
  * 
    Each element of `pCommandBuffers` must be in the
    [pending or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    If any element of `pCommandBuffers` was not recorded with the
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT` flag, it must not be
    in the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    If any element of `pCommandBuffers` was not recorded with the
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT` flag, it must not
    have already been recorded to `commandBuffer`
  * 
    If any element of `pCommandBuffers` was not recorded with the
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT` flag, it must not
    appear more than once in `pCommandBuffers`
  * 
    Each element of `pCommandBuffers` must have been allocated from a
    `VkCommandPool` that was created for the same queue family as the
    `VkCommandPool` from which `commandBuffer` was allocated
  * 
    If this command is called within a render pass instance, each element of
    `pCommandBuffers` must have been recorded with the
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
  * 
    If this command is called within a render pass instance, and any element
    of `pCommandBuffers` was recorded with
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`framebuffer` not equal to
    dlink:VK_NULL_HANDLE, that `VkFramebuffer` must match the
    `VkFramebuffer` used in the current render pass instance
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), and [vkCmdNextSubpass](vkCmdNextSubpass.md) has not been
    called in the current render pass instance, the `contents` parameter
    of [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md) must have been
    `VK_SUBPASS_CONTENTS_SECONDARY_COMMAND_BUFFERS`
, or `VK_SUBPASS_CONTENTS_INLINE_AND_SECONDARY_COMMAND_BUFFERS_EXT`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), and [vkCmdNextSubpass](vkCmdNextSubpass.md) has been called
    in the current render pass instance, the `contents` parameter of the
    last call to [vkCmdNextSubpass](vkCmdNextSubpass.md) must have been
    `VK_SUBPASS_CONTENTS_SECONDARY_COMMAND_BUFFERS`
, or `VK_SUBPASS_CONTENTS_INLINE_AND_SECONDARY_COMMAND_BUFFERS_KHR`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), each element of `pCommandBuffers` must
    have been recorded with
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`subpass` set to the index of
    the subpass which the given command buffer will be executed in
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), the render passes specified in the
    `pBeginInfo`->pInheritanceInfo->renderPass members of the
    `vkBeginCommandBuffer` commands used to begin recording each element
    of `pCommandBuffers` must be
    [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-compatibility) with the current render pass
  * 
    If this command is called within a render pass instance that included
    [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md) in the `pNext` chain of
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), then each element of `pCommandBuffers`
    must have been recorded with
    [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md) in the
    `pNext` chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)
  * 
    If this command is called within a render pass instance that included
    [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md) in the `pNext` chain of
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), then each element of `pCommandBuffers`
    must have been recorded with
    [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md)::`transform`
    identical to [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md)::`transform`
  * 
    If this command is called within a render pass instance that included
    [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md) in the `pNext` chain of
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), then each element of `pCommandBuffers`
    must have been recorded with
    [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md)::`renderArea`
    identical to [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea`
  * 
    If `vkCmdExecuteCommands` is not being called within a render pass
    instance, each element of `pCommandBuffers` must not have been
    recorded with the `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
  * 
    If the [`inheritedQueries`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inheritedQueries) feature is
    not enabled, `commandBuffer` must not have any queries
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active)
  * 
    If `commandBuffer` has a `VK_QUERY_TYPE_OCCLUSION` query
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active), then each element of
    `pCommandBuffers` must have been recorded with
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`occlusionQueryEnable` set to
    `VK_TRUE`
  * 
    If `commandBuffer` has a `VK_QUERY_TYPE_OCCLUSION` query
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active), then each element of
    `pCommandBuffers` must have been recorded with
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`queryFlags` having all bits
    set that are set for the query
  * 
    If `commandBuffer` has a `VK_QUERY_TYPE_PIPELINE_STATISTICS`
    query [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active), then each element of
    `pCommandBuffers` must have been recorded with
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)::`pipelineStatistics` having
    all bits set that are set in the `VkQueryPool` the query uses
  * 
    Each element of `pCommandBuffers` must not begin any query types
    that are [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) in `commandBuffer`
  * 
    `commandBuffer` must not have any queries other than
    `VK_QUERY_TYPE_OCCLUSION` and
    `VK_QUERY_TYPE_PIPELINE_STATISTICS`
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active)
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    each element of `pCommandBuffers` must be a protected command
    buffer
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    each element of `pCommandBuffers` must be an unprotected command
    buffer
  * 
    This command must not be recorded when transform feedback is active
  * 
    If this command is called within a render pass instance and any recorded
    command in `commandBuffer` in the current subpass will write to an
    image subresource as an attachment, commands recorded in elements of
    `pCommandBuffers` must not read from the memory backing that image
    subresource in any other way
  * 
    If this command is called within a render pass instance and any recorded
    command in `commandBuffer` in the current subpass will read from an
    image subresource used as an attachment in any way other than as an
    attachment, commands recorded in elements of `pCommandBuffers` must
    not write to that image subresource as an attachment
  * 
    If this command is called within a render pass instance and any recorded
    command in a given element of `pCommandBuffers` will write to an
    image subresource as an attachment, commands recorded in elements of
    `pCommandBuffers` at a higher index must not read from the memory
    backing that image subresource in any other way
  * 
    If this command is called within a render pass instance and any recorded
    command in a given element of `pCommandBuffers` will read from an
    image subresource used as an attachment in any way other than as an
    attachment, commands recorded in elements of `pCommandBuffers` at a
    higher index must not write to that image subresource as an attachment
  * 
    If `pCommandBuffers` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), there must be no action or synchronization
    commands between that render pass instance and any render pass instance
    that resumes it
  * 
    If `pCommandBuffers` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), there must be no render pass instances between
    that render pass instance and any render pass instance that resumes it
  * 
    If the [`variableSampleLocations`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-variableSampleLocations)
    limit is not supported, and any element of `pCommandBuffers`
    contains any [suspended render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension),
    where a graphics pipeline has been bound, any pipelines bound in the
    render pass instance that resumes it, or any subsequent render pass
    instances that resume from that one and so on, must use the same sample
    locations
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), its [VkRenderingInfo](VkRenderingInfo.md)::`flags`
    parameter must have included
    `VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the render passes specified in the
    `pBeginInfo`->pInheritanceInfo->renderPass members of the
    `vkBeginCommandBuffer` commands used to begin recording each element
    of `pCommandBuffers` must be dlink:VK_NULL_HANDLE
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the `flags` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    [VkRenderingInfo](VkRenderingInfo.md)::`flags` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md), excluding
    `VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the `colorAttachmentCount` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), if the `imageView` member of an element
    of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the corresponding
    element of the `pColorAttachmentFormats` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    format used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), if the `imageView` member of an element
    of the [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is dlink:VK_NULL_HANDLE, the corresponding
    element of the `pColorAttachmentFormats` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), if the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of the
    `depthAttachmentFormat` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    format used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), if the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of the
    `stencilAttachmentFormat` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    format used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) was dlink:VK_NULL_HANDLE, the value of the
    `depthAttachmentFormat` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) was dlink:VK_NULL_HANDLE, the value of the
    `stencilAttachmentFormat` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and contains a custom resolve, then each
    element of `pCommandBuffers` must have been recorded with a
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) struct chained to its
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and does not contain a custom resolve, then
    each element of `pCommandBuffers` must not have been recorded with
    a [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) struct chained to its
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, then each element of
    `pCommandBuffers` must have been recorded with
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` as `VK_TRUE`
  * 
    If the current render pass instance was begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and contains a custom resolve, and
    [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not been recorded in the render
    pass instance, then each element of `pCommandBuffers` must have
    been recorded with
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` as
    `VK_FALSE`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) that contains a custom resolve, the
    `colorAttachmentCount` member of the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure included in the `pNext`
    chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to
    begin recording each element of `pCommandBuffers` must be equal to
    the [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) that contains a custom resolve, if the
    `resolveImageView` member of an element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the corresponding
    element of the `pColorAttachmentFormats` member of the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure included in the `pNext`
    chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to
    begin recording each element of `pCommandBuffers` must be equal to
    the format used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) that contains a custom resolve, if the
    `resolveImageView` member of an element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is dlink:VK_NULL_HANDLE, the corresponding
    element of the `pColorAttachmentFormats` member of the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure included in the `pNext`
    chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to
    begin recording each element of `pCommandBuffers` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), if the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of the
    `depthAttachmentFormat` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    format used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) that contains a custom resolve, if the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the
    value of the `stencilAttachmentFormat` member of the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure included in the `pNext`
    chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to
    begin recording each element of `pCommandBuffers` must be equal to
    the format used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) that contains a custom resolve and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) was dlink:VK_NULL_HANDLE, the
    value of the `depthAttachmentFormat` member of the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure included in the `pNext`
    chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to
    begin recording each element of `pCommandBuffers` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) that contains a custom resolve and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) was dlink:VK_NULL_HANDLE, the
    value of the `stencilAttachmentFormat` member of the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure included in the `pNext`
    chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to
    begin recording each element of `pCommandBuffers` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, and the `resolveImageView`
    member of an element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be equal to the sample count used to create that
    `resolveImageView`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->resolveImageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the
    value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be equal to the sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has been
    recorded in the render pass instance, and the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->resolveImageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the
    value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be equal to the sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the `viewMask` member of the
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    [VkRenderingInfo](VkRenderingInfo.md)::`viewMask` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the `pNext` chain of
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, if the `imageView`
    member of an element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the corresponding
    element of the `pColorAttachmentSamples` member of the
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the `pNext` chain of
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, if the
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of the
    `depthStencilAttachmentSamples` member of the
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the `pNext` chain of
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, if the
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of the
    `depthStencilAttachmentSamples` member of the
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure included in the
    `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), and the `pNext` chain of
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) does not include a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure,
[vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render pass instance, and
    if the `imageView` member of an element of the
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` parameter to
    [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be equal to the sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the `pNext` chain of
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) does not include a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure,
[vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render pass instance, and
    if the [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`->imageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the
    value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be equal to the sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) and the `pNext` chain of
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) does not include a
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure,
[vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md) has not yet been recorded in the render pass instance, and
    if the [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`->imageView
    parameter to [vkCmdBeginRendering](vkCmdBeginRendering.md) is not dlink:VK_NULL_HANDLE, the
    value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be equal to the sample count used to create that image view
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), with any color attachment using a resolve
    mode of `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    the `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) used to
    create each element of `pCommandBuffers` must include a
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure with an `externalFormat`
    matching that used to create the resolve attachment in the render pass
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md) with any color attachment using a resolve mode
    of `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, and the
    `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) does not
    include a [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` structure, the value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`rasterizationSamples`
    must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    `commandBuffer` must not be a [secondary command
    buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary)
    unless the [`nestedCommandBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBuffer)
    feature is enabled
  * 
    If the [`nestedCommandBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBuffer)
    feature is enabled, and `commandBuffer` is a [secondary
    command buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary), the [command buffer nesting level](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary) of each
    element of `pCommandBuffers` must be less than
    [`maxCommandBufferNestingLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxCommandBufferNestingLevel)
  * 
    If the [`nestedCommandBufferRendering`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBufferRendering) feature is not enabled, and
    `commandBuffer` is a [secondary command buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary),
    `commandBuffer` must not have been recorded with
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
  * 
    If the [`nestedCommandBufferSimultaneousUse`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBufferSimultaneousUse) feature is not enabled, and
    `commandBuffer` is a [secondary command buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary), each
    element of `pCommandBuffers` must not have been recorded with
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT`
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the color attachment mapping state specified
    by [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md) in the inheritance info of
    each element of `pCommandBuffers` and in the current state of
    `commandBuffer` must match
  * 
    If this command is called within a render pass instance begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md), the input attachment mapping state specified
    by [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md) in the inheritance info of
    each element of `pCommandBuffers` and in the current state of
    `commandBuffer` must match
  * 
    If this command is called within a render pass instance, the
    `memory` member of the [VkTileMemoryBindInfoQCOM](VkTileMemoryBindInfoQCOM.md) structure
    included in the `pNext` chain of
    [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)::`pInheritanceInfo` used to begin
    recording each element of `pCommandBuffers` must be equal to the
    active [bound tile memory object](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-bind-tile-memory) in
    `commandBuffer`
  * 
    If this command is being recorded within a render pass instance with
    [tile shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading) enabled, all elements of
    `pCommandBuffers` must have been recorded with
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` included in
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If the [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model)
    is enabled, all elements of `pCommandBuffers` must have been
    recorded with
    `VK_TILE_SHADING_RENDER_PASS_PER_TILE_EXECUTION_BIT_QCOM` included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If this command is being recorded within a render pass instance, the
    `tileApronSize` used to create the render pass instance must equal
    the [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`tileApronSize`
    used to record all elements of `pCommandBuffers`
  * 
    If any element of `pCommandBuffers` was recorded with
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` included in
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`, this command
    must be recorded in a render pass that has tile shading enabled
  * 
    If any element of `pCommandBuffers` was recorded with
    `VK_TILE_SHADING_RENDER_PASS_PER_TILE_EXECUTION_BIT_QCOM` included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`,
    [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) must
    be enabled
  * 
    If this command is not being recorded into a render pass instance, the
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`tileApronSize` that
    was recorded into all elements of `pCommandBuffers` must equal
    `(0,0)`
  * 
    If there is a sampler descriptor heap bound to `commandBuffer`, each
    element of `pCommandBuffers` must have been recorded with a value
    of
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pSamplerHeapBindInfo`
    that is either `NULL` or a pointer to a bind info that is identical to
    that set via the last call to [vkCmdBindSamplerHeapEXT](vkCmdBindSamplerHeapEXT.md)
  * 
    If there is a resource descriptor heap bound to `commandBuffer`,
    each element of `pCommandBuffers` must have been recorded with a
    value of
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pResourceHeapBindInfo`
    that is either `NULL` or a pointer to a bind info that is identical to
    that set via the last call to [vkCmdBindResourceHeapEXT](vkCmdBindResourceHeapEXT.md)
  * 
    If there is no sampler descriptor heap bound to `commandBuffer`,
    each element of `pCommandBuffers` must have been recorded with a
    value of
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pSamplerHeapBindInfo`
    set to `NULL`
  * 
    If there is no resource descriptor heap bound to `commandBuffer`,
    each element of `pCommandBuffers` must have been recorded with a
    value of
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pResourceHeapBindInfo`
    set to `NULL`
  * 
    `commandBuffer` must not have any shader instrumentation
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-instrumentation-active)

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pCommandBuffers` must be a valid pointer to an array of `commandBufferCount` valid [VkCommandBuffer](VkCommandBuffer.md) handles
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a video coding scope
*  `commandBufferCount` must be greater than `0`
*  Both of `commandBuffer`, and the elements of `pCommandBuffers` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Indirection
```

### Conditional Rendering
vkCmdExecuteCommands is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdExecuteCommands).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md), [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md), [VkTileMemoryBindInfoQCOM](VkTileMemoryBindInfoQCOM.md), [vkCmdBeginCustomResolveEXT](vkCmdBeginCustomResolveEXT.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBindResourceHeapEXT](vkCmdBindResourceHeapEXT.md), [vkCmdBindSamplerHeapEXT](vkCmdBindSamplerHeapEXT.md), [vkCmdNextSubpass](vkCmdNextSubpass.md).
