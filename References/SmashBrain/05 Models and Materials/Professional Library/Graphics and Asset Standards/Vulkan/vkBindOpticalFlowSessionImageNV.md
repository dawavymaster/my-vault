---
title: "vkBindOpticalFlowSessionImageNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc"
license: "CC-BY-4.0"
---

# vkBindOpticalFlowSessionImageNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkBindOpticalFlowSessionImageNV - Bind image to an optical flow session

## C Specification

To bind a Vulkan image to an optical flow session object, call:

```c
VkResult vkBindOpticalFlowSessionImageNV(
    VkDevice                                    device,
    VkOpticalFlowSessionNV                      session,
    VkOpticalFlowSessionBindingPointNV          bindingPoint,
    VkImageView                                 view,
    VkImageLayout                               layout);
```

## Parameters

  * `device` is the device which owns the optical flow session object
    `session`.
  * `session` is the optical flow session object to which the image view
    is to be bound.
  * `bindingPoint` specifies the binding point
    [VkOpticalFlowSessionBindingPointNV](VkOpticalFlowSessionBindingPointNV.md) to which the image view is
    bound.
  * `view` is a `VkImageView` to be bound.
  * `layout` must specify the layout that the image subresources
    accessible from `view` will be in at the time the optical flow
    vectors are calculated with [vkCmdOpticalFlowExecuteNV](vkCmdOpticalFlowExecuteNV.md) on a
    `VkDevice`.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `session` must be a valid `VkOpticalFlowSessionNV` handle
*  `bindingPoint` must be a valid [VkOpticalFlowSessionBindingPointNV](VkOpticalFlowSessionBindingPointNV.md) value
*  If `view` is not dlink:VK_NULL_HANDLE, `view` must be a valid `VkImageView` handle
*  `layout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `session` must have been created, allocated, or retrieved from `device`
*  If `view` is a valid handle, it must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_optical_flow, `VkDevice`, [VkImageLayout](VkImageLayout.md), `VkImageView`, [VkOpticalFlowSessionBindingPointNV](VkOpticalFlowSessionBindingPointNV.md), `VkOpticalFlowSessionNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkBindOpticalFlowSessionImageNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageLayout](VkImageLayout.md), [VkOpticalFlowSessionBindingPointNV](VkOpticalFlowSessionBindingPointNV.md), [VkResult](VkResult.md), [vkCmdOpticalFlowExecuteNV](vkCmdOpticalFlowExecuteNV.md).
