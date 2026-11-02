---
title: "VkRenderPassCreateInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassCreateInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderPassCreateInfo2 - Structure specifying parameters of a newly created render pass

## C Specification

The `VkRenderPassCreateInfo2` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassCreateInfo2 {
    VkStructureType                    sType;
    const void*                        pNext;
    VkRenderPassCreateFlags            flags;
    uint32_t                           attachmentCount;
    const VkAttachmentDescription2*    pAttachments;
    uint32_t                           subpassCount;
    const VkSubpassDescription2*       pSubpasses;
    uint32_t                           dependencyCount;
    const VkSubpassDependency2*        pDependencies;
    uint32_t                           correlatedViewMaskCount;
    const uint32_t*                    pCorrelatedViewMasks;
} VkRenderPassCreateInfo2;
```

```c
typedef VkRenderPassCreateInfo2 VkRenderPassCreateInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkRenderPassCreateFlagBits`.
  * `attachmentCount` is the number of attachments used by this render
    pass.
  * `pAttachments` is a pointer to an array of `attachmentCount`
    [VkAttachmentDescription2](VkAttachmentDescription2.md) structures describing the attachments
    used by the render pass.
  * `subpassCount` is the number of subpasses to create.
  * `pSubpasses` is a pointer to an array of `subpassCount`
    [VkSubpassDescription2](VkSubpassDescription2.md) structures describing each subpass.
  * `dependencyCount` is the number of dependencies between pairs of
    subpasses.
  * `pDependencies` is a pointer to an array of `dependencyCount`
    [VkSubpassDependency2](VkSubpassDependency2.md) structures describing dependencies between
    pairs of subpasses.
  * `correlatedViewMaskCount` is the number of correlation masks.
  * `pCorrelatedViewMasks` is a pointer to an array of view masks
    indicating sets of views that may be more efficient to render
    concurrently.

## Description

Parameters defined by this structure with the same name as those in
[VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) have the identical effect to those parameters;
the child structures are variants of those used in
[VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) which add `sType` and `pNext`
parameters, allowing them to be extended.

If the [VkSubpassDescription2](VkSubpassDescription2.md)::`viewMask` member of any element of
`pSubpasses` is not zero, _multiview_ functionality is considered to be
enabled for this render pass.

`correlatedViewMaskCount` and `pCorrelatedViewMasks` have the same
effect as [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`correlationMaskCount`
and [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pCorrelationMasks`,
respectively.

