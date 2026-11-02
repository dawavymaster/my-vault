---
title: "vkCmdSetConservativeRasterizationModeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetConservativeRasterizationModeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetConservativeRasterizationModeEXT - Specify the conservative rasterization mode dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the
`conservativeRasterizationMode`, call:

```c
void vkCmdSetConservativeRasterizationModeEXT(
    VkCommandBuffer                             commandBuffer,
    VkConservativeRasterizationModeEXT          conservativeRasterizationMode);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `conservativeRasterizationMode` specifies the
    `conservativeRasterizationMode` state.

## Description

This command sets the `conservativeRasterizationMode` state for
subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_CONSERVATIVE_RASTERIZATION_MODE_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md)::`conservativeRasterizationMode`
value used to create the currently active pipeline.

### Valid Usage

  * 
    At least one of the following must be true:
    * The `extendedDynamicState3ConservativeRasterizationMode` feature is
     enabled
    * The `shaderObject` feature is enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `conservativeRasterizationMode` must be a valid `VkConservativeRasterizationModeEXT` value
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
vkCmdSetConservativeRasterizationModeEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_conservative_rasterization, reflink:VK_EXT_extended_dynamic_state3, reflink:VK_EXT_shader_object, [VkCommandBuffer](VkCommandBuffer.md), `VkConservativeRasterizationModeEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetConservativeRasterizationModeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md).
