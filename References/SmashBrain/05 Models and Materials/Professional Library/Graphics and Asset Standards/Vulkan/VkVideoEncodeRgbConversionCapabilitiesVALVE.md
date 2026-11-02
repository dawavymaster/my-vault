---
title: "VkVideoEncodeRgbConversionCapabilitiesVALVE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeRgbConversionCapabilitiesVALVE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeRgbConversionCapabilitiesVALVE - Structure describing video encode rgb conversion capabilities for a video profile

## C Specification

When calling [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) with
`pVideoProfile`->videoCodecOperation specifying an encode operation, the
`VkVideoEncodeRgbConversionCapabilitiesVALVE` structure can be included
in the `pNext` chain of the [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) structure to
retrieve capabilities specific to video encode {RGBprime} conversion.

The `VkVideoEncodeRgbConversionCapabilitiesVALVE` structure is defined
as:

```c
typedef struct VkVideoEncodeRgbConversionCapabilitiesVALVE {
    VkStructureType                               sType;
    void*                                         pNext;
    VkVideoEncodeRgbModelConversionFlagsVALVE     rgbModels;
    VkVideoEncodeRgbRangeCompressionFlagsVALVE    rgbRanges;
    VkVideoEncodeRgbChromaOffsetFlagsVALVE        xChromaOffsets;
    VkVideoEncodeRgbChromaOffsetFlagsVALVE        yChromaOffsets;
} VkVideoEncodeRgbConversionCapabilitiesVALVE;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `rgbModels` is a bitmask of
    [VkVideoEncodeRgbModelConversionFlagBitsVALVE](VkVideoEncodeRgbModelConversionFlagBitsVALVE.md) describing supported
    [model conversions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rgb-conversion-model-conversion) for video
    encode {RGBprime} conversion.
  * `rgbRanges` is a bitmask of
    [VkVideoEncodeRgbRangeCompressionFlagBitsVALVE](VkVideoEncodeRgbRangeCompressionFlagBitsVALVE.md) describing supported
    [range compressions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rgb-conversion-range-compression) for video
    encode {RGBprime} conversion.
  * `xChromaOffsets` is a bitmask of
    [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md) describing supported
    offsets of the output location of the downsampled chroma component on
    the X axis for video encode {RGBprime} conversion.
  * `yChromaOffsets` is a bitmask of
    [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md) describing supported
    offsets of the output location of the downsampled chroma component on
    the Y axis for video encode {RGBprime} conversion.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_RGB_CONVERSION_CAPABILITIES_VALVE`

### Structure Chaining
Extends the structure::
  * [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)

## See Also

reflink:VK_VALVE_video_encode_rgb_conversion, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeRgbChromaOffsetFlagsVALVE, tlink:VkVideoEncodeRgbModelConversionFlagsVALVE, tlink:VkVideoEncodeRgbRangeCompressionFlagsVALVE

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeRgbConversionCapabilitiesVALVE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md), [VkVideoEncodeRgbModelConversionFlagBitsVALVE](VkVideoEncodeRgbModelConversionFlagBitsVALVE.md), [VkVideoEncodeRgbRangeCompressionFlagBitsVALVE](VkVideoEncodeRgbRangeCompressionFlagBitsVALVE.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
