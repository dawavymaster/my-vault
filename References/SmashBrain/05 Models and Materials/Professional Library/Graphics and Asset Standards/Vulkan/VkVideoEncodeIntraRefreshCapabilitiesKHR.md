---
title: "VkVideoEncodeIntraRefreshCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeIntraRefreshCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeIntraRefreshCapabilitiesKHR - Structure describing video encode intra refresh capabilities for a video profile

## C Specification

When calling [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) with
`pVideoProfile`->videoCodecOperation specifying an encode operation, the
`VkVideoEncodeIntraRefreshCapabilitiesKHR` structure can be included in
the `pNext` chain of the [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) structure to
retrieve capabilities specific to video encode intra refresh.

The `VkVideoEncodeIntraRefreshCapabilitiesKHR` structure is defined as:

```c
typedef struct VkVideoEncodeIntraRefreshCapabilitiesKHR {
    VkStructureType                          sType;
    void*                                    pNext;
    VkVideoEncodeIntraRefreshModeFlagsKHR    intraRefreshModes;
    uint32_t                                 maxIntraRefreshCycleDuration;
    uint32_t                                 maxIntraRefreshActiveReferencePictures;
    VkBool32                                 partitionIndependentIntraRefreshRegions;
    VkBool32                                 nonRectangularIntraRefreshRegions;
} VkVideoEncodeIntraRefreshCapabilitiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `intraRefreshModes` is a bitmask of
    [VkVideoEncodeIntraRefreshModeFlagBitsKHR](VkVideoEncodeIntraRefreshModeFlagBitsKHR.md) values indicating the set
    of supported [intra refresh modes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes).
  * `maxIntraRefreshCycleDuration` specifies the maximum supported
    [intra refresh cycle duration](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-cycle-duration).
  * `maxIntraRefreshActiveReferencePictures` is the maximum number of
    [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures) when encoding
    pictures with [intra refresh](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh) enabled.
    This capability indicates additional restrictions beyond the maximum
    number of [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures)
    supported by the video profile, as reported in
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`maxActiveReferencePictures` and the
    maximum requested at video session creation time in
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxActiveReferencePictures`.
  * `partitionIndependentIntraRefreshRegions` specifies whether the
    implementation supports intra refresh regions that are independent of
    the picture partitioning used during encoding.
    If it is `VK_TRUE`, then pictures can be encoded with multiple
    picture partitions, independent of the used intra refresh mode.
    Otherwise, pictures cannot be encoded with multiple picture partitions
    with any intra refresh mode other than
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`.
**NOTE**
This capability is only indicative for [AV1 encode
profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile) and does not impose any restrictions on the application as
implementations may change the application requested picture partitioning
according to implementation-specific restrictions.
  * `nonRectangularIntraRefreshRegions` specifies whether the
    implementation supports non-rectangular intra refresh regions.
**NOTE**
If this capability is not supported, then using per picture partition intra
refresh may impose additional restrictions on the number of picture
partitions a picture can be encoded with.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_INTRA_REFRESH_CAPABILITIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)

## See Also

reflink:VK_KHR_video_encode_intra_refresh, `VkBool32`, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeIntraRefreshModeFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeIntraRefreshCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoEncodeIntraRefreshModeFlagBitsKHR](VkVideoEncodeIntraRefreshModeFlagBitsKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
