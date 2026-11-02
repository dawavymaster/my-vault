---
title: "vkCmdBindVertexBuffers"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindVertexBuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindVertexBuffers - Bind vertex buffers to a command buffer

## C Specification

To bind vertex buffers to a command buffer for use in subsequent drawing
commands, call:

```c
void vkCmdBindVertexBuffers(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstBinding,
    uint32_t                                    bindingCount,
    const VkBuffer*                             pBuffers,
    const VkDeviceSize*                         pOffsets);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `firstBinding` is the index of the first vertex input binding whose
    state is updated by the command.
  * `bindingCount` is the number of vertex input bindings whose state is
    updated by the command.
  * `pBuffers` is a pointer to an array of buffer handles.
  * `pOffsets` is a pointer to an array of buffer offsets.

## Description

The values taken from elements $i$ of `pBuffers` and `pOffsets`
replace the current state for the vertex input binding
$`firstBinding` {plus} i$, for $i$ in $[0,
`bindingCount`)$.
The vertex input binding is updated to start at the offset indicated by
`pOffsets`[i] from the start of the buffer `pBuffers`[i].
All vertex input attributes that use each of these bindings will use these
updated addresses in their address calculations for subsequent drawing
commands.
If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
elements of `pBuffers` can be dlink:VK_NULL_HANDLE, and can be used by
the vertex shader.
If a vertex input attribute is bound to a vertex input binding that is
dlink:VK_NULL_HANDLE, the values taken from memory are considered to be
zero, and missing G, B, or A components are
filled with $(0,0,1)$.

### Valid Usage
  * 
    `firstBinding` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    The sum of `firstBinding` and `bindingCount` must be less than
    or equal to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    All elements of `pOffsets` must be less than the size of the
    corresponding element in `pBuffers`
  * 
    All elements of `pBuffers` must have been created with the
    `VK_BUFFER_USAGE_VERTEX_BUFFER_BIT` flag
  * 
    Each element of `pBuffers` that is non-sparse must be bound
    completely and contiguously to a single `VkDeviceMemory` object
  * 
    If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, all elements of `pBuffers` must not be
    dlink:VK_NULL_HANDLE
  * 
    If an element of `pBuffers` is dlink:VK_NULL_HANDLE, then the
    corresponding element of `pOffsets` must be zero

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBuffers` must be a valid pointer to an array of `bindingCount` valid or dlink:VK_NULL_HANDLE `VkBuffer` handles
*  `pOffsets` must be a valid pointer to an array of `bindingCount` `VkDeviceSize` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `bindingCount` must be greater than `0`
*  Both of `commandBuffer`, and the elements of `pBuffers` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindVertexBuffers is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindVertexBuffers).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md).
