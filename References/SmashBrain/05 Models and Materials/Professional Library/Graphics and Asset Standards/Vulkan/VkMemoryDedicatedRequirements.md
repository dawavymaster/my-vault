---
title: "VkMemoryDedicatedRequirements"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkMemoryDedicatedRequirements

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkMemoryDedicatedRequirements - Structure describing dedicated allocation requirements of buffer and image resources

## C Specification

The `VkMemoryDedicatedRequirements` structure is defined as:

```c
typedef struct VkMemoryDedicatedRequirements {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           prefersDedicatedAllocation;
    VkBool32           requiresDedicatedAllocation;
} VkMemoryDedicatedRequirements;
```

```c
typedef VkMemoryDedicatedRequirements VkMemoryDedicatedRequirementsKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `prefersDedicatedAllocation` specifies that the implementation would
    prefer a dedicated allocation for this resource.
    The application is still free to suballocate the resource but it may
    get better performance if a dedicated allocation is used.
  * `requiresDedicatedAllocation` specifies that a dedicated allocation
    is required for this resource.

## Description

To determine the dedicated allocation requirements of a buffer or image
or tensor
resource, add a `VkMemoryDedicatedRequirements` structure to the
`pNext` chain of the `VkMemoryRequirements2` structure passed as the
`pMemoryRequirements` parameter of `vkGetBufferMemoryRequirements2`,
`vkGetTensorMemoryRequirementsARM`,
`vkGetDeviceBufferMemoryRequirements`,
`vkGetDeviceImageMemoryRequirements`,
or `vkGetImageMemoryRequirements2` respectively.

Constraints on the values returned for buffer resources are:

  * `requiresDedicatedAllocation` may be `VK_TRUE` if the
    `pNext` chain of [VkBufferCreateInfo](VkBufferCreateInfo.md) for the call to
    [vkCreateBuffer](vkCreateBuffer.md) used to create the buffer being queried included a
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md) structure, and any of the handle
    types specified in
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes` requires
    dedicated allocation, as reported by
    `vkGetPhysicalDeviceExternalBufferProperties` in
    `VkExternalBufferProperties`::`externalMemoryProperties`.externalMemoryFeatures.
    Otherwise, `requiresDedicatedAllocation` will be `VK_FALSE`.

  * When the implementation sets `requiresDedicatedAllocation` to
    `VK_TRUE`, it must also set `prefersDedicatedAllocation` to
    `VK_TRUE`.
  * If `VK_BUFFER_CREATE_SPARSE_BINDING_BIT` was set in
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`flags` when `buffer` was created,
    then both `prefersDedicatedAllocation` and
    `requiresDedicatedAllocation` will be `VK_FALSE`.

Constraints on the values returned for image resources are:

  * `requiresDedicatedAllocation` may be `VK_TRUE` if the
    `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) for the call to
    `vkCreateImage` used to create the image being queried included a
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md) structure, and any of the handle
    types specified in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` requires
    dedicated allocation, as reported by
    [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) in
    `VkExternalImageFormatProperties`::`externalMemoryProperties`.externalMemoryFeatures.
  * `requiresDedicatedAllocation` may be `VK_TRUE` if the image's
    tiling is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`.
  * `requiresDedicatedAllocation` will
    otherwise
    be `VK_FALSE`.
  * If `VK_IMAGE_CREATE_SPARSE_BINDING_BIT` was set in
    [VkImageCreateInfo](VkImageCreateInfo.md)::`flags` when `image` was created, then
    both `prefersDedicatedAllocation` and
    `requiresDedicatedAllocation` will be `VK_FALSE`.

Constraints on the values returned for tensor resources are:

  * `requiresDedicatedAllocation` may be `VK_TRUE` if the
    `pNext` chain of [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md) for the call to
    `vkCreateTensorARM` used to create the tensor being queried included
    a [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md) structure, and any of the
    handle types specified in
    [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md)::`handleTypes` requires
    dedicated allocation, as reported by
    `vkGetPhysicalDeviceExternalTensorPropertiesARM` in
    `VkExternalTensorPropertiesARM`::`externalMemoryProperties`.externalMemoryFeatures.
  * `requiresDedicatedAllocation` will be `VK_TRUE` if the
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`tiling` provided via the
    [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md) structure for the call to
    `vkCreateTensorARM` used to create the tensor being queried was
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM`.
  * `requiresDedicatedAllocation` will
    otherwise
    be `VK_FALSE`.
  * When the implementation sets `requiresDedicatedAllocation` to
    `VK_TRUE`, it must also set `prefersDedicatedAllocation` to
    `VK_TRUE`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_DEDICATED_REQUIREMENTS`

### Structure Chaining
Extends the structure::
  * `VkMemoryRequirements2`

## See Also

reflink:VK_KHR_dedicated_allocation, reflink:VK_VERSION_1_1, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryDedicatedRequirements).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md), [vkCreateBuffer](vkCreateBuffer.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
