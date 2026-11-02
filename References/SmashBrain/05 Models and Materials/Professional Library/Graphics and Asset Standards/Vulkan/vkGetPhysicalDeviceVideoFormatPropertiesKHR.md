---
title: "vkGetPhysicalDeviceVideoFormatPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceVideoFormatPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceVideoFormatPropertiesKHR - Query supported video decode and encode image formats and capabilities

## C Specification

To enumerate the supported video formats and corresponding capabilities for
a specific video profile, call:

```c
VkResult vkGetPhysicalDeviceVideoFormatPropertiesKHR(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceVideoFormatInfoKHR*   pVideoFormatInfo,
    uint32_t*                                   pVideoFormatPropertyCount,
    VkVideoFormatPropertiesKHR*                 pVideoFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    video format properties.
  * `pVideoFormatInfo` is a pointer to a
    `VkPhysicalDeviceVideoFormatInfoKHR` structure specifying the usage
    and video profiles for which supported image formats and capabilities
    are returned.
  * `pVideoFormatPropertyCount` is a pointer to an integer related to
    the number of video format properties available or queried, as described
    below.
  * `pVideoFormatProperties` is a pointer to an array of
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) structures in which supported image
    formats and capabilities are returned.

## Description

If `pVideoFormatProperties` is `NULL`, then the number of video format
properties supported for the given `physicalDevice` is returned in
`pVideoFormatPropertyCount`.
Otherwise, `pVideoFormatPropertyCount` must point to a variable set by
the application to the number of elements in the
`pVideoFormatProperties` array, and on return the variable is
overwritten with the number of values actually written to
`pVideoFormatProperties`.
If the value of `pVideoFormatPropertyCount` is less than the number of
video format properties supported, at most `pVideoFormatPropertyCount`
values will be written to `pVideoFormatProperties`, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the available values were returned.

Video format properties are always queried with respect to a specific set of
video profiles.
These are specified by chaining the [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
structure to `pVideoFormatInfo`.

For most use cases, the images are used by a single video session and a
single video profile is provided.
For a use case such as video transcoding, where a decode session output
image can be used as encode input in one or more encode sessions, multiple
video profiles corresponding to the video sessions that will share the image
must be provided.

If any of the [video profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) specified via
[VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)::`pProfiles` are not supported, then
this command returns one of the [video-profile-specific error codes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-error-codes).
Furthermore, if `VkPhysicalDeviceVideoFormatInfoKHR`::`imageUsage`
includes any image usage flags not supported by the specified video
profiles, then this command returns
`VK_ERROR_IMAGE_USAGE_NOT_SUPPORTED_KHR`.

If the decode capability flags include
`VK_VIDEO_DECODE_CAPABILITY_DPB_AND_OUTPUT_COINCIDE_BIT_KHR`, then
querying video format properties that support both decode DPB and output
usage can be done by including both
`VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR` and
`VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` in
`VkPhysicalDeviceVideoFormatInfoKHR`::`imageUsage`.
However, even in this case, querying video format properties with
`VkPhysicalDeviceVideoFormatInfoKHR`::`imageUsage` including only
`VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR` or
`VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` will also return formats
supporting both.

**NOTE**
This enables applications to be able to query all formats supporting
`VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR` and/or
`VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` by just including one of the
flags, respectively, regardless of whether the implementation supports
`VK_VIDEO_DECODE_CAPABILITY_DPB_AND_OUTPUT_COINCIDE_BIT_KHR`,
`VK_VIDEO_DECODE_CAPABILITY_DPB_AND_OUTPUT_DISTINCT_BIT_KHR`, or both.
This makes enumerating decode DPB and output formats simpler and unified.

The `imageUsage` member of the `VkPhysicalDeviceVideoFormatInfoKHR`
structure specifies the expected video usage flags that the returned video
formats must support.
Correspondingly, the `imageUsageFlags` member of each
[VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) structure returned will contain at least
the same set of image usage flags.

If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, `usage` from that structure specifies the expected video
usage flags instead of
`VkPhysicalDeviceVideoFormatInfoKHR`::`imageUsage`.

If the implementation supports using images of a particular format in
operations other than video decode/encode then the `imageUsageFlags`
member of the corresponding [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) structure
returned will include additional image usage flags indicating that.

**NOTE**
For most use cases, only decode or encode related usage flags are going to
be specified.
For a use case such as transcode, if the image were to be shared between
decode and encode session(s), then both decode and encode related usage
flags can be set.

Multiple [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) entries may be returned with the
same `format` member with different `componentMapping`,
`imageType`, or `imageTiling` values, as described later.

If `VkPhysicalDeviceVideoFormatInfoKHR`::`imageUsage` includes
`VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
`VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, multiple
[VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) entries may be returned with the same
`format`, `componentMapping`, `imageType`, and `imageTiling`
member values, but different `quantizationMapTexelSize` returned in the
[VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md) structure, if one is
included in the [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`pNext` chain, when
the queried [quantization map type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map) supports
multiple distinct [quantization map
texel sizes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map-texel-size).

In addition, a different set of [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) entries
may be returned depending on the `imageUsage` member of the
`VkPhysicalDeviceVideoFormatInfoKHR` structure, even for the same set of
video profiles, for example, based on whether encode input, encode DPB,
decode output, and/or decode DPB usage is requested.

The application can select the parameters returned in the
[VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) entries and use compatible parameters when
creating the input, output, and DPB images.
The implementation will report all image creation and usage flags that are
valid for images used with the requested video profiles but applications
should create images only with those that are necessary for the particular
use case.

Before creating an image, the application can obtain the complete set of
supported image format features by calling
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) using parameters derived
from the members of one of the reported [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)
entries and adding the same [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure to the
`pNext` chain of [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md).

The following applies to all [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) entries
returned by `vkGetPhysicalDeviceVideoFormatPropertiesKHR`:

  * [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) must succeed when called
    with [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format`
  * If [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageTiling` is
    `VK_IMAGE_TILING_OPTIMAL`, then the `optimalTilingFeatures`
    returned by [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) must include all
    format features required by the image usage flags reported in
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageUsageFlags` for the format,
    as indicated in the [Format
    Feature Dependent Usage Flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#format-feature-dependent-usage-flags) section.
  * If [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageTiling` is
    `VK_IMAGE_TILING_LINEAR`, then the `linearTilingFeatures`
    returned by [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) must include all
    format features required by the image usage flags reported in
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageUsageFlags` for the format,
    as indicated in the [Format
    Feature Dependent Usage Flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#format-feature-dependent-usage-flags) section.
  * [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) must succeed when
    called with a [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) structure
    containing the following information:
    * The `pNext` chain including the same
     [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure used to call
     `vkGetPhysicalDeviceVideoFormatPropertiesKHR`.
    * `format` set to the value of
     [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format`.
    * `type` set to the value of
     [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageType`.
    * `tiling` set to the value of
     [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageTiling`.
    * `usage` set to the value of
     [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageUsageFlags`.
    * `flags` set to the value of
     [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageCreateFlags`.

The `componentMapping` member of [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)
defines the ordering of the {YCbCr} color channels from the perspective of
the video codec operations specified in [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md).
For example, if the implementation produces video decode output with the
format `VK_FORMAT_G8_B8R8_2PLANE_420_UNORM` where the blue and red
chrominance channels are swapped then the `componentMapping` member of
the corresponding [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) structure will have the
following member values:

```c++
components.r = VK_COMPONENT_SWIZZLE_B;        // Cb component
components.g = VK_COMPONENT_SWIZZLE_IDENTITY; // Y component
components.b = VK_COMPONENT_SWIZZLE_R;        // Cr component
components.a = VK_COMPONENT_SWIZZLE_IDENTITY; // unused, defaults to 1.0
```

### Valid Usage
  * 
    The `pNext` chain of `pVideoFormatInfo` must include a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure with `profileCount`
    greater than `0`
  * 
    If the `pNext` chain of `pVideoFormatInfo` includes a
    `VkVideoEncodeProfileRgbConversionInfoVALVE` structure, then the
    [`videoEncodeRgbConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeRgbConversion)
    feature must be supported

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pVideoFormatInfo` must be a valid pointer to a valid `VkPhysicalDeviceVideoFormatInfoKHR` structure
*  `pVideoFormatPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pVideoFormatPropertyCount` is not `0`, and `pVideoFormatProperties` is not `NULL`, `pVideoFormatProperties` must be a valid pointer to an array of `pVideoFormatPropertyCount` [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md) structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_IMAGE_USAGE_NOT_SUPPORTED_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`
* `VK_ERROR_VIDEO_PICTURE_LAYOUT_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_CODEC_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_FORMAT_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_OPERATION_NOT_SUPPORTED_KHR`

## See Also

reflink:VK_KHR_video_queue, [VkPhysicalDevice](VkPhysicalDevice.md), `VkPhysicalDeviceVideoFormatInfoKHR`, [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceVideoFormatPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkResult](VkResult.md), [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md), [VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md), [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
