---
title: "vkGetMemoryMetalHandleEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkGetMemoryMetalHandleEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetMemoryMetalHandleEXT - Get a Metal handle for a memory object

## C Specification

To export a Metal handle representing the payload of a Vulkan device memory
object, call:

```c
VkResult vkGetMemoryMetalHandleEXT(
    VkDevice                                    device,
    const VkMemoryGetMetalHandleInfoEXT*        pGetMetalHandleInfo,
    void**                                      pHandle);
```

## Parameters

  * `device` is the logical device that created the device memory being
    exported.
  * `pGetMetalHandleInfo` is a pointer to a
    [VkMemoryGetMetalHandleInfoEXT](VkMemoryGetMetalHandleInfoEXT.md) structure containing parameters of
    the export operation.
  * `pHandle` will return the Metal handle representing the payload of
    the device memory object.

## Description

Unless the app retains the handle object returned by the call, the lifespan
will be the same as the associated `VkDeviceMemory`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pGetMetalHandleInfo` must be a valid pointer to a valid [VkMemoryGetMetalHandleInfoEXT](VkMemoryGetMetalHandleInfoEXT.md) structure
*  `pHandle` must be a valid pointer to a pointer value

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_external_memory_metal, `VkDevice`, [VkMemoryGetMetalHandleInfoEXT](VkMemoryGetMetalHandleInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetMemoryMetalHandleEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryGetMetalHandleInfoEXT](VkMemoryGetMetalHandleInfoEXT.md), [VkResult](VkResult.md).
