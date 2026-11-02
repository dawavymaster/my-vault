---
title: "VkPhysicalDeviceFeatures2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceFeatures2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceFeatures2 - Structure describing the fine-grained features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceFeatures2` structure is defined as:

```c
typedef struct VkPhysicalDeviceFeatures2 {
    VkStructureType             sType;
    void*                       pNext;
    VkPhysicalDeviceFeatures    features;
} VkPhysicalDeviceFeatures2;
```

```c
typedef VkPhysicalDeviceFeatures2 VkPhysicalDeviceFeatures2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `features` is a [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md) structure describing
    the fine-grained features of the Vulkan 1.0 API.

## Description

The `pNext` chain of this structure is used to extend the structure with
features defined by extensions.
This structure can be used in [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md) or can be
included in the `pNext` chain of a [VkDeviceCreateInfo](VkDeviceCreateInfo.md) structure,
in which case it controls which features are enabled in lieu of
`pEnabledFeatures`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FEATURES_2`

### Structure Chaining
Extends the structure::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceFeatures2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
