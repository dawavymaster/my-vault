---
title: "vkCmdBindVertexBuffers3KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindVertexBuffers3KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindVertexBuffers3KHR - Bind strided address ranges as vertex buffers to a command buffer and dynamically set strides

## C Specification

To bind strided address ranges as vertex buffers to a command buffer for use
in subsequent drawing commands, call:

```c
void vkCmdBindVertexBuffers3KHR(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstBinding,
    uint32_t                                    bindingCount,
    const VkBindVertexBuffer3InfoKHR*           pBindingInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `firstBinding` is the index of the first vertex input binding whose
    state is updated by the command.
  * `bindingCount` is the number of vertex input bindings whose state is
    updated by the command.
  * `pInfos` is a pointer to an array of
    [VkBindVertexBuffer3InfoKHR](VkBindVertexBuffer3InfoKHR.md) structures defining address ranges to
    bind as vertex buffers.

## Description

The values taken from the address ranges defined by elements $i$ of
`pInfos` replace the current state for the vertex input binding
$`firstBinding` {plus} i$, for $i$ in $[0,
`bindingCount`)$.
The vertex input binding is updated to the range of memory indicated by
`pInfos`[i].
All vertex input attributes that use each of these bindings will use these
updated addresses in their address calculations for subsequent drawing
commands.
If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
elements of `pInfos` can have a `addressRange`.size and
`addressRange`.address of 0.
If a vertex input attribute is bound to a vertex input binding with a
`size` and `address` of 0, the values taken from memory are
considered to be zero, and missing G, B, or A components are
filled with $(0,0,1)$.

This command also [dynamically sets](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the byte
strides between consecutive elements within the strided range defined by
`pInfos`[i] to the value of `pInfos`[i].addressRange.stride
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, strides are specified by the
VkVertexInputBindingDescription::stride values used to create the currently
active pipeline.

If
drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects)
or if
the bound pipeline state object was also created with the
`VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
then [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) can be used instead of
`vkCmdBindVertexBuffers3KHR` to set the stride.

**NOTE**
Unlike the static state to set the same, `stride` for each address range
must be between 0 and the maximum extent of the attributes in the binding.
[vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) does not have this restriction so can be used
if other stride values are desired.

### Valid Usage
  * 
    `firstBinding` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    The sum of `firstBinding` and `bindingCount` must be less than
    or equal to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    The `addressRange`.stride of all elements of `pInfos` must be
    either 0 or greater than or equal to the maximum extent of all vertex
    input attributes fetched from the corresponding binding, where the
    extent is calculated as the
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`offset` plus
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format` size

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBindingInfos` must be a valid pointer to an array of `bindingCount` valid [VkBindVertexBuffer3InfoKHR](VkBindVertexBuffer3InfoKHR.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `bindingCount` must be greater than `0`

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
vkCmdBindVertexBuffers3KHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_device_address_commands, [VkBindVertexBuffer3InfoKHR](VkBindVertexBuffer3InfoKHR.md), [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindVertexBuffers3KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindVertexBuffer3InfoKHR](VkBindVertexBuffer3InfoKHR.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md), [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md).
