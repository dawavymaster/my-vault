---
title: "vkGetDescriptorSetLayoutSupport"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkGetDescriptorSetLayoutSupport

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetDescriptorSetLayoutSupport - Query whether a descriptor set layout can be created

## C Specification

To query information about whether a descriptor set layout can be created,
call:

```c
void vkGetDescriptorSetLayoutSupport(
    VkDevice                                    device,
    const VkDescriptorSetLayoutCreateInfo*      pCreateInfo,
    VkDescriptorSetLayoutSupport*               pSupport);
```

```c
void vkGetDescriptorSetLayoutSupportKHR(
    VkDevice                                    device,
    const VkDescriptorSetLayoutCreateInfo*      pCreateInfo,
    VkDescriptorSetLayoutSupport*               pSupport);
```

## Parameters

  * `device` is the logical device that would create the descriptor set
    layout.
  * `pCreateInfo` is a pointer to a
    [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) structure specifying the state of
    the descriptor set layout object.
  * `pSupport` is a pointer to a `VkDescriptorSetLayoutSupport`
    structure, in which information about support for the descriptor set
    layout object is returned.

## Description

Some implementations have limitations on what fits in a descriptor set which
are not easily expressible in terms of existing limits like
`maxDescriptorSet`*, for example if all descriptor types share a limited
space in memory but each descriptor is a different size or alignment.
This command returns information about whether a descriptor set satisfies
this limit.
If the descriptor set layout satisfies the
[VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md)::`maxPerSetDescriptors`
limit, this command is guaranteed to return `VK_TRUE` in
`VkDescriptorSetLayoutSupport`::`supported`.
If the descriptor set layout exceeds the
[VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md)::`maxPerSetDescriptors`
limit, whether the descriptor set layout is supported is
implementation-dependent and may depend on whether the descriptor sizes and
alignments cause the layout to exceed an internal limit.

This command does not consider other limits such as
`maxPerStageDescriptor`*, and so a descriptor set layout that is
supported according to this command must still satisfy the pipeline layout
limits such as `maxPerStageDescriptor`* in order to be used in a
pipeline layout.

**NOTE**
This is a `VkDevice` query rather than [VkPhysicalDevice](VkPhysicalDevice.md) because
the answer may depend on enabled features.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) structure
*  `pSupport` must be a valid pointer to a `VkDescriptorSetLayoutSupport` structure

## See Also

reflink:VK_KHR_maintenance3, reflink:VK_VERSION_1_1, [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), `VkDescriptorSetLayoutSupport`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDescriptorSetLayoutSupport).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md).