### Valid Usage
  * 
    If any two subpasses operate on attachments with overlapping ranges of
    the same `VkDeviceMemory` object, and at least one subpass writes to
    that area of `VkDeviceMemory`, a subpass dependency must be
    included (either directly or via some intermediate subpasses) between
    them
  * 
    If the `attachment` member of any element of
    `pInputAttachments`, `pColorAttachments`,
    `pResolveAttachments` or `pDepthStencilAttachment`, or the
    attachment indexed by any element of `pPreserveAttachments` in any
    element of `pSubpasses` is bound to a range of a
    `VkDeviceMemory` object that overlaps with any other attachment in
    any subpass (including the same subpass), the
    [VkAttachmentDescription2](VkAttachmentDescription2.md) structures describing them must include
    `VK_ATTACHMENT_DESCRIPTION_MAY_ALIAS_BIT` in `flags`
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
    If the `pSubpasses` `pNext` chain includes a
    [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md) structure and the
    `pDepthStencilResolveAttachment` member is not `NULL` and does not
    have the value `VK_ATTACHMENT_UNUSED`, then `attachment` must
    be less than `attachmentCount`
  * 
    If the `pSubpasses` `pNext` chain includes a
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) structure and the
    `pFragmentShadingRateAttachment` member is not `NULL` and does not
    have the value `VK_ATTACHMENT_UNUSED`, then `attachment` must
    be less than `attachmentCount`
  * 
    For any member of `pAttachments` with a `loadOp` equal to
    `VK_ATTACHMENT_LOAD_OP_CLEAR`, the first use of that attachment
    must not specify a `layout` equal to
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    For any member of `pAttachments` with a `stencilLoadOp` equal to
    `VK_ATTACHMENT_LOAD_OP_CLEAR`, the first use of that attachment
    must not specify a `layout` equal to
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`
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
    The set of bits included in any element of `pCorrelatedViewMasks`
    must not overlap with the set of bits included in any other element of
    `pCorrelatedViewMasks`
  * 
    If the [VkSubpassDescription2](VkSubpassDescription2.md)::`viewMask` member of all
    elements of `pSubpasses` is `0`, `correlatedViewMaskCount` must
    be `0`
  * 
    The [VkSubpassDescription2](VkSubpassDescription2.md)::`viewMask` member of all elements
    of `pSubpasses` must either all be `0`, or all not be `0`
  * 
    If the [VkSubpassDescription2](VkSubpassDescription2.md)::`viewMask` member of all
    elements of `pSubpasses` is `0`, the `dependencyFlags` member of
    any element of `pDependencies` must not include
    `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    For each element of `pDependencies` where its `srcSubpass`
    member equals its `dstSubpass` member, if the `viewMask` member
    of the corresponding element of `pSubpasses` includes more than one
    bit, its `dependencyFlags` member must include
    `VK_DEPENDENCY_VIEW_LOCAL_BIT`
  * 
    If the `attachment` member of any element of the
    `pInputAttachments` member of any element of `pSubpasses` is not
    `VK_ATTACHMENT_UNUSED`, the `aspectMask` member of that element
    of `pInputAttachments` must only include aspects that are present
    in images of the format specified by the element of `pAttachments`
    specified by `attachment`
  * 
    The `srcSubpass` member of each element of `pDependencies` must
    be less than `subpassCount`
  * 
    The `dstSubpass` member of each element of `pDependencies` must
    be less than `subpassCount`
  * 
    If any element of `pAttachments` is used as a fragment shading rate
    attachment in any subpass, it must not be used as any other attachment
    in the render pass
  * 
    If any element of `pAttachments` is used as a fragment shading rate
    attachment, the `loadOp` for that attachment must not be
    `VK_ATTACHMENT_LOAD_OP_CLEAR`
  * 
    If `flags` includes `VK_RENDER_PASS_CREATE_TRANSFORM_BIT_QCOM`,
    an element of `pSubpasses` includes an instance of
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) in its `pNext` chain,
    and the `pFragmentShadingRateAttachment` member of that structure is
    not equal to `NULL`, the `attachment` member of
    `pFragmentShadingRateAttachment` must be `VK_ATTACHMENT_UNUSED`
  * 
    If any element of `pAttachments` is used as a fragment shading rate
    attachment in any subpass, it must have an image format whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain
    `VK_FORMAT_FEATURE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `attachment` member of the `pDepthStencilAttachment`
    member of an element of `pSubpasses` is not
    `VK_ATTACHMENT_UNUSED`, the `layout` member of that same
    structure is either `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`, and the `pNext` chain
    of that structure does not include a
    `VkAttachmentReferenceStencilLayout` structure, then the element of
    `pAttachments` with an index equal to `attachment` must not
    have a `format` that includes both depth and stencil components
  * 
    If the `attachment` member of the `pDepthStencilAttachment`
    member of an element of `pSubpasses` is not
    `VK_ATTACHMENT_UNUSED` and the `layout` member of that same
    structure is either `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`, then the element of
    `pAttachments` with an index equal to `attachment` must have a
    `format` that includes only a stencil component
  * 
    If the `attachment` member of the `pDepthStencilAttachment`
    member of an element of `pSubpasses` is not
    `VK_ATTACHMENT_UNUSED` and the `layout` member of that same
    structure is either `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`, then the element of
    `pAttachments` with an index equal to `attachment` must not
    have a `format` that includes only a stencil component
  * 
    If any element of `pResolveAttachments` of any element of
    `pSubpasses` references an attachment description with a format of
    `VK_FORMAT_UNDEFINED`,
    [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md)::`fragmentDensityMapAttachment`->attachment
    must be `VK_ATTACHMENT_UNUSED`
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
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_CREATE_INFO_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkRenderPassCreationControlEXT](VkRenderPassCreationControlEXT.md), `VkRenderPassCreationFeedbackCreateInfoEXT`, [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), or [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkRenderPassCreateFlagBits` values
*  If `attachmentCount` is not `0`, `pAttachments` must be a valid pointer to an array of `attachmentCount` valid [VkAttachmentDescription2](VkAttachmentDescription2.md) structures
*  `pSubpasses` must be a valid pointer to an array of `subpassCount` valid [VkSubpassDescription2](VkSubpassDescription2.md) structures
*  If `dependencyCount` is not `0`, `pDependencies` must be a valid pointer to an array of `dependencyCount` valid [VkSubpassDependency2](VkSubpassDependency2.md) structures
*  If `correlatedViewMaskCount` is not `0`, `pCorrelatedViewMasks` must be a valid pointer to an array of `correlatedViewMaskCount` `uint32_t` values
*  `subpassCount` must be greater than `0`

## See Also

reflink:VK_KHR_create_renderpass2, reflink:VK_VERSION_1_2, [VkAttachmentDescription2](VkAttachmentDescription2.md), tlink:VkRenderPassCreateFlags, [VkStructureType](VkStructureType.md), [VkSubpassDependency2](VkSubpassDependency2.md), [VkSubpassDescription2](VkSubpassDescription2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassCreateInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassCreationControlEXT](VkRenderPassCreationControlEXT.md), [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md), [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkStructureType](VkStructureType.md), [VkSubpassDependency2](VkSubpassDependency2.md), [VkSubpassDescription2](VkSubpassDescription2.md), [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md), [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md), [vkCreateRenderPass2](vkCreateRenderPass2.md).
