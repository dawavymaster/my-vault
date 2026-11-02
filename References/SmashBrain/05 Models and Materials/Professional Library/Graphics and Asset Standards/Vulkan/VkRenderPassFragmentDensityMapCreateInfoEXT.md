---
title: "VkRenderPassFragmentDensityMapCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassFragmentDensityMapCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassFragmentDensityMapCreateInfoEXT - Structure containing fragment density map attachment for render pass

## C Specification

If the [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)::`pNext` chain includes a
`VkRenderPassFragmentDensityMapCreateInfoEXT` structure, then that
structure includes a fragment density map attachment for the render pass.

The `VkRenderPassFragmentDensityMapCreateInfoEXT` structure is defined
as:

WARNING: This functionality is superseded by Vulkan Version 1.4 and `VK_KHR_dynamic_rendering_local_read`. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassFragmentDensityMapCreateInfoEXT {
    VkStructureType          sType;
    const void*              pNext;
    VkAttachmentReference    fragmentDensityMapAttachment;
} VkRenderPassFragmentDensityMapCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `fragmentDensityMapAttachment` is the fragment density map to use
    for the render pass.

## Description

The fragment density map is read at an implementation-dependent time with
the following constraints determined by the attachment's image view
`flags`:

  * `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DYNAMIC_BIT_EXT`
    specifies that the fragment density map will be read by the device
    during `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DEFERRED_BIT_EXT`
    specifies that the fragment density map will be read by the host during
    [vkEndCommandBuffer](vkEndCommandBuffer.md) of the primary command buffer that the render
    pass is recorded into
  * Otherwise the fragment density map will be read by the host during
    [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md)

The fragment density map may additionally be read by the device during
`VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT` for any mode.

If this structure is not present, it is as if
`fragmentDensityMapAttachment` was given as `VK_ATTACHMENT_UNUSED`.

### Valid Usage
  * 
    If `fragmentDensityMapAttachment` is not `VK_ATTACHMENT_UNUSED`,
    `fragmentDensityMapAttachment` must not be an element of
    [VkSubpassDescription](VkSubpassDescription.md)::`pInputAttachments`,
    [VkSubpassDescription](VkSubpassDescription.md)::`pColorAttachments`,
    [VkSubpassDescription](VkSubpassDescription.md)::`pResolveAttachments`,
    [VkSubpassDescription](VkSubpassDescription.md)::`pDepthStencilAttachment`, or
    [VkSubpassDescription](VkSubpassDescription.md)::`pPreserveAttachments` for any subpass
  * 
    If `fragmentDensityMapAttachment` is not `VK_ATTACHMENT_UNUSED`,
    `layout` must be equal to
    `VK_IMAGE_LAYOUT_FRAGMENT_DENSITY_MAP_OPTIMAL_EXT`, or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If `fragmentDensityMapAttachment` is not `VK_ATTACHMENT_UNUSED`,
    `fragmentDensityMapAttachment` must reference an attachment with a
    `loadOp` equal to `VK_ATTACHMENT_LOAD_OP_LOAD` or
    `VK_ATTACHMENT_LOAD_OP_DONT_CARE`
  * 
    If `fragmentDensityMapAttachment` is not `VK_ATTACHMENT_UNUSED`,
    `fragmentDensityMapAttachment` must reference an attachment with a
    `storeOp` equal to `VK_ATTACHMENT_STORE_OP_DONT_CARE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_FRAGMENT_DENSITY_MAP_CREATE_INFO_EXT`
*  `fragmentDensityMapAttachment` must be a valid `VkAttachmentReference` structure

### Structure Chaining
Extends the structures::
  * [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)
  * [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)

## See Also

reflink:VK_EXT_fragment_density_map, `VkAttachmentReference`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassFragmentDensityMapCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription](VkSubpassDescription.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkEndCommandBuffer](vkEndCommandBuffer.md).
