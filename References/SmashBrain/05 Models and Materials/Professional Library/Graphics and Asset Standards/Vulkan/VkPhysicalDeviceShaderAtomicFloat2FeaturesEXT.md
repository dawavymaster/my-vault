---
title: "VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT - Structure describing features supported by VK_EXT_shader_atomic_float2

## C Specification

The `VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT` structure is defined
as:

```c
typedef struct VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           shaderBufferFloat16Atomics;
    VkBool32           shaderBufferFloat16AtomicAdd;
    VkBool32           shaderBufferFloat16AtomicMinMax;
    VkBool32           shaderBufferFloat32AtomicMinMax;
    VkBool32           shaderBufferFloat64AtomicMinMax;
    VkBool32           shaderSharedFloat16Atomics;
    VkBool32           shaderSharedFloat16AtomicAdd;
    VkBool32           shaderSharedFloat16AtomicMinMax;
    VkBool32           shaderSharedFloat32AtomicMinMax;
    VkBool32           shaderSharedFloat64AtomicMinMax;
    VkBool32           shaderImageFloat32AtomicMinMax;
    VkBool32           sparseImageFloat32AtomicMinMax;
} VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT;
```

## Members

This structure describes the following features:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

  *  `shaderBufferFloat16Atomics`
    indicates whether shaders can perform 16-bit floating-point load,
    store, and exchange atomic operations on storage buffers.
  * 
    `shaderBufferFloat16AtomicAdd` indicates whether shaders can
    perform 16-bit floating-point add atomic operations on storage buffers.
  * 
    `shaderBufferFloat16AtomicMinMax` indicates whether shaders can
    perform 16-bit floating-point min and max atomic operations on storage
    buffers.
  * 
    `shaderBufferFloat32AtomicMinMax` indicates whether shaders can
    perform 32-bit floating-point min and max atomic operations on storage
    buffers.
  * 
    `shaderBufferFloat64AtomicMinMax` indicates whether shaders can
    perform 64-bit floating-point min and max atomic operations on storage
    buffers.
  *  `shaderSharedFloat16Atomics`
    indicates whether shaders can perform 16-bit floating-point load,
    store, and exchange atomic operations on shared
    and payload
    memory.
  * 
    `shaderSharedFloat16AtomicAdd` indicates whether shaders can
    perform 16-bit floating-point add atomic operations on shared
    and payload
    memory.
  * 
    `shaderSharedFloat16AtomicMinMax` indicates whether shaders can
    perform 16-bit floating-point min and max atomic operations on shared
    and payload
    memory.
  * 
    `shaderSharedFloat32AtomicMinMax` indicates whether shaders can
    perform 32-bit floating-point min and max atomic operations on shared
    and payload
    memory.
  * 
    `shaderSharedFloat64AtomicMinMax` indicates whether shaders can
    perform 64-bit floating-point min and max atomic operations on shared
    and payload
    memory.
  * 
    `shaderImageFloat32AtomicMinMax` indicates whether shaders can
    perform 32-bit floating-point min and max atomic image operations.
  * 
    `sparseImageFloat32AtomicMinMax` indicates whether 32-bit
    floating-point min and max atomic operations can be used on sparse
    images.

If the `VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ATOMIC_FLOAT_2_FEATURES_EXT`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_shader_atomic_float2, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
