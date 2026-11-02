---
title: "VkFramebufferCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkFramebufferCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFramebufferCreateInfo - Structure specifying parameters of a newly created framebuffer

## C Specification

The `VkFramebufferCreateInfo` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkFramebufferCreateInfo {
    VkStructureType             sType;
    const void*                 pNext;
    VkFramebufferCreateFlags    flags;
    VkRenderPass                renderPass;
    uint32_t                    attachmentCount;
    const VkImageView*          pAttachments;
    uint32_t                    width;
    uint32_t                    height;
    uint32_t                    layers;
} VkFramebufferCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkFramebufferCreateFlagBits`.
  * `renderPass` is a render pass defining what render passes the
    framebuffer will be compatible with.
    See [Render Pass Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-compatibility) for details.
    The implementation must not access this object outside of the duration
    of the command this structure is passed to.
  * `attachmentCount` is the number of attachments.
  * `pAttachments` is a pointer to an array of `VkImageView`
    handles, each of which will be used as the corresponding attachment in a
    render pass instance.
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, this
    parameter is ignored.
  * `width`, `height` and `layers` define the dimensions of the
    framebuffer.
    If the render pass uses multiview, then `layers` must be one and
    each attachment requires a number of layers that is greater than the
    maximum bit index set in the view mask in the subpasses in which it is
    used.

## Description

For any depth/stencil attachments used by this framebuffer in
`pAttachments`,
or set later through
`VkRenderPassAttachmentBeginInfoKHR`::`pAttachments`,
the `aspectMask` is ignored.

It is legal for a subpass to use no color or depth/stencil attachments,
either because it has no attachment references or because all of them are
`VK_ATTACHMENT_UNUSED`.
This kind of subpass can use shader side effects such as image stores and
atomics to produce an output.
In this case, the subpass continues to use the `width`, `height`,
and `layers` of the framebuffer to define the dimensions of the
rendering area, and the `rasterizationSamples` from each pipeline's
[VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) to define the number of samples
used in rasterization; however, if
[VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md)::`variableMultisampleRate` is
`VK_FALSE`, then all pipelines to be bound with the subpass must have
the same value for
[VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`rasterizationSamples`.
In all such cases, `rasterizationSamples` must be a valid
[VkSampleCountFlagBits](VkSampleCountFlagBits.md) value that is set in
[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`framebufferNoAttachmentsSampleCounts`.

### Valid Usage
  * 
    `attachmentCount` must be equal to the attachment count specified
    in `renderPass`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT` and `attachmentCount` is
    not `0`, `pAttachments` must be a valid pointer to an array of
    `attachmentCount` valid `VkImageView` handles
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as a color attachment or resolve
    attachment by `renderPass` must have been created with the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` usage flag set
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as a depth/stencil attachment by
    `renderPass` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as a depth/stencil resolve attachment by
    `renderPass` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If `renderpass` is not dlink:VK_NULL_HANDLE, `flags` does not
    include `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as an input attachment by
    `renderPass` must have been created with the
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flag set
  * 
    Each element of `pAttachments` that is used as a fragment density
    map attachment by `renderPass` must not have been created with a
    `flags` value including `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`
  * 
    If `renderPass` has a fragment density map attachment and the
    [`fragmentDensityMapNonSubsampledImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapNonSubsampledImages) feature is not enabled,
    each element of `pAttachments` must have been created with a
    `flags` value including `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`
    unless that element is the fragment density map attachment
  * 
    If `renderPass` was created with
    `VK_RENDER_PASS_CREATE_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE`, then
    `layers` must be less than or equal to
    [`maxFragmentDensityMapLayers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentDensityMapLayers)
  * 
    If flags does not include VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT, then each
    element of `pAttachments` that is used as a resolve attachment by
    `renderPass` must not be bound to a `VkDeviceMemory` object
    allocated from a `VkMemoryHeap` with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` must have been created with a [VkFormat](VkFormat.md) value
    that matches the [VkFormat](VkFormat.md) specified by the corresponding
    [VkAttachmentDescription](VkAttachmentDescription.md) in `renderPass`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` must have been created with a `samples` value
    that matches the `samples` value specified by the corresponding
    [VkAttachmentDescription](VkAttachmentDescription.md) in `renderPass`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as an input, color, resolve, or
    depth/stencil attachment by `renderPass` must have been created
    with a [VkImageCreateInfo](VkImageCreateInfo.md)::`extent`.width greater than or equal
    to `width`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as an input, color, resolve, or
    depth/stencil attachment by `renderPass` must have been created
    with a [VkImageCreateInfo](VkImageCreateInfo.md)::`extent`.height greater than or
    equal to `height`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as an input, color, resolve, or
    depth/stencil attachment by `renderPass` must have been created
    with a [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`subresourceRange`.layerCount
    greater than or equal to `layers`
  * 
    If `renderPass` was specified with non-zero view masks, each element
    of `pAttachments` that is used as an input, color, resolve, or
    depth/stencil attachment by `renderPass` must have a
    `layerCount` greater than the index of the most significant bit set
    in any of those view masks
  * 
    Each element of `pAttachments` that is referenced by
    `fragmentDensityMapAttachment` must have a `layerCount` equal
    to `1`
    or if `renderPass` was specified with non-zero view masks, greater
    than the index of the most significant bit set in any of those view
    masks
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, an element of
    `pAttachments` that is referenced by
    `fragmentDensityMapAttachment` must have a width at least as large
    as
    $\left\lceil{\frac{width}{maxFragmentDensityTexelSize_{width}}}\right\rceil$
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, an element of
    `pAttachments` that is referenced by
    `fragmentDensityMapAttachment` must have a height at least as large
    as
    $\left\lceil{\frac{height}{maxFragmentDensityTexelSize_{height}}}\right\rceil$
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, and `renderPass` was
    specified with non-zero view masks, each element of `pAttachments`
    that is used as a [fragment
    shading rate attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) by `renderPass` must have a
    `layerCount` that is either `1`, or greater than the index of the
    most significant bit set in any of those view masks
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, and `renderPass` was not
    specified with non-zero view masks, each element of `pAttachments`
    that is used as a [fragment
    shading rate attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) by `renderPass` must have a
    `layerCount` that is either `1`, or greater than `layers`
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0,
    `flags` does not include `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`,
    an element of `pAttachments` that is used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) must have a width at least as large as
    ${lceil}`width` / `texelWidth`{rceil}$, where `texelWidth`
    is the largest value of `shadingRateAttachmentTexelSize`.width in a
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) which references that
    attachment
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0,
    `flags` does not include `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`,
    an element of `pAttachments` that is used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) must have a height at least as large as
    ${lceil}`height` / `texelHeight`{rceil}$, where
    `texelHeight` is the largest value of
    `shadingRateAttachmentTexelSize`.height in a
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) which references that
    attachment
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` must only specify a single mip level
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` must have been created with the identity swizzle
  * 
    `width` must be greater than `0`
  * 
    `width` must be less than or equal to [`maxFramebufferWidth`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferWidth)
  * 
    `height` must be greater than `0`
  * 
    `height` must be less than or equal to
    [`maxFramebufferHeight`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferHeight)
  * 
    `layers` must be greater than `0`
  * 
    `layers` must be less than or equal to
    [`maxFramebufferLayers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferLayers)
  * 
    If `renderPass` was specified with non-zero view masks, `layers`
    must be `1`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is a 2D or 2D array image view taken from a 3D
    image must not be a depth/stencil format
  * 
    If the [`imagelessFramebuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imagelessFramebuffer)
    feature is not enabled, `flags` must not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `pNext` chain must include a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `attachmentImageInfoCount` member of a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the `pNext`
    chain must be equal to either zero or `attachmentCount`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `width` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the
    `pNext` chain that is used as an input, color, resolve, or
    depth/stencil attachment in `renderPass` must be greater than or
    equal to `width`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `height` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the
    `pNext` chain that is used as an input, color, resolve, or
    depth/stencil attachment in `renderPass` must be greater than or
    equal to `height`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `width` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the
    `pNext` chain that is referenced by
    [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md)::`fragmentDensityMapAttachment`
    in `renderPass` must be greater than or equal to
    $\left\lceil{\frac{width}{maxFragmentDensityTexelSize_{width}}}\right\rceil$
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `height` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included
    in the `pNext` chain that is referenced by
    [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md)::`fragmentDensityMapAttachment`
    in `renderPass` must be greater than or equal to
    $\left\lceil{\frac{height}{maxFragmentDensityTexelSize_{height}}}\right\rceil$
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0, and
    `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `width` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the
    `pNext` chain that is used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) must be greater than or equal to ${lceil}`width` /
    `texelWidth`{rceil}$, where `texelWidth` is the largest value of
    `shadingRateAttachmentTexelSize`.width in a
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) which references that
    attachment
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0, and
    `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `height` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the
    `pNext` chain that is used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) must be greater than or equal to ${lceil}`height`
    / `texelHeight`{rceil}$, where `texelHeight` is the largest value
    of `shadingRateAttachmentTexelSize`.height in a
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) which references that
    attachment
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `layerCount` member of any element of the
    `pAttachmentImageInfos` member of a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the `pNext`
    chain that is used as a [fragment shading rate attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) must be either `1`, or greater than
    or equal to `layers`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT` and
    `renderPass` was specified with non-zero view masks, the
    `layerCount` member of any element of the
    `pAttachmentImageInfos` member of a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure in the `pNext`
    chain that is used as a [fragment shading rate attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment) must be either `1`, or greater than
    the index of the most significant bit set in any of those view masks
  * 
    If multiview is enabled for `renderPass` and `flags` includes
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the `layerCount` member
    of any element of the `pAttachmentImageInfos` member of a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included in the
    `pNext` chain used as an input, color, resolve, or depth/stencil
    attachment in `renderPass` must be greater than the maximum bit
    index set in the view mask in the subpasses in which it is used in
    `renderPass`
  * 
    If
    multiview is not enabled for `renderPass` and
    `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `layerCount` member of any element of the
    `pAttachmentImageInfos` member of a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included in the
    `pNext` chain used as an input, color, resolve, or depth/stencil
    attachment in `renderPass` must be greater than or equal to
    `layers`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `usage` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included
    in the `pNext` chain that refers to an attachment used as a color
    attachment or resolve attachment by `renderPass` must include
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `usage` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included
    in the `pNext` chain that refers to an attachment used as a
    depth/stencil attachment by `renderPass` must include
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `usage` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included
    in the `pNext` chain that refers to an attachment used as a
    depth/stencil resolve attachment by `renderPass` must include
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `usage` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included
    in the `pNext` chain that refers to an attachment used as an input
    attachment by `renderPass` must include
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, at
    least one element of the `pViewFormats` member of any element of the
    `pAttachmentImageInfos` member of a
    [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included in the
    `pNext` chain must be equal to the corresponding value of
    [VkAttachmentDescription](VkAttachmentDescription.md)::`format` used to create
    `renderPass`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` must have been created with
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`viewType` not equal to
    `VK_IMAGE_VIEW_TYPE_3D`
  * 
    If `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, each element of
    `pAttachments` that is used as a fragment shading rate attachment by
    `renderPass` must have been created with the
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage flag
    set
  * 
    If `flags` includes `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`, the
    `usage` member of any element of the `pAttachmentImageInfos`
    member of a [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md) structure included
    in the `pNext` chain that refers to an attachment used as a fragment
    shading rate attachment by `renderPass` must include
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If
    [multisampled-render-to-single-sampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#subpass-multisampledrendertosinglesampled)
    is enabled for any subpass, all color, depth/stencil, and input
    attachments used in that subpass which have
    [VkAttachmentDescription](VkAttachmentDescription.md)::`samples` or
    [VkAttachmentDescription2](VkAttachmentDescription2.md)::`samples` equal to
    `VK_SAMPLE_COUNT_1_BIT` must have been created with
    `VK_IMAGE_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT` in
    their [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`
  * 
    If
    [multisampled-render-to-single-sampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#subpass-multisampledrendertosinglesampled)
    is enabled for any subpass, all color, depth/stencil, and input
    attachments used in that subpass which have
    [VkAttachmentDescription](VkAttachmentDescription.md)::`samples` or
    [VkAttachmentDescription2](VkAttachmentDescription2.md)::`samples` equal to
    `VK_SAMPLE_COUNT_1_BIT` must have a format that supports the sample
    count specified in
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md)::`rasterizationSamples`
  * 
    If the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) is `VK_FALSE`,
    and `flags` does not include
    `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`,
    the format of the color attachment for each subpass in `renderPass`
    that includes an external format image as a resolve attachment must
    have a format equal to the value of
    [VkAndroidHardwareBufferFormatResolvePropertiesANDROID](VkAndroidHardwareBufferFormatResolvePropertiesANDROID.md)::`colorAttachmentFormat`
    as returned by a call to
    `vkGetAndroidHardwareBufferPropertiesANDROID` for the Android
    hardware buffer that was used to create the image view used as its
    resolve attachment
  * 
    If
    `flags` does not include `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`,
    then if
    an element of `pAttachments` has a format of
    `VK_FORMAT_UNDEFINED`, it must have been created with a
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` value identical to
    that provided in the [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat`
    specified by the corresponding [VkAttachmentDescription2](VkAttachmentDescription2.md) in
    `renderPass`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FRAMEBUFFER_CREATE_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkFramebufferCreateFlagBits` values
*  `renderPass` must be a valid `VkRenderPass` handle
*  Both of `renderPass`, and the elements of `pAttachments` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, tlink:VkFramebufferCreateFlags, `VkImageView`, `VkRenderPass`, [VkStructureType](VkStructureType.md), `vkCreateFramebuffer`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFramebufferCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatResolvePropertiesANDROID](VkAndroidHardwareBufferFormatResolvePropertiesANDROID.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md), [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkRenderPassFragmentDensityMapCreateInfoEXT](VkRenderPassFragmentDensityMapCreateInfoEXT.md), [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md).
