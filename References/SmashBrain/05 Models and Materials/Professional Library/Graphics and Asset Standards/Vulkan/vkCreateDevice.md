---
title: "vkCreateDevice"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkCreateDevice

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateDevice - Create a new device instance

## C Specification

A logical device is created as a _connection_ to a physical device.
To create a logical device, call:

```c
VkResult vkCreateDevice(
    VkPhysicalDevice                            physicalDevice,
    const VkDeviceCreateInfo*                   pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkDevice*                                   pDevice);
```

## Parameters

  * `physicalDevice` must be one of the device handles returned from a
    call to [vkEnumeratePhysicalDevices](vkEnumeratePhysicalDevices.md) (see
    [Physical Device
    Enumeration](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-physical-device-enumeration)).
  * `pCreateInfo` is a pointer to a [VkDeviceCreateInfo](VkDeviceCreateInfo.md) structure
    containing information about how to create the device.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pDevice` is a pointer to a handle in which the created
    `VkDevice` is returned.

## Description

`vkCreateDevice` verifies that extensions and features requested in the
`ppEnabledExtensionNames` and `pEnabledFeatures` members of
`pCreateInfo`, respectively, are supported by the implementation.
If any requested extension is not supported, `vkCreateDevice` must
return `VK_ERROR_EXTENSION_NOT_PRESENT`.
If any requested feature is not supported, `vkCreateDevice` must return
`VK_ERROR_FEATURE_NOT_PRESENT`.
Support for extensions can be checked before creating a device by querying
[vkEnumerateDeviceExtensionProperties](vkEnumerateDeviceExtensionProperties.md).
Support for features can similarly be checked by querying
`vkGetPhysicalDeviceFeatures`.

After verifying and enabling the extensions the `VkDevice` object is
created and returned to the application.

Multiple logical devices can be created from the same physical device.
Logical device creation may fail due to lack of device-specific resources
(in addition to other errors).
If that occurs, `vkCreateDevice` will return
`VK_ERROR_TOO_MANY_OBJECTS`.

### Valid Usage
  * 
    All [required device
    extensions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-extensions-extensiondependencies) for each extension in the
    [VkDeviceCreateInfo](VkDeviceCreateInfo.md)::`ppEnabledExtensionNames` list must also
    be present in that list

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pCreateInfo` must be a valid pointer to a valid [VkDeviceCreateInfo](VkDeviceCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pDevice` must be a valid pointer to a `VkDevice` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_EXTENSION_NOT_PRESENT`
* `VK_ERROR_FEATURE_NOT_PRESENT`
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateDevice).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkEnumerateDeviceExtensionProperties](vkEnumerateDeviceExtensionProperties.md), [vkEnumeratePhysicalDevices](vkEnumeratePhysicalDevices.md).
