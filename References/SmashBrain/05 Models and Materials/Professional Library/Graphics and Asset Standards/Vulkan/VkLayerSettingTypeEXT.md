---
title: "VkLayerSettingTypeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkLayerSettingTypeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLayerSettingTypeEXT - Type of the values that can be passed to a layer

## C Specification

Possible values of [VkLayerSettingEXT](VkLayerSettingEXT.md)::`type`, specifying the type
of the data returned in [VkLayerSettingEXT](VkLayerSettingEXT.md)::`pValues`, are:

```c
typedef enum VkLayerSettingTypeEXT {
    VK_LAYER_SETTING_TYPE_BOOL32_EXT = 0,
    VK_LAYER_SETTING_TYPE_INT32_EXT = 1,
    VK_LAYER_SETTING_TYPE_INT64_EXT = 2,
    VK_LAYER_SETTING_TYPE_UINT32_EXT = 3,
    VK_LAYER_SETTING_TYPE_UINT64_EXT = 4,
    VK_LAYER_SETTING_TYPE_FLOAT32_EXT = 5,
    VK_LAYER_SETTING_TYPE_FLOAT64_EXT = 6,
    VK_LAYER_SETTING_TYPE_STRING_EXT = 7,
} VkLayerSettingTypeEXT;
```

## Description

  * `VK_LAYER_SETTING_TYPE_BOOL32_EXT` specifies that the layer
    setting's type is `VkBool32`.
  * `VK_LAYER_SETTING_TYPE_INT32_EXT` specifies that the layer setting's
    type is signed 32-bit integer.
  * `VK_LAYER_SETTING_TYPE_INT64_EXT` specifies that the layer setting's
    type is signed 64-bit integer.
  * `VK_LAYER_SETTING_TYPE_UINT32_EXT` specifies that the layer
    setting's type is unsigned 32-bit integer.
  * `VK_LAYER_SETTING_TYPE_UINT64_EXT` specifies that the layer
    setting's type is unsigned 64-bit integer.
  * `VK_LAYER_SETTING_TYPE_FLOAT32_EXT` specifies that the layer
    setting's type is 32-bit floating-point.
  * `VK_LAYER_SETTING_TYPE_FLOAT64_EXT` specifies that the layer
    setting's type is 64-bit floating-point.
  * `VK_LAYER_SETTING_TYPE_STRING_EXT` specifies that the layer
    setting's type is a pointer to a null-terminated UTF-8 string.

## See Also

reflink:VK_EXT_layer_settings, [VkLayerSettingEXT](VkLayerSettingEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLayerSettingTypeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkLayerSettingEXT](VkLayerSettingEXT.md).
