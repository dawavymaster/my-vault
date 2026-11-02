---
title: "vkSetHdrMetadataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkSetHdrMetadataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkSetHdrMetadataEXT - Set HDR metadata

## C Specification

To provide HDR metadata to an implementation, call:

```c
void vkSetHdrMetadataEXT(
    VkDevice                                    device,
    uint32_t                                    swapchainCount,
    const VkSwapchainKHR*                       pSwapchains,
    const VkHdrMetadataEXT*                     pMetadata);
```

## Parameters

  * `device` is the logical device where the swapchain(s) were created.
  * `swapchainCount` is the number of swapchains included in
    `pSwapchains`.
  * `pSwapchains` is a pointer to an array of `swapchainCount`
    [VkSwapchainKHR](VkSwapchainKHR.md) handles.
  * `pMetadata` is a pointer to an array of `swapchainCount`
    [VkHdrMetadataEXT](VkHdrMetadataEXT.md) structures.

## Description

The metadata will be applied to the specified [VkSwapchainKHR](VkSwapchainKHR.md) objects
at the next [vkQueuePresentKHR](vkQueuePresentKHR.md) call using that [VkSwapchainKHR](VkSwapchainKHR.md)
object.
The metadata will persist until a subsequent `vkSetHdrMetadataEXT`
changes it.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pSwapchains` must be a valid pointer to an array of `swapchainCount` valid [VkSwapchainKHR](VkSwapchainKHR.md) handles
*  `pMetadata` must be a valid pointer to an array of `swapchainCount` valid [VkHdrMetadataEXT](VkHdrMetadataEXT.md) structures
*  `swapchainCount` must be greater than `0`
*  Each element of `pSwapchains` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} each member of `pSwapchains` must be externally synchronized

## See Also

reflink:VK_EXT_hdr_metadata, `VkDevice`, [VkHdrMetadataEXT](VkHdrMetadataEXT.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSetHdrMetadataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkHdrMetadataEXT](VkHdrMetadataEXT.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
