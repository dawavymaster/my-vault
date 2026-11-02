---
title: "VkPhysicalDeviceInfoPropertiesINTEL"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceInfoPropertiesINTEL

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceInfoPropertiesINTEL - Structure containing the IP version of a physical device

## C Specification

The `VkPhysicalDeviceInfoPropertiesINTEL` structure is defined as:

```c
typedef struct VkPhysicalDeviceInfoPropertiesINTEL {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           deviceIpVersionArch;
    uint32_t           deviceIpVersionRelease;
    uint32_t           deviceIpVersionRevision;
} VkPhysicalDeviceInfoPropertiesINTEL;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `deviceIpVersionArch` is the major architecture generation of the
    intellectual property (IP) block implemented by the physical device.
  * `deviceIpVersionRelease` is the release of that architecture
    generation implemented by the physical device.
  * `deviceIpVersionRevision` is the revision, or stepping, of that
    release implemented by the physical device.

## Description

Together these three values identify the graphics IP of the physical device,
ordered from most to least significant.
`deviceIpVersionRelease` is only meaningful relative to a given
`deviceIpVersionArch`, and `deviceIpVersionRevision` is only
meaningful relative to a given `deviceIpVersionRelease`.

A physical device implementing a later graphics IP must report values that
compare greater, in that order of significance, than the values reported by
a physical device implementing an earlier graphics IP.
Applications can rely on this ordering to determine whether a physical
device implements at least a given graphics IP.

If the physical device does not report an IP version, all three values will
be zero.

If the `VkPhysicalDeviceInfoPropertiesINTEL` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

These are properties of the IP version of a physical device.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_INFO_PROPERTIES_INTEL`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_INTEL_device_info, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceInfoPropertiesINTEL).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
