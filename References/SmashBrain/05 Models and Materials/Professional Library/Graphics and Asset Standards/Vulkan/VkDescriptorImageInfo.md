---
title: "VkDescriptorImageInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorImageInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorImageInfo - Structure specifying descriptor image information

## C Specification

The `VkDescriptorImageInfo` structure is defined as:

```c
typedef struct VkDescriptorImageInfo {
    VkSampler        sampler;
    VkImageView      imageView;
    VkImageLayout    imageLayout;
} VkDescriptorImageInfo;
```

## Members

  * `sampler` is a sampler handle, and is used in descriptor updates for
    types `VK_DESCRIPTOR_TYPE_SAMPLER` and
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` if the binding being
    updated does not use immutable samplers.
  * `imageView` is
    dlink:VK_NULL_HANDLE or
    an image view handle, and is used in descriptor updates for types
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`.
  * `imageLayout` is the layout that the image subresources accessible
    from `imageView` will be in at the time this descriptor is accessed.
    `imageLayout` is used in descriptor updates for types
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`.

## Description

Members of `VkDescriptorImageInfo` that are not used in an update (as
described above) are ignored.

### Valid Usage
  * 
    `imageView` must not be a 2D array image view created from a 3D
    image
  * 
    If `imageView` is a 2D view created from a 3D image, then
    `descriptorType` must be `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`
  * 
    If `imageView` is a 2D view created from a 3D image, then the image
    must have been created with
    `VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT` set
  * 
    If the [`image2DViewOf3D`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-image2DViewOf3D) feature is
    not enabled or `descriptorType` is not
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` then
    `imageView` must not be a 2D view created from a 3D image
  * 
    If the [`sampler2DViewOf3D`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sampler2DViewOf3D) feature
    is not enabled or `descriptorType` is not
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` then
    `imageView` must not be a 2D view created from a 3D image
  * 
    If `imageView` is created from a depth/stencil image, the
    `aspectMask` used to create the `imageView` must include either
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT` but
    not both
  * 
    If `imageLayout` is `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`,
    then the `aspectMask` used to create `imageView` must not
    include either `VK_IMAGE_ASPECT_DEPTH_BIT` or
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `imageLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`, then the
    `aspectMask` used to create `imageView` must not include
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `sampler` is used and the [VkFormat](VkFormat.md) of the image is a
    [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar), the image must have been
    created with `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`, and the
    `aspectMask` of the `imageView` must be a valid
    [multi-planar aspect mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect) bit
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`mutableComparisonSamplers`
    is `VK_FALSE`, then `sampler` must have been created with
    [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`compareEnable` set to `VK_FALSE`

### Valid Usage (Implicit)
*  Both of `imageView`, and `sampler` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, [VkDescriptorDataEXT](VkDescriptorDataEXT.md), [VkImageLayout](VkImageLayout.md), `VkImageView`, `VkSampler`, [VkWriteDescriptorSet](VkWriteDescriptorSet.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorImageInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorDataEXT](VkDescriptorDataEXT.md), [VkFormat](VkFormat.md), [VkImageLayout](VkImageLayout.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).
