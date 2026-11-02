---
title: "VkBorderColor"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkBorderColor

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBorderColor - Specify border color used for texture lookups

## C Specification

Possible values of [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor`, specifying
the border color used for texture lookups, are:

```c
typedef enum VkBorderColor {
    VK_BORDER_COLOR_FLOAT_TRANSPARENT_BLACK = 0,
    VK_BORDER_COLOR_INT_TRANSPARENT_BLACK = 1,
    VK_BORDER_COLOR_FLOAT_OPAQUE_BLACK = 2,
    VK_BORDER_COLOR_INT_OPAQUE_BLACK = 3,
    VK_BORDER_COLOR_FLOAT_OPAQUE_WHITE = 4,
    VK_BORDER_COLOR_INT_OPAQUE_WHITE = 5,
  // Provided by VK_EXT_custom_border_color
    VK_BORDER_COLOR_FLOAT_CUSTOM_EXT = 1000287003,
  // Provided by VK_EXT_custom_border_color
    VK_BORDER_COLOR_INT_CUSTOM_EXT = 1000287004,
} VkBorderColor;
```

## Description

  * `VK_BORDER_COLOR_FLOAT_TRANSPARENT_BLACK` specifies a transparent,
    floating-point format, black color.
  * `VK_BORDER_COLOR_INT_TRANSPARENT_BLACK` specifies a transparent,
    integer format, black color.
  * `VK_BORDER_COLOR_FLOAT_OPAQUE_BLACK` specifies an opaque,
    floating-point format, black color.
  * `VK_BORDER_COLOR_INT_OPAQUE_BLACK` specifies an opaque, integer
    format, black color.
  * `VK_BORDER_COLOR_FLOAT_OPAQUE_WHITE` specifies an opaque,
    floating-point format, white color.
  * `VK_BORDER_COLOR_INT_OPAQUE_WHITE` specifies an opaque, integer
    format, white color.
  * `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` specifies that a
    [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md) structure is included in
    the [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`pNext` chain containing the color
    data in floating-point format.
  * `VK_BORDER_COLOR_INT_CUSTOM_EXT` specifies that a
    [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md) structure is included in
    the [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`pNext` chain containing the color
    data in integer format.

These colors are described in detail in [Border Replacement](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-border-replacement).

## See Also

reflink:VK_VERSION_1_0, [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBorderColor).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md).
