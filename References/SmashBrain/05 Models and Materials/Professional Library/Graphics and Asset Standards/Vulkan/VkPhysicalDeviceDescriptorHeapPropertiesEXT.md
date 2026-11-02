---
title: "VkPhysicalDeviceDescriptorHeapPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDescriptorHeapPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceDescriptorHeapPropertiesEXT - Structure describing descriptor heap properties supported by an implementation

## C Specification

The `VkPhysicalDeviceDescriptorHeapPropertiesEXT` structure is defined
as:

```c
typedef struct VkPhysicalDeviceDescriptorHeapPropertiesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkDeviceSize       samplerHeapAlignment;
    VkDeviceSize       resourceHeapAlignment;
    VkDeviceSize       maxSamplerHeapSize;
    VkDeviceSize       maxResourceHeapSize;
    VkDeviceSize       minSamplerHeapReservedRange;
    VkDeviceSize       minSamplerHeapReservedRangeWithEmbedded;
    VkDeviceSize       minResourceHeapReservedRange;
    VkDeviceSize       samplerDescriptorSize;
    VkDeviceSize       imageDescriptorSize;
    VkDeviceSize       bufferDescriptorSize;
    VkDeviceSize       samplerDescriptorAlignment;
    VkDeviceSize       imageDescriptorAlignment;
    VkDeviceSize       bufferDescriptorAlignment;
    VkDeviceSize       maxPushDataSize;
    size_t             imageCaptureReplayOpaqueDataSize;
    uint32_t           maxDescriptorHeapEmbeddedSamplers;
    uint32_t           samplerYcbcrConversionCount;
    VkBool32           sparseDescriptorHeaps;
    VkBool32           protectedDescriptorHeaps;
} VkPhysicalDeviceDescriptorHeapPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `samplerHeapAlignment` specifies the
    required alignment of the `heapRange`->address member of
    `VkBindHeapInfoEXT` for binding sampler heaps.
    It must be a power-of-two value.
  *  `resourceHeapAlignment` specifies
    the required alignment of the `heapRange`->address member of
    `VkBindHeapInfoEXT` for binding resource heaps.
    It must be a power-of-two value.
  *  `maxSamplerHeapSize` describes maximum
    value of the `size` member of `VkDeviceAddressRangeKHR` for
    binding sampler heaps, including the reservation, when embedded samplers
    are used.
  *  `maxResourceHeapSize` describes
    maximum value of the `size` member of `VkDeviceAddressRangeKHR`
    for binding resource heaps, including the reservation.
  *  `minSamplerHeapReservedRange`
    specifies the minimum amount of data that the implementation needs to be
    reserved within the bound sampler heap range when embedded samplers are
    not used.
  * 
    `minSamplerHeapReservedRangeWithEmbedded` specifies the minimum
    amount of data that the implementation needs to be reserved within the
    bound sampler heap range when embedded samplers are used.
  * 
    `minResourceHeapReservedRange` specifies the minimum amount of data
    that the implementation needs to be reserved within the bound resource
    heap range.
  *  `samplerDescriptorSize` specifies
    the size of sampler descriptors written by
    [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md).
    It must be a power-of-two value.
  *  `imageDescriptorSize` specifies the
    maximum size of image and texel buffer descriptors written by
    [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md).
    It must be a power-of-two value.
  *  `bufferDescriptorSize` specifies the
    maximum size of unformatted buffer descriptors
    or acceleration structures
    written by [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md).
    It must be a power-of-two value.
  *  `samplerDescriptorAlignment`
    specifies the required alignment of sampler descriptors within a sampler
    heap.
    It must be a power-of-two value, and less than or equal to
    `samplerDescriptorSize`.
  *  `imageDescriptorAlignment`
    specifies the required alignment of image descriptors within a resource
    heap.
    It must be a power-of-two value, and less than or equal to
    `imageDescriptorSize`.
  *  `bufferDescriptorAlignment`
    specifies the required alignment of unformatted buffer descriptors
    or acceleration structures
    within a resource heap.
    It must be a power-of-two value, and less than or equal to
    `bufferDescriptorSize`.
  *  `maxPushDataSize` specifies the maximum
    total size of all push data.
    It must be greater than or equal to [maxPushConstantsSize](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPushConstantsSize).
  * 
    `imageCaptureReplayOpaqueDataSize` specifies the size of the opaque
    capture/replay data for an image.
  * 
    `maxDescriptorHeapEmbeddedSamplers` specifies the maximum number of
    unique embedded samplers across all pipelines.
  *  `samplerYcbcrConversionCount`
    specifies the number of sampler descriptors required for any sampler
    using YC~B~C~R~ conversion.
  *  `sparseDescriptorHeaps` specifies
    whether descriptor heaps can be backed by sparse memory or not.
    If this value is `VK_FALSE`, buffers cannot be specified as both
    sparse and having descriptor heap usage.
  *  `protectedDescriptorHeaps`
    specifies whether descriptor heaps can be used with protected
    submissions or not.
    If this value is `VK_FALSE`, buffers cannot be specified as both
    protected and having descriptor heap usage.

## Description

If the `VkPhysicalDeviceDescriptorHeapPropertiesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_HEAP_PROPERTIES_EXT`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_descriptor_heap, `VkBool32`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDescriptorHeapPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md), [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md), [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md).
