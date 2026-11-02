---
title: "vkEnumerateDeviceExtensionProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/extensions.adoc"
license: "CC-BY-4.0"
---

# vkEnumerateDeviceExtensionProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/extensions.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkEnumerateDeviceExtensionProperties - Returns properties of available physical device extensions

## C Specification

To query the extensions available to a given physical device, call:

```c
VkResult vkEnumerateDeviceExtensionProperties(
    VkPhysicalDevice                            physicalDevice,
    const char*                                 pLayerName,
    uint32_t*                                   pPropertyCount,
    VkExtensionProperties*                      pProperties);
```

## Parameters

  * `physicalDevice` is the physical device that will be queried.
  * `pLayerName` is either `NULL` or a pointer to a null-terminated
    UTF-8 string naming the layer to retrieve extensions from.
  * `pPropertyCount` is a pointer to an integer related to the number of
    extension properties available or queried, and is treated in the same
    fashion as the
    [vkEnumerateInstanceExtensionProperties](vkEnumerateInstanceExtensionProperties.md)::`pPropertyCount`
    parameter.
  * `pProperties` is either `NULL` or a pointer to an array of
    `VkExtensionProperties` structures.

## Description

When the `pLayerName` parameter is `NULL`, only extensions provided by
the Vulkan implementation or by implicitly enabled layers are returned.
When `pLayerName` is the name of a layer, the device extensions provided
by that layer are returned.

Implementations must not advertise any pair of extensions that cannot be
enabled together due to behavioral differences, or any extension that cannot
be enabled against the advertised version.

If the ``VK_KHR_ray_tracing_pipeline`` extension is advertised as
supported by this query, the ``VK_KHR_pipeline_library`` extension
must also be supported.

If the ``VK_EXT_descriptor_heap`` extension is advertised as supported
by this query, the ``VK_KHR_shader_untyped_pointers`` extension must
also be supported.

**NOTE**
Due to platform details on Android,
`vkEnumerateDeviceExtensionProperties` may be called with
`physicalDevice` equal to `NULL` during layer discovery.
This behavior will only be observed by layer implementations, and not the
underlying Vulkan driver.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  If `pLayerName` is not `NULL`, `pLayerName` must be a null-terminated UTF-8 string
*  `pPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertyCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertyCount` `VkExtensionProperties` structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_LAYER_NOT_PRESENT`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkExtensionProperties`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEnumerateDeviceExtensionProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkEnumerateInstanceExtensionProperties](vkEnumerateInstanceExtensionProperties.md).
