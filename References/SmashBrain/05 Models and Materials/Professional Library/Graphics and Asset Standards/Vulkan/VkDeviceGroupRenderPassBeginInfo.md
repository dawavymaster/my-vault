---
title: "VkDeviceGroupRenderPassBeginInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupRenderPassBeginInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceGroupRenderPassBeginInfo - Set the initial device mask and render areas for a render pass instance

## C Specification

If the `pNext` chain of [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
or [VkRenderingInfo](VkRenderingInfo.md)
includes a `VkDeviceGroupRenderPassBeginInfo` structure, then that
structure includes a device mask and set of render areas for the render pass
instance.

The `VkDeviceGroupRenderPassBeginInfo` structure is defined as:

```c
typedef struct VkDeviceGroupRenderPassBeginInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           deviceMask;
    uint32_t           deviceRenderAreaCount;
    const VkRect2D*    pDeviceRenderAreas;
} VkDeviceGroupRenderPassBeginInfo;
```

```c
typedef VkDeviceGroupRenderPassBeginInfo VkDeviceGroupRenderPassBeginInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `deviceMask` is the device mask for the render pass instance.
  * `deviceRenderAreaCount` is the number of elements in the
    `pDeviceRenderAreas` array.
  * `pDeviceRenderAreas` is a pointer to an array of `VkRect2D`
    structures defining the render area for each physical device.

## Description

The `deviceMask` serves several purposes.
It is an upper bound on the set of physical devices that can be used during
the render pass instance, and the initial device mask when the render pass
instance begins.
In addition, commands transitioning to the next subpass in a render pass
instance and commands ending the render pass instance, and, accordingly
render pass [load](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations),
[store](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations), and [multisample resolve](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations) operations and subpass dependencies corresponding to
the render pass instance, are executed on the physical devices included in
the device mask provided here.

If `deviceRenderAreaCount` is not zero, then the elements of
`pDeviceRenderAreas` override the value of
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea`, and provide a render area
specific to each physical device.
These render areas serve the same purpose as
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea`, including controlling the
region of attachments that are cleared by `VK_ATTACHMENT_LOAD_OP_CLEAR`
and that are resolved into resolve attachments.

If this structure is not present, the render pass instance's device mask is
the value of [VkDeviceGroupCommandBufferBeginInfo](VkDeviceGroupCommandBufferBeginInfo.md)::`deviceMask`.
If this structure is not present or if `deviceRenderAreaCount` is zero,
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderArea` is used for all physical
devices.

### Valid Usage
  * 
    `deviceMask` must be a valid device mask value
  * 
    `deviceMask` must not be zero
  * 
    `deviceMask` must be a subset of the command buffer's initial
    device mask
  * 
    `deviceRenderAreaCount` must either be zero or equal to the number
    of physical devices in the logical device
  * 
    The `offset`.x member of any element of `pDeviceRenderAreas`
    must be greater than or equal to 0
  * 
    The `offset`.y member of any element of `pDeviceRenderAreas`
    must be greater than or equal to 0
  * 
    The sum of the `offset`.x and `extent`.width members of any
    element of `pDeviceRenderAreas` must be less than or equal to
    [`maxFramebufferWidth`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferWidth)
  * 
    The sum of the `offset`.y and `extent`.height members of any
    element of `pDeviceRenderAreas` must be less than or equal to
    [`maxFramebufferHeight`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferHeight)
  * 
    The `extent`.width member of any element of `pDeviceRenderAreas`
    must be greater than 0
  * 
    The `extent`.height member of any element of
    `pDeviceRenderAreas` must be greater than 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_RENDER_PASS_BEGIN_INFO`
*  If `deviceRenderAreaCount` is not `0`, `pDeviceRenderAreas` must be a valid pointer to an array of `deviceRenderAreaCount` `VkRect2D` structures

### Structure Chaining
Extends the structures::
  * [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, `VkRect2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupRenderPassBeginInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceGroupCommandBufferBeginInfo](VkDeviceGroupCommandBufferBeginInfo.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
