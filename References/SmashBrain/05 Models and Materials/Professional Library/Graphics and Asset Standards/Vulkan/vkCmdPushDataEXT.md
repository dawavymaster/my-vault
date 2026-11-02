---
title: "vkCmdPushDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# vkCmdPushDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdPushDataEXT - Update the values of push data

## C Specification

To update push data when using descriptor heaps, call:

```c
void vkCmdPushDataEXT(
    VkCommandBuffer                             commandBuffer,
    const VkPushDataInfoEXT*                    pPushDataInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which the push data update
    will be recorded.
  * `pPushDataInfo` is a pointer to a `VkPushDataInfoEXT` structure.

## Description

When `vkCmdPushDataEXT` is recorded, it
[immediately invalidates all non-heap
descriptor state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptorheaps-invalidate-sets).
Similarly, recording any non-heap descriptor state commands immediately
invalidates state set by this command.

All push data is available to all shaders using the existing
`PushConstant` {StorageClass}.

**NOTE**
Device addresses in push data are intended as the fast path for
shader-constant data that does not fit into push data directly.
These addresses can also be mapped to an existing buffer declaration in the
shader using [set and binding decorations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptorheaps-bindings),
which will be the preferred path for some implementations initially, though
such implementations are expected to lean less on this mechanism over time.

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pPushDataInfo` must be a valid pointer to a valid `VkPushDataInfoEXT` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdPushDataEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_descriptor_heap, [VkCommandBuffer](VkCommandBuffer.md), `VkPushDataInfoEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdPushDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md).
