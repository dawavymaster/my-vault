---
title: "VkPhysicalDeviceDescriptorIndexingFeatures"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDescriptorIndexingFeatures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceDescriptorIndexingFeatures - Structure describing descriptor indexing features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDescriptorIndexingFeatures` structure is defined
as:

```c
typedef struct VkPhysicalDeviceDescriptorIndexingFeatures {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           shaderInputAttachmentArrayDynamicIndexing;
    VkBool32           shaderUniformTexelBufferArrayDynamicIndexing;
    VkBool32           shaderStorageTexelBufferArrayDynamicIndexing;
    VkBool32           shaderUniformBufferArrayNonUniformIndexing;
    VkBool32           shaderSampledImageArrayNonUniformIndexing;
    VkBool32           shaderStorageBufferArrayNonUniformIndexing;
    VkBool32           shaderStorageImageArrayNonUniformIndexing;
    VkBool32           shaderInputAttachmentArrayNonUniformIndexing;
    VkBool32           shaderUniformTexelBufferArrayNonUniformIndexing;
    VkBool32           shaderStorageTexelBufferArrayNonUniformIndexing;
    VkBool32           descriptorBindingUniformBufferUpdateAfterBind;
    VkBool32           descriptorBindingSampledImageUpdateAfterBind;
    VkBool32           descriptorBindingStorageImageUpdateAfterBind;
    VkBool32           descriptorBindingStorageBufferUpdateAfterBind;
    VkBool32           descriptorBindingUniformTexelBufferUpdateAfterBind;
    VkBool32           descriptorBindingStorageTexelBufferUpdateAfterBind;
    VkBool32           descriptorBindingUpdateUnusedWhilePending;
    VkBool32           descriptorBindingPartiallyBound;
    VkBool32           descriptorBindingVariableDescriptorCount;
    VkBool32           runtimeDescriptorArray;
} VkPhysicalDeviceDescriptorIndexingFeatures;
```

```c
typedef VkPhysicalDeviceDescriptorIndexingFeatures VkPhysicalDeviceDescriptorIndexingFeaturesEXT;

