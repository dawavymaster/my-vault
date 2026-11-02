---
title: "vkCmdSetVertexInputEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetVertexInputEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetVertexInputEXT - Set the vertex input state dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the vertex input attribute
and vertex input binding descriptions, call:

```c
void vkCmdSetVertexInputEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    vertexBindingDescriptionCount,
    const VkVertexInputBindingDescription2EXT*  pVertexBindingDescriptions,
    uint32_t                                    vertexAttributeDescriptionCount,
    const VkVertexInputAttributeDescription2EXT* pVertexAttributeDescriptions);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `vertexBindingDescriptionCount` is the number of vertex binding
    descriptions provided in `pVertexBindingDescriptions`.
  * `pVertexBindingDescriptions` is a pointer to an array of
    [VkVertexInputBindingDescription2EXT](VkVertexInputBindingDescription2EXT.md) structures.
  * `vertexAttributeDescriptionCount` is the number of vertex attribute
    descriptions provided in `pVertexAttributeDescriptions`.
  * `pVertexAttributeDescriptions` is a pointer to an array of
    [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md) structures.

## Description

This command sets the vertex input attribute and vertex input binding
descriptions state for subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pVertexInputState` values used to
create the currently active pipeline.

If
drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects),
or if
the bound pipeline state object was also created with the
`VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE` dynamic state enabled,
then [vkCmdBindVertexBuffers2](vkCmdBindVertexBuffers2.md) can be used instead of
`vkCmdSetVertexInputEXT` to dynamically set the stride.

The vertex attribute description for any location in the range
$[0,[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputAttributes`)$ not
specified in the `pVertexAttributeDescriptions` array becomes
undefined:.

### Valid Usage
  * 
    Either the [`vertexInputDynamicState`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexInputDynamicState) feature or the [`shaderObject`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderObject) feature or both must be enabled
  * 
    `vertexBindingDescriptionCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    `vertexAttributeDescriptionCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputAttributes`
  * 
    For every `binding` specified by each element of
    `pVertexAttributeDescriptions`, a
    [VkVertexInputBindingDescription2EXT](VkVertexInputBindingDescription2EXT.md) must exist in
    `pVertexBindingDescriptions` with the same value of `binding`
  * 
    All elements of `pVertexBindingDescriptions` must describe distinct
    binding numbers
  * 
    All elements of `pVertexAttributeDescriptions` must describe
    distinct attribute locations

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `vertexBindingDescriptionCount` is not `0`, `pVertexBindingDescriptions` must be a valid pointer to an array of `vertexBindingDescriptionCount` valid [VkVertexInputBindingDescription2EXT](VkVertexInputBindingDescription2EXT.md) structures
*  If `vertexAttributeDescriptionCount` is not `0`, `pVertexAttributeDescriptions` must be a valid pointer to an array of `vertexAttributeDescriptionCount` valid [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope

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
vkCmdSetVertexInputEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_shader_object, reflink:VK_EXT_vertex_input_dynamic_state, [VkCommandBuffer](VkCommandBuffer.md), [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md), [VkVertexInputBindingDescription2EXT](VkVertexInputBindingDescription2EXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetVertexInputEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md), [VkVertexInputBindingDescription2EXT](VkVertexInputBindingDescription2EXT.md), [vkCmdBindVertexBuffers2](vkCmdBindVertexBuffers2.md).
