---
title: "VkRenderPassFragmentDensityMapOffsetEndInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassFragmentDensityMapOffsetEndInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderPassFragmentDensityMapOffsetEndInfoEXT - Structure specifying fragment density map offset subpass end information

## C Specification

If the `VkSubpassEndInfo`::`pNext` chain
or `VkRenderingEndInfoEXT`::`pNext` chain
includes a `VkRenderPassFragmentDensityMapOffsetEndInfoEXT` structure,
then that structure includes an array of fragment density map offsets per
layer for the render pass.

The `VkRenderPassFragmentDensityMapOffsetEndInfoEXT` structure is
defined as:

```c
typedef struct VkRenderPassFragmentDensityMapOffsetEndInfoEXT {
    VkStructureType      sType;
    const void*          pNext;
    uint32_t             fragmentDensityOffsetCount;
    const VkOffset2D*    pFragmentDensityOffsets;
} VkRenderPassFragmentDensityMapOffsetEndInfoEXT;
```

```c
typedef VkRenderPassFragmentDensityMapOffsetEndInfoEXT VkSubpassFragmentDensityMapOffsetEndInfoQCOM;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `fragmentDensityOffsetCount` is the number of offsets being
    specified.
  * `pFragmentDensityOffsets` is a pointer to an array of
    `VkOffset2D` structs, each of which describes the offset per layer.

## Description

The array elements are given per `layer` as defined by
[Fetch Density Value](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragmentdensitymap-fetch-density-value), where
$index = layer$.
Each $(x,y)$ offset is in framebuffer pixels and shifts the fetch of the
fragment density map by that amount.
Offsets can be positive or negative.

If neither the `VkSubpassEndInfo`::`pNext` chain for the last
subpass of a render pass nor the `VkRenderingEndInfoEXT`::`pNext`
chain of a dynamic render pass include
`VkRenderPassFragmentDensityMapOffsetEndInfoEXT`, or if
`fragmentDensityOffsetCount` is zero, then the offset $(0,0)$ is
used for [Fetch Density Value](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragmentdensitymap-fetch-density-value).

### Valid Usage
  * 
    If the [`fragmentDensityMapOffset`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapOffset) feature is not enabled or fragment
    density map is not enabled in the render pass,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If
    [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md)::`fragmentDensityMapAttachment`
    is not `VK_ATTACHMENT_UNUSED` and was not created with
    `VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If the depth or stencil attachments for the render pass are used and
    were not created with
    `VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If any used input attachments for the render pass were not created with
    `VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If any used color attachments for the render pass were not created with
    `VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If any used resolve attachments for the render pass were not created
    with `VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If any used preserve attachments for the render pass were not created
    with `VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`,
    `fragmentDensityOffsetCount` must equal `0`
  * 
    If `fragmentDensityOffsetCount` is not `0` and multiview is enabled
    for the render pass, `fragmentDensityOffsetCount` must equal the
    `layerCount` that was specified in creating the fragment density map
    attachment view
  * 
    If `fragmentDensityOffsetCount` is not `0` and multiview is not
    enabled for the render pass, `fragmentDensityOffsetCount` must
    equal `1`
  * 
    The `x` component of each element of `pFragmentDensityOffsets`
    must be an integer multiple of
    `fragmentDensityOffsetGranularity`.width
  * 
    The `y` component of each element of `pFragmentDensityOffsets`
    must be an integer multiple of
    `fragmentDensityOffsetGranularity`.height
  * 
    Each element of `pFragmentDensityOffsets` must be identical for
    every [vkCmdEndRendering2KHR](vkCmdEndRendering2KHR.md) call made in a render pass

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_FRAGMENT_DENSITY_MAP_OFFSET_END_INFO_EXT`
*  If `fragmentDensityOffsetCount` is not `0`, `pFragmentDensityOffsets` must be a valid pointer to an array of `fragmentDensityOffsetCount` `VkOffset2D` structures

### Structure Chaining
Extends the structures::
  * `VkRenderingEndInfoKHR`
  * `VkSubpassEndInfo`

## See Also

reflink:VK_EXT_fragment_density_map_offset, reflink:VK_QCOM_fragment_density_map_offset, `VkOffset2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassFragmentDensityMapOffsetEndInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCmdEndRendering2KHR](vkCmdEndRendering2KHR.md).
