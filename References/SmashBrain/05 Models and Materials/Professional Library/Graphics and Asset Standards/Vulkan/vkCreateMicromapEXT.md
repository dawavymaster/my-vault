---
title: "vkCreateMicromapEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkCreateMicromapEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateMicromapEXT - Create a new micromap object

## C Specification

To create a micromap, call:

```c
VkResult vkCreateMicromapEXT(
    VkDevice                                    device,
    const VkMicromapCreateInfoEXT*              pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkMicromapEXT*                              pMicromap);
```

## Parameters

  * `device` is the logical device that creates the micromap structure
    object.
  * `pCreateInfo` is a pointer to a [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md)
    structure containing parameters affecting creation of the micromap.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pMicromap` is a pointer to a `VkMicromapEXT` handle in which
    the resulting micromap object is returned.

## Description

Similar to other objects in Vulkan, the micromap creation merely creates an
object with a specific "`shape`".
The type and quantity of geometry that can be built into a micromap is
determined by the parameters of [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md).

The micromap data is stored in the object referred to by
[VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md)::`buffer`.
Once memory has been bound to that buffer, it must be populated by micromap
build or micromap copy commands such as [vkCmdBuildMicromapsEXT](vkCmdBuildMicromapsEXT.md),
[vkBuildMicromapsEXT](vkBuildMicromapsEXT.md), [vkCmdCopyMicromapEXT](vkCmdCopyMicromapEXT.md), and
`vkCopyMicromapEXT`.

**NOTE**
The expected usage for a trace capture/replay tool is that it will serialize
and later deserialize the micromap data using micromap copy commands.
During capture the tool will set
`VkCopyMicromapToMemoryInfoEXT`::`mode` to
`VK_COPY_MICROMAP_MODE_SERIALIZE_EXT`, and during replay the tool will
set [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md)::`mode` to
`VK_COPY_MICROMAP_MODE_DESERIALIZE_EXT`.

### Valid Usage
  * 
    The
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pMicromap` must be a valid pointer to a `VkMicromapEXT` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_opacity_micromap, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md), `VkMicromapEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateMicromapEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md), [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkResult](VkResult.md), [vkBuildMicromapsEXT](vkBuildMicromapsEXT.md), [vkCmdBuildMicromapsEXT](vkCmdBuildMicromapsEXT.md), [vkCmdCopyMicromapEXT](vkCmdCopyMicromapEXT.md).
