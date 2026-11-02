---
title: "VkDescriptorSetLayoutCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorSetLayoutCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorSetLayoutCreateInfo - Structure specifying parameters of a newly created descriptor set layout

## C Specification

Information about the descriptor set layout is passed in a
`VkDescriptorSetLayoutCreateInfo` structure:

```c
typedef struct VkDescriptorSetLayoutCreateInfo {
    VkStructureType                        sType;
    const void*                            pNext;
    VkDescriptorSetLayoutCreateFlags       flags;
    uint32_t                               bindingCount;
    const VkDescriptorSetLayoutBinding*    pBindings;
} VkDescriptorSetLayoutCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask
    of [VkDescriptorSetLayoutCreateFlagBits](VkDescriptorSetLayoutCreateFlagBits.md)
    specifying options for descriptor set layout creation.
  * `bindingCount` is the number of elements in `pBindings`.
  * `pBindings` is a pointer to an array of
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) structures.

## Description

### Valid Usage
  * 
    If the [`perStageDescriptorSet`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-perStageDescriptorSet)
    feature is not enabled, or `flags` does not contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PER_STAGE_BIT_NV`, then the
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)::`binding` members of the
    elements of the `pBindings` array must each have different values
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`,
    and the `VK_KHR_push_descriptor` extension is not enabled,
    [`pushDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pushDescriptor) must be enabled
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`, then all
    elements of `pBindings` must not have a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`, then all
    elements of `pBindings` must not have a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`, then the
    total number of elements of all bindings must be less than or equal to
    `VkPhysicalDevicePushDescriptorProperties`::`maxPushDescriptors`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`, `flags`
    must not contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`,
    `pBindings` must not have a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
  * 
    If any binding has the `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
    bit set, `flags` must include
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`
  * 
    If any binding has the `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
    bit set, then all bindings must not have `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`,
    `flags` must not contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT`
  * 
    If any element `pBindings`[i] has a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, then the `pNext` chain must
    include a [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md) structure, and
    `mutableDescriptorTypeListCount` must be greater than i
  * 
    If a binding has a `descriptorType` value of
    `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, then `pImmutableSamplers`
    must be `NULL`
  * 
    If
    [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md)::`mutableDescriptorType`
    is not enabled, `pBindings` must not contain a `descriptorType`
    of `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT`,
    [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md)::`mutableDescriptorType`
    must be enabled
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, then
    all elements of `pBindings` must not have a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`,
    `flags` must also contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, then
    `flags` must not contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, then
    `flags` must not contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT`
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PER_STAGE_BIT_NV`, then
    [`perStageDescriptorSet`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-perStageDescriptorSet) must be
    enabled
  * 
    If `flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PER_STAGE_BIT_NV`, then there must
    not be any two elements of the `pBindings` array with the same
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)::`binding` value and their
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)::`stageFlags` containing the same
    bit

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_SET_LAYOUT_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDescriptorSetLayoutBindingFlagsCreateInfo](VkDescriptorSetLayoutBindingFlagsCreateInfo.md) or [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkDescriptorSetLayoutCreateFlagBits](VkDescriptorSetLayoutCreateFlagBits.md) values
*  If `bindingCount` is not `0`, `pBindings` must be a valid pointer to an array of `bindingCount` valid [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) structures

## See Also

reflink:VK_VERSION_1_0, [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), tlink:VkDescriptorSetLayoutCreateFlags, [VkStructureType](VkStructureType.md), [vkCreateDescriptorSetLayout](vkCreateDescriptorSetLayout.md), [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md), [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorSetLayoutCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkDescriptorSetLayoutBindingFlagsCreateInfo](VkDescriptorSetLayoutBindingFlagsCreateInfo.md), [VkDescriptorSetLayoutCreateFlagBits](VkDescriptorSetLayoutCreateFlagBits.md), [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md), [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md), [VkStructureType](VkStructureType.md), [vkCreateDescriptorSetLayout](vkCreateDescriptorSetLayout.md), [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md).
