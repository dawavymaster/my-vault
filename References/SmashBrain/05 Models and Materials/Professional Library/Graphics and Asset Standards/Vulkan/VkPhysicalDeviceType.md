---
title: "VkPhysicalDeviceType"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceType

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceType - Supported physical device types

## C Specification

The physical device types which may be returned in
[VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`deviceType` are:

```c
typedef enum VkPhysicalDeviceType {
    VK_PHYSICAL_DEVICE_TYPE_OTHER = 0,
    VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU = 1,
    VK_PHYSICAL_DEVICE_TYPE_DISCRETE_GPU = 2,
    VK_PHYSICAL_DEVICE_TYPE_VIRTUAL_GPU = 3,
    VK_PHYSICAL_DEVICE_TYPE_CPU = 4,
} VkPhysicalDeviceType;
```

## Description

  * `VK_PHYSICAL_DEVICE_TYPE_OTHER` - the device does not match any
    other available types.
  * `VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU` - the device is typically
    one embedded in or tightly coupled with the host.
  * `VK_PHYSICAL_DEVICE_TYPE_DISCRETE_GPU` - the device is typically a
    separate processor connected to the host via an interlink.
  * `VK_PHYSICAL_DEVICE_TYPE_VIRTUAL_GPU` - the device is typically a
    virtual node in a virtualization environment.
  * `VK_PHYSICAL_DEVICE_TYPE_CPU` - the device is typically running on
    the same processors as the host.

The physical device type is advertised for informational purposes only, and
does not directly affect the operation of the system.
However, the device type may correlate with other advertised properties or
capabilities of the system, such as how many memory heaps there are.

## See Also

reflink:VK_VERSION_1_0, [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceType).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md).
