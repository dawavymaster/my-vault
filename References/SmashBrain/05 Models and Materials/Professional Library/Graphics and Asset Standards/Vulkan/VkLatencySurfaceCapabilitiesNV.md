---
title: "VkLatencySurfaceCapabilitiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkLatencySurfaceCapabilitiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLatencySurfaceCapabilitiesNV - Structure describing surface optimized presentation modes for use with low latency mode

## C Specification

The `VkLatencySurfaceCapabilitiesNV` structure is defined as:

```c
typedef struct VkLatencySurfaceCapabilitiesNV {
    VkStructureType      sType;
    const void*          pNext;
    uint32_t             presentModeCount;
    VkPresentModeKHR*    pPresentModes;
} VkLatencySurfaceCapabilitiesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentModeCount` is the number of presentation modes provided.
  * `pPresentModes` is a list of presentation modes optimized for use
    with low latency mode with `presentModeCount` entries.

## Description

If `pPresentModes` is `NULL`, then the number of present modes that are
optimized for use with low latency mode is returned in
`presentModeCount`.
Otherwise, `presentModeCount` must be set by the application to the
number of elements in the `pPresentModes` array, and on return is
overwritten with the number of values actually written to
`pPresentModes`.
If the value of `presentModeCount` is less than the number of optimized
present modes, at most `presentModeCount` values will be written to
`pPresentModes`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_LATENCY_SURFACE_CAPABILITIES_NV`
*  If `presentModeCount` is not `0`, and `pPresentModes` is not `NULL`, `pPresentModes` must be a valid pointer to an array of `presentModeCount` [VkPresentModeKHR](VkPresentModeKHR.md) values

### Structure Chaining
Extends the structure::
  * [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)

## See Also

reflink:VK_NV_low_latency2, [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLatencySurfaceCapabilitiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md).
