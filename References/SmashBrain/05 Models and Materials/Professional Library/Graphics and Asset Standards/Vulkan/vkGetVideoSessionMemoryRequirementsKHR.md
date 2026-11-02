---
title: "vkGetVideoSessionMemoryRequirementsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkGetVideoSessionMemoryRequirementsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetVideoSessionMemoryRequirementsKHR - Get the memory requirements for a video session

## C Specification

To determine the memory requirements for a video session object, call:

```c
VkResult vkGetVideoSessionMemoryRequirementsKHR(
    VkDevice                                    device,
    VkVideoSessionKHR                           videoSession,
    uint32_t*                                   pMemoryRequirementsCount,
    VkVideoSessionMemoryRequirementsKHR*        pMemoryRequirements);
```

## Parameters

  * `device` is the logical device that owns the video session.
  * `videoSession` is the video session to query.
  * `pMemoryRequirementsCount` is a pointer to an integer related to the
    number of memory binding requirements available or queried, as described
    below.
  * `pMemoryRequirements` is `NULL` or a pointer to an array of
    `VkVideoSessionMemoryRequirementsKHR` structures in which the memory
    binding requirements of the video session are returned.

## Description

If `pMemoryRequirements` is `NULL`, then the number of memory bindings
required for the video session is returned in
`pMemoryRequirementsCount`.
Otherwise, `pMemoryRequirementsCount` must point to a variable set by
the application to the number of elements in the `pMemoryRequirements`
array, and on return the variable is overwritten with the number of memory
binding requirements actually written to `pMemoryRequirements`.
If `pMemoryRequirementsCount` is less than the number of memory bindings
required for the video session, then at most `pMemoryRequirementsCount`
elements will be written to `pMemoryRequirements`, and
`VK_INCOMPLETE` will be returned, instead of `VK_SUCCESS`, to
indicate that not all required memory binding requirements were returned.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `videoSession` must be a valid `VkVideoSessionKHR` handle
*  `pMemoryRequirementsCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pMemoryRequirementsCount` is not `0`, and `pMemoryRequirements` is not `NULL`, `pMemoryRequirements` must be a valid pointer to an array of `pMemoryRequirementsCount` `VkVideoSessionMemoryRequirementsKHR` structures
*  `videoSession` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_video_queue, `VkDevice`, `VkVideoSessionKHR`, `VkVideoSessionMemoryRequirementsKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetVideoSessionMemoryRequirementsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
