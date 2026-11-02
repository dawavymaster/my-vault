---
title: "VkDescriptorMappingSourceIndirectAddressEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorMappingSourceIndirectAddressEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorMappingSourceIndirectAddressEXT - Structure specifying mapping a uniform buffer to an address specified indirectly

## C Specification

The `VkDescriptorMappingSourceIndirectAddressEXT` structure is defined
as:

```c
typedef struct VkDescriptorMappingSourceIndirectAddressEXT {
    uint32_t    pushOffset;
    uint32_t    addressOffset;
} VkDescriptorMappingSourceIndirectAddressEXT;
```

## Members

  * `pushOffset` is a byte offset into push data where an indirect
    address containing the address for the mapped resource will be
    retrieved.
  * `addressOffset` is a byte offset into the indirect address where the
    address for the mapped resource will be retrieved.

## Description

Accessing data via the mapped resource in the shader will access data
backing the address specified in the indirect address at the supplied
offset:

  {empty}:: $indirectAddress =
            ((VkDeviceAddress*)pPushData)[pushOffset/8]$
  {empty}:: $resourceAddress =
            ((VkDeviceAddress*)indirectAddress)[addressOffset/8]$

where $pPushData$ is the total set of push data specified by
[vkCmdPushDataEXT](vkCmdPushDataEXT.md).
Reads through $indirectAddress$ are performed as non-volatile uniform
buffer reads, and can be synchronized using
`VK_ACCESS_2_UNIFORM_READ_BIT`.
Shader reads through $resourceAddress$ are performed according to the
mapped resource.
If the shader resource is an acceleration structure, the address must be a
valid acceleration structure address.

### Valid Usage
  * 
    `pushOffset` must be a multiple of 8
  * 
    `pushOffset` must be less than or equal to
    $`maxPushDataSize` - 8$
  * 
    `addressOffset` must be a multiple of 8

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorMappingSourceIndirectAddressEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md), [vkCmdPushDataEXT](vkCmdPushDataEXT.md).
