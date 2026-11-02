---
title: "VkVideoDecodeAV1ProfileInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeAV1ProfileInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_decode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeAV1ProfileInfoKHR - Structure specifying AV1 decode profile

## C Specification

A video profile supporting AV1 video decode operations is specified by
setting [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)::`videoCodecOperation` to
`VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR` and adding a
`VkVideoDecodeAV1ProfileInfoKHR` structure to the
[VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)::`pNext` chain.

The `VkVideoDecodeAV1ProfileInfoKHR` structure is defined as:

```c
typedef struct VkVideoDecodeAV1ProfileInfoKHR {
    VkStructureType       sType;
    const void*           pNext;
    StdVideoAV1Profile    stdProfile;
    VkBool32              filmGrainSupport;
} VkVideoDecodeAV1ProfileInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stdProfile` is a `StdVideoAV1Profile` value specifying the AV1
    codec profile, as defined in section A.2 of the [AV1
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
  *  `filmGrainSupport` specifies
    whether AV1 film grain, as defined in section 7.8.3 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1), can be used with the video profile.
    When this member is `VK_TRUE`, video session objects created against
    the video profile will be able to decode pictures that have
    [film grain](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-film-grain) enabled.

## Description

**NOTE**
Enabling `filmGrainSupport` may increase the memory requirements of
video sessions and/or video picture resources on some implementations.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_PROFILE_INFO_KHR`

### Structure Chaining
Extends the structures::
  * [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md)
  * [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_av1, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeAV1ProfileInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md).
