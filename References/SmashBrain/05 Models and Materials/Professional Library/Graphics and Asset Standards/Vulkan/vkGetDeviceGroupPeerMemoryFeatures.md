---
title: "vkGetDeviceGroupPeerMemoryFeatures"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceGroupPeerMemoryFeatures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetDeviceGroupPeerMemoryFeatures - Query supported peer memory features of a device

## C Specification

_Peer memory_ is memory that is allocated for a given physical device and
then bound to a resource and accessed by a different physical device, in a
logical device that represents multiple physical devices.
Some ways of reading and writing peer memory may not be supported by a
device.

To determine how peer memory can be accessed, call:

```c
void vkGetDeviceGroupPeerMemoryFeatures(
    VkDevice                                    device,
    uint32_t                                    heapIndex,
    uint32_t                                    localDeviceIndex,
    uint32_t                                    remoteDeviceIndex,
    VkPeerMemoryFeatureFlags*                   pPeerMemoryFeatures);
```

```c
void vkGetDeviceGroupPeerMemoryFeaturesKHR(
    VkDevice                                    device,
    uint32_t                                    heapIndex,
    uint32_t                                    localDeviceIndex,
    uint32_t                                    remoteDeviceIndex,
    VkPeerMemoryFeatureFlags*                   pPeerMemoryFeatures);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `heapIndex` is the index of the memory heap from which the memory is
    allocated.
  * `localDeviceIndex` is the device index of the physical device that
    performs the memory access.
  * `remoteDeviceIndex` is the device index of the physical device that
    the memory is allocated for.
  * `pPeerMemoryFeatures` is a pointer to a
    tlink:VkPeerMemoryFeatureFlags bitmask indicating which types of memory
    accesses are supported for the combination of heap, local, and remote
    devices.

## Description

### Valid Usage
  * 
    `heapIndex` must be less than `memoryHeapCount`
  * 
    `localDeviceIndex` must be a valid device index
  * 
    `remoteDeviceIndex` must be a valid device index
  * 
    `localDeviceIndex` must not equal `remoteDeviceIndex`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pPeerMemoryFeatures` must be a valid pointer to a tlink:VkPeerMemoryFeatureFlags value

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, `VkDevice`, tlink:VkPeerMemoryFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceGroupPeerMemoryFeatures).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
