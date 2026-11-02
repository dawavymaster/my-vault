---
title: "VkViewport"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# VkViewport

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkViewport - Structure specifying a viewport

## C Specification

The `VkViewport` structure is defined as:

```c
typedef struct VkViewport {
    float    x;
    float    y;
    float    width;
    float    height;
    float    minDepth;
    float    maxDepth;
} VkViewport;
```

## Members

  * `x` and `y` are the viewport's upper left corner $(x,y)$.
  * `width` and `height` are the viewport's width and height,
    respectively.
  * `minDepth` and `maxDepth` are the depth range for the viewport.

## Description

**NOTE**
Despite their names, `minDepth` can be less than, equal to, or greater
than `maxDepth`.

The framebuffer depth coordinate $`z`~f~$ may be represented using
either a fixed-point or floating-point representation.
However, a floating-point representation must be used if the depth/stencil
attachment has a floating-point depth component.
If an $m$-bit fixed-point representation is used, we assume that it
represents each value $\frac{k}{2^m - 1}$, where $k {elem} {
0, 1, ..., 2^m^-1 }$, as $k$ (e.g. 1.0 is represented in binary as a
string of all ones).

The viewport parameters shown in the above equations are found from these
values as

  {empty}:: $o~x~ = `x` {plus} `width` / 2$
  {empty}:: $o~y~ = `y` {plus} `height` / 2$
  {empty}:: $o~z~ = `minDepth`$
            (or $(`maxDepth` + `minDepth`) / 2$ if
            `VkPipelineViewportDepthClipControlCreateInfoEXT`::`negativeOneToOne`
            is `VK_TRUE`)
  {empty}:: $p~x~ = `width`$
  {empty}:: $p~y~ = `height`$
  {empty}:: $p~z~ = `maxDepth` - `minDepth`$
            (or $(`maxDepth` - `minDepth`) / 2$ if
            `VkPipelineViewportDepthClipControlCreateInfoEXT`::`negativeOneToOne`
            is `VK_TRUE`)

If a render pass transform is enabled, the values $(p~x~,p~y~)$ and
$(o~x~, o~y~)$ defining the viewport are transformed as described in
[render pass transform](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-renderpass-transform) before
participating in the viewport transform.

The application can specify a negative term for `height`, which has the
effect of negating the y coordinate in clip space before performing the
transform.
When using a negative `height`, the application should also adjust the
`y` value to point to the lower left corner of the viewport instead of
the upper left corner.
Using the negative `height` allows the application to avoid having to
negate the y component of the `Position` output from the last
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization).

The width and height of the [implementation-dependent maximum viewport dimensions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxViewportDimensions) must be greater than
or equal to the width and height of the largest image which can be created
and attached to a framebuffer.

The floating-point viewport bounds are represented with an
[implementation-dependent precision](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-viewportSubPixelBits).

### Valid Usage
  * 
    `width` must be greater than `0.0`
  * 
    `width` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewportDimensions`[0]
  * 
    If the `VK_KHR_maintenance1` extension is not enabled, the
    `VK_AMD_negative_viewport_height` extension is not enabled, and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1, `height` must be greater than `0.0`
  * 
    The absolute value of `height` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewportDimensions`[1]
  * 
    `x` must be greater than or equal to `viewportBoundsRange`[0]
  * 
    $(`x` {plus} `width`)$ must be less than or equal to
    `viewportBoundsRange`[1]
  * 
    `y` must be greater than or equal to `viewportBoundsRange`[0]
  * 
    `y` must be less than or equal to `viewportBoundsRange`[1]
  * 
    $(`y` {plus} `height`)$ must be greater than or equal to
    `viewportBoundsRange`[0]
  * 
    $(`y` {plus} `height`)$ must be less than or equal to
    `viewportBoundsRange`[1]
  * 
    If the ``VK_EXT_depth_range_unrestricted`` extension is not
    enabled,
    `minDepth` must be between `0.0` and `1.0`, inclusive
  * 
    If the ``VK_EXT_depth_range_unrestricted`` extension is not
    enabled,
    `maxDepth` must be between `0.0` and `1.0`, inclusive

## See Also

reflink:VK_VERSION_1_0, [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [vkCmdSetViewport](vkCmdSetViewport.md), [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md), [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkViewport).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [vkCmdSetViewport](vkCmdSetViewport.md), [vkCmdSetViewportWithCount](vkCmdSetViewportWithCount.md).
