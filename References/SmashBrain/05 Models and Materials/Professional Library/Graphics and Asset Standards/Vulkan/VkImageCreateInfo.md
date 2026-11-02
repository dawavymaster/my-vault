---
title: "VkImageCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageCreateInfo - Structure specifying the parameters of a newly created image object

## C Specification

The `VkImageCreateInfo` structure is defined as:

```c
typedef struct VkImageCreateInfo {
    VkStructureType          sType;
    const void*              pNext;
    VkImageCreateFlags       flags;
    VkImageType              imageType;
    VkFormat                 format;
    VkExtent3D               extent;
    uint32_t                 mipLevels;
    uint32_t                 arrayLayers;
    VkSampleCountFlagBits    samples;
    VkImageTiling            tiling;
    VkImageUsageFlags        usage;
    VkSharingMode            sharingMode;
    uint32_t                 queueFamilyIndexCount;
    const uint32_t*          pQueueFamilyIndices;
    VkImageLayout            initialLayout;
} VkImageCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) describing
    additional parameters of the image.
  * `imageType` is a `VkImageType` value specifying the basic
    dimensionality of the image.
    Layers in array textures do not count as a dimension for the purposes of
    the image type.
  * `format` is a [VkFormat](VkFormat.md) describing the format and type of the
    texel blocks that will be contained in the image.
  * `extent` is a `VkExtent3D` describing the number of
    texels/pixels in each dimension of the base level.
  * `mipLevels` describes the number of levels of detail available for
    minified sampling of the image.
  * `arrayLayers` is the number of layers in the image.
  * `samples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value specifying the
    number of [samples per texel](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling).
  * `tiling` is a `VkImageTiling` value specifying the tiling
    arrangement of the texel blocks in memory.
  * `usage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) describing the
    intended usage of the image.
  * `sharingMode` is a [VkSharingMode](VkSharingMode.md) value specifying the sharing
    mode of the image when it will be accessed by multiple queue families.
  * `queueFamilyIndexCount` is the number of entries in the
    `pQueueFamilyIndices` array.
  * `pQueueFamilyIndices` is a pointer to an array of queue families
    that will access this image.
    It is ignored if `sharingMode` is not
    `VK_SHARING_MODE_CONCURRENT`.
  * `initialLayout` is a [VkImageLayout](VkImageLayout.md) value specifying the
    initial [VkImageLayout](VkImageLayout.md) of all image subresources of the image.
    See [Image Layouts](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-layouts).

## Description

`flags` defines the [effective create
flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-effective-flags) for the image.
If the `pNext` chain includes a [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)
structure, `flags` is ignored, and the effective create flags are
defined by [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)::`flags`.

`usage` defines the [effective usage
flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-effective-flags) for the image.
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, `usage` is ignored, and the effective usage flags are defined
by [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`.

Images created with `tiling` equal to `VK_IMAGE_TILING_LINEAR` have
further restrictions on their limits and capabilities compared to images
created with `tiling` equal to `VK_IMAGE_TILING_OPTIMAL`.
Creation of images with tiling `VK_IMAGE_TILING_LINEAR` may not be
supported unless other parameters meet all of the constraints:

  * `imageType` is `VK_IMAGE_TYPE_2D`
  * `format` is not a depth/stencil format
  * `mipLevels` is 1
  * `arrayLayers` is 1
  * `samples` is `VK_SAMPLE_COUNT_1_BIT`
  * `usage` only includes `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` and/or
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT`

Images created with one of the [formats that require a sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion) have further
restrictions on their limits and capabilities compared to images created
with other formats.
Creation of images with a format requiring
[{YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion) may not
be supported unless other parameters meet all of the constraints:

  * `imageType` is `VK_IMAGE_TYPE_2D`
  * `mipLevels` is 1
  * `arrayLayers` is 1, unless
    the [`ycbcrImageArrays`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcrImageArrays) feature is
    enabled, or
    otherwise indicated by
    [VkImageFormatProperties](VkImageFormatProperties.md)::`maxArrayLayers`, as returned by
    [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md)
  * `samples` is `VK_SAMPLE_COUNT_1_BIT`

Images created with the `VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM` usage flag
set have further restrictions on their limits and capabilities compared to
images created without this flag.
Creation of images with usage including
`VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM` may not be supported unless
parameters meet all of the constraints:

  * `flags` is 0 or only includes `VK_IMAGE_CREATE_ALIAS_BIT`
  * `imageType` is `VK_IMAGE_TYPE_2D`
  * `mipLevels` is 1
  * `arrayLayers` is 1
  * `samples` is `VK_SAMPLE_COUNT_1_BIT`
  * `tiling` is `VK_IMAGE_TILING_OPTIMAL`
  * `usage` includes `VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM` and any
    valid combination of the following `VK_IMAGE_USAGE_SAMPLED_BIT`,
    `VK_IMAGE_USAGE_STORAGE_BIT`,
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`

Implementations may support additional limits and capabilities beyond those
listed above.

To determine the set of valid `usage` bits for a given format, call
`vkGetPhysicalDeviceFormatProperties`.

If the size of the resultant image would exceed `maxResourceSize`, then
`vkCreateImage` must fail and return
`VK_ERROR_OUT_OF_DEVICE_MEMORY`.
This failure may occur even when all image creation parameters satisfy
their valid usage requirements.

If the implementation reports `VK_TRUE` in
[VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md)::`identicalMemoryTypeRequirements`,
usage of `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` must not affect the memory
type requirements of the image as described in
[Sparse Resource Memory Requirements](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-memory-requirements) and
[Resource Memory Association](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-association).

