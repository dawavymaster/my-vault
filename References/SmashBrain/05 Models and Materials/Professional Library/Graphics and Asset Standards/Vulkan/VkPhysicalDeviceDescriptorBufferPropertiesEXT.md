---
title: "VkPhysicalDeviceDescriptorBufferPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDescriptorBufferPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceDescriptorBufferPropertiesEXT - Structure describing descriptor buffer properties supported by an implementation

## C Specification

The `VkPhysicalDeviceDescriptorBufferPropertiesEXT` structure is defined
as:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkPhysicalDeviceDescriptorBufferPropertiesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           combinedImageSamplerDescriptorSingleArray;
    VkBool32           bufferlessPushDescriptors;
    VkBool32           allowSamplerImageViewPostSubmitCreation;
    VkDeviceSize       descriptorBufferOffsetAlignment;
    uint32_t           maxDescriptorBufferBindings;
    uint32_t           maxResourceDescriptorBufferBindings;
    uint32_t           maxSamplerDescriptorBufferBindings;
    uint32_t           maxEmbeddedImmutableSamplerBindings;
    uint32_t           maxEmbeddedImmutableSamplers;
    size_t             bufferCaptureReplayDescriptorDataSize;
    size_t             imageCaptureReplayDescriptorDataSize;
    size_t             imageViewCaptureReplayDescriptorDataSize;
    size_t             samplerCaptureReplayDescriptorDataSize;
    size_t             accelerationStructureCaptureReplayDescriptorDataSize;
    size_t             samplerDescriptorSize;
    size_t             combinedImageSamplerDescriptorSize;
    size_t             sampledImageDescriptorSize;
    size_t             storageImageDescriptorSize;
    size_t             uniformTexelBufferDescriptorSize;
    size_t             robustUniformTexelBufferDescriptorSize;
    size_t             storageTexelBufferDescriptorSize;
    size_t             robustStorageTexelBufferDescriptorSize;
    size_t             uniformBufferDescriptorSize;
    size_t             robustUniformBufferDescriptorSize;
    size_t             storageBufferDescriptorSize;
    size_t             robustStorageBufferDescriptorSize;
    size_t             inputAttachmentDescriptorSize;
    size_t             accelerationStructureDescriptorSize;
    VkDeviceSize       maxSamplerDescriptorBufferRange;
    VkDeviceSize       maxResourceDescriptorBufferRange;
    VkDeviceSize       samplerDescriptorBufferAddressSpaceSize;
    VkDeviceSize       resourceDescriptorBufferAddressSpaceSize;
    VkDeviceSize       descriptorBufferAddressSpaceSize;
} VkPhysicalDeviceDescriptorBufferPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * 
    `combinedImageSamplerDescriptorSingleArray` indicates that the
    implementation does not require an array of
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` descriptors to be
    written into a descriptor buffer as an array of image descriptors,
    immediately followed by an array of sampler descriptors.
  *  `bufferlessPushDescriptors`
    indicates that the implementation does not require a buffer created with
    the `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`
    usage flag set to be bound when using push descriptors.
  * 
    `allowSamplerImageViewPostSubmitCreation` indicates that the
    implementation does not restrict when the `VkSampler` or
    `VkImageView` objects used to retrieve descriptor data can be
    created in relation to command buffer submission.
    If this value is `VK_FALSE`, then the application must create any
    `VkSampler` or `VkImageView` objects whose descriptor data is
    accessed during the execution of a command buffer, before the
    [vkQueueSubmit](vkQueueSubmit.md)
    , or [vkQueueSubmit2](vkQueueSubmit2.md),
    call that submits that command buffer.
  * 
    `descriptorBufferOffsetAlignment` indicates the required: alignment
    in bytes when setting offsets into the descriptor buffer.
  *  `maxDescriptorBufferBindings`
    indicates the maximum number of descriptor buffer bindings.
  * 
    `maxResourceDescriptorBufferBindings` indicates the maximum number
    of descriptor buffer bindings with
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` that can be
    used.
  * 
    `maxSamplerDescriptorBufferBindings` indicates the maximum number of
    descriptor buffer bindings with
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT` that can be
    used.
  * 
    `maxEmbeddedImmutableSamplerBindings` indicates the maximum number
    of embedded immutable sampler sets that can be bound.
  * 
    `maxEmbeddedImmutableSamplers` indicates the maximum number of
    unique immutable samplers in descriptor set layouts created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`,
    and pipeline layouts created from them, which can simultaneously exist
    on a device.
  * 
    `bufferCaptureReplayDescriptorDataSize` indicates the maximum size
    in bytes of the opaque data used for capture and replay with buffers.
  * 
    `imageCaptureReplayDescriptorDataSize` indicates the maximum size in
    bytes of the opaque data used for capture and replay with images.
  * 
    `imageViewCaptureReplayDescriptorDataSize` indicates the maximum
    size in bytes of the opaque data used for capture and replay with image
    views.
  * 
    `samplerCaptureReplayDescriptorDataSize` indicates the maximum size
    in bytes of the opaque data used for capture and replay with samplers.
  * 
    `accelerationStructureCaptureReplayDescriptorDataSize` indicates the
    maximum size in bytes of the opaque data used for capture and replay
    with acceleration structures.
  *  `samplerDescriptorSize`
    indicates the size in bytes of a `VK_DESCRIPTOR_TYPE_SAMPLER`
    descriptor.
  * 
    `combinedImageSamplerDescriptorSize` indicates the size in bytes of
    a `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` descriptor.
  *  `sampledImageDescriptorSize`
    indicates the size in bytes of a `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`
    descriptor.
  *  `storageImageDescriptorSize`
    indicates the size in bytes of a `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`
    descriptor.
  * 
    `uniformTexelBufferDescriptorSize` indicates the size in bytes of a
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` descriptor if the
    [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is not
    enabled.
  * 
    `robustUniformTexelBufferDescriptorSize` indicates the size in bytes
    of a `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` descriptor if the
    [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is
    enabled.
  * 
    `storageTexelBufferDescriptorSize` indicates the size in bytes of a
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor if the
    [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is not
    enabled.
  * 
    `robustStorageTexelBufferDescriptorSize` indicates the size in bytes
    of a `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor if the
    [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is
    enabled.
  *  `uniformBufferDescriptorSize`
    indicates the size in bytes of a `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`
    descriptor.
  * 
    `robustUniformBufferDescriptorSize` indicates the size in bytes of a
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` descriptor if the
    [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is
    enabled.
  *  `storageBufferDescriptorSize`
    indicates the size in bytes of a `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`
    descriptor.
  * 
    `robustStorageBufferDescriptorSize` indicates the size in bytes of a
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` descriptor if the
    [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is
    enabled.
  * 
    `inputAttachmentDescriptorSize` indicates the size in bytes of a
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` descriptor.
  * 
    `accelerationStructureDescriptorSize` indicates the size in bytes of
    a `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` or
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV` descriptor.
  * 
    `maxSamplerDescriptorBufferRange` indicates the maximum range in
    bytes from the address of a sampler descriptor buffer binding that is
    accessible to a shader.
  * 
    `maxResourceDescriptorBufferRange` indicates the maximum range in
    bytes from the address of a resource descriptor buffer binding that is
    accessible to a shader.
  * 
    `samplerDescriptorBufferAddressSpaceSize` indicates the total size
    in bytes of the address space available for descriptor buffers created
    with the `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT` usage
    flag set.
  * 
    `resourceDescriptorBufferAddressSpaceSize` indicates the total size
    in bytes of the address space available for descriptor buffers created
    with the `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` usage
    flag set.
  * 
    `descriptorBufferAddressSpaceSize` indicates the total size in bytes
    of the address space available for descriptor buffers created with both
    the `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT` and
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` usage flags
    set.

## Description

A descriptor binding with type `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` has a
descriptor size which is implied by the descriptor types included in the
[VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md)::`pDescriptorTypes` list.
The descriptor size is equal to the maximum size of any descriptor type
included in the `pDescriptorTypes` list.

As there is no way to request robust and non-robust descriptors separately,
or specify robust/non-robust descriptors in the set layout, if the
[`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature is enabled
then robust descriptors are always used.

If the `VkPhysicalDeviceDescriptorBufferPropertiesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_BUFFER_PROPERTIES_EXT`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_descriptor_buffer, `VkBool32`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDescriptorBufferPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md), [vkQueueSubmit](vkQueueSubmit.md), [vkQueueSubmit2](vkQueueSubmit2.md).
