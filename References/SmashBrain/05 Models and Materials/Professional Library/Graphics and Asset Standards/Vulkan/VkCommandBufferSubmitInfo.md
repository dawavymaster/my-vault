---
title: "VkCommandBufferSubmitInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferSubmitInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCommandBufferSubmitInfo - Structure specifying a command buffer submission

## C Specification

The `VkCommandBufferSubmitInfo` structure is defined as:

```c
typedef struct VkCommandBufferSubmitInfo {
    VkStructureType    sType;
    const void*        pNext;
    VkCommandBuffer    commandBuffer;
    uint32_t           deviceMask;
} VkCommandBufferSubmitInfo;
```

```c
typedef VkCommandBufferSubmitInfo VkCommandBufferSubmitInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `commandBuffer` is a [VkCommandBuffer](VkCommandBuffer.md) to be submitted for
    execution.
  * `deviceMask` is a bitmask indicating which devices in a device group
    execute the command buffer.
    A `deviceMask` of `0` is equivalent to setting all bits
    corresponding to valid devices in the group to `1`.

## Description

### Valid Usage
  * 
    `commandBuffer` must not have been allocated with
    `VK_COMMAND_BUFFER_LEVEL_SECONDARY`
  * 
    If `deviceMask` is not `0`, it must be a valid device mask
  * 
    If any render pass instance in `commandBuffer` was recorded with a
    [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md) structure in its `pNext` chain
    and did not specify the `VK_RENDERING_RESUMING_BIT` flag, a
    [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md) must be included in the
    `pNext` chain
  * 
    If a [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md) is included in the
    `pNext` chain, the value of
    [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md)::`stripeSemaphoreInfoCount`
    must be equal to the sum of the
    [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md)::`stripeInfoCount` parameters
    provided to render pass instances recorded in `commandBuffer` that
    did not specify the `VK_RENDERING_RESUMING_BIT` flag

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_SUBMIT_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo2](VkSubmitInfo2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferSubmitInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo2](VkSubmitInfo2.md).
