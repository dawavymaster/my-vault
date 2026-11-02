---
title: "VkHdrVividDynamicMetadataHUAWEI"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkHdrVividDynamicMetadataHUAWEI

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkHdrVividDynamicMetadataHUAWEI - specify HDR Vivid dynamic metadata

## C Specification

When the [`hdrVivid`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-hdrVivid) feature is enabled, HDR Vivid
dynamic metadata can be set to control the reproduction of content by
including the `VkHdrVividDynamicMetadataHUAWEI` in the `pNext` chain
of [VkHdrMetadataEXT](VkHdrMetadataEXT.md).

The `VkHdrVividDynamicMetadataHUAWEI` structure is defined as:

```c
typedef struct VkHdrVividDynamicMetadataHUAWEI {
    VkStructureType    sType;
    const void*        pNext;
    size_t             dynamicMetadataSize;
    const void*        pDynamicMetadata;
} VkHdrVividDynamicMetadataHUAWEI;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `dynamicMetadataSize` is the size in bytes of the dynamic metadata.
  * `pDynamicMetadata` is a pointer to the dynamic metadata.

## Description

**NOTE**
The HDR Vivid metadata is intended to be used as defined in the T/UWA
005.1-2022 specification.
The validity and use of this data is outside the scope of Vulkan.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_HDR_VIVID_DYNAMIC_METADATA_HUAWEI`
*  `pDynamicMetadata` must be a valid pointer to an array of `dynamicMetadataSize` bytes
*  `dynamicMetadataSize` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkHdrMetadataEXT](VkHdrMetadataEXT.md)

## See Also

reflink:VK_HUAWEI_hdr_vivid, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkHdrVividDynamicMetadataHUAWEI).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkHdrMetadataEXT](VkHdrMetadataEXT.md), [VkStructureType](VkStructureType.md).
