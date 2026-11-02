---
title: "VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM - Set the multiview per view render areas for a render pass instance

## C Specification

If a render pass instance enables multiview and if the
[`multiviewPerViewRenderAreas`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewRenderAreas)
feature is enabled, the
`VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM` structure can be
included in the `pNext` chain of [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
or [VkRenderingInfo](VkRenderingInfo.md)

The `VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM` structure is
defined as:

```c
typedef struct VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           perViewRenderAreaCount;
    const VkRect2D*    pPerViewRenderAreas;
} VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `perViewRenderAreaCount` is the number of elements in the
    `pPerViewRenderAreas` array.
  * `pPerViewRenderAreas` is a pointer to an array of `VkRect2D`
    structures defining the render area for each view.

## Description

If `perViewRenderAreaCount` is not zero, then the elements of
`pPerViewRenderAreas` override the value of
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea`
or [VkRenderingInfo](VkRenderingInfo.md)::`renderArea`
and define per-view render areas for the individual views of a multiview
render pass.
The render area for the view with _view index_ `i` is specified by
`pPerViewRenderAreas`[i].

The per-view render areas define per-view regions of attachments that are
loaded, stored, and resolved according to the `loadOp`, `storeOp`,
and `resolveMode` values of the render pass instance.
When per-view render areas are defined, the value of
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea`
or [VkRenderingInfo](VkRenderingInfo.md)::`renderArea`
must be a render area that includes the union of all per-view render areas,
may be used by the implementation for optimizations, but does not affect
loads, stores, or resolves.

If this structure is present and if `perViewRenderAreaCount` is not
zero, then `perViewRenderAreaCount` must be at least one greater than
the most significant bit set in any element of
[VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pViewMasks`.
or [VkRenderingInfo](VkRenderingInfo.md)::`viewMask`

If this structure is not present or if `perViewRenderAreaCount` is zero,
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea`
or [VkRenderingInfo](VkRenderingInfo.md)::`renderArea`
is used for all views.

### Valid Usage
  * 
    The `offset`.x member of any element of `pPerViewRenderAreas`
    must be greater than or equal to 0
  * 
    The `offset`.y member of any element of `pPerViewRenderAreas`
    must be greater than or equal to 0
  * 
    The sum of the `offset`.x and `extent`.width members of any
    element of `pPerViewRenderAreas` must be less than or equal to
    [`maxFramebufferWidth`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferWidth)
  * 
    The sum of the `offset`.y and `extent`.height members of any
    element of `pPerViewRenderAreas` must be less than or equal to
    [`maxFramebufferHeight`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferHeight)
  * 
    If this structure is in the `pNext` chain of
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md) and if the render pass object included an
    element in [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pViewMasks` that
    set bit `n`, then `perViewRenderAreaCount` must be at least equal
    to `n+1`
  * 
    If this structure is in the `pNext` chain of [VkRenderingInfo](VkRenderingInfo.md)
    and if [VkRenderingInfo](VkRenderingInfo.md)::`viewMask` set bit `n`, then
    `perViewRenderAreaCount` must be at least equal to `n+1`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MULTIVIEW_PER_VIEW_RENDER_AREAS_RENDER_PASS_BEGIN_INFO_QCOM`
*  If `perViewRenderAreaCount` is not `0`, `pPerViewRenderAreas` must be a valid pointer to an array of `perViewRenderAreaCount` `VkRect2D` structures

### Structure Chaining
Extends the structures::
  * [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_QCOM_multiview_per_view_render_areas, `VkRect2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
