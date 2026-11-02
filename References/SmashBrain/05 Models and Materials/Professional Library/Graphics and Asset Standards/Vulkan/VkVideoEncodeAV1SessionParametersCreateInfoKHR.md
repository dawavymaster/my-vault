---
title: "VkVideoEncodeAV1SessionParametersCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1SessionParametersCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1SessionParametersCreateInfoKHR - Structure specifies AV1 encoder parameter set information

## C Specification

When a [video session parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters) object is
created with the codec operation
`VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, the
[VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)::`pNext` chain must include
a `VkVideoEncodeAV1SessionParametersCreateInfoKHR` structure specifying
the contents of the object.

The `VkVideoEncodeAV1SessionParametersCreateInfoKHR` structure is
defined as:

```c
typedef struct VkVideoEncodeAV1SessionParametersCreateInfoKHR {
    VkStructureType                               sType;
    const void*                                   pNext;
    const StdVideoAV1SequenceHeader*              pStdSequenceHeader;
    const StdVideoEncodeAV1DecoderModelInfo*      pStdDecoderModelInfo;
    uint32_t                                      stdOperatingPointCount;
    const StdVideoEncodeAV1OperatingPointInfo*    pStdOperatingPoints;
} VkVideoEncodeAV1SessionParametersCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdSequenceHeader` is a pointer to a
    `StdVideoAV1SequenceHeader` structure describing parameters of the
    [AV1 sequence header](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-sequence-header) entry to store in the
    created object.
  * `pStdDecoderModelInfo` is `NULL` or a pointer to a
    `StdVideoEncodeAV1DecoderModelInfo` structure specifying the
    [AV1 decoder model information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-decoder-model-info) to store
    in the created object.
  * `stdOperatingPointCount` is the number of elements in the
    `pStdOperatingPoints` array.
  * `pStdOperatingPoints` is `NULL` or a pointer to an array of
    `stdOperatingPointCount` number of
    `StdVideoEncodeAV1OperatingPointInfo` structures specifying the
    [AV1 operating point information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-operating-points) to store
    in the created object.
    Each element $i$ specifies the parameter values corresponding to
    element $i$ of the syntax elements defined in section 6.4 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).

## Description

### Valid Usage
  * 
    `pStdSequenceHeader`->flags.film_grain_params_present must be zero

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_SESSION_PARAMETERS_CREATE_INFO_KHR`
*  `pStdSequenceHeader` must be a valid pointer to a valid `StdVideoAV1SequenceHeader` value
*  If `pStdDecoderModelInfo` is not `NULL`, `pStdDecoderModelInfo` must be a valid pointer to a valid `StdVideoEncodeAV1DecoderModelInfo` value
*  If `stdOperatingPointCount` is not `0`, and `pStdOperatingPoints` is not `NULL`, `pStdOperatingPoints` must be a valid pointer to an array of `stdOperatingPointCount` `StdVideoEncodeAV1OperatingPointInfo` values

### Structure Chaining
Extends the structure::
  * [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_av1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1SessionParametersCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md).
