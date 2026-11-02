---
title: "VkPhysicalDeviceTensorFeaturesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTensorFeaturesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceTensorFeaturesARM - Structure describing tensor features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceTensorFeaturesARM` structure is defined as:

```c
typedef struct VkPhysicalDeviceTensorFeaturesARM {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           tensorNonPacked;
    VkBool32           shaderTensorAccess;
    VkBool32           shaderStorageTensorArrayDynamicIndexing;
    VkBool32           shaderStorageTensorArrayNonUniformIndexing;
    VkBool32           descriptorBindingStorageTensorUpdateAfterBind;
    VkBool32           tensors;
} VkPhysicalDeviceTensorFeaturesARM;
```

## Members

The members of the `VkPhysicalDeviceTensorFeaturesARM` structure
describe the following features:

## Description

  *  `tensorNonPacked` indicates whether the
    implementation supports the creation of tensors that are not packed
    tensors.
  *  `shaderTensorAccess` indicates
    whether shader modules can declare the `TensorsARM` capability.
  * 
    `shaderStorageTensorArrayDynamicIndexing` indicates whether arrays
    of storage tensors can be indexed by dynamically uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM` must be indexed only by constant
    integral expressions when aggregated into arrays in shader code.
    This also indicates whether shader modules can declare the
    `StorageTensorArrayDynamicIndexingARM` capability.
  * 
    `shaderStorageTensorArrayNonUniformIndexing` indicates whether
    arrays of storage tensors can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM` must not be indexed by non-uniform
    integer expressions when aggregated into arrays in shader code.
    This also indicates whether shader modules can declare the
    `StorageTensorArrayNonUniformIndexingARM` capability.
  * 
    `descriptorBindingStorageTensorUpdateAfterBind` indicates whether
    the implementation supports updating storage tensor descriptors after a
    set is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM`.
  *  `tensors` indicates whether the implementation
    supports tensor resources.

If the `VkPhysicalDeviceTensorFeaturesARM` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceTensorFeaturesARM`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TENSOR_FEATURES_ARM`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_ARM_tensors, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTensorFeaturesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
