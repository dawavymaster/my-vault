---
title: "vkCmdBeginCustomResolveEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginCustomResolveEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBeginCustomResolveEXT - Begins a shader resolve operation

## C Specification

To begin resolving attachments using render pass draws, call:

```c
void vkCmdBeginCustomResolveEXT(
    VkCommandBuffer                             commandBuffer,
    const VkBeginCustomResolveInfoEXT*          pBeginCustomResolveInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pBeginCustomResolveInfo` is an optional struct with which to extend
    functionality.

## Description

Following this call, any `resolveImageView` with `resolveMode` set
to `VK_RESOLVE_MODE_CUSTOM_BIT_EXT` will be written by outputs which
would otherwise have written to the `imageView` image until the end of
the current render pass instance.

Following this call, the fragment area may be reduced to $(1,1)$ if a
fragment density map is attached.
If this occurs, reads of input attachments mapped to a color, depth, or
stencil attachment return the value for the original larger fragment
containing the smaller fragment.
Reads of input attachments not mapped to a color, depth, or stencil
attachment use the new fragment area.

**NOTE**
Because the content of any depth/stencil resolve attachment as well as any
color resolve attachment is undefined: at the beginning of a resolve
operation, any depth testing, stencil testing, or blending operation which
sources these undefined: values also has undefined: result value.

During a custom resolve pass, multiple fragment invocations writing to the
same (x, y, layer,
view,
sample) coordinate, i.e. overdraw, will produce undefined: behavior.

**NOTE**
Implementations are allowed to implement custom resolve attachment writes
through other mechanisms than framebuffer attachment writes, which would
normally obey rules of rasterization order.

### Valid Usage
  * 
    The current render pass instance must have been started or resumed by
    [vkCmdBeginRendering](vkCmdBeginRendering.md) in this `commandBuffer`
  * 
    `vkCmdBeginCustomResolveEXT` must not have already been recorded in
    the current render pass instance
  * 
    The current render pass instance must have specified
    `VK_RENDERING_CUSTOM_RESOLVE_BIT_EXT`
  * 
    The current render pass instance must not have specified
    `VK_RENDERING_SUSPENDING_BIT`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `pBeginCustomResolveInfo` is not `NULL`, `pBeginCustomResolveInfo` must be a valid pointer to a valid `VkBeginCustomResolveInfoEXT` structure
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
Secondary|Inside|Outside|VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdBeginCustomResolveEXT is affected by conditional rendering

## See Also

reflink:VK_EXT_custom_resolve, reflink:VK_KHR_dynamic_rendering, reflink:VK_VERSION_1_3, `VkBeginCustomResolveInfoEXT`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginCustomResolveEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [vkCmdBeginRendering](vkCmdBeginRendering.md).
