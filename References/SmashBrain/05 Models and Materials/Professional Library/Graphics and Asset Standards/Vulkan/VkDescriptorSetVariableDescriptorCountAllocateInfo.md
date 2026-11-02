---
title: "VkDescriptorSetVariableDescriptorCountAllocateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorSetVariableDescriptorCountAllocateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDescriptorSetVariableDescriptorCountAllocateInfo - Structure specifying additional allocation parameters for descriptor sets

## C Specification

If the `pNext` chain of a [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md) structure
includes a `VkDescriptorSetVariableDescriptorCountAllocateInfo`
structure, then that structure includes an array of descriptor counts for
variable-sized descriptor bindings, one for each descriptor set being
allocated.

The `VkDescriptorSetVariableDescriptorCountAllocateInfo` structure is
defined as:

```c
typedef struct VkDescriptorSetVariableDescriptorCountAllocateInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           descriptorSetCount;
    const uint32_t*    pDescriptorCounts;
} VkDescriptorSetVariableDescriptorCountAllocateInfo;
```

```c
typedef VkDescriptorSetVariableDescriptorCountAllocateInfo VkDescriptorSetVariableDescriptorCountAllocateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `descriptorSetCount` is zero or the number of elements in
    `pDescriptorCounts`.
  * `pDescriptorCounts` is a pointer to an array of descriptor counts,
    with each member specifying the number of descriptors in a
    variable-sized descriptor binding in the corresponding descriptor set
    being allocated.

## Description

If `descriptorSetCount` is zero or this structure is not included in the
`pNext` chain, then the variable lengths are considered to be zero.
Otherwise, `pDescriptorCounts`[i] is the number of descriptors in the
variable-sized descriptor binding in the corresponding descriptor set
layout.
If the variable-sized descriptor binding in the corresponding descriptor set
layout has a descriptor type of
`VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then
`pDescriptorCounts`[i] specifies the binding's capacity in bytes.
If [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md)::`pSetLayouts`[i] does not include
a variable-sized descriptor binding, then `pDescriptorCounts`[i] is
ignored.

### Valid Usage
  * 
    If `descriptorSetCount` is not zero, `descriptorSetCount` must
    equal [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md)::`descriptorSetCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_SET_VARIABLE_DESCRIPTOR_COUNT_ALLOCATE_INFO`
*  If `descriptorSetCount` is not `0`, `pDescriptorCounts` must be a valid pointer to an array of `descriptorSetCount` `uint32_t` values

### Structure Chaining
Extends the structure::
  * [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md)

## See Also

reflink:VK_EXT_descriptor_indexing, reflink:VK_VERSION_1_2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorSetVariableDescriptorCountAllocateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md), [VkStructureType](VkStructureType.md).
