---
title: "vkGetDescriptorEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# vkGetDescriptorEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDescriptorEXT - To get a descriptor to place in a buffer

## C Specification

To get descriptor data to place in a buffer, call:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
void vkGetDescriptorEXT(
    VkDevice                                    device,
    const VkDescriptorGetInfoEXT*               pDescriptorInfo,
    size_t                                      dataSize,
    void*                                       pDescriptor);
```

## Parameters

  * `device` is the logical device that gets the descriptor.
  * `pDescriptorInfo` is a pointer to a `VkDescriptorGetInfoEXT`
    structure specifying the parameters of the descriptor to get.
  * `dataSize` is the amount of the descriptor data to get in bytes.
  * `pDescriptor` is a pointer to an application-allocated buffer where
    the descriptor will be written.

## Description

The size of the data for each descriptor type is determined by the value in
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md).
This value also defines the stride in bytes for arrays of that descriptor
type.

If the
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`combinedImageSamplerDescriptorSingleArray`
property is `VK_FALSE` the implementation requires an array of
`VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` descriptors to be written
into a descriptor buffer as an array of image descriptors, immediately
followed by an array of sampler descriptors.
Applications must write the first
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`sampledImageDescriptorSize`
bytes of the data returned through `pDescriptor` to the first array, and
the remaining
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`samplerDescriptorSize`
bytes of the data to the second array.
For variable-sized descriptor bindings of
`VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` descriptors, the two arrays
each have a size equal to the upper bound `descriptorCount` of that
binding.

A descriptor obtained by this command references the underlying
`VkImageView` or `VkSampler`, and these objects must not be
destroyed before the last time a descriptor is dynamically accessed.
For descriptor types which consume an address instead of an object, the
underlying `VkBuffer` is referenced instead.

### Valid Usage
  * 
    The [`descriptorBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBuffer) feature must
    be enabled
  * 
    If `pDescriptorInfo`->type is not
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` or
    `pDescriptorInfo`->data.pCombinedImageSampler has an `imageView`
    member that was not created with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
    structure in its `pNext` chain,
    `dataSize` must equal the size of a descriptor of type
    `VkDescriptorGetInfoEXT`::`type` determined by the value in
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)
    , or determined by
    `VkPhysicalDeviceDescriptorBufferDensityMapPropertiesEXT`::`combinedImageSamplerDensityMapDescriptorSize`
    if `pDescriptorInfo` specifies a
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` whose `VkSampler`
    was created with `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT` set
  * 
    If `pDescriptorInfo`->type is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` and
    `pDescriptorInfo`->data.pCombinedImageSampler has an `imageView`
    member that was created with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
    structure
    without an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats)
    in its `pNext` chain, `dataSize` must equal the size of
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`combinedImageSamplerDescriptorSize`
    times
    [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md)::`combinedImageSamplerDescriptorCount`
  * 
    If `pDescriptorInfo`->type is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` and
    `pDescriptorInfo`->data.pCombinedImageSampler has an `imageView`
    member that was created with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
    structure with an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats) in its `pNext` chain, `dataSize` must equal
    the size of
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`combinedImageSamplerDescriptorSize`
    times
    [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md)::`maxCombinedImageSamplerDescriptorCount`
  * 
    If `pDescriptorInfo`->type is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` and it has a
    `imageView` that is dlink:VK_NULL_HANDLE then `dataSize` must
    be equal to the size of
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`combinedImageSamplerDescriptorSize`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pDescriptorInfo` must be a valid pointer to a valid `VkDescriptorGetInfoEXT` structure
*  `pDescriptor` must be a valid pointer to an array of `dataSize` bytes
*  `dataSize` must be greater than `0`

## See Also

reflink:VK_EXT_descriptor_buffer, `VkDescriptorGetInfoEXT`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDescriptorEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md), [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md).
