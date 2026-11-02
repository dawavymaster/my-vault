---
title: "VkLayerSettingsCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkLayerSettingsCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLayerSettingsCreateInfoEXT - Specify layer capabilities for a Vulkan instance

## C Specification

To create a Vulkan instance with a specific configuration of layer settings,
add `VkLayerSettingsCreateInfoEXT` structures to the `pNext` chain
of the [VkInstanceCreateInfo](VkInstanceCreateInfo.md) structure, specifying the settings to be
configured.

```c
typedef struct VkLayerSettingsCreateInfoEXT {
    VkStructureType             sType;
    const void*                 pNext;
    uint32_t                    settingCount;
    const VkLayerSettingEXT*    pSettings;
} VkLayerSettingsCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `settingCount` is the number of settings to configure.
  * `pSettings` is a pointer to an array of `settingCount`
    [VkLayerSettingEXT](VkLayerSettingEXT.md) values specifying the settings to be configured.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_LAYER_SETTINGS_CREATE_INFO_EXT`
*  If `settingCount` is not `0`, `pSettings` must be a valid pointer to an array of `settingCount` valid [VkLayerSettingEXT](VkLayerSettingEXT.md) structures

### Structure Chaining
Extends the structure::
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)

## See Also

reflink:VK_EXT_layer_settings, [VkLayerSettingEXT](VkLayerSettingEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLayerSettingsCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkLayerSettingEXT](VkLayerSettingEXT.md), [VkStructureType](VkStructureType.md).
