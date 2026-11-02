---
title: "vkGetMicromapBuildSizesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetMicromapBuildSizesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetMicromapBuildSizesEXT - Retrieve the required size for a micromap

## C Specification

To get the build sizes for a micromap, call:

```c
void vkGetMicromapBuildSizesEXT(
    VkDevice                                    device,
    VkAccelerationStructureBuildTypeKHR         buildType,
    const VkMicromapBuildInfoEXT*               pBuildInfo,
    VkMicromapBuildSizesInfoEXT*                pSizeInfo);
```

## Parameters

  * `device` is the logical device that will be used for creating the
    micromap.
  * `buildType` defines whether host or device operations (or both) are
    being queried for.
  * `pBuildInfo` is a pointer to a [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)
    structure describing parameters of a build operation.
  * `pSizeInfo` is a pointer to a [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md)
    structure which returns the size required for a micromap and the sizes
    required for the scratch buffers, given the build parameters.
    The size requirements for a scratch buffer may be zero.

## Description

The `dstMicromap`, `mode`, `data`, `scratchData`, and
`triangleArray` members of `pBuildInfo` are ignored by this command.

A micromap created with the `micromapSize` returned by this command
supports any build with a [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structure subject to
the following properties:

  * The build command is a host build command, and `buildType` is
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_HOST_KHR` or
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_HOST_OR_DEVICE_KHR`
  * The build command is a device build command, and `buildType` is
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_DEVICE_KHR` or
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_HOST_OR_DEVICE_KHR`
  * For [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md):
    * Its `type` and `flags` members are equal to
     `pBuildInfo`->type and `pBuildInfo`->flags, respectively.
    * The sum of usage information in either `pUsageCounts` or
     `ppUsageCounts` is equal to the sum of usage information in either
     `pBuildInfo`->pUsageCounts or `pBuildInfo`->ppUsageCounts.

Similarly, the `buildScratchSize` value will support any build command
specifying the `VK_BUILD_MICROMAP_MODE_BUILD_EXT` `mode` under the
above conditions.

### Valid Usage
  * 
    The
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled
  * 
    If `device` was created with multiple physical devices, the
    [`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDevice) feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `buildType` must be a valid `VkAccelerationStructureBuildTypeKHR` value
*  `pBuildInfo` must be a valid pointer to a valid [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structure
*  `pSizeInfo` must be a valid pointer to a [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md) structure

## See Also

reflink:VK_EXT_opacity_micromap, `VkAccelerationStructureBuildTypeKHR`, `VkDevice`, [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md), [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetMicromapBuildSizesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md), [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md).
