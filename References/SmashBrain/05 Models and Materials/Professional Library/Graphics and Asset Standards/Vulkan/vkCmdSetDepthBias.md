---
title: "vkCmdSetDepthBias"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetDepthBias

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetDepthBias - Set depth bias factors and clamp dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the depth bias parameters,
call:

```c
void vkCmdSetDepthBias(
    VkCommandBuffer                             commandBuffer,
    float                                       depthBiasConstantFactor,
    float                                       depthBiasClamp,
    float                                       depthBiasSlopeFactor);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `depthBiasConstantFactor` is a scalar factor controlling the
    constant depth value added to each fragment.
  * `depthBiasClamp` is the maximum (or minimum) depth bias of a
    fragment.
  * `depthBiasSlopeFactor` is a scalar factor applied to a fragment's
    slope in depth bias calculations.

## Description

This command sets the depth bias parameters for subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with `VK_DYNAMIC_STATE_DEPTH_BIAS`
set in [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the corresponding
[VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`depthBiasConstantFactor`,
`depthBiasClamp`, and `depthBiasSlopeFactor` values used to create
the currently active pipeline.

Calling this function is equivalent to calling `vkCmdSetDepthBias2EXT`
without a `VkDepthBiasRepresentationInfoEXT` structure in the
`pNext` chain of [VkDepthBiasInfoEXT](VkDepthBiasInfoEXT.md).

### Valid Usage
  * 
    If the [`depthBiasClamp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-depthBiasClamp) feature is not
    enabled, `depthBiasClamp` must be `0.0`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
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
vkCmdSetDepthBias is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetDepthBias).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDepthBiasInfoEXT](VkDepthBiasInfoEXT.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md).
