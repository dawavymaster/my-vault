---
title: "VkVideoDecodeH264ProfileInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeH264ProfileInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeH264ProfileInfoKHR - Structure specifying H.264 decode-specific video profile parameters

## C Specification

A video profile supporting H.264 video decode operations is specified by
setting [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)::`videoCodecOperation` to
`VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and adding a
`VkVideoDecodeH264ProfileInfoKHR` structure to the
[VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)::`pNext` chain.

The `VkVideoDecodeH264ProfileInfoKHR` structure is defined as:

```c
typedef struct VkVideoDecodeH264ProfileInfoKHR {
    VkStructureType                              sType;
    const void*                                  pNext;
    StdVideoH264ProfileIdc                       stdProfileIdc;
    VkVideoDecodeH264PictureLayoutFlagBitsKHR    pictureLayout;
} VkVideoDecodeH264ProfileInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stdProfileIdc` is a `StdVideoH264ProfileIdc` value specifying
    the H.264 codec profile IDC, where enum constant
    `STD_VIDEO_H264_PROFILE_IDC_BASELINE` identifies the Constrained
    Baseline profile as defined in A.2.1.1 of the [ITU-T H.264
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264), and all other values correspond to profiles defined in
    section A.2 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264).
  * `pictureLayout` is a [VkVideoDecodeH264PictureLayoutFlagBitsKHR](VkVideoDecodeH264PictureLayoutFlagBitsKHR.md)
    value specifying the picture layout used by the H.264 video sequence to
    be decoded.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_H264_PROFILE_INFO_KHR`
*  If `pictureLayout` is not `0`, `pictureLayout` must be a valid [VkVideoDecodeH264PictureLayoutFlagBitsKHR](VkVideoDecodeH264PictureLayoutFlagBitsKHR.md) value

### Structure Chaining
Extends the structures::
  * [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md)
  * [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_h264, [VkStructureType](VkStructureType.md), [VkVideoDecodeH264PictureLayoutFlagBitsKHR](VkVideoDecodeH264PictureLayoutFlagBitsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeH264ProfileInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeH264PictureLayoutFlagBitsKHR](VkVideoDecodeH264PictureLayoutFlagBitsKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md).
