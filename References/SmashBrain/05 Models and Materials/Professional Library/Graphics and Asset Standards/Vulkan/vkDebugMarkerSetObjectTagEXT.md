---
title: "vkDebugMarkerSetObjectTagEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkDebugMarkerSetObjectTagEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDebugMarkerSetObjectTagEXT - Attach arbitrary data to an object

## C Specification

In addition to setting a name for an object, debugging and validation layers
may have uses for additional binary data on a per-object basis that has no
other place in the Vulkan API.
For example, a `VkShaderModule` could have additional debugging data
attached to it to aid in offline shader tracing.
To attach data to an object, call:

```c
VkResult vkDebugMarkerSetObjectTagEXT(
    VkDevice                                    device,
    const VkDebugMarkerObjectTagInfoEXT*        pTagInfo);
```

## Parameters

  * `device` is the device that created the object.
  * `pTagInfo` is a pointer to a [VkDebugMarkerObjectTagInfoEXT](VkDebugMarkerObjectTagInfoEXT.md)
    structure specifying the parameters of the tag to attach to the object.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pTagInfo` must be a valid pointer to a valid [VkDebugMarkerObjectTagInfoEXT](VkDebugMarkerObjectTagInfoEXT.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_debug_marker, [VkDebugMarkerObjectTagInfoEXT](VkDebugMarkerObjectTagInfoEXT.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDebugMarkerSetObjectTagEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugMarkerObjectTagInfoEXT](VkDebugMarkerObjectTagInfoEXT.md), [VkResult](VkResult.md).
