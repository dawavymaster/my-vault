---
title: "vkGetDeferredOperationResultKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_deferred_host_operations/deferred_host_operations.adoc"
license: "CC-BY-4.0"
---

# vkGetDeferredOperationResultKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_deferred_host_operations/deferred_host_operations.adoc). Copyright 2014-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeferredOperationResultKHR - Query the result of a deferred operation

## C Specification

The `vkGetDeferredOperationResultKHR` function is defined as:

```c
VkResult vkGetDeferredOperationResultKHR(
    VkDevice                                    device,
    VkDeferredOperationKHR                      operation);
```

## Parameters

  * `device` is the device which owns `operation`.
  * `operation` is the operation whose deferred result is being queried.

## Description

If no command has been deferred on `operation`,
`vkGetDeferredOperationResultKHR` returns `VK_SUCCESS`.

If the deferred operation is pending, `vkGetDeferredOperationResultKHR`
returns `VK_NOT_READY`.

If the deferred operation is complete, it returns the appropriate return
value from the original command.
This value must be one of the [VkResult](VkResult.md) values which could have been
returned by the original command if the operation had not been deferred.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `operation` must be a valid `VkDeferredOperationKHR` handle
*  `operation` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_NOT_READY`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_deferred_host_operations, `VkDeferredOperationKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeferredOperationResultKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
