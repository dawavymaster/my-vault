---
title: "vkGetDeviceFaultDebugInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceFaultDebugInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeviceFaultDebugInfoKHR - Retrieve vendor-specific crash dump data for the specified logical device

## C Specification

To retrieve a vendor-specific binary crash dump call:

```c
VkResult vkGetDeviceFaultDebugInfoKHR(
    VkDevice                                    device,
    VkDeviceFaultDebugInfoKHR*                  pDebugInfo);
```

## Parameters

  * `device` is the logical device from which to query the crash dump.
  * `pDebugInfo` is a pointer to a [VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md)
    structure which will be populated with the vendor binary data crash dump
    binary, as described below.

## Description

If `pDebugInfo`->pVendorBinaryData is `NULL`, then the size of any
vendor-specific binary crash dump is returned in
`pDebugInfo`->vendorBinarySize.

If the `pDebugInfo`->pVendorBinaryData is not `NULL` then it must point
to a buffer of size `pDebugInfo`->vendorBinarySize bytes.

On return, `pDebugInfo`->vendorBinarySize will be overwritten with the
number of bytes actually written to the `pDebugInfo`->pVendorBinaryData.

If `pDebugInfo`->pVendorBinaryData is not `NULL`, then subsequent calls
to `vkGetDeviceFaultDebugInfoKHR` for the same `device` must return
identical binary values in the `pDebugInfo`->pVendorBinaryData buffer up
to the limit defined by `pDebugInfo`->vendorBinarySize.

If the [vendor-specific crash dumps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceFaultVendorBinary)
feature is not enabled, then implementations must set
`pDebugInfo`\->vendorBinarySize to zero and must not modify
`pDebugInfo`\->pVendorBinaryData.

### Valid Usage
  * 
    `device` must be [lost](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-lost-device)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pDebugInfo` must be a valid pointer to a [VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md) structure

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_NOT_ENOUGH_SPACE_KHR`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_device_fault, `VkDevice`, [VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceFaultDebugInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md), [VkResult](VkResult.md).
