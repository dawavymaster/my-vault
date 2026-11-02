---
title: "VkVideoCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoCapabilitiesKHR - Structure describing general video capabilities for a video profile

## C Specification

The `VkVideoCapabilitiesKHR` structure is defined as:

```c
typedef struct VkVideoCapabilitiesKHR {
    VkStructureType              sType;
    void*                        pNext;
    VkVideoCapabilityFlagsKHR    flags;
    VkDeviceSize                 minBitstreamBufferOffsetAlignment;
    VkDeviceSize                 minBitstreamBufferSizeAlignment;
    VkExtent2D                   pictureAccessGranularity;
    VkExtent2D                   minCodedExtent;
    VkExtent2D                   maxCodedExtent;
    uint32_t                     maxDpbSlots;
    uint32_t                     maxActiveReferencePictures;
    VkExtensionProperties        stdHeaderVersion;
} VkVideoCapabilitiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkVideoCapabilityFlagBitsKHR`
    specifying capability flags.
  * `minBitstreamBufferOffsetAlignment` is the minimum alignment for
    bitstream buffer offsets.
  * `minBitstreamBufferSizeAlignment` is the minimum alignment for
    bitstream buffer range sizes.
  * `pictureAccessGranularity` is the granularity at which image access
    to video picture resources happens.
  * `minCodedExtent` is the minimum width and height of the coded
    frames.
  * `maxCodedExtent` is the maximum width and height of the coded
    frames.
  * `maxDpbSlots` is the maximum number of [DPB slots](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot)
    supported by a single video session.
  * `maxActiveReferencePictures` is the maximum number of
    [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures) a single video
    coding operation can use.
  *  `stdHeaderVersion` is a
    `VkExtensionProperties` structure reporting the Video Std header
    name and version supported for the video profile.

## Description

**NOTE**
It is common for video compression standards to allow using all reference
pictures associated with active DPB slots as active reference pictures,
hence for video decode profiles the values returned in `maxDpbSlots` and
`maxActiveReferencePictures` are often equal.
Similarly, in case of video decode profiles supporting field pictures the
value of `maxActiveReferencePictures` often equals
$`maxDpbSlots` {times} 2$.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_CAPABILITIES_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkVideoDecodeAV1CapabilitiesKHR`, `VkVideoDecodeCapabilitiesKHR`, [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md), [VkVideoDecodeH265CapabilitiesKHR](VkVideoDecodeH265CapabilitiesKHR.md), `VkVideoDecodeVP9CapabilitiesKHR`, [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeAV1QuantizationMapCapabilitiesKHR](VkVideoEncodeAV1QuantizationMapCapabilitiesKHR.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), `VkVideoEncodeFeedback2CapabilitiesKHR`, [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264QuantizationMapCapabilitiesKHR](VkVideoEncodeH264QuantizationMapCapabilitiesKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265QuantizationMapCapabilitiesKHR](VkVideoEncodeH265QuantizationMapCapabilitiesKHR.md), [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md), `VkVideoEncodeQuantizationMapCapabilitiesKHR`, or [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_video_queue, `VkDeviceSize`, `VkExtensionProperties`, `VkExtent2D`, [VkStructureType](VkStructureType.md), tlink:VkVideoCapabilityFlagsKHR, [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md), [VkVideoDecodeH265CapabilitiesKHR](VkVideoDecodeH265CapabilitiesKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeAV1QuantizationMapCapabilitiesKHR](VkVideoEncodeAV1QuantizationMapCapabilitiesKHR.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264QuantizationMapCapabilitiesKHR](VkVideoEncodeH264QuantizationMapCapabilitiesKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265QuantizationMapCapabilitiesKHR](VkVideoEncodeH265QuantizationMapCapabilitiesKHR.md), [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md), [VkVideoEncodeRgbConversionCapabilitiesVALVE](VkVideoEncodeRgbConversionCapabilitiesVALVE.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
