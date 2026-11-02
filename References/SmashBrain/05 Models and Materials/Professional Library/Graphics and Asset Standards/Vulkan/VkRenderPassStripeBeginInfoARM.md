---
title: "VkRenderPassStripeBeginInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassStripeBeginInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassStripeBeginInfoARM - Structure specifying striped rendering information

## C Specification

The `VkRenderPassStripeBeginInfoARM` structure is defined as:

```c
typedef struct VkRenderPassStripeBeginInfoARM {
    VkStructureType                     sType;
    const void*                         pNext;
    uint32_t                            stripeInfoCount;
    const VkRenderPassStripeInfoARM*    pStripeInfos;
} VkRenderPassStripeBeginInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stripeInfoCount` is the number of stripes in this render pass
    instance.
  * `pStripeInfos` is a pointer to an array of `stripeInfoCount`
    [VkRenderPassStripeInfoARM](VkRenderPassStripeInfoARM.md) structures describing the stripes used
    by the render pass instance.

## Description

This structure can be included in the `pNext` chain of
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
or [VkRenderingInfo](VkRenderingInfo.md)
to define how the render pass instance is split into stripes.

### Valid Usage
  * 
    `stripeInfoCount` must be less than or equal to
    `VkPhysicalDeviceRenderPassStripedPropertiesARM`::`maxRenderPassStripes`
  * 
    The `stripeArea` defined by each element of `pStripeInfos` must
    not overlap the `stripeArea` of any other element

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_STRIPE_BEGIN_INFO_ARM`
*  `pStripeInfos` must be a valid pointer to an array of `stripeInfoCount` valid [VkRenderPassStripeInfoARM](VkRenderPassStripeInfoARM.md) structures
*  `stripeInfoCount` must be greater than `0`

### Structure Chaining
Extends the structures::
  * [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_ARM_render_pass_striped, [VkRenderPassStripeInfoARM](VkRenderPassStripeInfoARM.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassStripeBeginInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderPassStripeInfoARM](VkRenderPassStripeInfoARM.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
