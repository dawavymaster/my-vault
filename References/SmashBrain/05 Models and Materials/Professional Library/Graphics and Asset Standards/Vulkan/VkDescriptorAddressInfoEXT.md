---
title: "VkDescriptorAddressInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorAddressInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorAddressInfoEXT - Structure specifying descriptor buffer address info

## C Specification

Data describing a `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`,
`VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`,
`VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`, or
`VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor is passed in a
`VkDescriptorAddressInfoEXT` structure:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkDescriptorAddressInfoEXT {
    VkStructureType    sType;
    void*              pNext;
    VkDeviceAddress    address;
    VkDeviceSize       range;
    VkFormat           format;
} VkDescriptorAddressInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `address` is either `0` or a device address at an offset in a
    buffer, where the base address can be queried from
    [vkGetBufferDeviceAddress](vkGetBufferDeviceAddress.md).
  * `range` is the size in bytes of the buffer or buffer view used by
    the descriptor.
  * `format` is the format of the data elements in the buffer view and
    is ignored for buffers.

## Description

### Valid Usage
  * 
    If
    `address` is not zero, and
    the descriptor is of type `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`
    or `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`, then `format`
    must not be `VK_FORMAT_UNDEFINED`
  * 
    If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled,
    `address` must not be zero
  * 
    If `address` is zero, `range` must be `VK_WHOLE_SIZE`
  * 
    If `address` is not zero,
    `range` must not be `VK_WHOLE_SIZE`
  * 
    If `address` is not zero, then `range` must be less than or
    equal to the size of the buffer containing `address` minus the
    offset of `address` from the base address of the buffer
  * 
    `range` must not be zero
  * 
    If
Vulkan 1.3 is not supported and
    the [`ycbcr2plane444Formats`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcr2plane444Formats)
    feature is not enabled, `format` must not be
    `VK_FORMAT_G8_B8R8_2PLANE_444_UNORM`,
    `VK_FORMAT_G10X6_B10X6R10X6_2PLANE_444_UNORM_3PACK16`,
    `VK_FORMAT_G12X4_B12X4R12X4_2PLANE_444_UNORM_3PACK16`, or
    `VK_FORMAT_G16_B16R16_2PLANE_444_UNORM`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_ADDRESS_INFO_EXT`
*  `pNext` must be `NULL`
*  If `address` is not `0`, `address` must be a valid `VkDeviceAddress` value
*  `format` must be a valid [VkFormat](VkFormat.md) value

If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
`address` can be zero.
Loads from a null descriptor return zero values and stores and atomics to a
null descriptor are discarded.

## See Also

reflink:VK_EXT_descriptor_buffer, [VkDescriptorDataEXT](VkDescriptorDataEXT.md), `VkDeviceAddress`, `VkDeviceSize`, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorAddressInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorDataEXT](VkDescriptorDataEXT.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [vkGetBufferDeviceAddress](vkGetBufferDeviceAddress.md).
