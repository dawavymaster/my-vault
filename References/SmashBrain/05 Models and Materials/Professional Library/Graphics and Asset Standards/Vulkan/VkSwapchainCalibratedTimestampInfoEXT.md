---
title: "VkSwapchainCalibratedTimestampInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainCalibratedTimestampInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSwapchainCalibratedTimestampInfoEXT - Structure specifying the swapchain to calibrate a swapchain-local timestamp query

## C Specification

The `VkSwapchainCalibratedTimestampInfoEXT` structure is defined as:

```c
typedef struct VkSwapchainCalibratedTimestampInfoEXT {
    VkStructureType           sType;
    const void*               pNext;
    VkSwapchainKHR            swapchain;
    VkPresentStageFlagsEXT    presentStage;
    uint64_t                  timeDomainId;
} VkSwapchainCalibratedTimestampInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchain` is the swapchain to retrieve the swapchain-local
    timestamp from.
  * `presentStage` is zero or a tlink:VkPresentStageFlagsEXT value used
    to identify a single present stage when calibrating a timestamp in the
    `VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT` time domain.
  * `timeDomainId` is the id for the opaque time domain being
    calibrated.

## Description

`timeDomainId` must be an id previously reported by
[vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md) for `swapchain`.
If the `timeDomainId` is no longer supported by the `swapchain`,
implementations may report zero as the calibrated timestamp value.

### Valid Usage
  * 
    If the `timeDomain` member of the `VkCalibratedTimestampInfoKHR`
    structure in this structure's `pNext` chain is
    `VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT`, `presentStage` must
    specify one and only one present stage

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_CALIBRATED_TIMESTAMP_INFO_EXT`
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  If `presentStage` is not `0`, `presentStage` must be a valid combination of [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md) values

### Structure Chaining
Extends the structure::
  * `VkCalibratedTimestampInfoKHR`

## See Also

reflink:VK_EXT_present_timing, tlink:VkPresentStageFlagsEXT, [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainCalibratedTimestampInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md).
