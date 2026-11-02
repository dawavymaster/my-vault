---
title: "VkSubpassResolvePerformanceQueryEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkSubpassResolvePerformanceQueryEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubpassResolvePerformanceQueryEXT - Structure specifying the efficiency of subpass resolve for an attachment with a format

## C Specification

To query the performance characteristics of a [subpass
resolve](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-subpass) operation for an attachment with a [VkFormat](VkFormat.md), add a
`VkSubpassResolvePerformanceQueryEXT` structure to the `pNext` chain
of `VkFormatProperties2`.

The `VkSubpassResolvePerformanceQueryEXT` structure is defined as:

```c
typedef struct VkSubpassResolvePerformanceQueryEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           optimal;
} VkSubpassResolvePerformanceQueryEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `optimal` specifies that a subpass resolve operation is optimally
    performed.

## Description

If `optimal` is `VK_FALSE` for a [VkFormat](VkFormat.md), using a subpass
resolve operation on a multisampled attachment with this format can incur
additional costs, including additional memory bandwidth usage and a higher
memory footprint.
If an attachment with such a format is used in a
[multisampled-render-to-single-sampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#subpass-multisampledrendertosinglesampled)
subpass, the additional memory and memory bandwidth usage can nullify the
benefits of using the ``VK_EXT_multisampled_render_to_single_sampled``
extension.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBPASS_RESOLVE_PERFORMANCE_QUERY_EXT`

### Structure Chaining
Extends the structure::
  * `VkFormatProperties2`

## See Also

reflink:VK_EXT_multisampled_render_to_single_sampled, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassResolvePerformanceQueryEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).
