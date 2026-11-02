---
title: "VkSwapchainTimeDomainPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainTimeDomainPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSwapchainTimeDomainPropertiesEXT - List of available time domains for a swapchain

## C Specification

The `VkSwapchainTimeDomainPropertiesEXT` structure is defined as:

```c
typedef struct VkSwapchainTimeDomainPropertiesEXT {
    VkStructureType     sType;
    void*               pNext;
    uint32_t            timeDomainCount;
    VkTimeDomainKHR*    pTimeDomains;
    uint64_t*           pTimeDomainIds;
} VkSwapchainTimeDomainPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `timeDomainCount` is an integer related to the number of time
    domains available or queried, as described below.
  * `pTimeDomains` is a pointer to an array of [VkTimeDomainKHR](VkTimeDomainKHR.md)
    values representing time domains that are available for the swapchain.
  * `pTimeDomainIds` is a pointer to an array of unique identifiers for
    each time domain.

## Description

When calling [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md), if
`pTimeDomains` is `NULL` and `pTimeDomainIds` is `NULL`, then the
number of time domains supported for the given `swapchain` is returned
in `timeDomainCount`.
Otherwise, `timeDomainCount` must specify the number of elements in
`pTimeDomains` and `pTimeDomainIds`, and on return is overwritten
with the number of values actually written to each array.

Implementations must advertise support for at least one time domain of
`VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT`.

**NOTE**
Due to the dynamic nature of their underlying `VkSurfaceKHR` properties,
swapchains may need to expose multiple swapchain-local opaque time domains
using the same [VkTimeDomainKHR](VkTimeDomainKHR.md) value over time, for example when a
surface is moved from one display hardware to another.
Arbitrary identifiers, provided in `pTimeDomainIds`, are used by the
implementation to differentiate opaque time domains of identical scopes.

### Valid Usage
  * 
    `pTimeDomains` and `pTimeDomainIds` must both be `NULL` or both
    not be `NULL`
  * 
    If `pTimeDomains` and `pTimeDomainIds` are not `NULL`, then
    `timeDomainCount` must not be zero

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_TIME_DOMAIN_PROPERTIES_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_present_timing, [VkStructureType](VkStructureType.md), [VkTimeDomainKHR](VkTimeDomainKHR.md), [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainTimeDomainPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkTimeDomainKHR](VkTimeDomainKHR.md), [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md).
