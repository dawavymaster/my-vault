---
title: "VkVideoDecodeAV1SessionParametersCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeAV1SessionParametersCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_decode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeAV1SessionParametersCreateInfoKHR - Structure specifies AV1 decoder parameter set information

## C Specification

When a [video session parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters) object is
created with the codec operation
`VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, the
[VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)::`pNext` chain must include
a `VkVideoDecodeAV1SessionParametersCreateInfoKHR` structure specifying
the contents of the object.

The `VkVideoDecodeAV1SessionParametersCreateInfoKHR` structure is
defined as:

```c
typedef struct VkVideoDecodeAV1SessionParametersCreateInfoKHR {
    VkStructureType                     sType;
    const void*                         pNext;
    const StdVideoAV1SequenceHeader*    pStdSequenceHeader;
} VkVideoDecodeAV1SessionParametersCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdSequenceHeader` is a pointer to a
    `StdVideoAV1SequenceHeader` structure describing the
    [AV1 sequence header](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-sequence-header) entry to store in the
    created object.

## Description

**NOTE**
As AV1 video session parameters objects will only ever contain a single AV1
sequence header, this has to be specified at object creation time and such
video session parameters objects cannot be updated using the
[vkUpdateVideoSessionParametersKHR](vkUpdateVideoSessionParametersKHR.md) command.
When a new AV1 sequence header is decoded from the input video bitstream the
application needs to create a new video session parameters object to store
it.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_SESSION_PARAMETERS_CREATE_INFO_KHR`
*  `pStdSequenceHeader` must be a valid pointer to a valid `StdVideoAV1SequenceHeader` value

### Structure Chaining
Extends the structure::
  * [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_av1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeAV1SessionParametersCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md), [vkUpdateVideoSessionParametersKHR](vkUpdateVideoSessionParametersKHR.md).
