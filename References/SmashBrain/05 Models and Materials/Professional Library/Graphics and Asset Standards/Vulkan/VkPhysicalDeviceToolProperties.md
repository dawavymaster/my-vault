---
title: "VkPhysicalDeviceToolProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceToolProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceToolProperties - Structure providing information about an active tool

## C Specification

The `VkPhysicalDeviceToolProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceToolProperties {
    VkStructureType       sType;
    void*                 pNext;
    char                  name[VK_MAX_EXTENSION_NAME_SIZE];
    char                  version[VK_MAX_EXTENSION_NAME_SIZE];
    VkToolPurposeFlags    purposes;
    char                  description[VK_MAX_DESCRIPTION_SIZE];
    char                  layer[VK_MAX_EXTENSION_NAME_SIZE];
} VkPhysicalDeviceToolProperties;
```

```c
typedef VkPhysicalDeviceToolProperties VkPhysicalDeviceToolPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `name` is a null-terminated UTF-8 string containing the name of the
    tool.
  * `version` is a null-terminated UTF-8 string containing the version
    of the tool.
  * `purposes` is a bitmask of [VkToolPurposeFlagBits](VkToolPurposeFlagBits.md) which is
    populated with purposes supported by the tool.
  * `description` is a null-terminated UTF-8 string containing a
    description of the tool.
  * `layer` is a null-terminated UTF-8 string containing the name of the
    layer implementing the tool, if the tool is implemented in a layer -
    otherwise it may be an empty string.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TOOL_PROPERTIES`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_tooling_info, reflink:VK_VERSION_1_3, [VkStructureType](VkStructureType.md), tlink:VkToolPurposeFlags, [vkGetPhysicalDeviceToolProperties](vkGetPhysicalDeviceToolProperties.md), [vkGetPhysicalDeviceToolProperties](vkGetPhysicalDeviceToolProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceToolProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkToolPurposeFlagBits](VkToolPurposeFlagBits.md), [vkGetPhysicalDeviceToolProperties](vkGetPhysicalDeviceToolProperties.md).
