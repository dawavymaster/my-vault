---
title: "VkDeviceFaultFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceFaultFlagBitsKHR - Bits which may be set in a VkDeviceFaultFlagsKHR bitmask

## C Specification

Bits which can be set in [VkDeviceFaultInfoKHR](VkDeviceFaultInfoKHR.md)::`flags` providing
information of the status of the fault reported and which additional fields
have been populated by the driver, are:

```c
typedef enum VkDeviceFaultFlagBitsKHR {
    VK_DEVICE_FAULT_FLAG_DEVICE_LOST_KHR = 0x00000001,
    VK_DEVICE_FAULT_FLAG_MEMORY_ADDRESS_KHR = 0x00000002,
    VK_DEVICE_FAULT_FLAG_INSTRUCTION_ADDRESS_KHR = 0x00000004,
    VK_DEVICE_FAULT_FLAG_VENDOR_KHR = 0x00000008,
    VK_DEVICE_FAULT_FLAG_WATCHDOG_TIMEOUT_KHR = 0x00000010,
    VK_DEVICE_FAULT_FLAG_OVERFLOW_KHR = 0x00000020,
} VkDeviceFaultFlagBitsKHR;
```

## Description

  * `VK_DEVICE_FAULT_FLAG_DEVICE_LOST_KHR` specifies that the fault has
    resulted in a device lost condition.
    No subsequent entries will be returned for this device.
  * `VK_DEVICE_FAULT_FLAG_MEMORY_ADDRESS_KHR` specifies that the fault
    has associated memory access address information which is stored in the
    faultAddressInfo field (see [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md)).
  * `VK_DEVICE_FAULT_FLAG_INSTRUCTION_ADDRESS_KHR` specifies that the
    fault has an associated instruction address which is stored in the
    instructionAddressInfo field (see [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md)).
  * `VK_DEVICE_FAULT_FLAG_VENDOR_KHR` specifies that the fault has
    associated vendor information stored in the vendorInfo field (see
    `VkDeviceFaultVendorInfoKHR`).
  * `VK_DEVICE_FAULT_FLAG_WATCHDOG_TIMEOUT_KHR` specifies that the fault
    was the result of a GPU timeout.
    Further information may be made available using other platform specific
    extensions via the `pNext` chain of the [VkDeviceFaultInfoKHR](VkDeviceFaultInfoKHR.md)
    structure.
  * `VK_DEVICE_FAULT_FLAG_OVERFLOW_KHR` specifies that prior faults have
    occurred, but information about them is no longer available.
    This typically indicates that faults are occurring more rapidly than the
    calling application is able to read them back.

## See Also

reflink:VK_KHR_device_fault, tlink:VkDeviceFaultFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md), [VkDeviceFaultInfoKHR](VkDeviceFaultInfoKHR.md).
