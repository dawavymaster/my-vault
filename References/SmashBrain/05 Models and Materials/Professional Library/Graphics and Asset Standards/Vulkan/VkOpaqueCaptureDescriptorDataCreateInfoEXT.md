---
title: "VkOpaqueCaptureDescriptorDataCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# VkOpaqueCaptureDescriptorDataCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkOpaqueCaptureDescriptorDataCreateInfoEXT - Structure specifying opaque capture descriptor data

## C Specification

The `VkOpaqueCaptureDescriptorDataCreateInfoEXT` structure is defined
as:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkOpaqueCaptureDescriptorDataCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    const void*        opaqueCaptureDescriptorData;
} VkOpaqueCaptureDescriptorDataCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `opaqueCaptureDescriptorData` is a pointer to an
    application-allocated buffer containing opaque capture data retrieved
    using `vkGetBufferOpaqueCaptureDescriptorDataEXT`,
    `vkGetImageOpaqueCaptureDescriptorDataEXT`,
    `vkGetImageViewOpaqueCaptureDescriptorDataEXT`,
    `vkGetTensorOpaqueCaptureDescriptorDataARM`,
    `vkGetTensorViewOpaqueCaptureDescriptorDataARM`,
    `vkGetSamplerOpaqueCaptureDescriptorDataEXT`, or
    `vkGetAccelerationStructureOpaqueCaptureDescriptorDataEXT`.

## Description

During replay, opaque descriptor capture data can be specified by adding a
`VkOpaqueCaptureDescriptorDataCreateInfoEXT` structure to the relevant
`pNext` chain of a
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md),
[VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md),
[VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorViewCreateInfoARM](VkTensorViewCreateInfoARM.md),
[VkBufferCreateInfo](VkBufferCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md),
[VkImageViewCreateInfo](VkImageViewCreateInfo.md), or [VkSamplerCreateInfo](VkSamplerCreateInfo.md) structure.

When providing opaque capture data for an image, if the `pNext` chain of
[VkImageCreateInfo](VkImageCreateInfo.md)
or [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)
contains an instance of both this structure and
[VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md), they should both specify data from
the same original resource.
If they have capture data from different original resources, resource
creation is much more likely to fail.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_OPAQUE_CAPTURE_DESCRIPTOR_DATA_CREATE_INFO_EXT`
*  `opaqueCaptureDescriptorData` must be a pointer value

### Structure Chaining
Extends the structures::
  * [VkAccelerationStructureCreateInfo2KHR](VkAccelerationStructureCreateInfo2KHR.md)
  * [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)
  * [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md)
  * [VkBufferCreateInfo](VkBufferCreateInfo.md)
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)
  * [VkSamplerCreateInfo](VkSamplerCreateInfo.md)
  * [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)
  * [VkTensorViewCreateInfoARM](VkTensorViewCreateInfoARM.md)

## See Also

reflink:VK_EXT_descriptor_buffer, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkOpaqueCaptureDescriptorDataCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfo2KHR](VkAccelerationStructureCreateInfo2KHR.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorViewCreateInfoARM](VkTensorViewCreateInfoARM.md).
