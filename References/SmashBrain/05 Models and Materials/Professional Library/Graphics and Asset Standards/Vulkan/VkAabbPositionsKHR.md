---
title: "VkAabbPositionsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAabbPositionsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAabbPositionsKHR - Structure specifying two opposing corners of an axis-aligned bounding box

## C Specification

The `VkAabbPositionsKHR` structure is defined as:

```c
typedef struct VkAabbPositionsKHR {
    float    minX;
    float    minY;
    float    minZ;
    float    maxX;
    float    maxY;
    float    maxZ;
} VkAabbPositionsKHR;
```

```c
typedef VkAabbPositionsKHR VkAabbPositionsNV;

```

## Members

  * `minX` is the x position of one opposing corner of a bounding box.
  * `minY` is the y position of one opposing corner of a bounding box.
  * `minZ` is the z position of one opposing corner of a bounding box.
  * `maxX` is the x position of the other opposing corner of a bounding
    box.
  * `maxY` is the y position of the other opposing corner of a bounding
    box.
  * `maxZ` is the z position of the other opposing corner of a bounding
    box.

## Description

### Valid Usage
  * 
    `minX` must be less than or equal to `maxX`
  * 
    `minY` must be less than or equal to `maxY`
  * 
    `minZ` must be less than or equal to `maxZ`

## See Also

reflink:VK_KHR_acceleration_structure, reflink:VK_NV_ray_tracing

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAabbPositionsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
