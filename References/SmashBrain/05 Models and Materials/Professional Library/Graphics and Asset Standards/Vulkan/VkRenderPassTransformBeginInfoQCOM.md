---
title: "VkRenderPassTransformBeginInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassTransformBeginInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassTransformBeginInfoQCOM - Structure describing transform parameters of a render pass instance

## C Specification

To begin a render pass instance with [render pass transform](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-renderpass-transform) enabled, add the
`VkRenderPassTransformBeginInfoQCOM` to the `pNext` chain of
[VkRenderPassBeginInfo](VkRenderPassBeginInfo.md) structure passed to the
[vkCmdBeginRenderPass](vkCmdBeginRenderPass.md) command specifying the render pass transform.

The `VkRenderPassTransformBeginInfoQCOM` structure is defined as:

```c
typedef struct VkRenderPassTransformBeginInfoQCOM {
    VkStructureType                  sType;
    const void*                      pNext;
    VkSurfaceTransformFlagBitsKHR    transform;
} VkRenderPassTransformBeginInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `transform` is a [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
    describing the transform to be applied to rasterization.

## Description

### Valid Usage
  * 
    `transform` must be `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`,
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, or
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`
  * 
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderPass` must have been created
    with [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)::`flags` containing
    `VK_RENDER_PASS_CREATE_TRANSFORM_BIT_QCOM`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_TRANSFORM_BEGIN_INFO_QCOM`

### Structure Chaining
Extends the structure::
  * [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)

## See Also

reflink:VK_QCOM_render_pass_transform, [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassTransformBeginInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md).
