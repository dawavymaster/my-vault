---
title: "VkDescriptorUpdateTemplateEntry"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorUpdateTemplateEntry

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDescriptorUpdateTemplateEntry - Describes a single descriptor update of the descriptor update template

## C Specification

The `VkDescriptorUpdateTemplateEntry` structure is defined as:

```c
typedef struct VkDescriptorUpdateTemplateEntry {
    uint32_t            dstBinding;
    uint32_t            dstArrayElement;
    uint32_t            descriptorCount;
    VkDescriptorType    descriptorType;
    size_t              offset;
    size_t              stride;
} VkDescriptorUpdateTemplateEntry;
```

```c
typedef VkDescriptorUpdateTemplateEntry VkDescriptorUpdateTemplateEntryKHR;

```

## Members

  * `dstBinding` is the descriptor binding to update when using this
    descriptor update template.
  * `dstArrayElement` is the starting element in the array belonging to
    `dstBinding`.
    If the descriptor binding identified by `dstBinding` has a
    descriptor type of `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then
    `dstArrayElement` specifies the starting byte offset to update.
  * `descriptorCount` is the number of descriptors to update.
    If `descriptorCount` is greater than the number of remaining array
    elements in the destination binding, those affect consecutive bindings
    in a manner similar to [VkWriteDescriptorSet](VkWriteDescriptorSet.md) above.
    If the descriptor binding identified by `dstBinding` has a
    descriptor type of `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then
    `descriptorCount` specifies the number of bytes to update and the
    remaining array elements in the destination binding refer to the
    remaining number of bytes in it.
  * `descriptorType` is a [VkDescriptorType](VkDescriptorType.md) specifying the type of
    the descriptor.
  * `offset` is the offset in bytes of the first binding in the raw data
    structure.
  * `stride` is the stride in bytes between two consecutive array
    elements of the descriptor update information in the raw data structure.
    The actual pointer ptr for each array element j of update entry i is
    computed using the following formula:
```c++
    const char *ptr = (const char *)pData + pDescriptorUpdateEntries[i].offset + j * pDescriptorUpdateEntries[i].stride
```
The stride is useful in case the bindings are stored in structs along with
other data.
If `descriptorType` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
then the value of `stride` is ignored and the stride is assumed to be
`1`, i.e. the descriptor update information for them is always specified as
a contiguous range.

## Description

### Valid Usage
  * 
    `dstBinding` must be a valid binding in the descriptor set layout
    implicitly specified when using a descriptor update template to update
    descriptors
  * 
    `dstArrayElement` and `descriptorCount` must be less than or
    equal to the number of array elements in the descriptor set binding
    implicitly specified when using a descriptor update template to update
    descriptors, and all applicable [consecutive bindings](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates-consecutive)
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, `dstArrayElement`
    must be an integer multiple of `4`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, `descriptorCount`
    must be an integer multiple of `4`

### Valid Usage (Implicit)
*  `descriptorType` must be a valid [VkDescriptorType](VkDescriptorType.md) value

## See Also

reflink:VK_KHR_descriptor_update_template, reflink:VK_VERSION_1_1, [VkDescriptorType](VkDescriptorType.md), [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorUpdateTemplateEntry).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorType](VkDescriptorType.md), [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).
