---
title: "VkDescriptorSetVariableDescriptorCountLayoutSupport"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorSetVariableDescriptorCountLayoutSupport

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDescriptorSetVariableDescriptorCountLayoutSupport - Structure returning information about whether a descriptor set layout can be supported

## C Specification

If the `pNext` chain of a `VkDescriptorSetLayoutSupport` structure
includes a `VkDescriptorSetVariableDescriptorCountLayoutSupport`
structure, then that structure returns additional information about whether
the descriptor set layout is supported.

```c
typedef struct VkDescriptorSetVariableDescriptorCountLayoutSupport {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxVariableDescriptorCount;
} VkDescriptorSetVariableDescriptorCountLayoutSupport;
```

```c
typedef VkDescriptorSetVariableDescriptorCountLayoutSupport VkDescriptorSetVariableDescriptorCountLayoutSupportEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maxVariableDescriptorCount` indicates the maximum number of
    descriptors supported in the highest numbered binding of the layout, if
    that binding is variable-sized.
    If the highest numbered binding of the layout has a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then
    `maxVariableDescriptorCount` indicates the maximum byte size
    supported for the binding, if that binding is variable-sized.

## Description

If the [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) structure specified in
[vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md)::`pCreateInfo` includes a
variable-sized descriptor, then `supported` is determined assuming the
requested size of the variable-sized descriptor, and
`maxVariableDescriptorCount` is the maximum size of that descriptor that
can be successfully created (which is greater than or equal to the
requested size passed in).
If the [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) structure does not include a
variable-sized descriptor, or if the
[VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingVariableDescriptorCount`
feature is not enabled, then `maxVariableDescriptorCount` is zero.
For the purposes of this command, a variable-sized descriptor binding with a
`descriptorCount` of zero is treated as having a `descriptorCount`
of
four if `descriptorType` is
`VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, or one otherwise,
and thus the binding is not ignored and the maximum descriptor count will be
returned.
If the layout is not supported, then the value written to
`maxVariableDescriptorCount` is undefined:.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_SET_VARIABLE_DESCRIPTOR_COUNT_LAYOUT_SUPPORT`

### Structure Chaining
Extends the structure::
  * `VkDescriptorSetLayoutSupport`

## See Also

reflink:VK_EXT_descriptor_indexing, reflink:VK_VERSION_1_2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorSetVariableDescriptorCountLayoutSupport).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md), [VkStructureType](VkStructureType.md), [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md).
