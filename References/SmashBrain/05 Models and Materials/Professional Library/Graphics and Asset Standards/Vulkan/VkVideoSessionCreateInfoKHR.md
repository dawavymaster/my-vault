---
title: "VkVideoSessionCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoSessionCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoSessionCreateInfoKHR - Structure specifying parameters of a newly created video session

## C Specification

The `VkVideoSessionCreateInfoKHR` structure is defined as:

```c
typedef struct VkVideoSessionCreateInfoKHR {
    VkStructureType                 sType;
    const void*                     pNext;
    uint32_t                        queueFamilyIndex;
    VkVideoSessionCreateFlagsKHR    flags;
    const VkVideoProfileInfoKHR*    pVideoProfile;
    VkFormat                        pictureFormat;
    VkExtent2D                      maxCodedExtent;
    VkFormat                        referencePictureFormat;
    uint32_t                        maxDpbSlots;
    uint32_t                        maxActiveReferencePictures;
    const VkExtensionProperties*    pStdHeaderVersion;
} VkVideoSessionCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `queueFamilyIndex` is the index of the queue family the created
    video session will be used with.
  * `flags` is a bitmask of [VkVideoSessionCreateFlagBitsKHR](VkVideoSessionCreateFlagBitsKHR.md)
    specifying creation flags.
  * `pVideoProfile` is a pointer to a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
    structure specifying the video profile the created video session will be
    used with.
  * `pictureFormat` is the image format the created video session will
    be used with.
    If `pVideoProfile`->videoCodecOperation specifies a decode
    operation, then `pictureFormat` is the image format of
    [decode output pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) usable with the
    created video session.
    If `pVideoProfile`->videoCodecOperation specifies an encode
    operation, then `pictureFormat` is the image format of
    [encode input pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) usable with the created
    video session.
  * `maxCodedExtent` is the maximum width and height of the coded frames
    the created video session will be used with.
  * `referencePictureFormat` is the image format of
    [reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) stored in the [DPB](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb) the
    created video session will be used with.
  * `maxDpbSlots` is the maximum number of [DPB Slots](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) that
    can be used with the created video session.
  * `maxActiveReferencePictures` is the maximum number of
    [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures) that can be
    used in a single video coding operation using the created video session.
  * `pStdHeaderVersion` is a pointer to a `VkExtensionProperties`
    structure requesting the Video Std header version to use for the
    `videoCodecOperation` specified in `pVideoProfile`.

## Description

### Valid Usage
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is
    not enabled or if [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`flags` does not
    include `VK_VIDEO_CAPABILITY_PROTECTED_CONTENT_BIT_KHR`, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified by `pVideoProfile`, then `flags` must not include
    `VK_VIDEO_SESSION_CREATE_PROTECTED_CONTENT_BIT_KHR`
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, then
    [`videoMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance1) must be enabled
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, then
    [`videoMaintenance2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance2) must be enabled
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, then
    `pVideoProfile`->videoCodecOperation must specify a decode
    operation
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    or `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`, then
    the [`videoEncodeQuantizationMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeQuantizationMap) feature must be enabled
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    or `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`, then
    `pVideoProfile`->videoCodecOperation must specify an encode
    operation
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`,
    then it must not also include
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`
  * 
    If [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_CAPABILITY_QUANTIZATION_DELTA_MAP_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile specified by `pVideoProfile`, then `flags` must not
    include
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
  * 
    If [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_CAPABILITY_EMPHASIS_MAP_BIT_KHR`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified by `pVideoProfile`, then `flags` must not include
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`
  * 
    `pVideoProfile`->videoCodecOperation must be supported by the queue
    family index specified in `queueFamilyIndex`, as reported in
    `VkQueueFamilyVideoPropertiesKHR`::`videoCodecOperations`
  * 
    `pVideoProfile` must be a [supported video
    profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-support)
  * 
    `maxDpbSlots` must be less than or equal to
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`maxDpbSlots`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified by `pVideoProfile`
  * 
    `maxActiveReferencePictures` must be less than or equal to
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`maxActiveReferencePictures`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile specified by `pVideoProfile`
  * 
    If either `maxDpbSlots` or `maxActiveReferencePictures` is `0`,
    then both must be `0`
  * 
    `maxCodedExtent` must be between
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`minCodedExtent` and
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`maxCodedExtent`, inclusive, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile specified by `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation specifies a decode operation
    and `maxActiveReferencePictures` is greater than `0`, then
    `referencePictureFormat` must be one of the supported decode DPB
    formats, as returned by
    [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) in
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format` when called with the
    `imageUsage` member of its `pVideoFormatInfo` parameter
    containing `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`, and with a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure specified in the `pNext`
    chain of its `pVideoFormatInfo` parameter whose `pProfiles`
    member contains an element matching `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation specifies an encode
    operation and `maxActiveReferencePictures` is greater than `0`, then
    `referencePictureFormat` must be one of the supported decode DPB
    formats, as returned by then `referencePictureFormat` must be one
    of the supported encode DPB formats, as returned by
    [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) in
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format` when called with the
    `imageUsage` member of its `pVideoFormatInfo` parameter
    containing `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`, and with a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure specified in the `pNext`
    chain of its `pVideoFormatInfo` parameter whose `pProfiles`
    member contains an element matching `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation specifies a decode
    operation, then `pictureFormat` must be one of the supported decode
    output formats, as returned by
    [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) in
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format` when called with the
    `imageUsage` member of its `pVideoFormatInfo` parameter
    containing `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`, and with a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure specified in the `pNext`
    chain of its `pVideoFormatInfo` parameter whose `pProfiles`
    member contains an element matching `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation specifies an encode
    operation, then `pictureFormat` must be one of the supported encode
    input formats, as returned by
    [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) in
    [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format` when called with the
    `imageUsage` member of its `pVideoFormatInfo` parameter
    containing `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`, and with a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure specified in the `pNext`
    chain of its `pVideoFormatInfo` parameter whose `pProfiles`
    member contains an element matching `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation specifies an encode
    operation, the `pNext` chain of this structure includes a
    `VkVideoEncodeSessionIntraRefreshCreateInfoKHR` structure, and its
    `intraRefreshMode` member is not
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_NONE_KHR`, then the
    [`videoEncodeIntraRefresh`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeIntraRefresh)
    feature must be enabled
  * 
    If `pVideoProfile`->videoCodecOperation specifies an encode
    operation, the `pNext` chain of this structure includes a
    `VkVideoEncodeSessionIntraRefreshCreateInfoKHR` structure, and its
    `intraRefreshMode` member is not
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_NONE_KHR`, then
    `intraRefreshMode` must specify one of the bits included in
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`intraRefreshModes`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile specified by `pVideoProfile`
  * 
    `pStdHeaderVersion`->extensionName must match
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`stdHeaderVersion`.extensionName, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile specified by `pVideoProfile`
  * 
    `pStdHeaderVersion`->specVersion must be less than or equal to
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`stdHeaderVersion`.specVersion, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile specified by `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    [`videoDecodeVP9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoDecodeVP9) feature must be
    enabled
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and the `pNext`
    chain of this structure includes a
    [VkVideoEncodeH264SessionCreateInfoKHR](VkVideoEncodeH264SessionCreateInfoKHR.md) structure, then its
    `maxLevelIdc` member must be less than or equal to
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`maxLevelIdc`, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified in `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the `pNext`
    chain of this structure includes a
    [VkVideoEncodeH265SessionCreateInfoKHR](VkVideoEncodeH265SessionCreateInfoKHR.md) structure, then its
    `maxLevelIdc` member must be less than or equal to
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxLevelIdc`, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified in `pVideoProfile`
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the
    [`videoEncodeAV1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeAV1) feature must be
    enabled
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the `pNext`
    chain of this structure includes a
    `VkVideoEncodeAV1SessionCreateInfoKHR` structure, then its
    `maxLevel` member must be less than or equal to
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxLevel`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified in `pVideoProfile`
  * 
    If the `pVideoProfile`->pNext chain includes a
    `VkVideoEncodeProfileRgbConversionInfoVALVE` structure, then the
    [`videoEncodeRgbConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeRgbConversion)
    feature must be enabled
  * 
    If a `VkVideoEncodeProfileRgbConversionInfoVALVE` structure is
    included in the `pNext` chain of `pVideoProfile` and
    `VkVideoEncodeProfileRgbConversionInfoVALVE`::`performEncodeRgbConversion`
    is enabled, a [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md)
    structure must be included in the `pNext` chain of
    `VkVideoSessionCreateInfoKHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_SESSION_CREATE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkVideoEncodeAV1SessionCreateInfoKHR`, [VkVideoEncodeH264SessionCreateInfoKHR](VkVideoEncodeH264SessionCreateInfoKHR.md), [VkVideoEncodeH265SessionCreateInfoKHR](VkVideoEncodeH265SessionCreateInfoKHR.md), `VkVideoEncodeSessionIntraRefreshCreateInfoKHR`, or [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkVideoSessionCreateFlagBitsKHR](VkVideoSessionCreateFlagBitsKHR.md) values
*  `pVideoProfile` must be a valid pointer to a valid [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure
*  `pictureFormat` must be a valid [VkFormat](VkFormat.md) value
*  `referencePictureFormat` must be a valid [VkFormat](VkFormat.md) value
*  `pStdHeaderVersion` must be a valid pointer to a valid `VkExtensionProperties` structure

## See Also

reflink:VK_KHR_video_queue, `VkExtensionProperties`, `VkExtent2D`, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), tlink:VkVideoSessionCreateFlagsKHR, [vkCreateVideoSessionKHR](vkCreateVideoSessionKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoSessionCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264SessionCreateInfoKHR](VkVideoEncodeH264SessionCreateInfoKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265SessionCreateInfoKHR](VkVideoEncodeH265SessionCreateInfoKHR.md), [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md), [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md), [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [VkVideoSessionCreateFlagBitsKHR](VkVideoSessionCreateFlagBitsKHR.md), [vkCreateVideoSessionKHR](vkCreateVideoSessionKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md).
