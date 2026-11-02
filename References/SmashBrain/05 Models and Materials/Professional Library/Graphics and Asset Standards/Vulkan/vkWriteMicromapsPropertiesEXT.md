---
title: "vkWriteMicromapsPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# vkWriteMicromapsPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWriteMicromapsPropertiesEXT - Query micromap meta-data on the host

## C Specification

To query `VkMicromapEXT` size parameters on the host, call:

WARNING: This functionality is superseded by vkCmdWriteMicromapsPropertiesEXT. See Legacy Functionality for more information.

```c
VkResult vkWriteMicromapsPropertiesEXT(
    VkDevice                                    device,
    uint32_t                                    micromapCount,
    const VkMicromapEXT*                        pMicromaps,
    VkQueryType                                 queryType,
    size_t                                      dataSize,
    void*                                       pData,
    size_t                                      stride);
```

## Parameters

  * `device` is the device which owns the micromaps in `pMicromaps`.
  * `micromapCount` is the count of micromaps for which to query the
    property.
  * `pMicromaps` is a pointer to an array of existing previously built
    micromaps.
  * `queryType` is a [VkQueryType](VkQueryType.md) value specifying the property to
    be queried.
  * `dataSize` is the size in bytes of the buffer pointed to by
    `pData`.
  * `pData` is a pointer to an application-allocated buffer where the
    results will be written.
  * `stride` is the stride in bytes between results for individual
    queries within `pData`.

## Description

This command fulfills the same task as
[vkCmdWriteMicromapsPropertiesEXT](vkCmdWriteMicromapsPropertiesEXT.md) but is executed by the host.

### Valid Usage

  * 
    All micromaps in `pMicromaps` must have been constructed with
    `VK_BUILD_MICROMAP_ALLOW_COMPACTION_BIT_EXT` if `queryType` is
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT`
  * 
    `queryType` must be
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT`, or
    `VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT` or
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT` then `stride` must
    be a multiple of the size of `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT` or
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT` then `pData` must
    point to a `VkDeviceSize`
  * 
    `dataSize` must be greater than or equal to
    $`micromapCount`*`stride`$
  * 
    The `buffer` used to create each micromap in `pMicromaps` must
    be bound to host-visible device memory
  * 
    The [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromapHostCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapHostCommandsEXT)
    feature must be enabled
  * 
    The `buffer` used to create each micromap in `pMicromaps` must
    be bound to memory that was not allocated with multiple instances
  * 
    All micromaps in `pMicromaps` must have been constructed prior to
    the execution of this command

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pMicromaps` must be a valid pointer to an array of `micromapCount` valid `VkMicromapEXT` handles
*  `queryType` must be a valid [VkQueryType](VkQueryType.md) value
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  `micromapCount` must be greater than `0`
*  `dataSize` must be greater than `0`
*  Each element of `pMicromaps` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_opacity_micromap, `VkDevice`, `VkMicromapEXT`, [VkQueryType](VkQueryType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWriteMicromapsPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkQueryType](VkQueryType.md), [VkResult](VkResult.md), [vkCmdWriteMicromapsPropertiesEXT](vkCmdWriteMicromapsPropertiesEXT.md).