```

## Members

This structure describes the following features:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}features-shaderInputAttachmentArrayDynamicIndexing]]
    `shaderInputAttachmentArrayDynamicIndexing` indicates whether arrays
    of input attachments can be indexed by integer expressions that are
    dynamically uniform within
    either the subgroup or
    the invocation group in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` must be indexed only by
    constant integral expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `InputAttachmentArrayDynamicIndexing` capability.
  * [[{anchor-prefix}features-shaderUniformTexelBufferArrayDynamicIndexing]]
    `shaderUniformTexelBufferArrayDynamicIndexing` indicates whether
    arrays of uniform texel buffers can be indexed by integer expressions
    that are dynamically uniform within
    either the subgroup or
    the invocation group in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` must be indexed only by
    constant integral expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `UniformTexelBufferArrayDynamicIndexing` capability.
  * [[{anchor-prefix}features-shaderStorageTexelBufferArrayDynamicIndexing]]
    `shaderStorageTexelBufferArrayDynamicIndexing` indicates whether
    arrays of storage texel buffers can be indexed by integer expressions
    that are dynamically uniform within
    either the subgroup or
    the invocation group in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` must be indexed only by
    constant integral expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `StorageTexelBufferArrayDynamicIndexing` capability.
  * [[{anchor-prefix}features-shaderUniformBufferArrayNonUniformIndexing]]
    `shaderUniformBufferArrayNonUniformIndexing` indicates whether
    arrays of uniform buffers can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` or
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `UniformBufferArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-shaderSampledImageArrayNonUniformIndexing]]
    `shaderSampledImageArrayNonUniformIndexing` indicates whether arrays
    of samplers or sampled images can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, or
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `SampledImageArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-shaderStorageBufferArrayNonUniformIndexing]]
    `shaderStorageBufferArrayNonUniformIndexing` indicates whether
    arrays of storage buffers can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `StorageBufferArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-shaderStorageImageArrayNonUniformIndexing]]
    `shaderStorageImageArrayNonUniformIndexing` indicates whether arrays
    of storage images can be indexed by non-uniform integer expressions in
    shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `StorageImageArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-shaderInputAttachmentArrayNonUniformIndexing]]
    `shaderInputAttachmentArrayNonUniformIndexing` indicates whether
    arrays of input attachments can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `InputAttachmentArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-shaderUniformTexelBufferArrayNonUniformIndexing]]
    `shaderUniformTexelBufferArrayNonUniformIndexing` indicates whether
    arrays of uniform texel buffers can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `UniformTexelBufferArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-shaderStorageTexelBufferArrayNonUniformIndexing]]
    `shaderStorageTexelBufferArrayNonUniformIndexing` indicates whether
    arrays of storage texel buffers can be indexed by non-uniform integer
    expressions in shader code.
    If this feature is not enabled, resources with a descriptor type of
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` must not be indexed by
    non-uniform integer expressions when aggregated into arrays in shader
    code.
    This also indicates whether shader modules can declare the
    `StorageTexelBufferArrayNonUniformIndexing` capability.
  * [[{anchor-prefix}features-descriptorBindingUniformBufferUpdateAfterBind]]
    `descriptorBindingUniformBufferUpdateAfterBind` indicates whether
    the implementation supports updating uniform buffer descriptors after a
    set is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`.
  * [[{anchor-prefix}features-descriptorBindingSampledImageUpdateAfterBind]]
    `descriptorBindingSampledImageUpdateAfterBind` indicates whether the
    implementation supports updating sampled image descriptors after a set
    is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, or
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`.
  * [[{anchor-prefix}features-descriptorBindingStorageImageUpdateAfterBind]]
    `descriptorBindingStorageImageUpdateAfterBind` indicates whether the
    implementation supports updating storage image descriptors after a set
    is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`.
  * [[{anchor-prefix}features-descriptorBindingStorageBufferUpdateAfterBind]]
    `descriptorBindingStorageBufferUpdateAfterBind` indicates whether
    the implementation supports updating storage buffer descriptors after a
    set is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`.
  * [[{anchor-prefix}features-descriptorBindingUniformTexelBufferUpdateAfterBind]]
    `descriptorBindingUniformTexelBufferUpdateAfterBind` indicates
    whether the implementation supports updating uniform texel buffer
    descriptors after a set is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`.
  * [[{anchor-prefix}features-descriptorBindingStorageTexelBufferUpdateAfterBind]]
    `descriptorBindingStorageTexelBufferUpdateAfterBind` indicates
    whether the implementation supports updating storage texel buffer
    descriptors after a set is bound.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used with
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`.
  * [[{anchor-prefix}features-descriptorBindingUpdateUnusedWhilePending]]
    `descriptorBindingUpdateUnusedWhilePending` indicates whether the
    implementation supports updating descriptors while the set is in use.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_UPDATE_UNUSED_WHILE_PENDING_BIT` must not be
    used.
  * [[{anchor-prefix}features-descriptorBindingPartiallyBound]]
    `descriptorBindingPartiallyBound` indicates whether the
    implementation supports statically using a descriptor set binding in
    which some descriptors are not valid.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_PARTIALLY_BOUND_BIT` must not be used.
  * [[{anchor-prefix}features-descriptorBindingVariableDescriptorCount]]
    `descriptorBindingVariableDescriptorCount` indicates whether the
    implementation supports descriptor sets with a variable-sized last
    binding.
    If this feature is not enabled,
    `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT` must not be
    used.
  * [[{anchor-prefix}features-runtimeDescriptorArray]]
    `runtimeDescriptorArray` indicates whether the implementation
    supports the SPIR-V `RuntimeDescriptorArray` capability.
    If this feature is not enabled, descriptors must not be declared in
    runtime arrays.

If the `VkPhysicalDeviceDescriptorIndexingFeatures` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceDescriptorIndexingFeatures`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_INDEXING_FEATURES`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_descriptor_indexing, reflink:VK_VERSION_1_2, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDescriptorIndexingFeatures).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
