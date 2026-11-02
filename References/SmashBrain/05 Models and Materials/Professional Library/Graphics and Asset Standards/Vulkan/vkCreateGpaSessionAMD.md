---
title: "vkCreateGpaSessionAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc"
license: "CC-BY-4.0"
---

# vkCreateGpaSessionAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateGpaSessionAMD - Create a new GPA session object

## C Specification

To create a GPA session object, call:

```c
VkResult vkCreateGpaSessionAMD(
    VkDevice                                    device,
    const VkGpaSessionCreateInfoAMD*            pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkGpaSessionAMD*                            pGpaSession);
```

## Parameters

  * `device` is the logical device that creates the GPA session object.
  * `pCreateInfo` is a pointer to a [VkGpaSessionCreateInfoAMD](VkGpaSessionCreateInfoAMD.md)
    structure containing information about how the GPA session object is to
    be created.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pGpaSession` is a pointer to a handle in which the resulting GPA
    session object is returned.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkGpaSessionCreateInfoAMD](VkGpaSessionCreateInfoAMD.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pGpaSession` must be a valid pointer to a `VkGpaSessionAMD` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_AMD_gpa_interface, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkGpaSessionAMD`, [VkGpaSessionCreateInfoAMD](VkGpaSessionCreateInfoAMD.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateGpaSessionAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkGpaSessionCreateInfoAMD](VkGpaSessionCreateInfoAMD.md), [VkResult](VkResult.md).
