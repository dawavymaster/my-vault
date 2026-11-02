---
title: "VkDescriptorDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorDataEXT - Structure specifying descriptor data

## C Specification

Data describing the descriptor is passed in a `VkDescriptorDataEXT`
structure:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef union VkDescriptorDataEXT {
    const VkSampler*                     pSampler;
    const VkDescriptorImageInfo*         pCombinedImageSampler;
    const VkDescriptorImageInfo*         pInputAttachmentImage;
    const VkDescriptorImageInfo*         pSampledImage;
    const VkDescriptorImageInfo*         pStorageImage;
    const VkDescriptorAddressInfoEXT*    pUniformTexelBuffer;
    const VkDescriptorAddressInfoEXT*    pStorageTexelBuffer;
    const VkDescriptorAddressInfoEXT*    pUniformBuffer;
    const VkDescriptorAddressInfoEXT*    pStorageBuffer;
    VkDeviceAddress                      accelerationStructure;
} VkDescriptorDataEXT;
```

## Members

  * `pSampler` is a pointer to a `VkSampler` handle specifying the
    parameters of a `VK_DESCRIPTOR_TYPE_SAMPLER` descriptor.
  * `pCombinedImageSampler` is a pointer to a
    [VkDescriptorImageInfo](VkDescriptorImageInfo.md) structure specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` descriptor.
  * `pInputAttachmentImage` is a pointer to a
    [VkDescriptorImageInfo](VkDescriptorImageInfo.md) structure specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` descriptor.
  * `pSampledImage` is a pointer to a [VkDescriptorImageInfo](VkDescriptorImageInfo.md)
    structure specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` descriptor.
  * `pStorageImage` is a pointer to a [VkDescriptorImageInfo](VkDescriptorImageInfo.md)
    structure specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` descriptor.
  * `pUniformTexelBuffer` is a pointer to a
    [VkDescriptorAddressInfoEXT](VkDescriptorAddressInfoEXT.md) structure specifying the parameters of
    a `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` descriptor.
  * `pStorageTexelBuffer` is a pointer to a
    [VkDescriptorAddressInfoEXT](VkDescriptorAddressInfoEXT.md) structure specifying the parameters of
    a `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor.
  * `pUniformBuffer` is a pointer to a [VkDescriptorAddressInfoEXT](VkDescriptorAddressInfoEXT.md)
    structure specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` descriptor.
  * `pStorageBuffer` is a pointer to a [VkDescriptorAddressInfoEXT](VkDescriptorAddressInfoEXT.md)
    structure specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` descriptor.
  * `accelerationStructure` is
     the address of a `VkAccelerationStructureKHR` specifying the
     parameters of a `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR`
     descriptor
, or 
    a `VkAccelerationStructureNV` handle specifying the parameters of a
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV` descriptor.

## Description

If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
`pSampledImage`, `pStorageImage`, `pUniformTexelBuffer`,
`pStorageTexelBuffer`, `pUniformBuffer`, and `pStorageBuffer`
can each be `NULL`.
Loads from a null descriptor return zero values and stores and atomics to a
null descriptor are discarded.

If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
`accelerationStructure` can be `0`.
A null acceleration structure descriptor results in the miss shader being
invoked.

### Valid Usage
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pCombinedImageSampler`->imageView must not be
    dlink:VK_NULL_HANDLE
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pSampledImage` must not be `NULL` and
    `pSampledImage`->imageView must not be dlink:VK_NULL_HANDLE
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pStorageImage` must not be `NULL` and
    `pStorageImage`->imageView must not be dlink:VK_NULL_HANDLE
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pUniformTexelBuffer` must not be `NULL`
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pStorageTexelBuffer` must not be `NULL`
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pUniformBuffer` must not be `NULL`
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `pStorageBuffer` must not be `NULL`
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `accelerationStructure` must not be `0`
  * 
    If `VkDescriptorGetInfoEXT`::`type` is
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `accelerationStructure` must not be `0`

## See Also

reflink:VK_EXT_descriptor_buffer, [VkDescriptorAddressInfoEXT](VkDescriptorAddressInfoEXT.md), `VkDescriptorGetInfoEXT`, [VkDescriptorImageInfo](VkDescriptorImageInfo.md), `VkDeviceAddress`, `VkSampler`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorAddressInfoEXT](VkDescriptorAddressInfoEXT.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md).
