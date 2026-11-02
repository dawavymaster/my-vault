---
title: "VkLayerSettingEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkLayerSettingEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLayerSettingEXT - Specify a layer capability to configure

## C Specification

The values of elements of the
[VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md)::`pSettings` array, specifying layer
settings to be configured, are:

```c
typedef struct VkLayerSettingEXT {
    const char*              pLayerName;
    const char*              pSettingName;
    VkLayerSettingTypeEXT    type;
    uint32_t                 valueCount;
    const void*              pValues;
} VkLayerSettingEXT;
```

## Members

  * `pLayerName` is a pointer to a null-terminated UTF-8 string naming
    the layer to configure the setting from.
  * `pSettingName` is a pointer to a null-terminated UTF-8 string naming
    the setting to configure.
    Values of `pSettingName` that are unknown to the layer are ignored.
  * `type` is a [VkLayerSettingTypeEXT](VkLayerSettingTypeEXT.md) value specifying the type of
    the `pValues` values.
  * `valueCount` is the number of values used to configure the layer
    setting.
  * `pValues` is a pointer to an array of `valueCount` values of the
    type indicated by `type` to configure the layer setting.

## Description

When multiple [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md) structures are chained and
the same `pSettingName` is referenced for the same `pLayerName`, the
value of the first reference of the layer setting is used.

### Valid Usage
  * 
    If `valueCount` is not `0`, `pValues` must be a valid pointer
    to an array of `valueCount` values of the type indicated by
    `type`

### Valid Usage (Implicit)
*  `pLayerName` must be a null-terminated UTF-8 string
*  `pSettingName` must be a null-terminated UTF-8 string
*  `type` must be a valid [VkLayerSettingTypeEXT](VkLayerSettingTypeEXT.md) value

## See Also

reflink:VK_EXT_layer_settings, [VkLayerSettingTypeEXT](VkLayerSettingTypeEXT.md), [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLayerSettingEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkLayerSettingTypeEXT](VkLayerSettingTypeEXT.md), [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md).
