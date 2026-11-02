---
title: "vkGetGpaSessionResultsAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc"
license: "CC-BY-4.0"
---

# vkGetGpaSessionResultsAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetGpaSessionResultsAMD - Getting the status of a GPA session

## C Specification

Once a GPA session's results are available, they can be obtained by:

```c
VkResult vkGetGpaSessionResultsAMD(
    VkDevice                                    device,
    VkGpaSessionAMD                             gpaSession,
    uint32_t                                    sampleID,
    size_t*                                     pSizeInBytes,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device used to create the GPA session.
  * `gpaSession` is the session whose results are queried.
  * `sampleID` is the sample ID, returned by
    `vkCmdBeginGpaSampleAMD`, whose results are to be queried.
  * `pSizeInBytes` is a pointer to a `size_t` value related to the
    size of the results data, as described below.
  * `pData` is either `NULL` or a pointer to an array of
    `pSizeInBytes` bytes where the results will be written.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `gpaSession` must be a valid `VkGpaSessionAMD` handle
*  `pSizeInBytes` must be a valid pointer to a `size_t` value
*  If the value referenced by `pSizeInBytes` is not `0`, and `pData` is not `NULL`, `pData` must be a valid pointer to an array of `pSizeInBytes` bytes
*  `gpaSession` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_AMD_gpa_interface, `VkDevice`, `VkGpaSessionAMD`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetGpaSessionResultsAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
