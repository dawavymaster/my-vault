---
title: "VkRenderPassBeginInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassBeginInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassBeginInfo - Structure specifying render pass begin information

## C Specification

The `VkRenderPassBeginInfo` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassBeginInfo {
    VkStructureType        sType;
    const void*            pNext;
    VkRenderPass           renderPass;
    VkFramebuffer          framebuffer;
    VkRect2D               renderArea;
    uint32_t               clearValueCount;
    const VkClearValue*    pClearValues;
} VkRenderPassBeginInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `renderPass` is the render pass to begin an instance of.
  * `framebuffer` is the framebuffer containing the attachments that are
    used with the render pass.
  * `renderArea` is the render area that is affected by the render pass
    instance, and is described in more detail below.
  * `clearValueCount` is the number of elements in `pClearValues`.
  * `pClearValues` is a pointer to an array of `clearValueCount`
    `VkClearValue` structures containing clear values for each
    attachment, if the attachment uses a `loadOp` value of
    `VK_ATTACHMENT_LOAD_OP_CLEAR` or if the attachment has a
    depth/stencil format and uses a `stencilLoadOp` value of
    `VK_ATTACHMENT_LOAD_OP_CLEAR`.
    The array is indexed by attachment number.
    Only elements corresponding to cleared attachments are used.
    Other elements of `pClearValues` are ignored.

## Description

`renderArea` is the render area that is affected by the render pass
instance.
The effects of attachment load, store, and multisample resolve operations
are restricted to the pixels whose x and y coordinates fall within the
render area on all attachments.
The render area extends to all layers of `framebuffer`.
The application must ensure (using scissor if necessary) that all rendering
is contained within the render area.
The render area, after any transform specified by
[VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md)::`transform` is applied, must
be contained within the framebuffer dimensions.

If [render pass transform](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-renderpass-transform) is
enabled, then `renderArea` must equal the framebuffer pre-transformed
dimensions.
After `renderArea` has been transformed by
[VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md)::`transform`, the resulting
render area must be equal to the framebuffer dimensions.

If multiview is enabled in `renderPass`, and the
[`multiviewPerViewRenderAreas`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewRenderAreas)
feature is enabled, and there is an instance of
[VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md) included in the
`pNext` chain with `perViewRenderAreaCount` not equal to `0`, then
the elements of
[VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md)::`pPerViewRenderAreas`
override `renderArea` and define a render area for each view.
In this case, `renderArea` must be an area at least as large as the
union of all the per-view render areas.

If the [`subpassShading`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subpassShading) feature is enabled,
then `renderArea` must equal the framebuffer dimensions.

**NOTE**
There may be a performance cost for using a render area smaller than the
framebuffer, unless it matches the render area granularity for the render
pass.

