---
title: "vkCopyMicromapToMemoryEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# vkCopyMicromapToMemoryEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCopyMicromapToMemoryEXT - Serialize a micromap on the host

## C Specification

To copy a `VkMicromapEXT` to host accessible memory, call:

WARNING: This functionality is superseded by vkCmdCopyMicromapToMemoryEXT. See Legacy Functionality for more information.

```c
VkResult vkCopyMicromapToMemoryEXT(
    VkDevice                                    device,
    VkDeferredOperationKHR                      deferredOperation,
    const VkCopyMicromapToMemoryInfoEXT*        pInfo);
```

## Parameters

  * `device` is the device which owns `pInfo`->src.
  * `deferredOperation` is an optional `VkDeferredOperationKHR` to
    [request deferral](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#deferred-host-operations-requesting) for this
    command.
  * `pInfo` is a pointer to a `VkCopyMicromapToMemoryInfoEXT`
    structure defining the copy operation.

## Description

This command fulfills the same task as [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md)
but is executed by the host.

This command produces the same results as
[vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md), but writes its result directly to a host
pointer, and is executed on the host rather than the device.
The output may not necessarily be bit-for-bit identical, but is compatible
for use with either [vkCmdCopyMemoryToMicromapEXT](vkCmdCopyMemoryToMicromapEXT.md) or
[vkCopyMemoryToMicromapEXT](vkCopyMemoryToMicromapEXT.md).

### Valid Usage

  * 
    Any previous deferred operation that was associated with
    `deferredOperation` must be complete
  * 
    The `buffer` used to create `pInfo`->src must be bound to
    host-visible device memory
  * 
    `pInfo`->dst.hostAddress must be a valid host pointer
  * 
    `pInfo`->dst.hostAddress must be aligned to 16 bytes
  * 
    The [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromapHostCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapHostCommandsEXT)
    feature must be enabled
  * 
    The `buffer` used to create `pInfo`->src must be bound to
    memory that was not allocated with multiple instances

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `deferredOperation` is not dlink:VK_NULL_HANDLE, `deferredOperation` must be a valid `VkDeferredOperationKHR` handle
*  `pInfo` must be a valid pointer to a valid `VkCopyMicromapToMemoryInfoEXT` structure
*  If `deferredOperation` is a valid handle, it must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_OPERATION_DEFERRED_KHR`
* `VK_OPERATION_NOT_DEFERRED_KHR`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_opacity_micromap, `VkCopyMicromapToMemoryInfoEXT`, `VkDeferredOperationKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCopyMicromapToMemoryEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkResult](VkResult.md), [vkCmdCopyMemoryToMicromapEXT](vkCmdCopyMemoryToMicromapEXT.md), [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md), [vkCopyMemoryToMicromapEXT](vkCopyMemoryToMicromapEXT.md).