**NOTE**
For images created without the `VK_IMAGE_CREATE_EXTENDED_USAGE_BIT` flag
set, a `usage` bit is valid if it is supported for the format the image
is created with.

For images created with `VK_IMAGE_CREATE_EXTENDED_USAGE_BIT` a
`usage` bit is valid if it is supported for at least one of the formats
a `VkImageView` created from the image can have (see
[Image Views](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views) for more detail).

### Image Creation Limits
Valid values for some image creation parameters are limited by a numerical
upper bound or by inclusion in a bitset.
For example, `VkImageCreateInfo`::`arrayLayers` is limited by
`imageCreateMaxArrayLayers`, defined below; and
`VkImageCreateInfo`::`samples` is limited by
`imageCreateSampleCounts`, also defined below.

Several limiting values are defined below, as well as assisting values from
which the limiting values are derived.
The limiting values are referenced by the relevant valid usage statements of
`VkImageCreateInfo`.

  * Let `uint64_t imageCreateDrmFormatModifiers[]` be the set of
    [Linux DRM format modifiers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier) that the
    resultant image may have.
    * If `tiling` is not `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`,
     then `imageCreateDrmFormatModifiers` is empty.
    * If `VkImageCreateInfo`::`pNext` contains
     [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md), then
     `imageCreateDrmFormatModifiers` contains exactly one modifier,
     [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md)::`drmFormatModifier`.
    * If `VkImageCreateInfo`::`pNext` contains
     [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md), then
     `imageCreateDrmFormatModifiers` contains the entire array
     [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md)::`pDrmFormatModifiers`.

  * Let `VkBool32 imageCreateMaybeLinear` indicate if the resultant image
    may be [linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource).
    * If `tiling` is `VK_IMAGE_TILING_LINEAR`, then
     `imageCreateMaybeLinear` is `VK_TRUE`.
    * If `tiling` is `VK_IMAGE_TILING_OPTIMAL`, then
     `imageCreateMaybeLinear` is `VK_FALSE`.
    * If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then
     `imageCreateMaybeLinear` is `VK_TRUE` if and only if
     `imageCreateDrmFormatModifiers` contains
     etext:DRM_FORMAT_MOD_LINEAR.

  * Let `VkFormatFeatureFlags imageCreateFormatFeatures` be the set of valid
    _format features_ available during image creation.
    * If `tiling` is `VK_IMAGE_TILING_LINEAR`, then
     `imageCreateFormatFeatures` is the value of
     [VkFormatProperties](VkFormatProperties.md)::`linearTilingFeatures` found by calling
     `vkGetPhysicalDeviceFormatProperties` with parameter `format`
     equal to `VkImageCreateInfo`::`format`.
    * If `tiling` is `VK_IMAGE_TILING_OPTIMAL`,
     and if the `pNext` chain includes no
     [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
     or
     [VkExternalFormatQNX](VkExternalFormatQNX.md)
     structure with non-zero `externalFormat`,
     then `imageCreateFormatFeatures` is the value of
     [VkFormatProperties](VkFormatProperties.md)::`optimalTilingFeatures` found by calling
     `vkGetPhysicalDeviceFormatProperties` with parameter `format`
     equal to `VkImageCreateInfo`::`format`.
    * If `tiling` is `VK_IMAGE_TILING_OPTIMAL`, and if the
     `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure
     with non-zero `externalFormat`, then
     `imageCreateFormatFeatures` is empty.
    * If `tiling` is `VK_IMAGE_TILING_OPTIMAL`, and if the
     `pNext` chain includes a [VkExternalFormatQNX](VkExternalFormatQNX.md) structure with
     non-zero `externalFormat`, then `imageCreateFormatFeatures` is
     the value of
     [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md)::`formatFeatures` obtained
     by `vkGetScreenBufferPropertiesQNX` with a matching
     `externalFormat` value.
    * If the `pNext` chain includes a
     `VkBufferCollectionImageCreateInfoFUCHSIA` structure, then
     `imageCreateFormatFeatures` is the value of
     [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md)::`formatFeatures` found
     by calling [vkGetBufferCollectionPropertiesFUCHSIA](vkGetBufferCollectionPropertiesFUCHSIA.md) with a
     parameter `collection` equal to
     `VkBufferCollectionImageCreateInfoFUCHSIA`::`collection`
    * If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then
     the value of `imageCreateFormatFeatures` is found by calling
     [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) with `format` equal to
     `VkImageCreateInfo`::`format` and with
     [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md) chained into
     `VkFormatProperties2`; by collecting all members of the returned
     array
     [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md)::`pDrmFormatModifierProperties`
     whose `drmFormatModifier` belongs to
     `imageCreateDrmFormatModifiers`; and by taking the bitwise
     intersection, over the collected array members, of
     `drmFormatModifierTilingFeatures`.
     The resultant `imageCreateFormatFeatures` may be empty.

  * Let `VkImageFormatProperties2 imageCreateImageFormatPropertiesList[]` be
    defined as follows.
    * If `VkImageCreateInfo`::`pNext` contains no
     [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
     or
     [VkExternalFormatQNX](VkExternalFormatQNX.md)
     structure with non-zero `externalFormat`, then
     `imageCreateImageFormatPropertiesList` is
     the list of structures obtained by calling
     [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), possibly multiple
     times, as follows:
  *** The parameters [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`format`,
      `imageType`, `tiling`, `usage`, and `flags` must be
      equal to those in `VkImageCreateInfo`.
  *** If `VkImageCreateInfo`::`pNext` contains a
      [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure whose
      `handleTypes` is not `0`, then
      [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` must contain a
      [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md) structure whose
      `handleType` is not `0`; and
      [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) must be called for
      each handle type in
      [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes`, successively
      setting
      [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md)::`handleType` on
      each call.
  *** If `VkImageCreateInfo`::`pNext` contains no
      [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure, or contains a
      structure whose `handleTypes` is `0`, then
      [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` must either
      contain no [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md) structure, or
      contain a structure whose `handleType` is `0`.
  *** If `VkImageCreateInfo`::`pNext` contains a
      [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure then
      [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` must also contain
      the same [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure on each call.
  *** If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`,
      then:
  **** [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` must contain a
       [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md) structure where
       `sharingMode` is equal to
       `VkImageCreateInfo`::`sharingMode`;
  **** if `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
       `queueFamilyIndexCount` and `pQueueFamilyIndices` must be
       equal to those in `VkImageCreateInfo`;
  **** if `flags` contains `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`,
       then the [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure included in the
       `pNext` chain of [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) must be
       equivalent to the one included in the `pNext` chain of
       `VkImageCreateInfo`;
  **** if `VkImageCreateInfo`::`pNext` contains a
       [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md) structure, then the
       [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` chain must
       contain an equivalent structure;
  **** [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) must be called for
       each modifier in `imageCreateDrmFormatModifiers`, successively
       setting
       [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md)::`drmFormatModifier`
       on each call.
  *** If `tiling` is not `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`,
      then [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` must contain
      no [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md) structure.
  *** If any call to [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) returns
      an error, then `imageCreateImageFormatPropertiesList` is defined
      to be the empty list.
    * If `VkImageCreateInfo`::`pNext` contains a
     [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure with non-zero
     `externalFormat`, then `imageCreateImageFormatPropertiesList`
     contains a single element where:
  *** [VkImageFormatProperties](VkImageFormatProperties.md)::`maxMipLevels` is
      ${lfloor}log~2~(max(`extent`.width, `extent`.height,
      `extent`.depth)){rfloor} {plus} 1$.
  *** [VkImageFormatProperties](VkImageFormatProperties.md)::`maxArrayLayers` is
      [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxImageArrayLayers`.
  *** Each component of [VkImageFormatProperties](VkImageFormatProperties.md)::`maxExtent` is
      [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxImageDimension2D`.
  *** [VkImageFormatProperties](VkImageFormatProperties.md)::`sampleCounts` contains exactly
      `VK_SAMPLE_COUNT_1_BIT`.

  * Let `uint32_t imageCreateMaxMipLevels` be
    the minimum value of [VkImageFormatProperties](VkImageFormatProperties.md)::`maxMipLevels`
    in `imageCreateImageFormatPropertiesList`.
    The value is undefined: if `imageCreateImageFormatPropertiesList` is
    empty.

  * Let `uint32_t imageCreateMaxArrayLayers` be
    the minimum value of [VkImageFormatProperties](VkImageFormatProperties.md)::`maxArrayLayers`
    in `imageCreateImageFormatPropertiesList`.
    The value is undefined: if `imageCreateImageFormatPropertiesList` is
    empty.

  * Let `VkExtent3D imageCreateMaxExtent` be
    the component-wise minimum over all
    [VkImageFormatProperties](VkImageFormatProperties.md)::`maxExtent` values in
    `imageCreateImageFormatPropertiesList`.
    The value is undefined: if `imageCreateImageFormatPropertiesList` is
    empty.

  * Let `VkSampleCountFlags imageCreateSampleCounts` be
    the intersection of each
    [VkImageFormatProperties](VkImageFormatProperties.md)::`sampleCounts` in
    `imageCreateImageFormatPropertiesList`.
    The value is undefined: if `imageCreateImageFormatPropertiesList` is
    empty.

  * Let `VkVideoFormatPropertiesKHR videoFormatProperties[]` be defined as
    follows.
    * If `VkImageCreateInfo`::`pNext` contains a
     [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure, then `videoFormatProperties`
     is the list of structures obtained by calling
     [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) with
     `VkPhysicalDeviceVideoFormatInfoKHR`::`imageUsage` equal to the
     `usage` member of `VkImageCreateInfo` and
     `VkPhysicalDeviceVideoFormatInfoKHR`::`pNext` containing the
     same [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure chained to
     `VkImageCreateInfo`.
    * If `VkImageCreateInfo`::`pNext` contains no
     [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure, then `videoFormatProperties`
     is an empty list.
  * Let `VkBool32 supportedVideoFormat` indicate if the image parameters are
    supported by the specified video profiles.
    * `supportedVideoFormat` is `VK_TRUE` if there exists an element in
     the `videoFormatProperties` list for which all of the following
     conditions are true:
  *** `VkImageCreateInfo`::`format` equals
      [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`format`.
  *** `VkImageCreateInfo`::`flags` only contains
      `VK_IMAGE_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR` and/or
      bits also set in
      [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageCreateFlags`.
  *** `VkImageCreateInfo`::`imageType` equals
      [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageType`.
  *** `VkImageCreateInfo`::`tiling` equals
      [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageTiling`.
  *** `VkImageCreateInfo`::`usage` only contains bits also set in
      [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageUsageFlags`, or
      `VkImageCreateInfo`::`flags` includes
      `VK_IMAGE_CREATE_EXTENDED_USAGE_BIT`.
    * Otherwise `supportedVideoFormat` is `VK_FALSE`.

### Valid Usage
  * 
    Each of the following values (as described in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits)) must not be
    undefined: : `imageCreateMaxMipLevels`,
    `imageCreateMaxArrayLayers`, `imageCreateMaxExtent`, and
    `imageCreateSampleCounts`
  * 
    If `sharingMode` is `VK_SHARING_MODE_CONCURRENT`,
    `pQueueFamilyIndices` must be a valid pointer to an array of
    `queueFamilyIndexCount` `uint32_t` values
  * 
    If the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is enabled
    and `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
    `queueFamilyIndexCount` must be greater than `0`
  * 
    If
    the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is not
    enabled and
    `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
    `queueFamilyIndexCount` must be greater than `1`
  * 
    If `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, each element
    of `pQueueFamilyIndices` must be unique and must be less than
    `pQueueFamilyPropertyCount` returned by either
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md) or
    [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md) for the
    `physicalDevice` that was used to create `device`
  * 
    If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure, and its `externalFormat` member is non-zero, the
    `format` must be `VK_FORMAT_UNDEFINED`
  * 
    If the `pNext` chain does not include a
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure, or does and its
    `externalFormat` member is `0`, the `format` must not be
    `VK_FORMAT_UNDEFINED`
  * 
    `extent`.width must be greater than `0`
  * 
    `extent`.height must be greater than `0`
  * 
    `extent`.depth must be greater than `0`
  * 
    `mipLevels` must be greater than `0`
  * 
    `arrayLayers` must be greater than `0`
  * 
    If `flags` contains `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT`,
    `imageType` must be `VK_IMAGE_TYPE_2D`
  * 
    If `flags` contains `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT`,
    `extent`.width and `extent`.height must be equal
  * 
    If `flags` contains `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT`,
    `arrayLayers` must be greater than or equal to 6
  * 
    If the [zeroInitializeDeviceMemory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-zeroInitializeDeviceMemory) feature is not enabled, `initialLayout`
    must not be `VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`
  * 
    If `usage` contains
    `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT`, `imageType` must
    be `VK_IMAGE_TYPE_2D`
  * 
    If `flags` contains `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT`,
    `imageType` must be `VK_IMAGE_TYPE_3D`
  * 
    If `flags` contains `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT`,
    `flags` must not include `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`,
    `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`, or
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT`, `imageType` must
    be `VK_IMAGE_TYPE_3D`
  * 
    If `flags` contains `VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT`
and either the [`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is not
enabled on the device or
[`image2DViewOf3DSparse`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-image2DViewOf3DSparse) is
`VK_FALSE`
    , `flags` must not include
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`,
    `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`, or
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    `extent`.width must be less than or equal to
    `imageCreateMaxExtent`.width (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits))
  * 
    `extent`.height must be less than or equal to
    `imageCreateMaxExtent`.height (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits))
  * 
    `extent`.depth must be less than or equal to
    `imageCreateMaxExtent`.depth (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits))
  * 
    If `imageType` is `VK_IMAGE_TYPE_1D`, both `extent`.height
    and `extent`.depth must be `1`
  * 
    If `imageType` is `VK_IMAGE_TYPE_2D`, `extent`.depth must
    be `1`
  * 
    `mipLevels` must be less than or equal to the number of levels in
    the complete mipmap chain based on $`extent`.width$,
    $`extent`.height$, and $`extent`.depth$
  * 
    `mipLevels` must be less than or equal to
    `imageCreateMaxMipLevels` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits))
  * 
    `arrayLayers` must be less than or equal to
    `imageCreateMaxArrayLayers` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits))
  * 
    If `imageType` is `VK_IMAGE_TYPE_3D`, `arrayLayers` must be
    `1`
  * 
    If `samples` is not `VK_SAMPLE_COUNT_1_BIT`, then
    `imageType` must be `VK_IMAGE_TYPE_2D`, `flags` must not
    contain `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT`, `mipLevels` must
    be equal to `1`, and `imageCreateMaybeLinear` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits)) must be
    `VK_FALSE`
  * 
    If `samples` is not `VK_SAMPLE_COUNT_1_BIT`, `usage` must
    not contain `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT`
  * 
    If `usage` includes `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`,
    then bits other than `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, and
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` must not be set
  * 
    If `usage` includes `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`, `extent`.width must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxFramebufferWidth`
  * 
    If `usage` includes `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`, `extent`.height must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxFramebufferHeight`
  * 
    If the [`fragmentDensityMapOffset`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapOffset) feature is not enabled and `usage`
    includes `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT`,
    `extent`.width must be less than or equal to
    $\left\lceil{\frac{maxFramebufferWidth}{minFragmentDensityTexelSize_{width}}}\right\rceil$
  * 
    If the [`fragmentDensityMapOffset`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapOffset) feature is not enabled and `usage`
    includes `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT`,
    `extent`.height must be less than or equal to
    $\left\lceil{\frac{maxFramebufferHeight}{minFragmentDensityTexelSize_{height}}}\right\rceil$
  * 
    If `usage` includes `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`,
    `usage` must also contain at least one of
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`
  * 
    `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value that is
    set in `imageCreateSampleCounts` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits))
  * 
    If the [`shaderStorageImageMultisample`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderStorageImageMultisample) feature is not enabled, and
    `usage` contains `VK_IMAGE_USAGE_STORAGE_BIT`, `samples`
    must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the [`sparseBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseBinding) feature is not
    enabled, `flags` must not contain
    `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`
  * 
    If the [`sparseResidencyAliased`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidencyAliased)
    feature is not enabled, `flags` must not contain
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`
  * 
    If `tiling` is `VK_IMAGE_TILING_LINEAR`, `flags` must not
    contain `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If `imageType` is `VK_IMAGE_TYPE_1D`, `flags` must not
    contain `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidencyImage2D`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidencyImage2D)
    feature is not enabled, and `imageType` is `VK_IMAGE_TYPE_2D`,
    `flags` must not contain `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidencyImage3D`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidencyImage3D)
    feature is not enabled, and `imageType` is `VK_IMAGE_TYPE_3D`,
    `flags` must not contain `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidency2Samples`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidency2Samples) feature is not enabled, `imageType`
    is `VK_IMAGE_TYPE_2D`, and `samples` is
    `VK_SAMPLE_COUNT_2_BIT`, `flags` must not contain
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidency4Samples`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidency4Samples) feature is not enabled, `imageType`
    is `VK_IMAGE_TYPE_2D`, and `samples` is
    `VK_SAMPLE_COUNT_4_BIT`, `flags` must not contain
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidency8Samples`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidency8Samples) feature is not enabled, `imageType`
    is `VK_IMAGE_TYPE_2D`, and `samples` is
    `VK_SAMPLE_COUNT_8_BIT`, `flags` must not contain
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidency16Samples`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidency16Samples) feature is not enabled, `imageType`
    is `VK_IMAGE_TYPE_2D`, and `samples` is
    `VK_SAMPLE_COUNT_16_BIT`, `flags` must not contain
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If `flags` contains `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT` or
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`, it must also contain
    `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`
  * 
    If any of the bits `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`,
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT` are set,
    `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT` must not also be set
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is
    not enabled, `flags` must not contain
    `VK_IMAGE_CREATE_PROTECTED_BIT`
  * 
    If any of the bits `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`,
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT` are set,
    `VK_IMAGE_CREATE_PROTECTED_BIT` must not also be set
  * 
    If the `pNext` chain includes a
    `VkExternalMemoryImageCreateInfoNV` structure, it must not contain
    a [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure, its `handleTypes`
    member must only contain bits that are also in
    `VkExternalImageFormatProperties`::`externalMemoryProperties`.compatibleHandleTypes,
    as returned by [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) with
    `format`, `imageType`, `tiling`, `usage`, and
    `flags` equal to those in this structure, and with a
    [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md) structure included in the
    `pNext` chain, with a `handleType` equal to any one of the
    handle types specified in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes`
  * 
    If the `pNext` chain includes a
    `VkExternalMemoryImageCreateInfoNV` structure, its `handleTypes`
    member must only contain bits that are also in
    [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md)::`compatibleHandleTypes`, as
    returned by [vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md)
    with `format`, `imageType`, `tiling`, `usage`, and
    `flags` equal to those in this structure, and with
    `externalHandleType` equal to any one of the handle types specified
    in `VkExternalMemoryImageCreateInfoNV`::`handleTypes`
  * 
    If the logical device was created with
    [VkDeviceGroupDeviceCreateInfo](VkDeviceGroupDeviceCreateInfo.md)::`physicalDeviceCount` equal to
    1, `flags` must not contain
    `VK_IMAGE_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT`, then
    `mipLevels` must be one, `arrayLayers` must be one,
    `imageType` must be `VK_IMAGE_TYPE_2D`, and
    `imageCreateMaybeLinear` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits)) must be
    `VK_FALSE`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT`, then `format`
    must be a [compressed image format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#compressed_image_formats)
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT`, then `flags`
    must also contain `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`
  * 
    `initialLayout` must be `VK_IMAGE_LAYOUT_UNDEFINED`,
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`,
    or `VK_IMAGE_LAYOUT_PREINITIALIZED`
  * 
    If `initialLayout` is `VK_IMAGE_LAYOUT_PREINITIALIZED`,
    `tiling` must be `VK_IMAGE_TILING_LINEAR`
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) or
    `VkExternalMemoryImageCreateInfoNV` structure whose
    `handleTypes` member is not `0`, `initialLayout` must be
    `VK_IMAGE_LAYOUT_UNDEFINED`
  * 
    If the image `format` is one of the
    [formats that require a
    sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion), `mipLevels` must be 1
  * 
    If the image `format` is one of the
    [formats that require a
    sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion), `samples` must be
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the image `format` is one of the
    [formats that require a
    sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion), `imageType` must be
    `VK_IMAGE_TYPE_2D`
  * 
    If `format` is a _multi-planar_ format, and if
    `imageCreateFormatFeatures` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits)) does not
    contain `VK_FORMAT_FEATURE_DISJOINT_BIT`, then `flags` must not
    contain `VK_IMAGE_CREATE_DISJOINT_BIT`
  * 
    If `format` is not a _multi-planar_ format, and `flags` does not
    include `VK_IMAGE_CREATE_ALIAS_BIT`, `flags` must not contain
    `VK_IMAGE_CREATE_DISJOINT_BIT`
  * 
    If `format` has a `_422` or `_420` suffix, `extent`.width
    must be a multiple of 2
  * 
    If `format` has a `_420` suffix, `extent`.height must be a
    multiple of 2
  * 
    If `format` is one of the etext:VK_FORMAT_PVRTC1_*_IMG formats,
    `extent`.width must be a power of 2
  * 
    If `format` is one of the etext:VK_FORMAT_PVRTC1_*_IMG formats,
    `extent`.height must be a power of 2
  * 
    If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then
    the `pNext` chain must include exactly one of
    [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md) or
    [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md) structures
  * 
    If the `pNext` chain includes a
    [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md) or
    [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md) structure, then
    `tiling` must be `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`
  * 
    If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT` and
    `flags` contains `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`, then the
    `pNext` chain must include a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)
    structure with non-zero `viewFormatCount`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT`,
    `format` must be a depth or depth/stencil format
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure whose `handleTypes`
    member includes
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    `imageType` must be `VK_IMAGE_TYPE_2D`
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure whose `handleTypes`
    member includes
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    `mipLevels` must either be `1` or equal to the number of levels in
    the complete mipmap chain based on $`extent`.width$,
    $`extent`.height$, and $`extent`.depth$
  * 
    If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure whose `externalFormat` member is not `0`, `flags`
    must not include `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`
  * 
    If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure whose `externalFormat` member is not `0`, `usage`
    must not include any usages except
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`, or
    `VK_IMAGE_USAGE_SAMPLED_BIT`
  * 
    If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure whose `externalFormat` member is not `0`, and the
    [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve) feature
    is not enabled, `usage` must not include
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`
  * 
    If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure whose `externalFormat` member is not `0`, `tiling`
    must be `VK_IMAGE_TILING_OPTIMAL`
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure whose `handleTypes`
    member includes
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX`,
    `imageType` must be `VK_IMAGE_TYPE_2D`
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure whose `handleTypes`
    member includes
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX`,
    `mipLevels` must either be `1` or equal to the number of levels in
    the complete mipmap chain based on $`extent`.width$,
    $`extent`.height$, and $`extent`.depth$
  * 
    If the `pNext` chain includes a [VkExternalFormatQNX](VkExternalFormatQNX.md) structure
    whose `externalFormat` member is not `0`, `flags` must not
    include `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`
  * 
    If the `pNext` chain includes a [VkExternalFormatQNX](VkExternalFormatQNX.md) structure
    whose `externalFormat` member is not `0`, `usage` must not
    include any usages except `VK_IMAGE_USAGE_SAMPLED_BIT`
  * 
    If the `pNext` chain includes a [VkExternalFormatQNX](VkExternalFormatQNX.md) structure
    whose `externalFormat` member is not `0`, `tiling` must be
    `VK_IMAGE_TILING_OPTIMAL`
  * 
    If `format` is a depth-stencil format, `usage` includes
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, and the `pNext`
    chain includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure, then its
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage` member must
    also include `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `format` is a depth-stencil format, `usage` does not include
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, and the `pNext`
    chain includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure, then its
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage` member must
    also not include `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `format` is a depth-stencil format, `usage` includes
    `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`, and the `pNext` chain
    includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure, then its
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage` member must
    also include `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`
  * 
    If `format` is a depth-stencil format, `usage` does not include
    `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`, and the `pNext` chain
    includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure, then its
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage` member must
    also not include `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`
  * 
    If `format` is a depth-stencil format and the `pNext` chain
    includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure with its
    `stencilUsage` member including
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`, `extent`.width must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxFramebufferWidth`
  * 
    If `format` is a depth-stencil format and the `pNext` chain
    includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure with its
    `stencilUsage` member including
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`, `extent`.height must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxFramebufferHeight`
  * 
    If the [`shaderStorageImageMultisample`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderStorageImageMultisample) feature is not enabled,
    `format` is a depth-stencil format and the `pNext` chain
    includes a [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure with its
    `stencilUsage` including `VK_IMAGE_USAGE_STORAGE_BIT`,
    `samples` must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `flags` contains `VK_IMAGE_CREATE_CORNER_SAMPLED_BIT_NV`,
    `imageType` must be `VK_IMAGE_TYPE_2D` or
    `VK_IMAGE_TYPE_3D`
  * 
    If `flags` contains `VK_IMAGE_CREATE_CORNER_SAMPLED_BIT_NV`, it
    must not contain `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT` and the
    `format` must not be a depth/stencil format
  * 
    If `flags` contains `VK_IMAGE_CREATE_CORNER_SAMPLED_BIT_NV` and
    `imageType` is `VK_IMAGE_TYPE_2D`, `extent`.width and
    `extent`.height must be greater than `1`
  * 
    If `flags` contains `VK_IMAGE_CREATE_CORNER_SAMPLED_BIT_NV` and
    `imageType` is `VK_IMAGE_TYPE_3D`, `extent`.width,
    `extent`.height, and `extent`.depth must be greater than `1`
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`,
    `imageType` must be `VK_IMAGE_TYPE_2D`
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`,
    `samples` must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the [`shadingRateImage`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shadingRateImage) feature is
    enabled and `usage` includes
    `VK_IMAGE_USAGE_SHADING_RATE_IMAGE_BIT_NV`, `tiling` must be
    `VK_IMAGE_TILING_OPTIMAL`
  * 
    If `flags` contains `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`,
    `tiling` must be `VK_IMAGE_TILING_OPTIMAL`
  * 
    If `flags` contains `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`,
    `imageType` must be `VK_IMAGE_TYPE_2D`
  * 
    If `flags` contains `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`,
    `flags` must not contain `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT`
  * 
    If `flags` contains `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`,
    `mipLevels` must be `1`
  * 
    If `usage` includes `VK_IMAGE_USAGE_INVOCATION_MASK_BIT_HUAWEI`,
    `tiling` must be `VK_IMAGE_TILING_LINEAR`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`imageView2DOn3DImage`
    is `VK_FALSE`, `flags` must not contain
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`multisampleArrayImage`
    is `VK_FALSE`, and `samples` is not `VK_SAMPLE_COUNT_1_BIT`,
    then `arrayLayers` must be `1`
  * 
    If a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure was included in the
    `pNext` chain and `format` is not a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` is not zero,
    then each format in
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`pViewFormats` must either be
    compatible with the `format` as described in the
    [compatibility table](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility) or, if `flags`
    contains `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT`, be an
    uncompressed format that is [size-compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-size-compatibility) with `format`
  * 
    If a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure was included in the
    `pNext` chain and `format` is a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and `flags` contains
    `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` and
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` is not zero,
    then each format in
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`pViewFormats` must be
    compatible with the [VkFormat](VkFormat.md) for the plane of the image format
  * 
    If `flags` does not contain `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`
    and the `pNext` chain includes a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)
    structure, then [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount`
    must be `0` or `1`
  * 
    If `usage` includes `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR`,
    `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`, or
    `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`,
    and `flags` does not include
    `VK_IMAGE_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`,
    then the `pNext` chain must include a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure with `profileCount`
    greater than `0` and `pProfiles` including at least one
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure with a `videoCodecOperation`
    member specifying a decode operation
  * 
    If `usage` includes `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`,
    `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR`, or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`,
    and `flags` does not include
    `VK_IMAGE_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`,
    then the `pNext` chain must include a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure with `profileCount`
    greater than `0` and `pProfiles` including at least one
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure with a `videoCodecOperation`
    member specifying an encode operation
  * 
    If `flags` includes
    `VK_IMAGE_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`, then
    [`videoMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance1) must be enabled
  * 
    If `flags` includes
    `VK_IMAGE_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR` and `usage`
    does not include `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`, then
    `usage` must not include
    `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`
  * 
    If `flags` includes
    `VK_IMAGE_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`, then
    `usage` must not include
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`,
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`
  * 
    If the `pNext` chain includes a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
    structure with `profileCount` greater than `0`, then
    `supportedVideoFormat` must be `VK_TRUE`
  * 
    If the `pNext` chain includes a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
    structure and for any element of its `pProfiles` member
    `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    [`videoDecodeVP9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoDecodeVP9) feature must be
    enabled
  * 
    If the `pNext` chain includes a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
    structure and for any element of its `pProfiles` member
    `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the
    [`videoEncodeAV1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeAV1) feature must be
    enabled
  * 
    If the `pNext` chain includes a
    `VkVideoEncodeProfileRgbConversionInfoVALVE` structure, then the
    [`videoEncodeRgbConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeRgbConversion)
    feature must be enabled
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, then the
    [`videoEncodeQuantizationMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeQuantizationMap) feature must be enabled
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, `imageType`
    must be `VK_IMAGE_TYPE_2D`
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, `samples`
    must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, then the
    `pNext` chain must include a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
    structure with `profileCount` equal to `1` and `pProfiles`
    pointing to a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure with a
    `videoCodecOperation` member specifying an encode operation
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`, then
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`flags` must include
    `VK_VIDEO_ENCODE_CAPABILITY_QUANTIZATION_DELTA_MAP_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile specified in the `pProfiles` member of the
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure included in the `pNext`
    chain
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, then
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`flags` must include
    `VK_VIDEO_ENCODE_CAPABILITY_EMPHASIS_MAP_BIT_KHR`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    specified in the `pProfiles` member of the
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure included in the `pNext`
    chain
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`,
    `extent`.width must be less than or equal to
    `VkVideoEncodeQuantizationMapCapabilitiesKHR`::`maxQuantizationMapExtent`.width,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile specified in the `pProfiles` member of the
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure included in the `pNext`
    chain
  * 
    If `usage` includes
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`,
    `extent`.height must be less than or equal to
    `VkVideoEncodeQuantizationMapCapabilitiesKHR`::`maxQuantizationMapExtent`.height,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile specified in the `pProfiles` member of the
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure included in the `pNext`
    chain
  * 
    If the `VkImage` is to be used to import memory from a
    `VkBufferCollectionFUCHSIA`, a
    `VkBufferCollectionImageCreateInfoFUCHSIA` structure must be
    chained to `pNext`
  * 
    If the [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature is not enabled,
    `flags` must not contain
    `VK_IMAGE_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT`,
    `samples` must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the `pNext` chain includes a [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)
    structure, `format` is a [multi-planar
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar), and [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`flags` includes
    `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT`, then
    [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`compressionControlPlaneCount`
    must be equal to the number of planes in `format`
  * 
    If the `pNext` chain includes a [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)
    structure, `format` is not a [multi-planar
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar), and [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`flags` includes
    `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT`, then
    [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`compressionControlPlaneCount`
    must be 1
  * 
    If the `pNext` chain includes a [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)
    structure, it must not contain a
    [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md) structure
  * 
    If `flags` includes
    `VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT`, the
    [`descriptorBufferCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferCaptureReplay)
or
    [`descriptorHeapCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeapCaptureReplay)
 feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure, `flags`
    must contain
    `VK_IMAGE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
  * 
    If the `pNext` chain includes a
    [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md) structure, its
    `exportObjectType` member must be either
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_TEXTURE_BIT_EXT` or
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_IOSURFACE_BIT_EXT`
  * 
    If the `pNext` chain includes a [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)
    structure, its `plane` member must be
    `VK_IMAGE_ASPECT_PLANE_0_BIT`, `VK_IMAGE_ASPECT_PLANE_1_BIT`, or
    `VK_IMAGE_ASPECT_PLANE_2_BIT`
  * 
    If the `pNext` chain includes a [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)
    structure and the image does not have a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar), then
    [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)::`plane` must be
    `VK_IMAGE_ASPECT_PLANE_0_BIT`
  * 
    If the `pNext` chain includes a [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)
    structure and the image has a [multi-planar
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) with only two planes, then
    [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)::`plane` must not be
    `VK_IMAGE_ASPECT_PLANE_2_BIT`
  * 
    If `imageCreateFormatFeatures` (as defined in
    [Image Creation Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-creation-limits)) does not
    contain `VK_FORMAT_FEATURE_2_HOST_IMAGE_TRANSFER_BIT`, then
    `usage` must not contain `VK_IMAGE_USAGE_HOST_TRANSFER_BIT`
  * 
    If `usage` includes `VK_IMAGE_USAGE_HOST_TRANSFER_BIT`, then the
    [`hostImageCopy`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-hostImageCopy) feature must be enabled
  * 
    If the [`tileMemoryHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileMemoryHeap) feature is not
    enabled, `usage` must not include
    `VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM`
  * 
    If the `pNext` chain contains a
    [VkImageAlignmentControlCreateInfoMESA](VkImageAlignmentControlCreateInfoMESA.md) structure, `tiling`
    must be `VK_IMAGE_TILING_OPTIMAL`
  * 
    If the `pNext` chain contains a
    [VkImageAlignmentControlCreateInfoMESA](VkImageAlignmentControlCreateInfoMESA.md) structure, it must not
    contain a [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure
  * 
    If `tiling` is VK_IMAGE_TILING_LINEAR then
    `VK_IMAGE_USAGE_TENSOR_ALIASING_BIT_ARM` must not be set in
    `usage`
  * 
    If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
    structure with non-zero `externalFormat`, `usage` must not
    include `VK_IMAGE_USAGE_TENSOR_ALIASING_BIT_ARM`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_ALIAS_SINGLE_LAYER_DESCRIPTOR_BIT_KHR`, the
    [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature must be enabled
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_ALIAS_SINGLE_LAYER_DESCRIPTOR_BIT_KHR`,
    `imageType` must be `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`
  * 
    If
Vulkan 1.3 is not supported and
    the [`ycbcr2plane444Formats`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcr2plane444Formats)
    feature is not enabled, `format` must not be
    `VK_FORMAT_G8_B8R8_2PLANE_444_UNORM`,
    `VK_FORMAT_G10X6_B10X6R10X6_2PLANE_444_UNORM_3PACK16`,
    `VK_FORMAT_G12X4_B12X4R12X4_2PLANE_444_UNORM_3PACK16`, or
    `VK_FORMAT_G16_B16R16_2PLANE_444_UNORM`
  * 
    If [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md)::`pData` is not `NULL`,
    `flags` must contain
    `VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT`
  * 
    If `flags` contains
    `VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT`, and
    [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md)::`pData` is not `NULL`,
    [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md)::`pData`->size must be equal
    to [`imageCaptureReplayOpaqueDataSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-imageCaptureReplayOpaqueDataSize)
  * 
    If the `pNext` chain includes a
    [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md) structure, then the `pNext`
    chain must not include a
    [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md) structure
  * 
    `pNext` must contain at most one of the structures
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) and
    [VkImageStencilUsage2CreateInfoKHR](VkImageStencilUsage2CreateInfoKHR.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkBufferCollectionImageCreateInfoFUCHSIA`, `VkDataGraphOpticalFlowImageFormatInfoARM`, [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), `VkExternalMemoryImageCreateInfoNV`, [VkImageAlignmentControlCreateInfoMESA](VkImageAlignmentControlCreateInfoMESA.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md), [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageStencilUsage2CreateInfoKHR](VkImageStencilUsage2CreateInfoKHR.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md), [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkImportMetalIOSurfaceInfoEXT](VkImportMetalIOSurfaceInfoEXT.md), [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md), [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), `VkOpticalFlowImageFormatInfoNV`, or [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md) or [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)
*  If `flags` is not `0`, `flags` must be a valid combination of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) values
*  `imageType` must be a valid `VkImageType` value
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
*  `tiling` must be a valid `VkImageTiling` value
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  `sharingMode` must be a valid [VkSharingMode](VkSharingMode.md) value
*  `initialLayout` must be a valid [VkImageLayout](VkImageLayout.md) value

## See Also

reflink:VK_VERSION_1_0, [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md), `VkDeviceImageSubresourceInfo`, `VkExtent3D`, [VkFormat](VkFormat.md), tlink:VkImageCreateFlags, [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md), [VkImageLayout](VkImageLayout.md), `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), `vkCreateImage`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md), [VkDeviceGroupDeviceCreateInfo](VkDeviceGroupDeviceCreateInfo.md), [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md), [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), [VkFormat](VkFormat.md), [VkFormatProperties](VkFormatProperties.md), [VkImageAlignmentControlCreateInfoMESA](VkImageAlignmentControlCreateInfoMESA.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageCreateFlagBits](VkImageCreateFlagBits.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md), [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md), [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageFormatProperties](VkImageFormatProperties.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkImageLayout](VkImageLayout.md), [VkImageStencilUsage2CreateInfoKHR](VkImageStencilUsage2CreateInfoKHR.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md), [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md).
