---
title: "VkVideoEncodeH265GopRemainingFrameInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH265GopRemainingFrameInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH265GopRemainingFrameInfoKHR - Structure specifying H.265 encode rate control GOP remaining frame counts

## C Specification

The `VkVideoEncodeH265GopRemainingFrameInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH265GopRemainingFrameInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           useGopRemainingFrames;
    uint32_t           gopRemainingI;
    uint32_t           gopRemainingP;
    uint32_t           gopRemainingB;
} VkVideoEncodeH265GopRemainingFrameInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `useGopRemainingFrames` indicates whether the implementation's rate
    control algorithm should use the values specified in
    `gopRemainingI`, `gopRemainingP`, and `gopRemainingB`.
    If `useGopRemainingFrames` is `VK_FALSE`, then the values of
    `gopRemainingI`, `gopRemainingP`, and `gopRemainingB` are
    ignored.
  * `gopRemainingI` specifies the number of [I
    frames](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-i-pic) the implementation's rate control algorithm should assume to
    be remaining in the [GOP](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-gop) prior to executing the video
    encode operation.
  * `gopRemainingP` specifies the number of [P
    frames](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-p-pic) the implementation's rate control algorithm should assume to
    be remaining in the [GOP](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-gop) prior to executing the video
    encode operation.
  * `gopRemainingB` specifies the number of [B
    frames](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-b-pic) the implementation's rate control algorithm should assume to
    be remaining in the [GOP](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-gop) prior to executing the video
    encode operation.

## Description

Setting `useGopRemainingFrames` to `VK_TRUE` and including this
structure in the `pNext` chain of [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md) is
only mandatory if the
[VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`requiresGopRemainingFrames`
reported for the used [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) is `VK_TRUE`.
However, implementations may use these remaining frame counts, when
specified, even when it is not required.
In particular, when the application does not use a
[regular GOP structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-regular-gop), these values may provide
additional guidance for the implementation's rate control algorithm.

The [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`prefersGopRemainingFrames`
capability is also used to indicate that the implementation's rate control
algorithm may operate more accurately if the application specifies the
remaining frame counts using this structure.

As with other rate control guidance values, if the effective order and
number of frames encoded by the application are not in line with the
remaining frame counts specified in this structure at any given point, then
the behavior of the implementation's rate control algorithm may deviate
from the one expected by the application.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H265_GOP_REMAINING_FRAME_INFO_KHR`

### Structure Chaining
Extends the structure::
  * [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_h265, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH265GopRemainingFrameInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md).
