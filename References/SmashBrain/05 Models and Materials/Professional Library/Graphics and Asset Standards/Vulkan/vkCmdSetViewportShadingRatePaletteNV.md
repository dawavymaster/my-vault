---
title: "vkCmdSetViewportShadingRatePaletteNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetViewportShadingRatePaletteNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetViewportShadingRatePaletteNV - Set shading rate image palettes dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the per-viewport shading
rate image palettes, call:

```c
void vkCmdSetViewportShadingRatePaletteNV(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstViewport,
    uint32_t                                    viewportCount,
    const VkShadingRatePaletteNV*               pShadingRatePalettes);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `firstViewport` is the index of the first viewport whose shading
    rate palette is updated by the command.
  * `viewportCount` is the number of viewports whose shading rate
    palettes are updated by the command.
  * `pShadingRatePalettes` is a pointer to an array of
    `VkShadingRatePaletteNV` structures defining the palette for each
    viewport.

## Description

This command sets the per-viewport shading rate image palettes for
subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_VIEWPORT_SHADING_RATE_PALETTE_NV` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md)::`pShadingRatePalettes`
values used to create the currently active pipeline.

### Valid Usage
  * 
    The [`shadingRateImage`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shadingRateImage) feature must
    be enabled
  * 
    The sum of `firstViewport` and `viewportCount` must be between
    `1` and [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports`, inclusive
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `firstViewport` must be `0`
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `viewportCount` must be `1`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pShadingRatePalettes` must be a valid pointer to an array of `viewportCount` valid `VkShadingRatePaletteNV` structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `viewportCount` must be greater than `0`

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
vkCmdSetViewportShadingRatePaletteNV is not affected by conditional rendering

## See Also

reflink:VK_NV_shading_rate_image, [VkCommandBuffer](VkCommandBuffer.md), `VkShadingRatePaletteNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetViewportShadingRatePaletteNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md).
