---
title: "vkCmdEndRendering2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdEndRendering2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdEndRendering2KHR - End a dynamic render pass instance

## C Specification

To end a render pass instance, call:

```c
void vkCmdEndRendering2KHR(
    VkCommandBuffer                             commandBuffer,
    const VkRenderingEndInfoKHR*                pRenderingEndInfo);
```

```c
void vkCmdEndRendering2EXT(
    VkCommandBuffer                             commandBuffer,
    const VkRenderingEndInfoKHR*                pRenderingEndInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pRenderingEndInfo` is `NULL` or a pointer to a
    `VkRenderingEndInfoKHR` structure containing information about how
    the render pass will be ended.

## Description

If the value of `pRenderingInfo`->flags used to begin this render pass
instance included `VK_RENDERING_SUSPENDING_BIT`, then this render pass
is suspended and will be resumed later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

**NOTE**
There is no implicit ordering between separate render passes, even in the
same command buffer, and even when the attachments match.
Some applications rely on the continuation of
rasterization order between multiple render passes with
attachments defined in the same way, in order to perform non-rendering
operations (such as copies or compute operations) between draw calls, but
this has never been required by the specification.
There is also no explicit barrier currently in the API that provides the
guarantee that applications rely on without additional performance
penalties.

New applications should avoid relying on this ordering until an appropriate
barrier is added to the API.

Implementations where applications are performing this splitting are
encouraged to continue supporting this guarantee until a suitable barrier is
added to the API.

Existing applications relying on this ordering should expect that it will
continue working on platforms where it currently does.
Once a new extension adds support for a new barrier, developers are
encouraged to adapt their applications to use this when available.

### Valid Usage
  * 
    The current render pass instance must have been begun with
    [vkCmdBeginRendering](vkCmdBeginRendering.md)
  * 
    The current render pass instance must have been begun in
    `commandBuffer`
  * 
    This command must not be recorded when transform feedback is active
  * 
    If [vkCmdBeginQuery](vkCmdBeginQuery.md)* was called within the render pass, the
    corresponding [vkCmdEndQuery](vkCmdEndQuery.md)* must have been called subsequently
    within the same subpass

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `pRenderingEndInfo` is not `NULL`, `pRenderingEndInfo` must be a valid pointer to a valid `VkRenderingEndInfoKHR` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Inside|Outside|VK_QUEUE_GRAPHICS_BIT|Action + 
State
```

### Conditional Rendering
vkCmdEndRendering2KHR is not affected by conditional rendering

## See Also

reflink:VK_EXT_fragment_density_map_offset, reflink:VK_KHR_maintenance10, [VkCommandBuffer](VkCommandBuffer.md), `VkRenderingEndInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdEndRendering2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdEndQuery](vkCmdEndQuery.md).
