---
title: "VkRenderPassTileShadingCreateInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassTileShadingCreateInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassTileShadingCreateInfoQCOM - Structure specifying, tile shading information for a render pass object.

## C Specification

To enable tile shading for a render pass object, add a
`VkRenderPassTileShadingCreateInfoQCOM` to the `pNext` chain of
[VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)
or [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)
.
To enable tile shading for a dynamic render pass, add a
`VkRenderPassTileShadingCreateInfoQCOM` to the `pNext` chain of
[VkRenderingInfo](VkRenderingInfo.md).
To execute a secondary command buffer within a render pass, add a
`VkRenderPassTileShadingCreateInfoQCOM` to the `pNext` chain of
[VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) when the secondary command buffer is
recorded.

The `VkRenderPassTileShadingCreateInfoQCOM` structure is defined as:

```c
typedef struct VkRenderPassTileShadingCreateInfoQCOM {
    VkStructureType                     sType;
    const void*                         pNext;
    VkTileShadingRenderPassFlagsQCOM    flags;
    VkExtent2D                          tileApronSize;
} VkRenderPassTileShadingCreateInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkTileShadingRenderPassFlagBitsQCOM`.
  * `tileApronSize` is a `VkExtent2D` describing the size of the
    [tiling apron](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading-aprons) in each dimension.

## Description

If this structure is not present, the render pass will have `flags` set
to `0` and `tileApronSize` is set to `(0,0)`.

### Valid Usage
  * 
    If the [`tileShading`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShading) feature is not
    enabled, `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` must not be
    included in `flags`
  * 
    If `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` is not included in
    `flags` or the [`tileShadingApron`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingApron)
    feature is not enabled, `tileApronSize` must be `(0,0)`
  * 
    If `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` is not included in
    `flags`, or neither the
    [tileShadingPerTileDispatch](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingPerTileDispatch) nor
    [tileShadingPerTileDraw](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingPerTileDraw) features are
    enabled, `flags` must not include
    `VK_TILE_SHADING_RENDER_PASS_PER_TILE_EXECUTION_BIT_QCOM`
  * 
    If the [`tileShadingAnisotropicApron`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingAnisotropicApron) feature is not enabled,
    `tileApronSize`.x must be equal to `tileApronSize`.y
  * 
    `tileApronSize`.x must be less than or equal to
    [`maxApronSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxApronSize)
  * 
    `tileApronSize`.y must be less than or equal to
    [`maxApronSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxApronSize)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_TILE_SHADING_CREATE_INFO_QCOM`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkTileShadingRenderPassFlagBitsQCOM` values

### Structure Chaining
Extends the structures::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)
  * [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_QCOM_tile_shading, `VkExtent2D`, [VkStructureType](VkStructureType.md), tlink:VkTileShadingRenderPassFlagsQCOM

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassTileShadingCreateInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
