---
title: "VkDeviceFaultAddressTypeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultAddressTypeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceFaultAddressTypeKHR - Page fault access types

## C Specification

Possible values of [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md)::`addressType` are:

```c
typedef enum VkDeviceFaultAddressTypeKHR {
    VK_DEVICE_FAULT_ADDRESS_TYPE_NONE_KHR = 0,
    VK_DEVICE_FAULT_ADDRESS_TYPE_READ_INVALID_KHR = 1,
    VK_DEVICE_FAULT_ADDRESS_TYPE_WRITE_INVALID_KHR = 2,
    VK_DEVICE_FAULT_ADDRESS_TYPE_EXECUTE_INVALID_KHR = 3,
    VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_UNKNOWN_KHR = 4,
    VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_INVALID_KHR = 5,
    VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_FAULT_KHR = 6,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_NONE_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_NONE_KHR,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_READ_INVALID_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_READ_INVALID_KHR,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_WRITE_INVALID_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_WRITE_INVALID_KHR,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_EXECUTE_INVALID_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_EXECUTE_INVALID_KHR,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_UNKNOWN_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_UNKNOWN_KHR,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_INVALID_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_INVALID_KHR,
  // Provided by VK_EXT_device_fault
    VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_FAULT_EXT = VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_FAULT_KHR,
} VkDeviceFaultAddressTypeKHR;
```

```c
typedef VkDeviceFaultAddressTypeKHR VkDeviceFaultAddressTypeEXT;

```

## Description

  * `VK_DEVICE_FAULT_ADDRESS_TYPE_NONE_KHR` specifies that
    [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md) does not describe a page fault, or an
    instruction address.
  * `VK_DEVICE_FAULT_ADDRESS_TYPE_READ_INVALID_KHR` specifies that
    [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md) describes a page fault triggered by an
    invalid read operation.
  * `VK_DEVICE_FAULT_ADDRESS_TYPE_WRITE_INVALID_KHR` specifies that
    [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md) describes a page fault triggered by an
    invalid write operation.
  * `VK_DEVICE_FAULT_ADDRESS_TYPE_EXECUTE_INVALID_KHR` specifies that
    [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md) describes a page fault triggered by an
    attempt to execute non-executable memory.
  * `VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_UNKNOWN_KHR`
    specifies an instruction pointer value at the time the fault occurred.
    This may or may not be related to a fault.
  * `VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_INVALID_KHR`
    specifies an instruction pointer value associated with an invalid
    instruction fault.
  * `VK_DEVICE_FAULT_ADDRESS_TYPE_INSTRUCTION_POINTER_FAULT_KHR`
    specifies an instruction pointer value associated with a fault.

**NOTE**
The instruction pointer values recorded may not identify the specific
instruction(s) that triggered the fault.
The relationship between the instruction pointer reported and triggering
instruction will be vendor-specific.

## See Also

reflink:VK_EXT_device_fault, reflink:VK_KHR_device_fault, [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultAddressTypeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md).
