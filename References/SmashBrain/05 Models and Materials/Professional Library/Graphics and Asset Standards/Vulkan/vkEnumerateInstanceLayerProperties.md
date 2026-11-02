---
title: "vkEnumerateInstanceLayerProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/extensions.adoc"
license: "CC-BY-4.0"
---

# vkEnumerateInstanceLayerProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/extensions.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkEnumerateInstanceLayerProperties - Returns up to requested number of global layer properties

## C Specification

To query the available layers, call:

```c
VkResult vkEnumerateInstanceLayerProperties(
    uint32_t*                                   pPropertyCount,
    VkLayerProperties*                          pProperties);
```

## Parameters

  * `pPropertyCount` is a pointer to an integer related to the number of
    layer properties available or queried, as described below.
  * `pProperties` is either `NULL` or a pointer to an array of
    `VkLayerProperties` structures.

## Description

If `pProperties` is `NULL`, then the number of layer properties
available is returned in `pPropertyCount`.
Otherwise, `pPropertyCount` must point to a variable set by the
application to the number of elements in the `pProperties` array, and on
return the variable is overwritten with the number of structures actually
written to `pProperties`.
If `pPropertyCount` is less than the number of layer properties
available, at most `pPropertyCount` structures will be written, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the available properties were returned.

The list of available layers may change at any time due to actions outside
of the Vulkan implementation, so two calls to
`vkEnumerateInstanceLayerProperties` with the same parameters may
return different results, or retrieve different `pPropertyCount` values
or `pProperties` contents.
Once an instance has been created, the layers enabled for that instance will
continue to be enabled and valid for the lifetime of that instance, even if
some of them become unavailable for future instances.

### Valid Usage (Implicit)
*  `pPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertyCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertyCount` `VkLayerProperties` structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkLayerProperties`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEnumerateInstanceLayerProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
