---
title: "VkVideoEncodeUsageInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeUsageInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeUsageInfoKHR - Structure specifying video encode usage information

## C Specification

Additional information about the video encode use case can be provided by
adding a `VkVideoEncodeUsageInfoKHR` structure to the `pNext` chain
of [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md).

The `VkVideoEncodeUsageInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeUsageInfoKHR {
    VkStructureType                 sType;
    const void*                     pNext;
    VkVideoEncodeUsageFlagsKHR      videoUsageHints;
    VkVideoEncodeContentFlagsKHR    videoContentHints;
    VkVideoEncodeTuningModeKHR      tuningMode;
} VkVideoEncodeUsageInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `videoUsageHints` is a bitmask of
    [VkVideoEncodeUsageFlagBitsKHR](VkVideoEncodeUsageFlagBitsKHR.md) specifying hints about the intended
    use of the video encode profile.
  * `videoContentHints` is a bitmask of
    `VkVideoEncodeContentFlagBitsKHR` specifying hints about the content
    to be encoded using the video encode profile.
  * `tuningMode` is a [VkVideoEncodeTuningModeKHR](VkVideoEncodeTuningModeKHR.md) value specifying
    the tuning mode to use when encoding with the video profile.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_USAGE_INFO_KHR`
*  If `videoUsageHints` is not `0`, `videoUsageHints` must be a valid combination of [VkVideoEncodeUsageFlagBitsKHR](VkVideoEncodeUsageFlagBitsKHR.md) values
*  If `videoContentHints` is not `0`, `videoContentHints` must be a valid combination of `VkVideoEncodeContentFlagBitsKHR` values
*  If `tuningMode` is not `0`, `tuningMode` must be a valid [VkVideoEncodeTuningModeKHR](VkVideoEncodeTuningModeKHR.md) value

### Structure Chaining
Extends the structures::
  * [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md)
  * [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_queue, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeContentFlagsKHR, [VkVideoEncodeTuningModeKHR](VkVideoEncodeTuningModeKHR.md), tlink:VkVideoEncodeUsageFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeUsageInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeTuningModeKHR](VkVideoEncodeTuningModeKHR.md), [VkVideoEncodeUsageFlagBitsKHR](VkVideoEncodeUsageFlagBitsKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md).
