---
title: "VkVideoEncodeH265SessionParametersGetInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH265SessionParametersGetInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH265SessionParametersGetInfoKHR - Structure specifying parameters for retrieving encoded H.265 parameter set data

## C Specification

The `VkVideoEncodeH265SessionParametersGetInfoKHR` structure is defined
as:

```c
typedef struct VkVideoEncodeH265SessionParametersGetInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           writeStdVPS;
    VkBool32           writeStdSPS;
    VkBool32           writeStdPPS;
    uint32_t           stdVPSId;
    uint32_t           stdSPSId;
    uint32_t           stdPPSId;
} VkVideoEncodeH265SessionParametersGetInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `writeStdVPS` indicates whether the encoded [H.265
    video parameter set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-vps) identified by `stdVPSId` is requested to be
    retrieved.
  * `writeStdSPS` indicates whether the encoded [H.265
    sequence parameter set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-sps) identified by the pair constructed from
    `stdVPSId` and `stdSPSId` is requested to be retrieved.
  * `writeStdPPS` indicates whether the encoded [H.265
    picture parameter set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-pps) identified by the triplet constructed from
    `stdVPSId`, `stdSPSId`, and `stdPPSId` is requested to be
    retrieved.
  * `stdVPSId` specifies the H.265 video parameter set ID used to
    identify the retrieved H.265 video, sequence, and/or picture parameter
    set(s).
  * `stdSPSId` specifies the H.265 sequence parameter set ID used to
    identify the retrieved H.265 sequence and/or picture parameter set(s)
    when `writeStdSPS` and/or `writeStdPPS` is `VK_TRUE`.
  * `stdPPSId` specifies the H.265 picture parameter set ID used to
    identify the retrieved H.265 picture parameter set when
    `writeStdPPS` is `VK_TRUE`.

## Description

When this structure is specified in the `pNext` chain of the
[VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md) structure passed to
[vkGetEncodedVideoSessionParametersKHR](vkGetEncodedVideoSessionParametersKHR.md), the command will write encoded
parameter data to the output buffer in the following order:

  . The [H.265 video parameter set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-vps) identified by
    `stdVPSId`, if `writeStdVPS` is `VK_TRUE`.
  . The [H.265 sequence parameter set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-sps) identified by the
    pair constructed from `stdVPSId` and `stdSPSId`, if
    `writeStdSPS` is `VK_TRUE`.
  . The [H.265 picture parameter set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-pps) identified by the
    triplet constructed from `stdVPSId`, `stdSPSId`, and
    `stdPPSId`, if `writeStdPPS` is `VK_TRUE`.

### Valid Usage
  * 
    At least one of `writeStdVPS`, `writeStdSPS`, and
    `writeStdPPS` must be `VK_TRUE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H265_SESSION_PARAMETERS_GET_INFO_KHR`

### Structure Chaining
Extends the structure::
  * [VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_h265, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH265SessionParametersGetInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md), [vkGetEncodedVideoSessionParametersKHR](vkGetEncodedVideoSessionParametersKHR.md).
