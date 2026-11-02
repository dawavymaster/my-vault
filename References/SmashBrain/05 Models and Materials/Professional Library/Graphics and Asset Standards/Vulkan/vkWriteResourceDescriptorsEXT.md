---
title: "vkWriteResourceDescriptorsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# vkWriteResourceDescriptorsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWriteResourceDescriptorsEXT - Write resource descriptors to memory

## C Specification

To write resource descriptors to memory, call:

```c
VkResult vkWriteResourceDescriptorsEXT(
    VkDevice                                    device,
    uint32_t                                    resourceCount,
    const VkResourceDescriptorInfoEXT*          pResources,
    const VkHostAddressRangeEXT*                pDescriptors);
```

## Parameters

  * `device` is the logical device that the descriptors are for.
  * `resourceCount` is the number of elements in `pResources` and
    `pDescriptors`.
  * `pResources` is a pointer to an array of
    [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md) structures defining properties of the
    resource descriptors that will be written.
  * `pDescriptors` is a pointer to an array of
    `VkHostAddressRangeEXT` structures defining the host address ranges
    that will be written to for each descriptor.

## Description

Each descriptor will be written to `pDescriptors`[i].address where
$i$ is the index of its create info in `pResources`.

If any image descriptor written by this command includes a
`VkSamplerYcbcrConversion`, multiple descriptors will be written
adjacent to each other for that descriptor, equal to
[VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md)::`combinedImageSamplerDescriptorCount`
for the image
or equal to
[VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md)::`maxCombinedImageSamplerDescriptorCount`
for an image with an
[Android external
format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats)
.

If any image descriptor written by this command is for an image created with
`flags` containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`, multiple
descriptors will be written adjacent to each other for that descriptor,
equal to
`VkSubsampledImageFormatPropertiesEXT`::`subsampledImageDescriptorCount`
for the image.

Descriptors using the same `type` and written using a fully identical
`VkTexelBufferDescriptorInfoEXT` or `VkDeviceAddressRangeKHR`
structure on the same `VkDevice` will always return the same bit
pattern.
If the [descriptorHeapCaptureReplay](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeapCaptureReplay)
feature is enabled, this applies to any `VkDevice` created with
identical parameters from the same [VkPhysicalDevice](VkPhysicalDevice.md).

**NOTE**
Recreating the same buffer descriptor during replay of a prior capture
requires that the device address is the same, which requires additional data
to be captured and provided during replay when creating a buffer and
allocating memory for it.

Image descriptors using the same `type` and written using a fully
identical `VkImageDescriptorInfoEXT` other than
`VkImageDescriptorInfoEXT`::`pView`->image, where image was
successfully created with
`VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT` and a
[VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md) with data captured via
[vkGetImageOpaqueCaptureDataEXT](vkGetImageOpaqueCaptureDataEXT.md) from an image used previously, will
write a descriptor with the same bit pattern if possible; if the same bit
pattern cannot be generated, `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`
will be returned instead.

Tensor descriptors using the same `type` and written using a fully
identical [VkTensorViewCreateInfoARM](VkTensorViewCreateInfoARM.md) other than
[VkTensorViewCreateInfoARM](VkTensorViewCreateInfoARM.md)::`tensor`, where tensor was successfully
created with [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md) with
`VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM` and a
[VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md) with data captured via
[vkGetTensorOpaqueCaptureDataARM](vkGetTensorOpaqueCaptureDataARM.md) from a tensor used previously, will
write a descriptor with the same bit pattern if possible; if the same bit
pattern cannot be generated, `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`
will be returned instead.

**NOTE**
Image creation is sufficiently complex that it may not be possible to
recreate all possible descriptors from an image during replay, even if the
image itself was successfully recreated.
The conditions for this happening will be largely the same as those which
could cause allocating a buffer with the same device address during replay
to fail.
Replay tools are advised to recreate captured descriptors for an image
immediately after recreating the image itself wherever possible.
The same is true for tensors.

### Valid Usage
  * 
    The [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature must be
    enabled
  * 
    The `size` member of each element of `pDescriptors` must be
    greater than or equal to the value returned by
    [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md) with a `descriptorType`
    equal to `type`
  * 
    If any element of `pResources` specifies a
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md) structure with a
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure
    without an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats)
    in its `pNext` chain, the corresponding element of
    `pDescriptors` must have a `size` member that is greater than
    or equal to the product of the value returned by
    [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md) with a `descriptorType`
    equal to `type` and
    [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md)::`combinedImageSamplerDescriptorCount`,
    as queried from [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) with image format
    info equivalent to the image view the descriptor is being created for
  * 
    If any element of `pResources` specifies a
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md) structure with a
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure with an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats) in its `pNext` chain, the corresponding element of
    `pDescriptors` must have a `size` member that is greater than
    or equal to the product of the value returned by
    [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md) with a `descriptorType`
    equal to `type` and
    [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md)::`maxCombinedImageSamplerDescriptorCount`
  * 
    If any element of `pResources` specifies a
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md) structure with an `image` created with
    `flags` containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`, the
    corresponding element of `pDescriptors` must have a `size`
    member that is greater than or equal to the product of the value
    returned by [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md) with a
    `descriptorType` equal to `type` and
    `VkSubsampledImageFormatPropertiesEXT`::`subsampledImageDescriptorCount`,
    as queried from [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) with image format
    info equivalent to the image view the descriptor is being created for
  * 
    If any element of `pResources` specifies a
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md) structure, `device` must support at
    least one queue family with one of the
    `VK_QUEUE_VIDEO_ENCODE_BIT_KHR`,
    `VK_QUEUE_VIDEO_DECODE_BIT_KHR`,
    `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` capabilities
  * 
    If any element of `pResources` specifies a
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md) structure,
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`image` must have been created from
    `device`
  * 
    Each element of `pDescriptors` must specify a unique,
    non-overlapping address range

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pResources` must be a valid pointer to an array of `resourceCount` valid [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md) structures
*  `pDescriptors` must be a valid pointer to an array of `resourceCount` valid `VkHostAddressRangeEXT` structures
*  `resourceCount` must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_descriptor_heap, `VkDevice`, `VkHostAddressRangeEXT`, [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWriteResourceDescriptorsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md), [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md), [VkResult](VkResult.md), [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md), [VkTensorViewCreateInfoARM](VkTensorViewCreateInfoARM.md), [vkGetImageOpaqueCaptureDataEXT](vkGetImageOpaqueCaptureDataEXT.md), [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md), [vkGetTensorOpaqueCaptureDataARM](vkGetTensorOpaqueCaptureDataARM.md).
