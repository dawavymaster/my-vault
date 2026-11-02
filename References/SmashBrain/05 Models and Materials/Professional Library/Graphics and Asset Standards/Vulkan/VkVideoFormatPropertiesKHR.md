---
title: "VkVideoFormatPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoFormatPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoFormatPropertiesKHR - Structure enumerating the video image formats

## C Specification

The `VkVideoFormatPropertiesKHR` structure is defined as:

```c
typedef struct VkVideoFormatPropertiesKHR {
    VkStructureType       sType;
    void*                 pNext;
    VkFormat              format;
    VkComponentMapping    componentMapping;
    VkImageCreateFlags    imageCreateFlags;
    VkImageType           imageType;
    VkImageTiling         imageTiling;
    VkImageUsageFlags     imageUsageFlags;
} VkVideoFormatPropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `format` is a [VkFormat](VkFormat.md) that specifies the format that can be
    used with the specified video profiles and image usages.
  * `componentMapping` defines the color channel order used for the
    format.
    `format` along with `componentMapping` describe how the color
    channels are ordered when producing video decoder output or are expected
    to be ordered in video encoder input, when applicable.
    If the `format` reported does not require component swizzling then
    all members of `componentMapping` will be set to
    `VK_COMPONENT_SWIZZLE_IDENTITY`.
  * `imageCreateFlags` is a bitmask of [VkImageCreateFlagBits](VkImageCreateFlagBits.md)
    specifying the supported image creation flags for the format.
  * `imageType` is a `VkImageType` that specifies the image type the
    format can be used with.
  * `imageTiling` is a `VkImageTiling` that specifies the image
    tiling the format can be used with.
  * `imageUsageFlags` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md)
    specifying the supported image usage flags for the format.

## Description

Only create flags representable in [VkImageCreateFlagBits](VkImageCreateFlagBits.md) are returned
in `imageCreateFlags`.
If the `pNext` chain includes a [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)
structure, all create flags are returned in
[VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)::`flags`.

Only usage flags representable in [VkImageUsageFlagBits](VkImageUsageFlagBits.md) are returned in
`imageUsageFlags`.
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, all usage flags are returned in
[VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_FORMAT_PROPERTIES_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkVideoFormatAV1QuantizationMapPropertiesKHR](VkVideoFormatAV1QuantizationMapPropertiesKHR.md), [VkVideoFormatH265QuantizationMapPropertiesKHR](VkVideoFormatH265QuantizationMapPropertiesKHR.md), or [VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_video_queue, [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), tlink:VkImageCreateFlags, `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoFormatPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), [VkImageCreateFlagBits](VkImageCreateFlagBits.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkStructureType](VkStructureType.md), [VkVideoFormatAV1QuantizationMapPropertiesKHR](VkVideoFormatAV1QuantizationMapPropertiesKHR.md), [VkVideoFormatH265QuantizationMapPropertiesKHR](VkVideoFormatH265QuantizationMapPropertiesKHR.md), [VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md).
