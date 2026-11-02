---
title: "VkVideoEncodeIntraRefreshModeFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeIntraRefreshModeFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeIntraRefreshModeFlagBitsKHR - Video encode intra refresh modes

## C Specification

The intra refresh modes are defined with the following enums:

```c
typedef enum VkVideoEncodeIntraRefreshModeFlagBitsKHR {
    VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_NONE_KHR = 0,
    VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR = 0x00000001,
    VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_BLOCK_BASED_BIT_KHR = 0x00000002,
    VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_BLOCK_ROW_BASED_BIT_KHR = 0x00000004,
    VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_BLOCK_COLUMN_BASED_BIT_KHR = 0x00000008,
} VkVideoEncodeIntraRefreshModeFlagBitsKHR;
```

## Description

  * `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_NONE_KHR` specifies that intra
    refresh must not be used.
  * `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`
    specifies the use of _per picture partition intra refresh_.
    In this mode each intra refresh region $i$ corresponds to the
    encoded picture partition $i$.
  * `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_BLOCK_BASED_BIT_KHR` specifies
    the use of any _block-based intra refresh_.
    In this mode each intra refresh region encompasses a set of coding
    blocks, independent of encoded picture partitions but without any
    additional guarantees on the granularity at which the picture is split
    into intra refresh regions.
    When using this mode, the set of coding blocks comprising the intra
    refresh regions and the direction of intra refresh are
    implementation-defined.
  * `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_BLOCK_ROW_BASED_BIT_KHR`
    specifies the use of _block-row-based intra refresh_.
    This mode is a block-based intra refresh mode where each intra refresh
    region encompasses a set of coding block rows.
  * `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_BLOCK_COLUMN_BASED_BIT_KHR`
    specifies the use of _block-column-based intra refresh_.
    This mode is a block-based intra refresh mode where each intra refresh
    region encompasses a set of coding block columns.

## See Also

reflink:VK_KHR_video_encode_intra_refresh, tlink:VkVideoEncodeIntraRefreshModeFlagsKHR, `VkVideoEncodeSessionIntraRefreshCreateInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeIntraRefreshModeFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
