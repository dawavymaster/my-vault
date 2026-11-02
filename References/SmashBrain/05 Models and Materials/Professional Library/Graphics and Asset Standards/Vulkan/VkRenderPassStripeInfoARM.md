---
title: "VkRenderPassStripeInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassStripeInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassStripeInfoARM - Structure specifying per rendering stripe information

## C Specification

The `VkRenderPassStripeInfoARM` structure is defined as:

```c
typedef struct VkRenderPassStripeInfoARM {
    VkStructureType    sType;
    const void*        pNext;
    VkRect2D           stripeArea;
} VkRenderPassStripeInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stripeArea` is the stripe area, and is described in more detail
    below.

## Description

`stripeArea` is the render area that is affected by this stripe of the
render pass instance.
It must be a subregion of the `renderArea` of the render pass instance.

### Valid Usage
  * 
    `stripeArea`.offset.x must be a multiple of
    `VkPhysicalDeviceRenderPassStripedPropertiesARM`::`renderPassStripeGranularity`.width
  * 
    `stripeArea`.extent.width must be a multiple of
    `VkPhysicalDeviceRenderPassStripedPropertiesARM`::`renderPassStripeGranularity`.width,
    or the sum of `stripeArea`.offset.x and
    `stripeArea`.extent.width must be equal to the
    `renderArea`.extent.width of the render pass instance
  * 
    `stripeArea`.offset.y must be a multiple of
    `VkPhysicalDeviceRenderPassStripedPropertiesARM`::`renderPassStripeGranularity`.height
  * 
    `stripeArea`.extent.height must be a multiple of
    `VkPhysicalDeviceRenderPassStripedPropertiesARM`::`renderPassStripeGranularity`.height,
    or the sum of `stripeArea`.offset.y and
    `stripeArea`.extent.height must be equal to the
    `renderArea`.extent.height of the render pass instance

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_STRIPE_INFO_ARM`
*  `pNext` must be `NULL`

## See Also

reflink:VK_ARM_render_pass_striped, `VkRect2D`, [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassStripeInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), [VkStructureType](VkStructureType.md).
