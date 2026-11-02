---
title: "VkPhysicalDeviceDescriptorIndexingProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDescriptorIndexingProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceDescriptorIndexingProperties - Structure describing descriptor indexing properties that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDescriptorIndexingProperties` structure is defined
as:

```c
typedef struct VkPhysicalDeviceDescriptorIndexingProperties {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxUpdateAfterBindDescriptorsInAllPools;
    VkBool32           shaderUniformBufferArrayNonUniformIndexingNative;
    VkBool32           shaderSampledImageArrayNonUniformIndexingNative;
    VkBool32           shaderStorageBufferArrayNonUniformIndexingNative;
    VkBool32           shaderStorageImageArrayNonUniformIndexingNative;
    VkBool32           shaderInputAttachmentArrayNonUniformIndexingNative;
    VkBool32           robustBufferAccessUpdateAfterBind;
    VkBool32           quadDivergentImplicitLod;
    uint32_t           maxPerStageDescriptorUpdateAfterBindSamplers;
    uint32_t           maxPerStageDescriptorUpdateAfterBindUniformBuffers;
    uint32_t           maxPerStageDescriptorUpdateAfterBindStorageBuffers;
    uint32_t           maxPerStageDescriptorUpdateAfterBindSampledImages;
    uint32_t           maxPerStageDescriptorUpdateAfterBindStorageImages;
    uint32_t           maxPerStageDescriptorUpdateAfterBindInputAttachments;
    uint32_t           maxPerStageUpdateAfterBindResources;
    uint32_t           maxDescriptorSetUpdateAfterBindSamplers;
    uint32_t           maxDescriptorSetUpdateAfterBindUniformBuffers;
    uint32_t           maxDescriptorSetUpdateAfterBindUniformBuffersDynamic;
    uint32_t           maxDescriptorSetUpdateAfterBindStorageBuffers;
    uint32_t           maxDescriptorSetUpdateAfterBindStorageBuffersDynamic;
    uint32_t           maxDescriptorSetUpdateAfterBindSampledImages;
    uint32_t           maxDescriptorSetUpdateAfterBindStorageImages;
    uint32_t           maxDescriptorSetUpdateAfterBindInputAttachments;
} VkPhysicalDeviceDescriptorIndexingProperties;
```

