---
title: "VkVideoEncodeSessionParametersFeedbackInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeSessionParametersFeedbackInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeSessionParametersFeedbackInfoKHR - Structure providing feedback about the requested video session parameters

## C Specification

The `VkVideoEncodeSessionParametersFeedbackInfoKHR` structure is defined
as:

```c
typedef struct VkVideoEncodeSessionParametersFeedbackInfoKHR {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           hasOverrides;
} VkVideoEncodeSessionParametersFeedbackInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `hasOverrides` indicates whether any of the requested parameter data
    were [overridden](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-overrides) by the implementation.

## Description

Depending on the used video encode operation, additional codec-specific
structures can be included in the `pNext` chain of this structure to
capture codec-specific feedback information about the requested parameter
data, as described in the corresponding sections.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_SESSION_PARAMETERS_FEEDBACK_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkVideoEncodeH264SessionParametersFeedbackInfoKHR` or [VkVideoEncodeH265SessionParametersFeedbackInfoKHR](VkVideoEncodeH265SessionParametersFeedbackInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_video_encode_queue, `VkBool32`, [VkStructureType](VkStructureType.md), [vkGetEncodedVideoSessionParametersKHR](vkGetEncodedVideoSessionParametersKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeSessionParametersFeedbackInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeH265SessionParametersFeedbackInfoKHR](VkVideoEncodeH265SessionParametersFeedbackInfoKHR.md), [vkGetEncodedVideoSessionParametersKHR](vkGetEncodedVideoSessionParametersKHR.md).
