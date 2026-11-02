---
title: "VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE - Structure describing SMPTE ST 2094-50 dynamic metadata capabilities of a surface

## C Specification

The `VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE` structure is defined
as:

```c
typedef struct VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           hdrSmpteSt209450Supported;
} VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `hdrSmpteSt209450Supported` is a boolean describing whether the
    surface is able to support SMPTE ST 2094-50 dynamic metadata.

## Description

This structure can be included in the `pNext` chain of
[VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md) to determine support for SMPTE ST 2094-50
dynamic metadata on a surface.
If `hdrSmpteSt209450Supported` is `VK_FALSE`, it indicates that
attaching SMPTE ST 2094-50 dynamic metadata is not possible for this
surface.

Applications must not attempt to include [VkHdrSmpteSt209450GOOGLE](VkHdrSmpteSt209450GOOGLE.md) in
the `pNext` chain of a [VkHdrMetadataEXT](VkHdrMetadataEXT.md) for a swapchain created
for a surface if `hdrSmpteSt209450Supported` is `VK_FALSE`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_HDR_SMPTE_ST_209450_GOOGLE`

### Structure Chaining
Extends the structure::
  * [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)

## See Also

reflink:VK_GOOGLE_hdr_smpte_st_209450_metadata, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkHdrMetadataEXT](VkHdrMetadataEXT.md), [VkHdrSmpteSt209450GOOGLE](VkHdrSmpteSt209450GOOGLE.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md).
