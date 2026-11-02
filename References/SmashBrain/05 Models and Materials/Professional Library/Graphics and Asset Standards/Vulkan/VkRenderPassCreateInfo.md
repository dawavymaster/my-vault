---
title: "VkRenderPassCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassCreateInfo - Structure specifying parameters of a newly created render pass

## C Specification

The `VkRenderPassCreateInfo` structure is defined as:

WARNING: This functionality is superseded by VkRenderPassCreateInfo2. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassCreateInfo {
    VkStructureType                   sType;
    const void*                       pNext;
    VkRenderPassCreateFlags           flags;
    uint32_t                          attachmentCount;
    const VkAttachmentDescription*    pAttachments;
    uint32_t                          subpassCount;
    const VkSubpassDescription*       pSubpasses;
    uint32_t                          dependencyCount;
    const VkSubpassDependency*        pDependencies;
} VkRenderPassCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkRenderPassCreateFlagBits`.
  * `attachmentCount` is the number of attachments used by this render
    pass.
  * `pAttachments` is a pointer to an array of `attachmentCount`
    [VkAttachmentDescription](VkAttachmentDescription.md) structures describing the attachments used
    by the render pass.
  * `subpassCount` is the number of subpasses to create.
  * `pSubpasses` is a pointer to an array of `subpassCount`
    [VkSubpassDescription](VkSubpassDescription.md) structures describing each subpass.
  * `dependencyCount` is the number of memory dependencies between pairs
    of subpasses.
  * `pDependencies` is a pointer to an array of `dependencyCount`
    [VkSubpassDependency](VkSubpassDependency.md) structures describing dependencies between
    pairs of subpasses.

## Description

**NOTE**
Care should be taken to avoid a data race here; if any subpasses access
attachments with overlapping memory locations, and one of those accesses is
a write, a subpass dependency needs to be included between them.

### Valid Usage
  * 
    If the `attachment` member of any element of
    `pInputAttachments`, `pColorAttachments`,
    `pResolveAttachments` or `pDepthStencilAttachment`, or any
    element of `pPreserveAttachments` in any element of `pSubpasses`
    is not `VK_ATTACHMENT_UNUSED`, then it must be less than
    `attachmentCount`
  * 
    If the `pNext` chain includes a
    [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md) structure and the
    `fragmentDensityMapAttachment` member is not
    `VK_ATTACHMENT_UNUSED`, then `attachment` must be less than
    `attachmentCount`
  * 
    If the [`fragmentDensityMapLayered`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapLayered) feature is not enabled, `flags`
    must not contain
    `VK_RENDER_PASS_CREATE_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE`
  * 
    For any member of `pAttachments` with a `loadOp` equal to
    `VK_ATTACHMENT_LOAD_OP_CLEAR`, the first use of that attachment
    must not specify a `layout` equal to
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`
  * 
    For any member of `pAttachments` with a `stencilLoadOp` equal to
    `VK_ATTACHMENT_LOAD_OP_CLEAR`, the first use of that attachment
    must not specify a `layout` equal to
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`
  * 
    For any member of `pAttachments` with a `loadOp` equal to
    `VK_ATTACHMENT_LOAD_OP_CLEAR`, the first use of that attachment
    must not specify a `layout` equal to
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    For any member of `pAttachments` with a `stencilLoadOp` equal to
    `VK_ATTACHMENT_LOAD_OP_CLEAR`, the first use of that attachment
    must not specify a `layout` equal to
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `pNext` chain includes a
    [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md) structure, the
    `subpass` member of each element of its `pAspectReferences`
    member must be less than `subpassCount`
  * 
    If the `pNext` chain includes a
    [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md) structure, the
    `inputAttachmentIndex` member of each element of its
    `pAspectReferences` member must be less than the value of
    `inputAttachmentCount` in the element of `pSubpasses` identified
    by its `subpass` member
  * 
    If the `pNext` chain includes a
    [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md) structure, for any
    element of the `pInputAttachments` member of any element of
    `pSubpasses` where the `attachment` member is not
    `VK_ATTACHMENT_UNUSED`, the `aspectMask` member of the
    corresponding element of
    [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md)::`pAspectReferences`
    must only include aspects that are present in images of the format
    specified by the element of `pAttachments` at `attachment`
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, and its
    `subpassCount` member is not zero, that member must be equal to the
    value of `subpassCount`
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, if its
    `dependencyCount` member is not zero, it must be equal to
    `dependencyCount`
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, for each non-zero
    element of `pViewOffsets`, the `srcSubpass` and `dstSubpass`
    members of `pDependencies` at the same index must not be equal
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, for each element of
    `pDependencies` with a `dependencyFlags` member that does not
    include `VK_DEPENDENCY_VIEW_LOCAL_BIT`, the corresponding element of
    the `pViewOffsets` member of that
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) instance must be `0`
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, elements of its
    `pViewMasks` member must either all be `0`, or all not be `0`
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, and each element of its
    `pViewMasks` member is `0`, the `dependencyFlags` member of each
    element of `pDependencies` must not include
    `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    If the `pNext` chain includes a
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md) structure, and each element of its
    `pViewMasks` member is `0`, its `correlationMaskCount` member
    must be `0`
  * 
    For each element of `pDependencies`, if the `srcSubpass` is not
    `VK_SUBPASS_EXTERNAL`, all stage flags included in the
    `srcStageMask` member of that dependency must be
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT` or a pipeline stage supported
    by the [pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-types) identified by
    the `pipelineBindPoint` member of the source subpass
  * 
    For each element of `pDependencies`, if the `dstSubpass` is not
    `VK_SUBPASS_EXTERNAL`, all stage flags included in the
    `dstStageMask` member of that dependency must be
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT` or a pipeline stage supported
    by the [pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-types) identified by
    the `pipelineBindPoint` member of the destination subpass
  * 
    For each element of `pDependencies`, if its `srcSubpass` is not
    `VK_SUBPASS_EXTERNAL`, it must be less than `subpassCount`
  * 
    For each element of `pDependencies`, if its `dstSubpass` is not
    `VK_SUBPASS_EXTERNAL`, it must be less than `subpassCount`
  * 
    If any element of `pResolveAttachments` of any element of
    `pSubpasses` references an attachment description with a format of
    `VK_FORMAT_UNDEFINED`,
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` must not be included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If
    [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md)::`fragmentDensityMapAttachment`
    is not `VK_ATTACHMENT_UNUSED`,
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` must not be included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If any subpass preserves an attachment, there must be a subpass
    dependency from a prior subpass which uses or preserves that attachment

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md), [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md), [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), or [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkRenderPassCreateFlagBits` values
*  If `attachmentCount` is not `0`, `pAttachments` must be a valid pointer to an array of `attachmentCount` valid [VkAttachmentDescription](VkAttachmentDescription.md) structures
*  `pSubpasses` must be a valid pointer to an array of `subpassCount` valid [VkSubpassDescription](VkSubpassDescription.md) structures
*  If `dependencyCount` is not `0`, `pDependencies` must be a valid pointer to an array of `dependencyCount` valid [VkSubpassDependency](VkSubpassDependency.md) structures
*  `subpassCount` must be greater than `0`

## See Also

reflink:VK_VERSION_1_0, [VkAttachmentDescription](VkAttachmentDescription.md), tlink:VkRenderPassCreateFlags, [VkStructureType](VkStructureType.md), [VkSubpassDependency](VkSubpassDependency.md), [VkSubpassDescription](VkSubpassDescription.md), [vkCreateRenderPass](vkCreateRenderPass.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md), [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md), [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkStructureType](VkStructureType.md), [VkSubpassDependency](VkSubpassDependency.md), [VkSubpassDescription](VkSubpassDescription.md), [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md), [vkCreateRenderPass](vkCreateRenderPass.md).
