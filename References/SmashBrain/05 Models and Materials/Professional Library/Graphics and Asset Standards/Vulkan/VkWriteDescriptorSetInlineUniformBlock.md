---
title: "VkWriteDescriptorSetInlineUniformBlock"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkWriteDescriptorSetInlineUniformBlock

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkWriteDescriptorSetInlineUniformBlock - Structure specifying inline uniform block data

## C Specification

If the `descriptorType` member of [VkWriteDescriptorSet](VkWriteDescriptorSet.md) is
`VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then the data to write to the
descriptor set is specified through a
`VkWriteDescriptorSetInlineUniformBlock` structure included in the
`pNext` chain of [VkWriteDescriptorSet](VkWriteDescriptorSet.md).

The `VkWriteDescriptorSetInlineUniformBlock` structure is defined as:

```c
typedef struct VkWriteDescriptorSetInlineUniformBlock {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           dataSize;
    const void*        pData;
} VkWriteDescriptorSetInlineUniformBlock;
```

```c
typedef VkWriteDescriptorSetInlineUniformBlock VkWriteDescriptorSetInlineUniformBlockEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `dataSize` is the number of bytes of inline uniform block data
    pointed to by `pData`.
  * `pData` is a pointer to `dataSize` number of bytes of data to
    write to the inline uniform block.

## Description

### Valid Usage
  * 
    `dataSize` must be an integer multiple of `4`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_WRITE_DESCRIPTOR_SET_INLINE_UNIFORM_BLOCK`
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  `dataSize` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkWriteDescriptorSet](VkWriteDescriptorSet.md)

## See Also

reflink:VK_EXT_inline_uniform_block, reflink:VK_VERSION_1_3, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkWriteDescriptorSetInlineUniformBlock).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).
