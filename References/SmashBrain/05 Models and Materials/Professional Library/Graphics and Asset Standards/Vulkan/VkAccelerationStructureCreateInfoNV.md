---
title: "VkAccelerationStructureCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureCreateInfoNV - Structure specifying the parameters of a newly created acceleration structure object

## C Specification

The `VkAccelerationStructureCreateInfoNV` structure is defined as:

```c
typedef struct VkAccelerationStructureCreateInfoNV {
    VkStructureType                  sType;
    const void*                      pNext;
    VkDeviceSize                     compactedSize;
    VkAccelerationStructureInfoNV    info;
} VkAccelerationStructureCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `compactedSize` is the size from the result of
    [vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md) if this acceleration
    structure is going to be the target of a compacting copy.
  * `info` is the [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md) structure
    specifying further parameters of the created acceleration structure.

## Description

### Valid Usage
  * 
    If `compactedSize` is not `0` then both `info`.geometryCount and
    `info`.instanceCount must be `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_CREATE_INFO_NV`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `info` must be a valid [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md) structure

## See Also

reflink:VK_NV_ray_tracing, [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkCreateAccelerationStructureNV](vkCreateAccelerationStructureNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md), [vkCreateAccelerationStructureNV](vkCreateAccelerationStructureNV.md).
