---
title: "VkVideoPictureResourceInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoPictureResourceInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoPictureResourceInfoKHR - Structure specifying the parameters of a video picture resource

## C Specification

The `VkVideoPictureResourceInfoKHR` structure is defined as:

```c
typedef struct VkVideoPictureResourceInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkOffset2D         codedOffset;
    VkExtent2D         codedExtent;
    uint32_t           baseArrayLayer;
    VkImageView        imageViewBinding;
} VkVideoPictureResourceInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `codedOffset` is the offset in texels of the image subregion to use.
  * `codedExtent` is the size in pixels of the coded image data.
  * `baseArrayLayer` is the array layer of the image view specified in
    `imageViewBinding` to use as the video picture resource.
  * `imageViewBinding` is an image view representing the video picture
    resource.

## Description

The image subresource referred to by such a structure is defined as the
image array layer index specified in `baseArrayLayer` relative to the
image subresource range the image view specified in `imageViewBinding`
was created with.

The meaning of the `codedOffset` and `codedExtent` depends on the
command and context the video picture resource is used in, as well as on the
used [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) and corresponding codec-specific
semantics, as described later.

A video picture resource is uniquely defined by the image subresource
referred to by an instance of this structure, together with the
`codedOffset` and `codedExtent` members that identify the image
subregion within the image subresource referenced corresponding to the video
picture resource according to the particular codec-specific semantics.

Accesses to image data within a video picture resource happen at the
granularity indicated by
[VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`pictureAccessGranularity`, as returned by
[vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles).
As a result, given an effective image subregion corresponding to a video
picture resource, the actual image subregion accessed may be larger than
that as it may include additional padding texels due to the picture access
granularity.
Any writes performed by video coding operations to such padding texels will
result in undefined: texel values.

Two video picture resources match if they refer to the same image
subresource and they specify identical `codedOffset` and
`codedExtent` values.

### Valid Usage
  * 
    `baseArrayLayer` must be less than the
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`subresourceRange`.layerCount specified
    when the image view `imageViewBinding` was created

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_PICTURE_RESOURCE_INFO_KHR`
*  `pNext` must be `NULL`
*  `imageViewBinding` must be a valid `VkImageView` handle

## See Also

reflink:VK_KHR_video_queue, `VkExtent2D`, `VkImageView`, `VkOffset2D`, [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoPictureResourceInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
