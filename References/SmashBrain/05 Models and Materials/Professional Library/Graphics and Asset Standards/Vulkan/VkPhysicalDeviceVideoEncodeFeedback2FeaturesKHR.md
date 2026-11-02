---
title: "VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR - Structure describing additional video encode feedback features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR` structure is
defined as:

```c
typedef struct VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           videoEncodeFeedback2;
} VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR;
```

## Members

This structure describes the following features:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `videoEncodeFeedback2` specifies
    that the implementation supports
    [per picture partition
    feedback](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-video-encode-per-partition-feedback) and the following additional
    [video encode feedback flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-video-encode-feedback), as
    reported in `VkVideoEncodeFeedback2CapabilitiesKHR` and/or
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`supportedEncodeFeedbackFlags`,
    respectively:
    * `VK_VIDEO_ENCODE_FEEDBACK_AVERAGE_QUANTIZATION_BIT_KHR`.
    * `VK_VIDEO_ENCODE_FEEDBACK_MIN_QUANTIZATION_BIT_KHR`.
    * `VK_VIDEO_ENCODE_FEEDBACK_MAX_QUANTIZATION_BIT_KHR`.
    * `VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR`.
    * `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`.
    * `VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR`.
    * `VK_VIDEO_ENCODE_FEEDBACK_PICTURE_PARTITION_COUNT_BIT_KHR`.
**NOTE**
Support for `videoEncodeFeedback2` does not indicate that all video
encode profiles support per picture partition feedback and the new video
encode feedback flags.
Support for individual video encode profiles is subject to
video-profile-specific capabilities.

## Description

If the `VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VIDEO_ENCODE_FEEDBACK_2_FEATURES_KHR`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_KHR_video_encode_feedback2, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
