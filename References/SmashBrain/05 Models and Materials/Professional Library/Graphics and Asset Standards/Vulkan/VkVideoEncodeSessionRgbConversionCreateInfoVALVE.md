---
title: "VkVideoEncodeSessionRgbConversionCreateInfoVALVE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeSessionRgbConversionCreateInfoVALVE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeSessionRgbConversionCreateInfoVALVE - Structure specifying video encode RGB conversion parameters for a video session

## C Specification

The `VkVideoEncodeSessionRgbConversionCreateInfoVALVE` structure is
defined as:

```c
typedef struct VkVideoEncodeSessionRgbConversionCreateInfoVALVE {
    VkStructureType                                  sType;
    const void*                                      pNext;
    VkVideoEncodeRgbModelConversionFlagBitsVALVE     rgbModel;
    VkVideoEncodeRgbRangeCompressionFlagBitsVALVE    rgbRange;
    VkVideoEncodeRgbChromaOffsetFlagBitsVALVE        xChromaOffset;
    VkVideoEncodeRgbChromaOffsetFlagBitsVALVE        yChromaOffset;
} VkVideoEncodeSessionRgbConversionCreateInfoVALVE;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `rgbModel` is the used
    [{RGBprime} model conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rgb-conversion-model-conversion)
    for the {RGBprime} conversion.
  * `rgbRange` is the used
    [{RGBprime} range compression](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rgb-conversion-range-compression)
    for the {RGBprime} conversion.
  * `xChromaOffset` describes the output location of downsampled chroma
    components in the x dimension for the {RGBprime} conversion.
  * `yChromaOffset` describes the output location of downsampled chroma
    components in the y dimension for the {RGBprime} conversion.

## Description

### Valid Usage
  * 
    `rgbModel` must only be a bit set in
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md)::`rgbModels` as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) with
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md) in the `pNext`
    chain of [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) with the given `pVideoProfile`
  * 
    `rgbRange` must only be a bit set in
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md)::`rgbRanges` as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) with
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md) in the `pNext`
    chain of [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) with the given `pVideoProfile`
  * 
    `xChromaOffset` must only be a bit set in
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md)::`xChromaOffsets`
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) with
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md) in the `pNext`
    chain of [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) with the given `pVideoProfile`
  * 
    `yChromaOffset` must only be a bit set in
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md)::`yChromaOffsets`
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) with
    [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md) in the `pNext`
    chain of [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) with the given `pVideoProfile`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_SESSION_RGB_CONVERSION_CREATE_INFO_VALVE`
*  `rgbModel` must be a valid [VkVideoEncodeRgbModelConversionFlagBitsVALVE](VkVideoEncodeRgbModelConversionFlagBitsVALVE.md) value
*  `rgbRange` must be a valid [VkVideoEncodeRgbRangeCompressionFlagBitsVALVE](VkVideoEncodeRgbRangeCompressionFlagBitsVALVE.md) value
*  `xChromaOffset` must be a valid [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md) value
*  `yChromaOffset` must be a valid [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md) value

### Structure Chaining
Extends the structure::
  * [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)

## See Also

reflink:VK_VALVE_video_encode_rgb_conversion, [VkStructureType](VkStructureType.md), [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md), [VkVideoEncodeRgbModelConversionFlagBitsVALVE](VkVideoEncodeRgbModelConversionFlagBitsVALVE.md), [VkVideoEncodeRgbRangeCompressionFlagBitsVALVE](VkVideoEncodeRgbRangeCompressionFlagBitsVALVE.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeSessionRgbConversionCreateInfoVALVE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoEncodeRgbChromaOffsetFlagBitsVALVE](VkVideoEncodeRgbChromaOffsetFlagBitsVALVE.md), [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md), [VkVideoEncodeRgbModelConversionFlagBitsVALVE](VkVideoEncodeRgbModelConversionFlagBitsVALVE.md), [VkVideoEncodeRgbRangeCompressionFlagBitsVALVE](VkVideoEncodeRgbRangeCompressionFlagBitsVALVE.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
