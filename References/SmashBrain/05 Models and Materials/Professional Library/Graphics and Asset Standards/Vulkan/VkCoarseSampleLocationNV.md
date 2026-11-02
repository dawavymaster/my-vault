---
title: "VkCoarseSampleLocationNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkCoarseSampleLocationNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCoarseSampleLocationNV - Structure specifying parameters controlling shading rate image usage

## C Specification

The `VkCoarseSampleLocationNV` structure identifies a specific pixel and
[sample index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling-coverage-mask) for one of the
coverage samples in a fragment that is larger than one pixel.
This structure is defined as:

```c
typedef struct VkCoarseSampleLocationNV {
    uint32_t    pixelX;
    uint32_t    pixelY;
    uint32_t    sample;
} VkCoarseSampleLocationNV;
```

## Members

  * `pixelX` is added to the x coordinate of the upper-leftmost pixel of
    each fragment to identify the pixel containing the coverage sample.
  * `pixelY` is added to the y coordinate of the upper-leftmost pixel of
    each fragment to identify the pixel containing the coverage sample.
  * `sample` is the number of the coverage sample in the pixel
    identified by `pixelX` and `pixelY`.

## Description

### Valid Usage
  * 
    `pixelX` must be less than the width (in pixels) of the fragment
  * 
    `pixelY` must be less than the height (in pixels) of the fragment
  * 
    `sample` must be less than the number of coverage samples in each
    pixel belonging to the fragment

## See Also

reflink:VK_NV_shading_rate_image, [VkCoarseSampleOrderCustomNV](VkCoarseSampleOrderCustomNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCoarseSampleLocationNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCoarseSampleOrderCustomNV](VkCoarseSampleOrderCustomNV.md).
