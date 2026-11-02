---
title: "VkVideoEncodeAV1StdFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1StdFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1StdFlagBitsKHR - Video encode AV1 syntax capability flags

## C Specification

Bits which may be set in
[VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`stdSyntaxFlags`, indicating the
capabilities related to the AV1 syntax elements, are:

```c
typedef enum VkVideoEncodeAV1StdFlagBitsKHR {
    VK_VIDEO_ENCODE_AV1_STD_UNIFORM_TILE_SPACING_FLAG_SET_BIT_KHR = 0x00000001,
    VK_VIDEO_ENCODE_AV1_STD_SKIP_MODE_PRESENT_UNSET_BIT_KHR = 0x00000002,
    VK_VIDEO_ENCODE_AV1_STD_PRIMARY_REF_FRAME_BIT_KHR = 0x00000004,
    VK_VIDEO_ENCODE_AV1_STD_DELTA_Q_BIT_KHR = 0x00000008,
} VkVideoEncodeAV1StdFlagBitsKHR;
```

## Description

  * `VK_VIDEO_ENCODE_AV1_STD_UNIFORM_TILE_SPACING_FLAG_SET_BIT_KHR`
    specifies whether the implementation supports using the
    application-provided value for
    `StdVideoAV1TileInfoFlags`::`uniform_tile_spacing_flag` in the
    [AV1 tile parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-tile-params) when that value is `1`,
    regardless of the coded extent of the [encode
    input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) and the number of tile columns and rows requested in the
    `TileCols` and `TileRows` members of `StdVideoAV1TileInfo`.
  * `VK_VIDEO_ENCODE_AV1_STD_SKIP_MODE_PRESENT_UNSET_BIT_KHR` specifies
    whether the implementation supports using the application-provided value
    for `StdVideoEncodeAV1PictureInfoFlags`::`skip_mode_present` when
    that value is `0`.
  * `VK_VIDEO_ENCODE_AV1_STD_PRIMARY_REF_FRAME_BIT_KHR` specifies
    whether the implementation supports using the application-provided value
    for `StdVideoEncodeAV1PictureInfo`::`primary_ref_frame`.
  * `VK_VIDEO_ENCODE_AV1_STD_DELTA_Q_BIT_KHR` specifies whether the
    implementation supports using the application-provided values for the
    `DeltaQYDc`, `DeltaQUDc`, `DeltaQUAc`, `DeltaQVDc`, and
    `DeltaQVAc` members of `StdVideoAV1Quantization`.

These capability flags provide information to the application about specific
AV1 syntax element values that the implementation supports without having to
[override](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-overrides) them and do not otherwise restrict the
values that the application can specify for any of the mentioned AV1 syntax
elements.

## See Also

reflink:VK_KHR_video_encode_av1, tlink:VkVideoEncodeAV1StdFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1StdFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md).
