---
title: "VkCommandBufferBeginInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferBeginInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandBufferBeginInfo - Structure specifying a command buffer begin operation

## C Specification

The `VkCommandBufferBeginInfo` structure is defined as:

```c
typedef struct VkCommandBufferBeginInfo {
    VkStructureType                          sType;
    const void*                              pNext;
    VkCommandBufferUsageFlags                flags;
    const VkCommandBufferInheritanceInfo*    pInheritanceInfo;
} VkCommandBufferBeginInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkCommandBufferUsageFlagBits`
    specifying usage behavior for the command buffer.
  * `pInheritanceInfo` is a pointer to a
    [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) structure, used if
    `commandBuffer` is a secondary command buffer.
    If this is a primary command buffer, then this value is ignored.

## Description

### Valid Usage
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support graphics operations
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`, the
    `framebuffer` member of `pInheritanceInfo` must be either
    dlink:VK_NULL_HANDLE, or a valid `VkFramebuffer` that is compatible
    with the `renderPass` member of `pInheritanceInfo`
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT` and the
    [`dynamicRendering`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRendering) feature is not
    enabled, the `renderPass` member of `pInheritanceInfo` must not
    be dlink:VK_NULL_HANDLE
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT` and the
    `renderPass` member of `pInheritanceInfo` is
    dlink:VK_NULL_HANDLE, the `pNext` chain of `pInheritanceInfo`
    must include a [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md) structure
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`, the
    `renderPass` member of `pInheritanceInfo` is
    dlink:VK_NULL_HANDLE, and the `pNext` chain of
    `pInheritanceInfo` includes a [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md)
    or `VkAttachmentSampleCountInfoNV` structure, the
    `colorAttachmentCount` member of that structure must be equal to
    the value of
    [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md)::`colorAttachmentCount`
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
    and the `renderPass` member of `pInheritanceInfo` is not
    dlink:VK_NULL_HANDLE,
    the `renderPass` member of `pInheritanceInfo` must be a valid
    `VkRenderPass`
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
    and the `renderPass` member of `pInheritanceInfo` is not
    dlink:VK_NULL_HANDLE,
    the `subpass` member of `pInheritanceInfo` must be a valid
    subpass index within the `renderPass` member of
    `pInheritanceInfo`
  * 
    If `flags` contains
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
    , the `renderPass` member of `pInheritanceInfo` is not
    dlink:VK_NULL_HANDLE,
    and `renderPass` was created with [tile
    shading enabled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading), `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM`
    must be included in
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If `flags` does not contain
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`
    , the `renderPass` member of `pInheritanceInfo` is
    dlink:VK_NULL_HANDLE,
    or `renderPass` was not created with tile shading enabled,
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` must not be included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` is included in
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`,
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`tileApronSize` must
    be equal to the `tileApronSize` used to create `renderPass`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkDeviceGroupCommandBufferBeginInfo](VkDeviceGroupCommandBufferBeginInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkCommandBufferUsageFlagBits` values

## See Also

reflink:VK_VERSION_1_0, [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), tlink:VkCommandBufferUsageFlags, [VkStructureType](VkStructureType.md), `vkBeginCommandBuffer`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferBeginInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkDeviceGroupCommandBufferBeginInfo](VkDeviceGroupCommandBufferBeginInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkStructureType](VkStructureType.md).
