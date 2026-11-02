---
title: "VkDescriptorSetLayoutBindingFlagsCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorSetLayoutBindingFlagsCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDescriptorSetLayoutBindingFlagsCreateInfo - Structure specifying creation flags for descriptor set layout bindings

## C Specification

If the `pNext` chain of a [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)
structure includes a `VkDescriptorSetLayoutBindingFlagsCreateInfo`
structure, then that structure includes an array of flags, one for each
descriptor set layout binding.

The `VkDescriptorSetLayoutBindingFlagsCreateInfo` structure is defined
as:

```c
typedef struct VkDescriptorSetLayoutBindingFlagsCreateInfo {
    VkStructureType                    sType;
    const void*                        pNext;
    uint32_t                           bindingCount;
    const VkDescriptorBindingFlags*    pBindingFlags;
} VkDescriptorSetLayoutBindingFlagsCreateInfo;
```

```c
typedef VkDescriptorSetLayoutBindingFlagsCreateInfo VkDescriptorSetLayoutBindingFlagsCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `bindingCount` is zero or the number of elements in
    `pBindingFlags`.
  * `pBindingFlags` is a pointer to an array of
    tlink:VkDescriptorBindingFlags bitfields, one for each descriptor set
    layout binding.

## Description

If `bindingCount` is zero or if this structure is not included in the
`pNext` chain, the tlink:VkDescriptorBindingFlags for each descriptor
set layout binding is considered to be zero.
Otherwise, the descriptor set layout binding at
[VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`pBindings`[i] uses the flags in
`pBindingFlags`[i].

### Valid Usage
  * 
    If `bindingCount` is not zero, `bindingCount` must equal
    [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`bindingCount`
  * 
    If [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`flags` includes
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`, then all
    elements of `pBindingFlags` must not include
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`,
    `VK_DESCRIPTOR_BINDING_UPDATE_UNUSED_WHILE_PENDING_BIT`, or
    `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`
  * 
    If an element of `pBindingFlags` includes
    `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`, then it must
    be the element with the highest `binding` number
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingUniformBufferUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingSampledImageUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, or
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingStorageImageUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingStorageBufferUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingUniformTexelBufferUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingStorageTexelBufferUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceInlineUniformBlockFeatures](VkPhysicalDeviceInlineUniformBlockFeatures.md)::`descriptorBindingInlineUniformBlockUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`descriptorBindingAccelerationStructureUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` or
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    All bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingUpdateUnusedWhilePending`
    is not enabled, all elements of `pBindingFlags` must not include
    `VK_DESCRIPTOR_BINDING_UPDATE_UNUSED_WHILE_PENDING_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingPartiallyBound`
    is not enabled, all elements of `pBindingFlags` must not include
    `VK_DESCRIPTOR_BINDING_PARTIALLY_BOUND_BIT`
  * 
    If
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md)::`descriptorBindingVariableDescriptorCount`
    is not enabled, all elements of `pBindingFlags` must not include
    `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`
  * 
    If an element of `pBindingFlags` includes
    `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`, that
    element's `descriptorType` must not be
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`
  * 
    If
    [VkPhysicalDeviceTensorFeaturesARM](VkPhysicalDeviceTensorFeaturesARM.md)::`descriptorBindingStorageTensorUpdateAfterBind`
    is not enabled, all bindings with descriptor type
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM` must not use
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_SET_LAYOUT_BINDING_FLAGS_CREATE_INFO`
*  If `bindingCount` is not `0`, `pBindingFlags` must be a valid pointer to an array of `bindingCount` valid combinations of [VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md) values

### Structure Chaining
Extends the structure::
  * [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)

## See Also

reflink:VK_EXT_descriptor_indexing, reflink:VK_VERSION_1_2, tlink:VkDescriptorBindingFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorSetLayoutBindingFlagsCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md), [VkPhysicalDeviceInlineUniformBlockFeatures](VkPhysicalDeviceInlineUniformBlockFeatures.md), [VkPhysicalDeviceTensorFeaturesARM](VkPhysicalDeviceTensorFeaturesARM.md), [VkStructureType](VkStructureType.md).
