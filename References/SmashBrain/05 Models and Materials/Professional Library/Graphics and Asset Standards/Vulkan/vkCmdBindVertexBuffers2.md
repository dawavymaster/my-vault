---
title: "vkCmdBindVertexBuffers2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindVertexBuffers2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdBindVertexBuffers2 - Bind vertex buffers to a command buffer and dynamically set strides

## C Specification

To bind vertex buffers, along with their sizes and strides, to a command
buffer for use in subsequent drawing commands, call:

```c
void vkCmdBindVertexBuffers2(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstBinding,
    uint32_t                                    bindingCount,
    const VkBuffer*                             pBuffers,
    const VkDeviceSize*                         pOffsets,
    const VkDeviceSize*                         pSizes,
    const VkDeviceSize*                         pStrides);
```

```c
void vkCmdBindVertexBuffers2EXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstBinding,
    uint32_t                                    bindingCount,
    const VkBuffer*                             pBuffers,
    const VkDeviceSize*                         pOffsets,
    const VkDeviceSize*                         pSizes,
    const VkDeviceSize*                         pStrides);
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
  * `pSizes` is `NULL` or a pointer to an array of the size in bytes of
    vertex data bound from `pBuffers`.
  * `pStrides` is `NULL` or a pointer to an array of buffer strides.

## Description

The values taken from elements $i$ of `pBuffers` and `pOffsets`
replace the current state for the vertex input binding
$`firstBinding` {plus} i$, for $i$ in $[0,
`bindingCount`)$.
The vertex input binding is updated to start at the offset indicated by
`pOffsets`[i] from the start of the buffer `pBuffers`[i].
If `pSizes` is not `NULL` then `pSizes`[i] specifies the bound size
of the vertex buffer starting from the corresponding elements of
`pBuffers`[i] plus `pOffsets`[i].
If `pSizes`[i] is `VK_WHOLE_SIZE` then the bound size is from
`pBuffers`[i] plus `pOffsets`[i] to the end of the buffer
`pBuffers`[i].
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

This command also [dynamically sets](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the byte
strides between consecutive elements within buffer `pBuffers`[i] to the
corresponding `pStrides`[i] value
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, strides are specified by the
`VkVertexInputBindingDescription`::`stride` values used to create
the currently active pipeline.

If
drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects)
or if
the bound pipeline state object was also created with the
`VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled
then [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) can be used instead of
`vkCmdBindVertexBuffers2` to set the stride.

**NOTE**
Unlike the static state to set the same, `pStrides` must be between 0
and the maximum extent of the attributes in the binding.
[vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) does not have this restriction so can be used
if other stride values are desired.

### Valid Usage

  * 
    At least one of the following must be true:
    * the `extendedDynamicState`
     feature is enabled
    * the `shaderObject` feature is enabled
    * the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
     the `VkInstance` parent of `commandBuffer` is greater than or
     equal to Version 1.3
  * 
    `firstBinding` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    The sum of `firstBinding` and `bindingCount` must be less than
    or equal to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    If `pSizes` is not `NULL`, all elements of `pOffsets` must be
    less than the size of the corresponding element in `pBuffers`
  * 
    If `pSizes` is not `NULL`, all elements of `pOffsets` plus
    `pSizes`
    , where `pSizes` is not `VK_WHOLE_SIZE`,
    must be less than or equal to the size of the corresponding element in
    `pBuffers`
  * 
    All elements of `pBuffers` must have been created with the
    `VK_BUFFER_USAGE_VERTEX_BUFFER_BIT` usage flag set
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
  * 
    If `pStrides` is not `NULL` each element of `pStrides` must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindingStride`
  * 
    If `pStrides` is not `NULL` each element of `pStrides` must be
    either 0 or greater than or equal to the maximum extent of all vertex
    input attributes fetched from the corresponding binding, where the
    extent is calculated as the
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`offset` plus
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format` size

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBuffers` must be a valid pointer to an array of `bindingCount` valid or dlink:VK_NULL_HANDLE `VkBuffer` handles
*  `pOffsets` must be a valid pointer to an array of `bindingCount` `VkDeviceSize` values
*  If `pSizes` is not `NULL`, `pSizes` must be a valid pointer to an array of `bindingCount` `VkDeviceSize` values
*  If `pStrides` is not `NULL`, `pStrides` must be a valid pointer to an array of `bindingCount` `VkDeviceSize` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  If any of `pSizes`, or `pStrides` are not `NULL`, `bindingCount` must be greater than `0`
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
vkCmdBindVertexBuffers2 is not affected by conditional rendering

## See Also

reflink:VK_EXT_extended_dynamic_state, reflink:VK_EXT_shader_object, reflink:VK_VERSION_1_3, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindVertexBuffers2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md), [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md).
