---
title: "VkDeviceFaultDebugInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultDebugInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceFaultDebugInfoKHR - Structure allowing retrieval of the vendor binary crash dump

## C Specification

The `VkDeviceFaultDebugInfoKHR` structure is defined as:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vendorBinarySize` is the size in bytes of a vendor-specific binary
    crash dump, which may provide additional information when imported into
    external tools.
  * `pVendorBinaryData` is `NULL` or a pointer to `vendorBinarySize`
    number of bytes of data, which will be populated with a vendor-specific
    binary crash dump, as described in [Vendor
    Binary Crash Dumps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vendor-binary-crash-dumps).

```c
typedef struct VkDeviceFaultDebugInfoKHR {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           vendorBinarySize;
    void*              pVendorBinaryData;
} VkDeviceFaultDebugInfoKHR;
```

## Members

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_FAULT_DEBUG_INFO_KHR`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkDeviceFaultShaderAbortMessageInfoKHR](VkDeviceFaultShaderAbortMessageInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_device_fault, [VkStructureType](VkStructureType.md), [vkGetDeviceFaultDebugInfoKHR](vkGetDeviceFaultDebugInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultDebugInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultShaderAbortMessageInfoKHR](VkDeviceFaultShaderAbortMessageInfoKHR.md), [VkStructureType](VkStructureType.md), [vkGetDeviceFaultDebugInfoKHR](vkGetDeviceFaultDebugInfoKHR.md).
