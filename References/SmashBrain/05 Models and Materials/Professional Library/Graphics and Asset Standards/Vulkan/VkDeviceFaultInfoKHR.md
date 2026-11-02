---
title: "VkDeviceFaultInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceFaultInfoKHR - Structure specifying device fault information

## C Specification

The `VkDeviceFaultInfoKHR` structure is defined as:

```c
typedef struct VkDeviceFaultInfoKHR {
    VkStructureType                sType;
    void*                          pNext;
    VkDeviceFaultFlagsKHR          flags;
    uint64_t                       groupId;
    char                           description[VK_MAX_DESCRIPTION_SIZE];
    VkDeviceFaultAddressInfoKHR    faultAddressInfo;
    VkDeviceFaultAddressInfoKHR    instructionAddressInfo;
    VkDeviceFaultVendorInfoKHR     vendorInfo;
} VkDeviceFaultInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkDeviceFaultFlagBitsKHR](VkDeviceFaultFlagBitsKHR.md) values giving
    information as to the type of fault and which additional fields have
    been populated by the driver provide further information.
  * `groupId` is a monotonically increasing value for associating
    multiple entries with a single fault.
  * `description` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a human readable
    description of the fault.
  * `faultAddressInfo` is a [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md) structure
    providing details of the memory access which caused a fault.
  * `instructionAddressInfo` is a [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md)
    structure providing details of the GPU instruction which caused a fault.
  * `vendorInfo` is a `VkDeviceFaultVendorInfoKHR` structure
    providing vendor specific fault information.

## Description

An implementation should populate as many members of
`VkDeviceFaultInfoKHR` as possible, given the information available at
the time of the fault and the constraints of the implementation itself.

A single error may generate multiple instances of
`VkDeviceFaultInfoKHR`.
For example, multiple page faults may be generated, with the
`faultAddressInfo` member of each instance identifying a different
memory address.
In this case, all instances of `VkDeviceFaultInfoKHR` should share the
same `groupId` where the implementation can reasonably ascertain this
association.

Due to hardware limitations, `faultAddressInfo` and
`instructionAddressInfo` describe ranges of GPU virtual address space,
rather than precise addresses.
The precise memory address accessed or the precise value of the instruction
pointer must lie within the region described.

**NOTE**
Each `VkDeviceFaultInfoKHR` reported may (depending on the `flags`
set) provide:

  * A memory access which may have triggered a page fault and may have
    contributed to device loss
  * The value of an active instruction pointer at the time a fault occurred.
    This value may be indicative of the active pipeline or shader at the
    time of device loss

Comparison of the GPU virtual addresses described by `faultAddressInfo`
or `instructionAddressInfo` to GPU virtual address ranges reported by
the ``VK_EXT_device_address_binding_report`` extension may allow
applications to correlate between these addresses and Vulkan objects.
Applications should be aware that these addresses may also correspond to
resources internal to an implementation, which will not be reported via the
``VK_EXT_device_address_binding_report`` extension.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_FAULT_INFO_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_device_fault, [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md), tlink:VkDeviceFaultFlagsKHR, `VkDeviceFaultVendorInfoKHR`, [VkStructureType](VkStructureType.md), [vkGetDeviceFaultReportsKHR](vkGetDeviceFaultReportsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md), [VkDeviceFaultFlagBitsKHR](VkDeviceFaultFlagBitsKHR.md), [VkStructureType](VkStructureType.md), [vkGetDeviceFaultReportsKHR](vkGetDeviceFaultReportsKHR.md).
