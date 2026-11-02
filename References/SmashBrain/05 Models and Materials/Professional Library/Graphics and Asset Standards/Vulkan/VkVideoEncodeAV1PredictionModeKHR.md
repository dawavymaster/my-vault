---
title: "VkVideoEncodeAV1PredictionModeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1PredictionModeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1PredictionModeKHR - AV1 encode prediction mode

## C Specification

Possible AV1 encode prediction modes are as follows:

```c
typedef enum VkVideoEncodeAV1PredictionModeKHR {
    VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_INTRA_ONLY_KHR = 0,
    VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_SINGLE_REFERENCE_KHR = 1,
    VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_UNIDIRECTIONAL_COMPOUND_KHR = 2,
    VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_BIDIRECTIONAL_COMPOUND_KHR = 3,
} VkVideoEncodeAV1PredictionModeKHR;
```

## Description

  * `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_INTRA_ONLY_KHR` specifies the
    use of _intra-only prediction mode_, used when encoding AV1 frames of
    type `STD_VIDEO_AV1_FRAME_TYPE_KEY` or
    `STD_VIDEO_AV1_FRAME_TYPE_INTRA_ONLY`.
  * `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_SINGLE_REFERENCE_KHR` specifies
    the use of _single reference prediction mode_, used when encoding AV1
    frames of type `STD_VIDEO_AV1_FRAME_TYPE_INTER` or
    `STD_VIDEO_AV1_FRAME_TYPE_SWITCH` with `reference_select`, as
    defined in section 6.8.23 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1),
    equal to 0.
    When using this prediction mode, the application must specify a
    reference picture for at least one [AV1
    reference name](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) in
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`referenceNameSlotIndices`
    that is supported by the implementation, as reported in
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`singleReferenceNameMask`.
  * `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_UNIDIRECTIONAL_COMPOUND_KHR`
    specifies the use of _unidirectional compound prediction mode_, used
    when encoding AV1 frames of type `STD_VIDEO_AV1_FRAME_TYPE_INTER` or
    `STD_VIDEO_AV1_FRAME_TYPE_SWITCH` with `reference_select`, as
    defined in section 6.8.23 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1),
    equal to 1, and both [reference names](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) used
    for prediction are from the same reference frame group, as defined in
    section 6.10.24 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
    When using this prediction mode, the application must specify a
    reference picture for at least two [AV1
    reference names](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) in
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`referenceNameSlotIndices`
    that is supported by the implementation, as reported in
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`unidirectionalCompoundReferenceNameMask`,
    where those two reference names are one of the allowed pairs of
    reference names, as defined in section 5.11.25 of the [AV1
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1), listed below:
    * `LAST_FRAME` and `LAST2_FRAME`,
    * `LAST_FRAME` and `LAST3_FRAME`,
    * `LAST_FRAME` and `GOLDEN_FRAME`, or
    * `BWDREF_FRAME` and `ALTREF_FRAME`.
  * `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_BIDIRECTIONAL_COMPOUND_KHR`
    specifies the use of _bidirectional compound prediction mode_, used when
    encoding AV1 frames of type `STD_VIDEO_AV1_FRAME_TYPE_INTER` or
    `STD_VIDEO_AV1_FRAME_TYPE_SWITCH` with `reference_select`, as
    defined in section 6.8.23 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1),
    equal to 1, and the two [reference names](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names)
    used for prediction are from different reference frame groups, as
    defined in section 6.10.24 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
    When using this prediction mode, the application must specify a
    reference picture for at least one [AV1
    reference name](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-names) from each reference frame group in
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`referenceNameSlotIndices`
    that is supported by the implementation, as reported in
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`bidirectionalCompoundReferenceNameMask`.

The effective prediction mode used to encode individual AV1 mode info blocks
may use simpler prediction modes than the one set by the application for
the frame, as allowed by the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1), in
particular:

  * Frames encoded with single reference prediction mode may contain mode
    info blocks encoded with intra-only prediction mode.
  * Frames encoded with unidirectional compound prediction mode may contain
    mode info blocks encoded with intra-only or single reference prediction
    mode.
  * Frames encoded with bidirectional compound prediction mode may contain
    mode info blocks encoded with intra-only, single reference, or
    unidirectional compound prediction mode.

## See Also

reflink:VK_KHR_video_encode_av1, [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1PredictionModeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md).
