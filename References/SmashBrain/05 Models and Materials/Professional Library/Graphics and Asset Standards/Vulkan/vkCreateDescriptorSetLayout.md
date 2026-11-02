---
title: "vkCreateDescriptorSetLayout"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkCreateDescriptorSetLayout

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateDescriptorSetLayout - Create a new descriptor set layout

## C Specification

To create descriptor set layout objects, call:

```c
VkResult vkCreateDescriptorSetLayout(
    VkDevice                                    device,
    const VkDescriptorSetLayoutCreateInfo*      pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkDescriptorSetLayout*                      pSetLayout);
```

## Parameters

  * `device` is the logical device that creates the descriptor set
    layout.
  * `pCreateInfo` is a pointer to a
    [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) structure specifying the state of
    the descriptor set layout object.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pSetLayout` is a pointer to a `VkDescriptorSetLayout` handle in
    which the resulting descriptor set layout object is returned.

## Description

### Valid Usage

  * 
    If the descriptor layout exceeds the limits reported through the
    [physical device limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits), then
    [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md) must have returned
    `VkDescriptorSetLayoutSupport` with `supported` equal to
    `VK_TRUE` for `pCreateInfo`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSetLayout` must be a valid pointer to a `VkDescriptorSetLayout` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDescriptorSetLayout`, [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateDescriptorSetLayout).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkResult](VkResult.md), [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md).
