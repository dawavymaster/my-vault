---
title: "VkHdrSmpteSt209450GOOGLE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkHdrSmpteSt209450GOOGLE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkHdrSmpteSt209450GOOGLE - specify SMPTE ST 2094-50 dynamic metadata

## C Specification

When the [`hdrSmpteSt209450`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-hdrSmpteSt209450) feature is
enabled and
[VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE](VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE.md)::`hdrSmpteSt209450Supported`
is `VK_TRUE` for the swapchain's surface, SMPTE ST 2094-50 dynamic
metadata can be set to control the reproduction of content by including the
`VkHdrSmpteSt209450GOOGLE` structure in the `pNext` chain of
[VkHdrMetadataEXT](VkHdrMetadataEXT.md).

The `VkHdrSmpteSt209450GOOGLE` structure is defined as:

```c
typedef struct VkHdrSmpteSt209450GOOGLE {
    VkStructureType                            sType;
    const void*                                pNext;
    size_t                                     metadataSize;
    const void*                                pMetadata;
    VkHdrSmpteSt209450PowerPreferenceGOOGLE    powerPreference;
} VkHdrSmpteSt209450GOOGLE;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `metadataSize` is the size in bytes of the buffer pointed to by
    `pMetadata`.
  * `pMetadata` is a pointer to a buffer containing the
    `smpte_st_2094_50_application_info`() bitstream, as defined in Annex
    C.2.1 of SMPTE ST 2094-50.
    This data is copied during the call to [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md), and
    the buffer may be modified or freed after the call.
    No validation is performed on the contents of this buffer.
  * `powerPreference` is a `VkHdrSmpteSt209450PowerPreferenceGOOGLE`
    value allowing an application to suggest a trade-off between color
    accuracy and power consumption.

## Description

**NOTE**
The SMPTE ST 2094-50 metadata is intended to be used as defined in the SMPTE
ST 2094-50 specification.
The validity and use of this data is outside the scope of Vulkan.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_HDR_SMPTE_ST_209450_GOOGLE`
*  `pMetadata` must be a valid pointer to an array of `metadataSize` bytes
*  `powerPreference` must be a valid `VkHdrSmpteSt209450PowerPreferenceGOOGLE` value
*  `metadataSize` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkHdrMetadataEXT](VkHdrMetadataEXT.md)

## See Also

reflink:VK_GOOGLE_hdr_smpte_st_209450_metadata, `VkHdrSmpteSt209450PowerPreferenceGOOGLE`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkHdrSmpteSt209450GOOGLE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkHdrMetadataEXT](VkHdrMetadataEXT.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE](VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE.md), [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md).
