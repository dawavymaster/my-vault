---
title: "VkPrimitiveTopology"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkPrimitiveTopology

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPrimitiveTopology - Supported primitive topologies

## C Specification

The primitive topologies defined by `VkPrimitiveTopology` are:

```c
typedef enum VkPrimitiveTopology {
    VK_PRIMITIVE_TOPOLOGY_POINT_LIST = 0,
    VK_PRIMITIVE_TOPOLOGY_LINE_LIST = 1,
    VK_PRIMITIVE_TOPOLOGY_LINE_STRIP = 2,
    VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST = 3,
    VK_PRIMITIVE_TOPOLOGY_TRIANGLE_STRIP = 4,
    VK_PRIMITIVE_TOPOLOGY_TRIANGLE_FAN = 5,
    VK_PRIMITIVE_TOPOLOGY_LINE_LIST_WITH_ADJACENCY = 6,
    VK_PRIMITIVE_TOPOLOGY_LINE_STRIP_WITH_ADJACENCY = 7,
    VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST_WITH_ADJACENCY = 8,
    VK_PRIMITIVE_TOPOLOGY_TRIANGLE_STRIP_WITH_ADJACENCY = 9,
    VK_PRIMITIVE_TOPOLOGY_PATCH_LIST = 10,
} VkPrimitiveTopology;
```

## Description

  * `VK_PRIMITIVE_TOPOLOGY_POINT_LIST` specifies a series of
    [separate point primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-point-lists).
  * `VK_PRIMITIVE_TOPOLOGY_LINE_LIST` specifies a series of
    [separate line primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-line-lists).
  * `VK_PRIMITIVE_TOPOLOGY_LINE_STRIP` specifies a series of
    [connected line primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-line-strips) with consecutive lines
    sharing a vertex.
  * `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST` specifies a series of
    [separate triangle primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-triangle-lists).
  * `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_STRIP` specifies a series of
    [connected triangle primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-triangle-strips) with
    consecutive triangles sharing an edge.
  * `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_FAN` specifies a series of
    [connected triangle primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-triangle-fans) with all
    triangles sharing a common vertex.
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`triangleFans`
    is `VK_FALSE`, then triangle fans are not supported by the
    implementation, and `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_FAN` must not
    be used.
  * `VK_PRIMITIVE_TOPOLOGY_LINE_LIST_WITH_ADJACENCY` specifies a series
    of [separate line primitives with
    adjacency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-line-lists-with-adjacency).
  * `VK_PRIMITIVE_TOPOLOGY_LINE_STRIP_WITH_ADJACENCY` specifies a series
    of [connected line primitives with
    adjacency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-line-strips-with-adjacency), with consecutive primitives sharing three vertices.
  * `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST_WITH_ADJACENCY` specifies a
    series of [separate triangle
    primitives with adjacency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-triangle-lists-with-adjacency).
  * `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_STRIP_WITH_ADJACENCY` specifies
    [connected triangle primitives
    with adjacency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-triangle-strips-with-adjacency), with consecutive triangles sharing an edge.
  * `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST` specifies
    [separate patch primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-patch-lists).

Each primitive topology, and its construction from a list of vertices, is
described in detail below with a supporting diagram, according to the
following key:

```text
^.^| [Source figure: pdfwidth=6pt,align="center",opts="{imageopts}"] — see the pinned upstream document.
### ^| Vertex
| A point in 3-dimensional space.
  Positions chosen within the diagrams are arbitrary and for
  illustration only.

^.^| [Source figure: pdfwidth=6pt,align="center",opts="{imageopts}"] — see the pinned upstream document.
### ^| Vertex Number
| Sequence position of a vertex within the provided vertex data.

^.^| [Source figure: pdfwidth=30pt,align="center",opts="{imageopts}"] — see the pinned upstream document.
### ^| Provoking Vertex
| Provoking vertex within the main primitive.
  The tail is angled towards the relevant primitive.
  Used in [flat shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-flatshading).

^.^| [Source figure: pdfwidth=30pt,align="center",opts="{imageopts}"] — see the pinned upstream document.
### ^| Primitive Edge
| An edge connecting the points of a main primitive.

^.^| [Source figure: pdfwidth=30pt,align="center",opts="{imageopts}"] — see the pinned upstream document.
### ^| Adjacency Edge
| Points connected by these lines do not contribute to a main primitive,
  and are only accessible in a [geometry shader](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#geometry).

^.^| [Source figure: pdfwidth=30pt,align="center",opts="{imageopts}"] — see the pinned upstream document.
### ^| Winding Order
| The relative order in which vertices are defined within a primitive,
  used in the [facing determination](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-polygons-basic).
  This ordering has no specific start or end point.
```

The diagrams are supported with mathematical definitions where the vertices
($v$) and primitives ($p$) are numbered starting from $0$;
$v~0~$ is the first vertex in the provided data and $p~0~$ is the
first primitive in the set of primitives defined by the vertices and
topology.

## See Also

reflink:VK_VERSION_1_0, [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md), [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md), [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPrimitiveTopology).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md), [vkCmdSetPrimitiveTopology](vkCmdSetPrimitiveTopology.md).
