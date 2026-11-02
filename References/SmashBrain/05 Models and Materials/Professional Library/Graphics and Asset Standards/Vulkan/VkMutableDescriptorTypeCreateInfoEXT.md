---
title: "VkMutableDescriptorTypeCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkMutableDescriptorTypeCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkMutableDescriptorTypeCreateInfoEXT - Structure describing the list of possible active descriptor types for mutable type descriptors

## C Specification

If the `pNext` chain of a [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) or
[VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md) structure includes a
`VkMutableDescriptorTypeCreateInfoEXT` structure, then that structure
specifies information about the possible descriptor types for mutable
descriptor types.

The `VkMutableDescriptorTypeCreateInfoEXT` structure is defined as:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkMutableDescriptorTypeCreateInfoEXT {
    VkStructureType                          sType;
    const void*                              pNext;
    uint32_t                                 mutableDescriptorTypeListCount;
    const VkMutableDescriptorTypeListEXT*    pMutableDescriptorTypeLists;
} VkMutableDescriptorTypeCreateInfoEXT;
```

```c
typedef VkMutableDescriptorTypeCreateInfoEXT VkMutableDescriptorTypeCreateInfoVALVE;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `mutableDescriptorTypeListCount` is the number of elements in
    `pMutableDescriptorTypeLists`.
  * `pMutableDescriptorTypeLists` is a pointer to an array of
    `VkMutableDescriptorTypeListEXT` structures.

## Description

If `mutableDescriptorTypeListCount` is zero or if this structure is not
included in the `pNext` chain, the `VkMutableDescriptorTypeListEXT`
for each element is considered to be zero or `NULL` for each member.
Otherwise, the descriptor set layout binding at
[VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`pBindings`[i] uses the
descriptor type lists in
`VkMutableDescriptorTypeCreateInfoEXT`::`pMutableDescriptorTypeLists`[i].

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MUTABLE_DESCRIPTOR_TYPE_CREATE_INFO_EXT`
*  If `mutableDescriptorTypeListCount` is not `0`, `pMutableDescriptorTypeLists` must be a valid pointer to an array of `mutableDescriptorTypeListCount` valid `VkMutableDescriptorTypeListEXT` structures

### Structure Chaining
Extends the structures::
  * [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md)
  * [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)

## See Also

reflink:VK_EXT_mutable_descriptor_type, reflink:VK_VALVE_mutable_descriptor_type, `VkMutableDescriptorTypeListEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMutableDescriptorTypeCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkStructureType](VkStructureType.md).
