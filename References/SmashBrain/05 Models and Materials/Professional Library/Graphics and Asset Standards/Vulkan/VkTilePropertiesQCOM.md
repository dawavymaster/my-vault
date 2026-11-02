---
title: "VkTilePropertiesQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkTilePropertiesQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTilePropertiesQCOM - Structure holding available tile properties

## C Specification

The `VkTilePropertiesQCOM` structure is defined as:

```c
typedef struct VkTilePropertiesQCOM {
    VkStructureType    sType;
    void*              pNext;
    VkExtent3D         tileSize;
    VkExtent2D         apronSize;
    VkOffset2D         origin;
} VkTilePropertiesQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `tileSize` is the dimensions of a tile, with width and height
    describing the width and height of a tile in pixels, and depth
    corresponding to the number of slices the tile spans.
  * `apronSize` is the dimension of the
    [apron](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading-aprons).
  * `origin` is the top-left corner of the first tile in attachment
    space.

## Description

All tiles will be tightly packed around the first tile, with edges being
multiples of tile width and/or height from the origin.

The `tileSize` is guaranteed to be a multiple of
[`tileGranularity`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-tileGranularity).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TILE_PROPERTIES_QCOM`
*  `pNext` must be `NULL`

## See Also

reflink:VK_QCOM_tile_properties, `VkExtent2D`, `VkExtent3D`, `VkOffset2D`, [VkStructureType](VkStructureType.md), `vkGetDynamicRenderingTilePropertiesQCOM`, [vkGetFramebufferTilePropertiesQCOM](vkGetFramebufferTilePropertiesQCOM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTilePropertiesQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetFramebufferTilePropertiesQCOM](vkGetFramebufferTilePropertiesQCOM.md).
