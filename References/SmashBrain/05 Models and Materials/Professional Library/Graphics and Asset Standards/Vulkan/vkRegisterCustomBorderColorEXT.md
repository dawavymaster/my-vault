---
title: "vkRegisterCustomBorderColorEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# vkRegisterCustomBorderColorEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkRegisterCustomBorderColorEXT - Register a custom border color

## C Specification

To register a custom border color, call:

```c
VkResult vkRegisterCustomBorderColorEXT(
    VkDevice                                    device,
    const VkSamplerCustomBorderColorCreateInfoEXT* pBorderColor,
    VkBool32                                    requestIndex,
    uint32_t*                                   pIndex);
```

## Parameters

  * `device` is the logical device where the border color is registered.
  * `pBorderColor` is a pointer to a
    [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md) structure specifying the
    custom border color value to register.
  * `requestIndex` is a Boolean value indicating if a specific index is
    requested or not.
  * `pIndex` is a pointer to a `uint32_t` index value that will be
    written by the command upon success.

## Description

If `requestIndex` is `VK_TRUE`, the value present in `pIndex`
when passed to the command is a requested index, and rather than returning a
new index, the implementation will attempt to register that index, leaving
the value intact.
If the implementation is unable to register a requested index,
`VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS` will be returned.
If an index has not been registered (either explicitly or implicitly by
creating a sampler object), or if it has been subsequently unregistered, the
implementation must register that index successfully.

If `requestIndex` is `VK_FALSE`, the value stored in `pIndex` is
ignored, and a new index will be returned if the implementation is able to
register a new index.
If the implementation is unable to register a new index,
`VK_ERROR_TOO_MANY_OBJECTS` will be returned.

If an index is successfully registered, it can be used when writing a
sampler descriptor or creating a sampler object to use with the custom
border color, via [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md).

**NOTE**
The type of border color is not specified by this command
(`VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` vs.
`VK_BORDER_COLOR_INT_CUSTOM_EXT`); the data will be interpreted at the
point the border color is sampled with an actual sampler.
Implementations are expected to store the data as raw bytes if they do not
need the format to be specified.

### Valid Usage
  * 
    If `requestIndex` is `VK_TRUE`, the value stored in `pIndex`
    must be less than [maxCustomBorderColorSamplers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxCustomBorderColorSamplers)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pBorderColor` must be a valid pointer to a valid [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md) structure
*  `pIndex` must be a valid pointer to a `uint32_t` value

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_custom_border_color, reflink:VK_EXT_descriptor_heap, `VkBool32`, `VkDevice`, [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkRegisterCustomBorderColorEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md), [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md).