### Valid Usage
  * 
    `clearValueCount` must be greater than the largest attachment index
    in `renderPass` specifying a `loadOp` (or `stencilLoadOp`,
    if the attachment has a depth/stencil format) of
    `VK_ATTACHMENT_LOAD_OP_CLEAR`
  * 
    If `clearValueCount` is not `0`, `pClearValues` must be a valid
    pointer to an array of `clearValueCount` `VkClearValue` unions
  * 
    `renderPass` must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-compatibility) with
    the `renderPass` member of the [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)
    structure specified when creating `framebuffer`
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    `renderArea`.extent.width must be greater than 0
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    `renderArea`.extent.height must be greater than 0
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    `renderArea`.offset.x must be greater than or equal to 0
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    `renderArea`.offset.y must be greater than or equal to 0
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    $`renderArea`.offset.x {plus} `renderArea`.extent.width$
    must be less than or equal to
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`width` the `framebuffer` was
    created with
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    $`renderArea`.offset.y {plus} `renderArea`.extent.height$
    must be less than or equal to
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`height` the `framebuffer` was
    created with
  * 
    If the `pNext` chain contains
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), $`offset`.x {plus}
    `extent`.width$ of each element of `pDeviceRenderAreas` must be
    less than or equal to [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`width` the
    `framebuffer` was created with
  * 
    If the `pNext` chain contains
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), $`offset`.y {plus}
    `extent`.height$ of each element of `pDeviceRenderAreas` must
    be less than or equal to [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`height` the
    `framebuffer` was created with
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that did not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, and the `pNext` chain
    includes a `VkRenderPassAttachmentBeginInfo` structure, its
    `attachmentCount` must be zero
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the `attachmentCount` of
    a `VkRenderPassAttachmentBeginInfo` structure included in the
    `pNext` chain must be equal to the value of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`attachmentImageInfoCount`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must have been created on
    the same `VkDevice` as `framebuffer` and `renderPass`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a value of [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`
    equal to the `flags` member of the corresponding element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each `pAttachments`
    member of `VkRenderPassAttachmentBeginInfo` that is used as a
    resolve attachment by `renderPass` must not be bound to a
    `VkDeviceMemory` object allocated from a `VkMemoryHeap` with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    with [an inherited usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-inherited-usage) equal to
    the `usage` member of the corresponding element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    with a width equal to the `width` member of the corresponding
    element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    with a height equal to the `height` member of the corresponding
    element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a value of
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`subresourceRange`.layerCount equal to
    the `layerCount` member of the corresponding element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a value of
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` equal to the
    `viewFormatCount` member of the corresponding element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a set of elements in
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`pViewFormats` equal to the set
    of elements in the `pViewFormats` member of the corresponding
    element of
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)::`pAttachmentImageInfos`
    used to create `framebuffer`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a value of
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`format` equal to the corresponding
    value of [VkAttachmentDescription](VkAttachmentDescription.md)::`format` in `renderPass`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, and the
    [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) is `VK_FALSE`,
    the format of the color attachment for each subpass that includes an
    external format image as a resolve attachment must have a format equal
    to the value of
    [VkAndroidHardwareBufferFormatResolvePropertiesANDROID](VkAndroidHardwareBufferFormatResolvePropertiesANDROID.md)::`colorAttachmentFormat`
    as returned by a call to
    `vkGetAndroidHardwareBufferPropertiesANDROID` for the Android
    hardware buffer that was used to create the image view used as its
    resolve attachment
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a value of
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` equal to
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` in the `pNext`
    chain of the corresponding [VkAttachmentDescription2](VkAttachmentDescription2.md) structure used
    to create `renderPass`
  * 
    If `framebuffer` was created with a
    [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)::`flags` value that included
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of the
    `pAttachments` member of a `VkRenderPassAttachmentBeginInfo`
    structure included in the `pNext` chain must be a `VkImageView`
    of an image created with a value of
    [VkImageCreateInfo](VkImageCreateInfo.md)::`samples` equal to the corresponding value
    of [VkAttachmentDescription](VkAttachmentDescription.md)::`samples` in `renderPass`
    , or `VK_SAMPLE_COUNT_1_BIT` if `renderPass` was created with a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure in the
    `pNext` chain with `multisampledRenderToSingleSampledEnable`
    equal to `VK_TRUE`
  * 
    If the `pNext` chain includes
    [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md), `renderArea`.offset must
    equal $(0,0)$
  * 
    If the `pNext` chain includes
    [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md), `renderArea`.extent
    transformed by [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md)::`transform`
    must equal the `framebuffer` dimensions
  * 
    If the `perViewRenderAreaCount` member of a
    [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md) structure
    included in the `pNext` chain is not `0`, then the
    [`multiviewPerViewRenderAreas`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewRenderAreas) feature must be enabled
  * 
    If the `perViewRenderAreaCount` member of a
    [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md) structure
    included in the `pNext` chain is not `0`, then `renderArea`
    must specify a render area that includes the union of all per view
    render areas
  * 
    If the `pNext` chain contains a [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md)
    structure, the union of stripe areas defined by the elements of
    [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md)::`pStripeInfos` must cover the
    `renderArea`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_BEGIN_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md), `VkRenderPassAttachmentBeginInfo`, [VkRenderPassPerformanceCountersByRegionBeginInfoARM](VkRenderPassPerformanceCountersByRegionBeginInfoARM.md), [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md), [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), or [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `renderPass` must be a valid `VkRenderPass` handle
*  `framebuffer` must be a valid `VkFramebuffer` handle
*  Both of `framebuffer`, and `renderPass` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, `VkClearValue`, `VkFramebuffer`, `VkRect2D`, `VkRenderPass`, [VkStructureType](VkStructureType.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdBeginRenderPass2](vkCmdBeginRenderPass2.md), [vkCmdBeginRenderPass2](vkCmdBeginRenderPass2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassBeginInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatResolvePropertiesANDROID](VkAndroidHardwareBufferFormatResolvePropertiesANDROID.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md), [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md), [VkRenderPassPerformanceCountersByRegionBeginInfoARM](VkRenderPassPerformanceCountersByRegionBeginInfoARM.md), [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md), [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md), [VkStructureType](VkStructureType.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdBeginRenderPass2](vkCmdBeginRenderPass2.md).
