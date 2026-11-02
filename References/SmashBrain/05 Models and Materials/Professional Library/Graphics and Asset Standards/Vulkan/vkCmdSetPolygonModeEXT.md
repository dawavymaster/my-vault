---
title: "vkCmdSetPolygonModeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetPolygonModeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetPolygonModeEXT - Specify polygon mode dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the polygon mode, call:

```c
void vkCmdSetPolygonModeEXT(
    VkCommandBuffer                             commandBuffer,
    VkPolygonMode                               polygonMode);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `polygonMode` specifies polygon mode.

## Description

This command sets the polygon mode for subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_POLYGON_MODE_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`polygonMode` value used
to create the currently active pipeline.

### Valid Usage

  * 
    At least one of the following must be true:
    * The `extendedDynamicState3PolygonMode` feature is
     enabled
    * The `shaderObject` feature is enabled
  * 
    If the [`fillModeNonSolid`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fillModeNonSolid) feature is
    not enabled, `polygonMode` must be `VK_POLYGON_MODE_FILL`
or `VK_POLYGON_MODE_FILL_RECTANGLE_NV`
  * 
    If the ``VK_NV_fill_rectangle`` extension is not enabled,
    `polygonMode` must not be `VK_POLYGON_MODE_FILL_RECTANGLE_NV`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `polygonMode` must be a valid [VkPolygonMode](VkPolygonMode.md) value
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
vkCmdSetPolygonModeEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_extended_dynamic_state3, reflink:VK_EXT_shader_object, [VkCommandBuffer](VkCommandBuffer.md), [VkPolygonMode](VkPolygonMode.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetPolygonModeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkPolygonMode](VkPolygonMode.md).
