---
title: "VkDeviceGroupPresentCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupPresentCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceGroupPresentCapabilitiesKHR - Present capabilities from other physical devices

## C Specification

The `VkDeviceGroupPresentCapabilitiesKHR` structure is defined as:

```c
typedef struct VkDeviceGroupPresentCapabilitiesKHR {
    VkStructureType                     sType;
    void*                               pNext;
    uint32_t                            presentMask[VK_MAX_DEVICE_GROUP_SIZE];
    VkDeviceGroupPresentModeFlagsKHR    modes;
} VkDeviceGroupPresentCapabilitiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentMask` is an array of `VK_MAX_DEVICE_GROUP_SIZE`
    `uint32_t` masks, where the mask at element $i$ is non-zero if
    physical device $i$ has a presentation engine, and where bit $j$
    is set in element $i$ if physical device $i$ can present
    swapchain images from physical device $j$.
    If element $i$ is non-zero, then bit $i$ must be set.
  * `modes` is a bitmask of `VkDeviceGroupPresentModeFlagBitsKHR`
    indicating which device group presentation modes are supported.

## Description

`modes` always has `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_BIT_KHR` set.

The present mode flags are also used when presenting an image, in
[VkDeviceGroupPresentInfoKHR](VkDeviceGroupPresentInfoKHR.md)::`mode`.

If a device group only includes a single physical device, then `modes`
must equal `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_BIT_KHR`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_PRESENT_CAPABILITIES_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_surface, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, tlink:VkDeviceGroupPresentModeFlagsKHR, [VkStructureType](VkStructureType.md), `vkGetDeviceGroupPresentCapabilitiesKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupPresentCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceGroupPresentInfoKHR](VkDeviceGroupPresentInfoKHR.md), [VkStructureType](VkStructureType.md).
