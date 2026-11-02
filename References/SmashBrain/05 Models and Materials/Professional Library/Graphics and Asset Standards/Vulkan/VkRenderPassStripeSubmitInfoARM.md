---
title: "VkRenderPassStripeSubmitInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassStripeSubmitInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassStripeSubmitInfoARM - Structure specifying striped rendering submit information

## C Specification

The `VkRenderPassStripeSubmitInfoARM` structure is defined as:

```c
typedef struct VkRenderPassStripeSubmitInfoARM {
    VkStructureType                 sType;
    const void*                     pNext;
    uint32_t                        stripeSemaphoreInfoCount;
    const VkSemaphoreSubmitInfo*    pStripeSemaphoreInfos;
} VkRenderPassStripeSubmitInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stripeSemaphoreInfoCount` is the number of semaphores used to
    signal stripe completion in the render pass instances in the submitted
    command buffer.
  * `pStripeSemaphoreInfos` is a pointer to an array of
    `stripeSemaphoreInfoCount` [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) structures
    describing the semaphores used to signal stripe completion.

## Description

This structure can be included in the `pNext` chain of
[VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md) to provide a set of semaphores to be
signaled for each striped render pass instance.

The elements of `pStripeSemaphoreInfos` are mapped to render pass
instances in [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md)::`commandBuffer` in
submission order and in stripe order within each render pass instance.
Each semaphore in `pStripeSemaphoreInfos` is signaled when the
implementation has completed execution of the associated stripe.
In a render pass instance that has multiview enabled, the stripe includes
all views in the view mask.
In a render pass instance with `layerCount` greater than 1, the stripe
includes all layers.

Render pass instances that specify the `VK_RENDERING_RESUMING_BIT` will
not have any elements of `pStripeSemaphoreInfos` mapped to them.
Instead, for suspending and resuming render pass instances, this mapping is
done for the first suspending render pass instance, and the per-stripe
semaphores are only signaled for the last resuming render pass instance.

### Valid Usage
  * 
    The `semaphore` member of each element of
    `pStripeSemaphoreInfos` must have been created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_BINARY`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_STRIPE_SUBMIT_INFO_ARM`
*  `pStripeSemaphoreInfos` must be a valid pointer to an array of `stripeSemaphoreInfoCount` valid [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) structures
*  `stripeSemaphoreInfoCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md)

## See Also

reflink:VK_ARM_render_pass_striped, [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassStripeSubmitInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md), [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkStructureType](VkStructureType.md).
