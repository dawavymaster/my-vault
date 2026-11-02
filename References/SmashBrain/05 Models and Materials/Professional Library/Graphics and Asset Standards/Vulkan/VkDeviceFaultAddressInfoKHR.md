---
title: "VkDeviceFaultAddressInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultAddressInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceFaultAddressInfoKHR - Structure specifying GPU virtual address information

## C Specification

The `VkDeviceFaultAddressInfoKHR` structure is defined as:

```c
typedef struct VkDeviceFaultAddressInfoKHR {
    VkDeviceFaultAddressTypeKHR    addressType;
    VkDeviceAddress                reportedAddress;
    VkDeviceSize                   addressPrecision;
} VkDeviceFaultAddressInfoKHR;
```

```c
typedef VkDeviceFaultAddressInfoKHR VkDeviceFaultAddressInfoEXT;

```

## Members

  * `addressType` is either the type of memory operation that triggered
    a page fault, or the type of association between an instruction pointer
    and a fault.
  * `reportedAddress` is the GPU virtual address recorded by the device.
  * `addressPrecision` is a power of two value that specifies how
    precisely the device can report the address.

## Description

The combination of `reportedAddress` and `addressPrecision` allow
the possible range of addresses to be calculated, such that:

```c++
lower_address = (pInfo->reportedAddress & ~(pInfo->addressPrecision-1))
upper_address = (pInfo->reportedAddress |  (pInfo->addressPrecision-1))
```

**NOTE**
It is valid for the `reportedAddress` to contain a more precise address
than indicated by `addressPrecision`.
In this case, the value of `reportedAddress` should be treated as an
additional hint as to the value of the address that triggered the page
fault, or to the value of an instruction pointer.

## See Also

reflink:VK_EXT_device_fault, reflink:VK_KHR_device_fault, `VkDeviceAddress`, [VkDeviceFaultAddressTypeKHR](VkDeviceFaultAddressTypeKHR.md), [VkDeviceFaultInfoEXT](VkDeviceFaultInfoEXT.md), [VkDeviceFaultInfoKHR](VkDeviceFaultInfoKHR.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultAddressInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultAddressTypeKHR](VkDeviceFaultAddressTypeKHR.md), [VkDeviceFaultInfoEXT](VkDeviceFaultInfoEXT.md), [VkDeviceFaultInfoKHR](VkDeviceFaultInfoKHR.md).
