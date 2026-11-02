---
title: "vkCreateOpticalFlowSessionNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc"
license: "CC-BY-4.0"
---

# vkCreateOpticalFlowSessionNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateOpticalFlowSessionNV - Creates an optical flow session object

## C Specification

To create an optical flow session object, call:

```c
VkResult vkCreateOpticalFlowSessionNV(
    VkDevice                                    device,
    const VkOpticalFlowSessionCreateInfoNV*     pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkOpticalFlowSessionNV*                     pSession);
```

## Parameters

  * `device` is the logical device that creates the optical flow session
    object.
  * `pCreateInfo` is a pointer to a
    [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md) structure containing parameters
    specifying the creation of the optical flow session.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pSession` is a pointer to a `VkOpticalFlowSessionNV` handle
    specifying the optical flow session object which will be created by this
    function when it returns `VK_SUCCESS`.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSession` must be a valid pointer to a `VkOpticalFlowSessionNV` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_optical_flow, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md), `VkOpticalFlowSessionNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateOpticalFlowSessionNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md), [VkResult](VkResult.md).
