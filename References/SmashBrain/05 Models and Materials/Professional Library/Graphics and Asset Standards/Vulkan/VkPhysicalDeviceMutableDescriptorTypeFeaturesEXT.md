---
title: "VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT - Structure describing whether the mutable descriptor type is supported

## C Specification

The `VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT` structure is
defined as:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           mutableDescriptorType;
} VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT;
```

```c
typedef VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT VkPhysicalDeviceMutableDescriptorTypeFeaturesVALVE;

```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `mutableDescriptorType` indicates
    that the implementation must support using the [VkDescriptorType](VkDescriptorType.md)
    of `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` with at least the following
    descriptor types, where any combination of the types must be supported:
    * `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`
    * `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`
    * `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`
    * `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`
    * `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`
    * `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`

## Description

  * Additionally, `mutableDescriptorType` indicates that:
    * Non-uniform descriptor indexing must be supported if all descriptor
     types in a `VkMutableDescriptorTypeListEXT` for
     `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` have the corresponding non-uniform
     indexing features enabled in
     [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md).
    * `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` with
     `descriptorType` of `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` relaxes
     the list of required descriptor types to the descriptor types which
     have the corresponding update-after-bind feature enabled in
     [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md).
    * Dynamically uniform descriptor indexing must be supported if all
     descriptor types in a `VkMutableDescriptorTypeListEXT` for
     `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` have the corresponding dynamic
     indexing features enabled.
    * `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT` must be
     supported.
    * `VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT` must be supported.

If the `VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MUTABLE_DESCRIPTOR_TYPE_FEATURES_EXT`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_mutable_descriptor_type, reflink:VK_VALVE_mutable_descriptor_type, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorType](VkDescriptorType.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
