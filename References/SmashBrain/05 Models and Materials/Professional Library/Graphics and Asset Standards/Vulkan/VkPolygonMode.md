---
title: "VkPolygonMode"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPolygonMode

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPolygonMode - Control polygon rasterization mode

## C Specification

Possible values of the
[VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`polygonMode` property of
the currently active pipeline, specifying the method of rasterization for
polygons, are:

```c
typedef enum VkPolygonMode {
    VK_POLYGON_MODE_FILL = 0,
    VK_POLYGON_MODE_LINE = 1,
    VK_POLYGON_MODE_POINT = 2,
  // Provided by VK_NV_fill_rectangle
    VK_POLYGON_MODE_FILL_RECTANGLE_NV = 1000153000,
} VkPolygonMode;
```

## Description

  * `VK_POLYGON_MODE_POINT` specifies that polygon vertices are drawn as
    points.
  * `VK_POLYGON_MODE_LINE` specifies that polygon edges are drawn as
    line segments.
  * `VK_POLYGON_MODE_FILL` specifies that polygons are rendered using
    the polygon rasterization rules in this section.
  * `VK_POLYGON_MODE_FILL_RECTANGLE_NV` specifies that polygons are
    rendered using polygon rasterization rules, modified to consider a
    sample within the primitive if the sample location is inside the
    axis-aligned bounding box of the triangle after projection.
    Note that the barycentric weights used in attribute interpolation can
    extend outside the range $[0,1]$ when these primitives are shaded.
    Special treatment is given to a sample position on the boundary edge of
    the bounding box.
    In such a case, if two rectangles lie on either side of a common edge
    (with identical endpoints) on which a sample position lies, then exactly
    one of the triangles must produce a fragment that covers that sample
    during rasterization.
Polygons rendered in `VK_POLYGON_MODE_FILL_RECTANGLE_NV` mode may be
clipped by the frustum or by user clip planes.
If clipping is applied, the triangle is culled rather than clipped.
Area calculation and facingness are determined for
`VK_POLYGON_MODE_FILL_RECTANGLE_NV` mode using the triangle's vertices.

These modes affect only the final rasterization of polygons: in particular,
a polygon's vertices are shaded and the polygon is clipped and possibly
culled before these modes are applied.

If [VkPhysicalDeviceMaintenance5Properties](VkPhysicalDeviceMaintenance5Properties.md)::`polygonModePointSize`
is `VK_TRUE`, the point size of the final rasterization of polygons is
taken from `PointSize` when [polygon mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-polygonmode) is
`VK_POLYGON_MODE_POINT`.

Otherwise, if
[VkPhysicalDeviceMaintenance5Properties](VkPhysicalDeviceMaintenance5Properties.md)::`polygonModePointSize` is
`VK_FALSE`, the point size of the final rasterization of polygons is 1.0
when [polygon mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-polygonmode) is `VK_POLYGON_MODE_POINT`.

## See Also

reflink:VK_VERSION_1_0, [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [vkCmdSetPolygonModeEXT](vkCmdSetPolygonModeEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPolygonMode).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceMaintenance5Properties](VkPhysicalDeviceMaintenance5Properties.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [vkCmdSetPolygonModeEXT](vkCmdSetPolygonModeEXT.md).
