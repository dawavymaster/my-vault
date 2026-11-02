---
title: "VkHdrMetadataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkHdrMetadataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkHdrMetadataEXT - Specify HDR metadata

## C Specification

The `VkHdrMetadataEXT` structure is defined as:

```c
typedef struct VkHdrMetadataEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkXYColorEXT       displayPrimaryRed;
    VkXYColorEXT       displayPrimaryGreen;
    VkXYColorEXT       displayPrimaryBlue;
    VkXYColorEXT       whitePoint;
    float              maxLuminance;
    float              minLuminance;
    float              maxContentLightLevel;
    float              maxFrameAverageLightLevel;
} VkHdrMetadataEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `displayPrimaryRed` is a `VkXYColorEXT` structure specifying the
    red primary of the display used to optimize the content.
  * `displayPrimaryGreen` is a `VkXYColorEXT` structure specifying
    the green primary of the display used to optimize the content.
  * `displayPrimaryBlue` is a `VkXYColorEXT` structure specifying
    the blue primary of the display used to optimize the content.
  * `whitePoint` is a `VkXYColorEXT` structure specifying the
    white-point of the display used to optimize the content.
  * `maxLuminance` is the maximum luminance of the display used to
    optimize the content in nits.
  * `minLuminance` is the minimum luminance of the display used to
    optimize the content in nits.
  * `maxContentLightLevel` is the value in nits of the desired luminance
    for the brightest pixels in the displayed image.
  * `maxFrameAverageLightLevel` is the value in nits of the average
    luminance of the frame which has the brightest average luminance
    anywhere in the content.

## Description

If any of the above values are unknown, they can be set to 0.

**NOTE**
The meta-data provided here is intended to be used as defined in the SMPTE
2086, CTA 861.3 and CIE 15:2004 specifications.
The validity and use of this data is outside the scope of Vulkan.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_HDR_METADATA_EXT`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkHdrSmpteSt209450GOOGLE](VkHdrSmpteSt209450GOOGLE.md) or [VkHdrVividDynamicMetadataHUAWEI](VkHdrVividDynamicMetadataHUAWEI.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_EXT_hdr_metadata, [VkStructureType](VkStructureType.md), `VkXYColorEXT`, [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkHdrMetadataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkHdrSmpteSt209450GOOGLE](VkHdrSmpteSt209450GOOGLE.md), [VkHdrVividDynamicMetadataHUAWEI](VkHdrVividDynamicMetadataHUAWEI.md), [VkStructureType](VkStructureType.md), [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md).