```c
typedef VkPhysicalDeviceDescriptorIndexingProperties VkPhysicalDeviceDescriptorIndexingPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}limits-maxUpdateAfterBindDescriptorsInAllPools]]
    `maxUpdateAfterBindDescriptorsInAllPools` is the maximum number of
    descriptors (summed over all descriptor types) that can be created
    across all pools that are created with the
    `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT` bit set.
    Pool creation may fail when this limit is exceeded, or when the space
    this limit represents is unable to satisfy a pool creation due to
    fragmentation.
  * [[{anchor-prefix}limits-shaderUniformBufferArrayNonUniformIndexingNative]]
    `shaderUniformBufferArrayNonUniformIndexingNative` is a boolean
    value indicating whether uniform buffer descriptors natively support
    non-uniform indexing.
    If this is `VK_FALSE`, then a single dynamic instance of an
    instruction that non-uniformly indexes an array of uniform buffers may
    execute multiple times in order to access all the descriptors.
  * [[{anchor-prefix}limits-shaderSampledImageArrayNonUniformIndexingNative]]
    `shaderSampledImageArrayNonUniformIndexingNative` is a boolean value
    indicating whether sampler and image descriptors natively support
    non-uniform indexing.
    If this is `VK_FALSE`, then a single dynamic instance of an
    instruction that non-uniformly indexes an array of samplers or images
    may execute multiple times in order to access all the descriptors.
  * [[{anchor-prefix}limits-shaderStorageBufferArrayNonUniformIndexingNative]]
    `shaderStorageBufferArrayNonUniformIndexingNative` is a boolean
    value indicating whether storage buffer descriptors natively support
    non-uniform indexing.
    If this is `VK_FALSE`, then a single dynamic instance of an
    instruction that non-uniformly indexes an array of storage buffers may
    execute multiple times in order to access all the descriptors.
  * [[{anchor-prefix}limits-shaderStorageImageArrayNonUniformIndexingNative]]
    `shaderStorageImageArrayNonUniformIndexingNative` is a boolean value
    indicating whether storage image descriptors natively support
    non-uniform indexing.
    If this is `VK_FALSE`, then a single dynamic instance of an
    instruction that non-uniformly indexes an array of storage images may
    execute multiple times in order to access all the descriptors.
  * [[{anchor-prefix}limits-shaderInputAttachmentArrayNonUniformIndexingNative]]
    `shaderInputAttachmentArrayNonUniformIndexingNative` is a boolean
    value indicating whether input attachment descriptors natively support
    non-uniform indexing.
    If this is `VK_FALSE`, then a single dynamic instance of an
    instruction that non-uniformly indexes an array of input attachments
    may execute multiple times in order to access all the descriptors.
  * [[{anchor-prefix}limits-robustBufferAccessUpdateAfterBind]]
    `robustBufferAccessUpdateAfterBind` is a boolean value indicating
    whether [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) can
    be enabled on a device simultaneously with
    `descriptorBindingUniformBufferUpdateAfterBind`,
    `descriptorBindingStorageBufferUpdateAfterBind`,
    `descriptorBindingUniformTexelBufferUpdateAfterBind`, and/or
    `descriptorBindingStorageTexelBufferUpdateAfterBind`.
    If this is `VK_FALSE`, then either `robustBufferAccess` must be
    disabled or all of these update-after-bind features must be disabled.
    Similarly, if this property is `VK_FALSE`, robustness must not be
    enabled through the [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md) mechanism.
  * [[{anchor-prefix}limits-quadDivergentImplicitLod]]
    `quadDivergentImplicitLod` is a boolean value indicating whether
    implicit LOD calculations for image operations have well-defined results
    when the image and/or sampler objects used for the instruction are not
    uniform within a quad.
    See [Derivative Image
    Operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-derivative-image-operations).
  * [[{anchor-prefix}limits-maxPerStageDescriptorUpdateAfterBindSamplers]]
    `maxPerStageDescriptorUpdateAfterBindSamplers` is similar to
    `maxPerStageDescriptorSamplers` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxPerStageDescriptorUpdateAfterBindUniformBuffers]]
    `maxPerStageDescriptorUpdateAfterBindUniformBuffers` is similar to
    `maxPerStageDescriptorUniformBuffers` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxPerStageDescriptorUpdateAfterBindStorageBuffers]]
    `maxPerStageDescriptorUpdateAfterBindStorageBuffers` is similar to
    `maxPerStageDescriptorStorageBuffers` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxPerStageDescriptorUpdateAfterBindSampledImages]]
    `maxPerStageDescriptorUpdateAfterBindSampledImages` is similar to
    `maxPerStageDescriptorSampledImages` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxPerStageDescriptorUpdateAfterBindStorageImages]]
    `maxPerStageDescriptorUpdateAfterBindStorageImages` is similar to
    `maxPerStageDescriptorStorageImages` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxPerStageDescriptorUpdateAfterBindInputAttachments]]
    `maxPerStageDescriptorUpdateAfterBindInputAttachments` is similar to
    `maxPerStageDescriptorInputAttachments` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxPerStageUpdateAfterBindResources]]
    `maxPerStageUpdateAfterBindResources` is similar to
    `maxPerStageResources` but counts descriptors from descriptor sets
    created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindSamplers]]
    `maxDescriptorSetUpdateAfterBindSamplers` is similar to
    `maxDescriptorSetSamplers` but counts descriptors from descriptor
    sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindUniformBuffers]]
    `maxDescriptorSetUpdateAfterBindUniformBuffers` is similar to
    `maxDescriptorSetUniformBuffers` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindUniformBuffersDynamic]]
    `maxDescriptorSetUpdateAfterBindUniformBuffersDynamic` is similar to
    `maxDescriptorSetUniformBuffersDynamic` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
    While an application can allocate dynamic uniform buffer descriptors
    from a pool created with
    `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT`, and can include
    dynamic uniform buffer descriptors in descriptor set layouts created
    with `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`,
    bindings for these descriptors must not be present in any descriptor
    set layout that includes bindings created with
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`.
    Therefore this limit has no practical effect and may be zero.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindStorageBuffers]]
    `maxDescriptorSetUpdateAfterBindStorageBuffers` is similar to
    `maxDescriptorSetStorageBuffers` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindStorageBuffersDynamic]]
    `maxDescriptorSetUpdateAfterBindStorageBuffersDynamic` is similar to
    `maxDescriptorSetStorageBuffersDynamic` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
    While an application can allocate dynamic storage buffer descriptors
    from a pool created with
    `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT`, and can include
    dynamic storage buffer descriptors in descriptor set layouts created
    with `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`,
    bindings for these descriptors must not be present in any descriptor
    set layout that includes bindings created with
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`.
    Therefore this limit has no practical effect and may be zero.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindSampledImages]]
    `maxDescriptorSetUpdateAfterBindSampledImages` is similar to
    `maxDescriptorSetSampledImages` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindStorageImages]]
    `maxDescriptorSetUpdateAfterBindStorageImages` is similar to
    `maxDescriptorSetStorageImages` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * [[{anchor-prefix}limits-maxDescriptorSetUpdateAfterBindInputAttachments]]
    `maxDescriptorSetUpdateAfterBindInputAttachments` is similar to
    `maxDescriptorSetInputAttachments` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
    While an application can allocate input attachment descriptors from a
    pool created with `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT`,
    and can include input attachment descriptors in descriptor set layouts
    created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`,
    bindings for these descriptors must not be created with
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`.
    Therefore this limit only exists to allow implementations exposing a
    higher limit for input attachment descriptors in a pipeline layout
    including any descriptor set layouts created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` than in
    a pipeline layout not including any descriptor set layouts created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` and
    may be zero to indicate that only the
    `maxDescriptorSetInputAttachments` applies.

If the `VkPhysicalDeviceDescriptorIndexingProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_INDEXING_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_descriptor_indexing, reflink:VK_VERSION_1_2, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDescriptorIndexingProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkStructureType](VkStructureType.md).
