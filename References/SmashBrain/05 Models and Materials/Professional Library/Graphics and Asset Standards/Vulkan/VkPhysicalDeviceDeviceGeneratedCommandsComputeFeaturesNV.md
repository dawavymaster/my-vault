---
title: "VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV - Structure describing the device-generated compute features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV` structure
is defined as:

```c
typedef struct VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           deviceGeneratedCompute;
    VkBool32           deviceGeneratedComputePipelines;
    VkBool32           deviceGeneratedComputeCaptureReplay;
} VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV;
```

## Members

This structure describes the following features:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `deviceGeneratedCompute`
    indicates whether the implementation supports functionality to generate
    dispatch commands and push constants for the compute pipeline on the
    device.
    See [Device-Generated Commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#device-generated-commands).
  * 
    `deviceGeneratedComputePipelines` indicates whether the
    implementation supports functionality to generate commands to bind
    compute pipelines on the device.
    See [Device-Generated Commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#device-generated-commands).
  * 
    `deviceGeneratedComputeCaptureReplay` indicates whether the
    implementation supports functionality to capture compute pipeline
    address and reuse later for replay in
    [Device-Generated Commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#device-generated-commands).

## Description

If the `VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEVICE_GENERATED_COMMANDS_COMPUTE_FEATURES_NV`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_NV_device_generated_commands_compute, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
