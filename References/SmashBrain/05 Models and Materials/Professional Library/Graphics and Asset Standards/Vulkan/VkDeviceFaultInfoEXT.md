---
title: "VkDeviceFaultInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceFaultInfoEXT - Structure specifying device fault information

## C Specification

The `VkDeviceFaultInfoEXT` structure is defined as:

```c
typedef struct VkDeviceFaultInfoEXT {
    VkStructureType                 sType;
    void*                           pNext;
    char                            description[VK_MAX_DESCRIPTION_SIZE];
    VkDeviceFaultAddressInfoKHR*    pAddressInfos;
    VkDeviceFaultVendorInfoKHR*     pVendorInfos;
    void*                           pVendorBinaryData;
} VkDeviceFaultInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `description` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a human readable
    description of the fault.
  * `pAddressInfos` is `NULL` or a pointer to an array of
    `VkDeviceFaultAddressInfoEXT` structures describing either memory
    accesses which may have caused a page fault, or describing active
    instruction pointers at the time of the fault.
    The length of `pAddressInfos` is specified by the
    `VkDeviceFaultCountsEXT`::`addressInfoCount` value passed to
    [vkGetDeviceFaultInfoEXT](vkGetDeviceFaultInfoEXT.md).
    If not `NULL`, each element of `pAddressInfos` describes a bounded
    region of GPU virtual address space containing either the GPU virtual
    address accessed, or the value of an active instruction pointer.
  * `pVendorInfos` is `NULL` or a pointer to an array of
    `VkDeviceFaultVendorInfoEXT` structures describing vendor-specific
    fault information.
    The length of `pVendorInfos` is specified by the
    `VkDeviceFaultCountsEXT`::`vendorInfoCount` value passed to
    [vkGetDeviceFaultInfoEXT](vkGetDeviceFaultInfoEXT.md).
  * `pVendorBinaryData` is `NULL` or a pointer to memory which will be
    populated with a vendor-specific binary crash dump, as described in
    [Vendor Binary Crash Dumps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vendor-binary-crash-dumps).
    The size of `pVendorBinaryData` is specified by the
    `VkDeviceFaultCountsEXT`::`vendorBinarySize` value passed to
    [vkGetDeviceFaultInfoEXT](vkGetDeviceFaultInfoEXT.md).

## Description

An implementation should populate as many members of
`VkDeviceFaultInfoEXT` as possible, given the information available at
the time of the fault and the constraints of the implementation itself.

Due to hardware limitations, `pAddressInfos` describes ranges of GPU
virtual address space, rather than precise addresses.
The precise memory address accessed or the precise value of the instruction
pointer must lie within the region described.

**NOTE**
Each element of `pAddressInfos` describes either:

  * A memory access which may have triggered a page fault and may have
    contributed to device loss
  * The value of an active instruction pointer at the time a fault occurred.
    This value may be indicative of the active pipeline or shader at the
    time of device loss

Comparison of the GPU virtual addresses described by `pAddressInfos` to
GPU virtual address ranges reported by the
``VK_EXT_device_address_binding_report`` extension may allow
applications to correlate between these addresses and Vulkan objects.
Applications should be aware that these addresses may also correspond to
resources internal to an implementation, which will not be reported via the
``VK_EXT_device_address_binding_report`` extension.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_FAULT_INFO_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_device_fault, [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md), `VkDeviceFaultVendorInfoKHR`, [VkStructureType](VkStructureType.md), [vkGetDeviceFaultInfoEXT](vkGetDeviceFaultInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultAddressInfoKHR](VkDeviceFaultAddressInfoKHR.md), [VkStructureType](VkStructureType.md), [vkGetDeviceFaultInfoEXT](vkGetDeviceFaultInfoEXT.md).
