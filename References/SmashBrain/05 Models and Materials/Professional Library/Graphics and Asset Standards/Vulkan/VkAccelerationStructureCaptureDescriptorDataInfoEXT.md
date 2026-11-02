---
title: "VkAccelerationStructureCaptureDescriptorDataInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureCaptureDescriptorDataInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureCaptureDescriptorDataInfoEXT - Structure specifying an acceleration structure for descriptor capture

## C Specification

Information about the acceleration structure to get descriptor buffer
capture data for is passed in a
`VkAccelerationStructureCaptureDescriptorDataInfoEXT` structure:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkAccelerationStructureCaptureDescriptorDataInfoEXT {
    VkStructureType               sType;
    const void*                   pNext;
    VkAccelerationStructureKHR    accelerationStructure;
    VkAccelerationStructureNV     accelerationStructureNV;
} VkAccelerationStructureCaptureDescriptorDataInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `accelerationStructure` is the `VkAccelerationStructureKHR`
    handle of the acceleration structure to get opaque capture data for.
  * `accelerationStructureNV` is the `VkAccelerationStructureNV`
    handle of the acceleration structure to get opaque capture data for.

## Description

### Valid Usage
  * 
    If `accelerationStructure` is not dlink:VK_NULL_HANDLE then
    `accelerationStructure` must have been created with
    `VK_ACCELERATION_STRUCTURE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
    set in [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`createFlags`
  * 
    If `accelerationStructureNV` is not dlink:VK_NULL_HANDLE then
    `accelerationStructureNV` must have been created with
    `VK_ACCELERATION_STRUCTURE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
    set in [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md)::`info`.flags
  * 
    If `accelerationStructure` is not dlink:VK_NULL_HANDLE then
    `accelerationStructureNV` must be dlink:VK_NULL_HANDLE
  * 
    If `accelerationStructureNV` is not dlink:VK_NULL_HANDLE then
    `accelerationStructure` must be dlink:VK_NULL_HANDLE
  * 
    {empty}
    If the [`accelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructure)
    feature is not enabled,
    `accelerationStructure` must be dlink:VK_NULL_HANDLE
  * 
    If the ``VK_NV_ray_tracing` extension` is not enabled, then
    `accelerationStructureNV` must be dlink:VK_NULL_HANDLE

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_CAPTURE_DESCRIPTOR_DATA_INFO_EXT`
*  `pNext` must be `NULL`
*  If `accelerationStructure` is not dlink:VK_NULL_HANDLE, `accelerationStructure` must be a valid `VkAccelerationStructureKHR` handle
*  If `accelerationStructureNV` is not dlink:VK_NULL_HANDLE, `accelerationStructureNV` must be a valid `VkAccelerationStructureNV` handle
*  Both of `accelerationStructure`, and `accelerationStructureNV` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_EXT_descriptor_buffer, reflink:VK_KHR_acceleration_structure, reflink:VK_NV_ray_tracing, `VkAccelerationStructureKHR`, `VkAccelerationStructureNV`, [VkStructureType](VkStructureType.md), `vkGetAccelerationStructureOpaqueCaptureDescriptorDataEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureCaptureDescriptorDataInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md), [VkStructureType](VkStructureType.md).
