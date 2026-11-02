---
title: "VkPhysicalDeviceExtendedFlagsFeaturesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceExtendedFlagsFeaturesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceExtendedFlagsFeaturesKHR - Structure describing whether the implementation supports extended flags functionality

## C Specification

The `VkPhysicalDeviceExtendedFlagsFeaturesKHR` structure is defined as:

```c
typedef struct VkPhysicalDeviceExtendedFlagsFeaturesKHR {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           extendedFlags;
} VkPhysicalDeviceExtendedFlagsFeaturesKHR;
```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `extendedFlags` indicates that the
    implementation supports the following:
  * [VkFormatProperties4KHR](VkFormatProperties4KHR.md), extending `VkFormatProperties2`, and
    corresponding `VkFormatFeatureFlagBits4KHR` and
    tlink:VkFormatFeatureFlags4KHR types providing up to 64 new format
    feature flags.
  * [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), extending structures passed to
    image create and query functions, and corresponding
    [VkImageCreateFlagBits2KHR](VkImageCreateFlagBits2KHR.md) and tlink:VkImageCreateFlags2KHR types
    providing up to 32 new image create flags.
  * [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), extending structures passed to
    image create and query functions, and corresponding
    [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) and tlink:VkImageUsageFlags2KHR types
    providing up to 32 new image usage flags.
  * The `VkPipelineCreateFlags2CreateInfoKHR`,
    tlink:VkPipelineCreateFlags2KHR, `VkPipelineCreateFlagBits2KHR`,
    `VkBufferUsageFlags2CreateInfoKHR`, tlink:VkBufferUsageFlags2KHR,
    and `VkBufferUsageFlagBits2KHR` types originally introduced by
    `VK_KHR_maintenance5`.

## Description

If the `VkPhysicalDeviceExtendedFlagsFeaturesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceExtendedFlagsFeaturesKHR`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTENDED_FLAGS_FEATURES_KHR`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_KHR_extended_flags, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceExtendedFlagsFeaturesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkFormatProperties4KHR](VkFormatProperties4KHR.md), [VkImageCreateFlagBits2KHR](VkImageCreateFlagBits2KHR.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
