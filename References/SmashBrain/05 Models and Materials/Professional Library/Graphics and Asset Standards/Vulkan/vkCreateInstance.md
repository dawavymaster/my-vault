---
title: "vkCreateInstance"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# vkCreateInstance

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateInstance - Create a new Vulkan instance

## C Specification

To create an instance object, call:

```c
VkResult vkCreateInstance(
    const VkInstanceCreateInfo*                 pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkInstance*                                 pInstance);
```

## Parameters

  * `pCreateInfo` is a pointer to a [VkInstanceCreateInfo](VkInstanceCreateInfo.md) structure
    controlling creation of the instance.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pInstance` is a pointer to a `VkInstance` handle in which the
    resulting instance is returned.

## Description

`vkCreateInstance` verifies that the requested layers exist.
If not, `vkCreateInstance` will return `VK_ERROR_LAYER_NOT_PRESENT`.
Next `vkCreateInstance` verifies that the requested extensions are
supported (e.g. in the implementation or in any enabled instance layer) and
if any requested extension is not supported, `vkCreateInstance` must
return `VK_ERROR_EXTENSION_NOT_PRESENT`.
After verifying and enabling the instance layers and extensions the
`VkInstance` object is created and returned to the application.
If a requested extension is only supported by a layer, both the layer and
the extension need to be specified at `vkCreateInstance` time for the
creation to succeed.

### Valid Usage
  * 
    All [required
    extensions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-extensions-extensiondependencies) for each extension in the
    [VkInstanceCreateInfo](VkInstanceCreateInfo.md)::`ppEnabledExtensionNames` list must
    also be present in that list

### Valid Usage (Implicit)
*  `pCreateInfo` must be a valid pointer to a valid [VkInstanceCreateInfo](VkInstanceCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pInstance` must be a valid pointer to a `VkInstance` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_EXTENSION_NOT_PRESENT`
* `VK_ERROR_INCOMPATIBLE_DRIVER`
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_LAYER_NOT_PRESENT`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkInstance`, [VkInstanceCreateInfo](VkInstanceCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateInstance).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkResult](VkResult.md).
