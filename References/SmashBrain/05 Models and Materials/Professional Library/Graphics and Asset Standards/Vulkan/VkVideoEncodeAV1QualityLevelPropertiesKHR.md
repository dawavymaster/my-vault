---
title: "VkVideoEncodeAV1QualityLevelPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1QualityLevelPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1QualityLevelPropertiesKHR - Structure describing the AV1 encode quality level properties

## C Specification

When calling [vkGetPhysicalDeviceVideoEncodeQualityLevelPropertiesKHR](vkGetPhysicalDeviceVideoEncodeQualityLevelPropertiesKHR.md)
with `pVideoProfile`->videoCodecOperation specified as
`VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, the
`VkVideoEncodeAV1QualityLevelPropertiesKHR` structure must be included
in the `pNext` chain of the [VkVideoEncodeQualityLevelPropertiesKHR](VkVideoEncodeQualityLevelPropertiesKHR.md)
structure to retrieve additional video encode quality level properties
specific to AV1 encoding.

The `VkVideoEncodeAV1QualityLevelPropertiesKHR` structure is defined as:

```c
typedef struct VkVideoEncodeAV1QualityLevelPropertiesKHR {
    VkStructureType                        sType;
    void*                                  pNext;
    VkVideoEncodeAV1RateControlFlagsKHR    preferredRateControlFlags;
    uint32_t                               preferredGopFrameCount;
    uint32_t                               preferredKeyFramePeriod;
    uint32_t                               preferredConsecutiveBipredictiveFrameCount;
    uint32_t                               preferredTemporalLayerCount;
    VkVideoEncodeAV1QIndexKHR              preferredConstantQIndex;
    uint32_t                               preferredMaxSingleReferenceCount;
    uint32_t                               preferredSingleReferenceNameMask;
    uint32_t                               preferredMaxUnidirectionalCompoundReferenceCount;
    uint32_t                               preferredMaxUnidirectionalCompoundGroup1ReferenceCount;
    uint32_t                               preferredUnidirectionalCompoundReferenceNameMask;
    uint32_t                               preferredMaxBidirectionalCompoundReferenceCount;
    uint32_t                               preferredMaxBidirectionalCompoundGroup1ReferenceCount;
    uint32_t                               preferredMaxBidirectionalCompoundGroup2ReferenceCount;
    uint32_t                               preferredBidirectionalCompoundReferenceNameMask;
} VkVideoEncodeAV1QualityLevelPropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `preferredRateControlFlags` is a bitmask of
    `VkVideoEncodeAV1RateControlFlagBitsKHR` values indicating the
    preferred flags to use for
    [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md)::`flags`.
  * `preferredGopFrameCount` indicates the preferred value to use for
    [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md)::`gopFrameCount`.
  * `preferredKeyFramePeriod` indicates the preferred value to use for
    [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md)::`keyFramePeriod`.
  * `preferredConsecutiveBipredictiveFrameCount` indicates the preferred
    value to use for
    [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md)::`consecutiveBipredictiveFrameCount`.
  * `preferredTemporalLayerCount` indicates the preferred value to use
    for [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md)::`temporalLayerCount`.
  * `preferredConstantQIndex` indicates the preferred value to use for
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`constantQIndex` when using
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes)
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`.
  * `preferredMaxSingleReferenceCount` indicates the preferred maximum
    number of reference pictures to use with
    [single reference prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes).
  * `preferredSingleReferenceNameMask` is a bitmask of preferred
    [AV1 reference names](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) when using
    [single reference prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes).
  * `preferredMaxUnidirectionalCompoundReferenceCount` indicates the
    preferred maximum number of reference pictures to use with
    [unidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes).
  * `preferredMaxUnidirectionalCompoundGroup1ReferenceCount` indicates
    the preferred maximum number of reference pictures to use with
    [unidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes)
    from reference frame group 1, as defined in section 6.10.24 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
  * `preferredUnidirectionalCompoundReferenceNameMask` is a bitmask of
    preferred [AV1 reference names](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) when using
    [unidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes).
  * `preferredMaxBidirectionalCompoundReferenceCount` indicates the
    preferred maximum number of reference pictures to use with
    [bidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes).
  * `preferredMaxBidirectionalCompoundGroup1ReferenceCount` indicates
    the preferred maximum number of reference pictures to use with
    [bidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes)
    from reference frame group 1, as defined in section 6.10.24 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
  * `preferredMaxBidirectionalCompoundGroup2ReferenceCount` indicates
    the preferred maximum number of reference pictures to use with
    [bidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes)
    from reference frame group 2, as defined in section 6.10.24 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
  * `preferredBidirectionalCompoundReferenceNameMask` is a bitmask of
    preferred [AV1 reference names](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) when using
    [bidirectional compound prediction mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-prediction-modes).

## Description

`preferredSingleReferenceNameMask`,
`preferredUnidirectionalCompoundReferenceNameMask`, and
`preferredBidirectionalCompoundReferenceNameMask` are encoded such that
when bit index $i$ is set, it indicates preference for using the
[AV1 reference name](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names)
$`STD_VIDEO_AV1_REFERENCE_NAME_LAST_FRAME` {plus} i$.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_QUALITY_LEVEL_PROPERTIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkVideoEncodeQualityLevelPropertiesKHR](VkVideoEncodeQualityLevelPropertiesKHR.md)

## See Also

reflink:VK_KHR_video_encode_av1, [VkStructureType](VkStructureType.md), `VkVideoEncodeAV1QIndexKHR`, tlink:VkVideoEncodeAV1RateControlFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1QualityLevelPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md), [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md), [VkVideoEncodeQualityLevelPropertiesKHR](VkVideoEncodeQualityLevelPropertiesKHR.md), [vkGetPhysicalDeviceVideoEncodeQualityLevelPropertiesKHR](vkGetPhysicalDeviceVideoEncodeQualityLevelPropertiesKHR.md).
