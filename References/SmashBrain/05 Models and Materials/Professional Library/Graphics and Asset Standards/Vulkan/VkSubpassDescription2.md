---
title: "VkSubpassDescription2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassDescription2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSubpassDescription2 - Structure specifying a subpass description

## C Specification

The `VkSubpassDescription2` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkSubpassDescription2 {
    VkStructureType                  sType;
    const void*                      pNext;
    VkSubpassDescriptionFlags        flags;
    VkPipelineBindPoint              pipelineBindPoint;
    uint32_t                         viewMask;
    uint32_t                         inputAttachmentCount;
    const VkAttachmentReference2*    pInputAttachments;
    uint32_t                         colorAttachmentCount;
    const VkAttachmentReference2*    pColorAttachments;
    const VkAttachmentReference2*    pResolveAttachments;
    const VkAttachmentReference2*    pDepthStencilAttachment;
    uint32_t                         preserveAttachmentCount;
    const uint32_t*                  pPreserveAttachments;
} VkSubpassDescription2;
```

```c
typedef VkSubpassDescription2 VkSubpassDescription2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkSubpassDescriptionFlagBits](VkSubpassDescriptionFlagBits.md)
    specifying usage of the subpass.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` value specifying
    the pipeline type supported for this subpass.
  * `viewMask` is a bitfield of view indices describing which views
    rendering is broadcast to in this subpass, when multiview is enabled.
  * `inputAttachmentCount` is the number of input attachments.
  * `pInputAttachments` is a pointer to an array of
    [VkAttachmentReference2](VkAttachmentReference2.md) structures defining the input attachments
    for this subpass and their layouts.
  * `colorAttachmentCount` is the number of color attachments.
  * `pColorAttachments` is a pointer to an array of
    `colorAttachmentCount` [VkAttachmentReference2](VkAttachmentReference2.md) structures
    defining the color attachments for this subpass and their layouts.
  * `pResolveAttachments` is `NULL` or a pointer to an array of
    `colorAttachmentCount` [VkAttachmentReference2](VkAttachmentReference2.md) structures
    defining the resolve attachments for this subpass and their layouts.
  * `pDepthStencilAttachment` is a pointer to a
    [VkAttachmentReference2](VkAttachmentReference2.md) structure specifying the depth/stencil
    attachment for this subpass and its layout.
  * `preserveAttachmentCount` is the number of preserved attachments.
  * `pPreserveAttachments` is a pointer to an array of
    `preserveAttachmentCount` render pass attachment indices identifying
    attachments that are not used by this subpass, but whose contents must
    be preserved throughout the subpass.

## Description

Parameters defined by this structure with the same name as those in
[VkSubpassDescription](VkSubpassDescription.md) have the identical effect to those parameters.

`viewMask` has the same effect for the described subpass as
[VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pViewMasks` has on each
corresponding subpass.

If a [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md) structure is included in
the `pNext` chain, `pFragmentShadingRateAttachment` is not `NULL`,
and its `attachment` member is not `VK_ATTACHMENT_UNUSED`, the
identified attachment defines a fragment shading rate attachment for that
subpass.

If any element of `pResolveAttachments` is an image specified with an
[VkExternalFormatANDROID](VkExternalFormatANDROID.md), values in the corresponding color attachment
will be resolved to the resolve attachment in the same manner as specified
for link:VkResolveModeFlagBits.html[`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`^].

If the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) limit is `VK_TRUE`,
values in the color attachment will be loaded from the resolve attachment at
the start of rendering, and may also be reloaded any time after a resolve
occurs or the resolve attachment is written to; if this occurs it must
happen-before any writes to the color attachment are performed which
happen-after the resolve that triggers this.
If any color component in the external format is subsampled, values will be
read from the nearest sample in the image when they are loaded.
If the color attachment is also used as an input attachment, the same
behavior applies.

Setting the color attachment to `VK_ATTACHMENT_UNUSED` when an external
resolve attachment is used and the
[`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) limit is `VK_TRUE`
will not result in color attachment writes being discarded for that
attachment.

When [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) is `VK_TRUE`, the
color output from the subpass can still be read via an input attachment; but
the application cannot bind an image view for the color attachment as there
is no such image view bound.
Instead to access the data as an input attachment applications can use the
resolve attachment in its place - using the resolve attachment image for the
descriptor, and setting the corresponding element of `pInputAttachments`
to the index of the resolve attachment.

Loads or input attachment reads from the resolve attachment are performed as
if using a [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md) with the following
parameters:

```c
VkSamplerYcbcrConversionCreateInfo createInfo = {
    .sType = VK_STRUCTURE_TYPE_SAMPLER_YCBCR_CONVERSION_CREATE_INFO,
    .pNext = NULL,
    .format = VK_FORMAT_UNDEFINED,
    .ycbcrModel = VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY,
    .ycbcrRange = VK_SAMPLER_YCBCR_RANGE_ITU_FULL,
    .components = {
        .r = VK_COMPONENT_SWIZZLE_B
        .g = VK_COMPONENT_SWIZZLE_R
        .b = VK_COMPONENT_SWIZZLE_G
        .a = VK_COMPONENT_SWIZZLE_IDENTITY},
    .xChromaOffset = properties.chromaOffsetX,
    .yChromaOffset = properties.chromaOffsetY,
    .chromaFilter = VK_FILTER_NEAREST,
    .forceExplicitReconstruction = ... };
```

where `properties` is equal to
[VkPhysicalDeviceExternalFormatResolvePropertiesANDROID](VkPhysicalDeviceExternalFormatResolvePropertiesANDROID.md) returned by the
device and `forceExplicitReconstruction` is effectively ignored as the
`VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY` model is used.
The applied swizzle is the same effective swizzle that would be applied by
the `VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_IDENTITY` model, but no
range expansion is applied.

### Valid Usage
  * 
    If the `attachment` member of an element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If the `attachment` member of an element of `pColorAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`
  * 
    If the `attachment` member of an element of
    `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`, its
    `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`
  * 
    If the `attachment` member of `pDepthStencilAttachment` is not
    `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL`
  * 
    If the `attachment` member of an element of `pColorAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If the `attachment` member of an element of
    `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`, its
    `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If the `attachment` member of an element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If the `attachment` member of an element of `pColorAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `attachment` member of an element of
    `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`, its
    `layout` member must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `attachment` member of an element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR`
  * 
    If the `attachment` member of an element of `pColorAttachments`
    is not `VK_ATTACHMENT_UNUSED`, its `layout` member must not be
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If the `attachment` member of an element of
    `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`, its
    `layout` member must not be
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_TILE_SHADING_APRON_BIT_QCOM`, the render
    pass must have been created with a
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`tileApronSize` greater
    than `(0,0)`
  * 
    `inputAttachmentCount` must be less than or equal to
    `maxPerStageDescriptorInputAttachments`
  * 
    `colorAttachmentCount` must be less than or equal to
    `maxColorAttachments`
  * 
    If the first use of an attachment in this render pass is as an input
    attachment, and the attachment is not also used as a color or
    depth/stencil attachment in the same subpass, then `loadOp` must
    not be `VK_ATTACHMENT_LOAD_OP_CLEAR`
  * 
    If the `attachment` member of `pDepthStencilAttachment` is not
    `VK_ATTACHMENT_UNUSED` and its `pNext` chain includes a
    `VkAttachmentReferenceStencilLayout` structure, the `layout`
    member of `pDepthStencilAttachment` must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    `pipelineBindPoint` must be `VK_PIPELINE_BIND_POINT_GRAPHICS`
    or `VK_PIPELINE_BIND_POINT_SUBPASS_SHADING_HUAWEI`
  * 
    If `pResolveAttachments` is not `NULL`, each resolve attachment that
    is not `VK_ATTACHMENT_UNUSED` must have a sample count of
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is not enabled and `pResolveAttachments` is not `NULL`, for
    each resolve attachment that does not have the value
    `VK_ATTACHMENT_UNUSED`, the corresponding color attachment must not
    have the value `VK_ATTACHMENT_UNUSED`
  * 
    If the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) property is
    `VK_FALSE` and `pResolveAttachments` is not `NULL`, for each
    resolve attachment that has a format of `VK_FORMAT_UNDEFINED`, the
    corresponding color attachment must not have the value
    `VK_ATTACHMENT_UNUSED`
  * 
    If the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) property is
    `VK_TRUE` and `pResolveAttachments` is not `NULL`, for each
    resolve attachment that has a format of `VK_FORMAT_UNDEFINED`, the
    corresponding color attachment must have the value
    `VK_ATTACHMENT_UNUSED`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is not enabled and `pResolveAttachments` is not `NULL`, for
    each resolve attachment that is not `VK_ATTACHMENT_UNUSED`, the
    corresponding color attachment must not have a sample count of
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is not enabled, each element of `pResolveAttachments` must
    have the same [VkFormat](VkFormat.md) as its corresponding color attachment
  * 
    If the [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature is not enabled, all
    attachments in `pColorAttachments` that are not
    `VK_ATTACHMENT_UNUSED` must have the same sample count
  * 
    All attachments in `pInputAttachments` that are not
    `VK_ATTACHMENT_UNUSED`
    and any of the following is true:
    * the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
     feature is not enabled
    * the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) property is
     `VK_FALSE`
    * does not have a non-zero value of
     [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat`

must have image formats whose [potential format
features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain at least `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` or
`VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    All attachments in `pColorAttachments` that are not
    `VK_ATTACHMENT_UNUSED` must have image formats whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
  * 
    All attachments in `pResolveAttachments` that are not
    `VK_ATTACHMENT_UNUSED` and do not have an image format of
    `VK_FORMAT_UNDEFINED` must have image formats whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
  * 
    If `pDepthStencilAttachment` is not `NULL` and the attachment is not
    `VK_ATTACHMENT_UNUSED` then it must have an image format whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If the [`linearColorAttachment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-linearColorAttachment)
    feature is enabled and the image is created with
    `VK_IMAGE_TILING_LINEAR`, all attachments in `pInputAttachments`
    that are not `VK_ATTACHMENT_UNUSED` must have image formats whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) must contain
    `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    If the [`linearColorAttachment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-linearColorAttachment)
    feature is enabled and the image is created with
    `VK_IMAGE_TILING_LINEAR`, all attachments in `pColorAttachments`
    that are not `VK_ATTACHMENT_UNUSED` must have image formats whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) must contain
    `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    If the [`linearColorAttachment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-linearColorAttachment)
    feature is enabled and the image is created with
    `VK_IMAGE_TILING_LINEAR`, all attachments in
    `pResolveAttachments` that are not `VK_ATTACHMENT_UNUSED` must
    have image formats whose [potential format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) must contain
    `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    If either of the following is enabled:
    * The ``VK_AMD_mixed_attachment_samples`` extension
    * The ``VK_NV_framebuffer_mixed_samples`` extension

all attachments in `pColorAttachments` that are not
`VK_ATTACHMENT_UNUSED` must have a sample count that is less than or
equal to the sample count of `pDepthStencilAttachment` if it is not
`VK_ATTACHMENT_UNUSED`
  * 
    If the `pNext` chain includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with
    `multisampledRenderToSingleSampledEnable` equal to `VK_TRUE`,
    then all attachments in `pColorAttachments` and
    `pDepthStencilAttachment` that are not `VK_ATTACHMENT_UNUSED`
    must have a sample count that is either `VK_SAMPLE_COUNT_1_BIT` or
    equal to
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md)::`rasterizationSamples`
  * 
    If the `pNext` chain includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure with
    `multisampledRenderToSingleSampledEnable` equal to `VK_TRUE`,
    and `pDepthStencilAttachment` is not `NULL`, does not have the value
    `VK_ATTACHMENT_UNUSED`, and has a sample count of
    `VK_SAMPLE_COUNT_1_BIT`, the `pNext` chain must also include a
    [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md) structure with
    `pDepthStencilResolveAttachment` that is either `NULL` or has the
    value `VK_ATTACHMENT_UNUSED`
  * 
    If none of the following are enabled:
    * The ``VK_AMD_mixed_attachment_samples`` extension
    * The ``VK_NV_framebuffer_mixed_samples`` extension
    * The [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature

all attachments in `pDepthStencilAttachment` and `pColorAttachments`
that are not `VK_ATTACHMENT_UNUSED` must have the same sample count
  * 
    Each element of `pPreserveAttachments` must not be
    `VK_ATTACHMENT_UNUSED`
  * 
    Each element of `pPreserveAttachments` must not also be an element
    of any other member of the subpass description
  * 
    If any attachment is used by more than one [VkAttachmentReference2](VkAttachmentReference2.md)
    member, then each use must use the same `layout`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_PER_VIEW_POSITION_X_ONLY_BIT_NVX`, it must
    also include `VK_SUBPASS_DESCRIPTION_PER_VIEW_ATTRIBUTES_BIT_NVX`
  * 
    If the `attachment` member of any element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, then the `aspectMask` member
    must be a valid combination of [VkImageAspectFlagBits](VkImageAspectFlagBits.md)
  * 
    If the `attachment` member of any element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, then the `aspectMask` member
    must not be `0`
  * 
    If the `attachment` member of any element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, then the `aspectMask` member
    must not include `VK_IMAGE_ASPECT_METADATA_BIT`
  * 
    If the `attachment` member of any element of `pInputAttachments`
    is not `VK_ATTACHMENT_UNUSED`, then the `aspectMask` member
    must not include `VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT` for
    any index _i_
  * 
    An attachment must not be used in both `pDepthStencilAttachment`
    and `pColorAttachments`
  * 
    If the [`multiview`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview) feature is not enabled,
    `viewMask` must be `0`
  * 
    The index of the most significant bit in `viewMask` must be less
    than [`maxMultiviewViewCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMultiviewViewCount)
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, `pResolveAttachments` is not `NULL`, and
    `colorAttachmentCount` is not `1`, any element of
    `pResolveAttachments` that is not `VK_ATTACHMENT_UNUSED` must
    not have a format of `VK_FORMAT_UNDEFINED`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, `pResolveAttachments` is not `NULL`, any element
    of `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED` and has a
    format of `VK_FORMAT_UNDEFINED`, and the corresponding element of
    `pColorAttachments` is not `VK_ATTACHMENT_UNUSED`, the color
    attachment must have a `samples` value of `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, `pResolveAttachments` is not `NULL`, and any
    element of `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`
    and has a format of `VK_FORMAT_UNDEFINED`, `viewMask` must be
    `0`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, `pResolveAttachments` is not `NULL`, and any
    element of `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`
    and has a format of `VK_FORMAT_UNDEFINED`,
    [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md)::`pFragmentShadingRateAttachment`
    must either be `NULL` or a [VkAttachmentReference2](VkAttachmentReference2.md) structure with
    a `attachment` value of `VK_ATTACHMENT_UNUSED`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, `pResolveAttachments` is not `NULL`, and any
    element of `pResolveAttachments` is not `VK_ATTACHMENT_UNUSED`
    and has a format of `VK_FORMAT_UNDEFINED`, elements of
    `pInputAttachments` referencing either a color attachment or resolve
    attachment used in this subpass must not include
    `VK_IMAGE_ASPECT_PLANE__{ibit}__BIT` for any index _i_ in its
    `aspectMask`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, and if
    `pResolveAttachments` is not `NULL`, then each resolve attachment
    must be `VK_ATTACHMENT_UNUSED`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, and if
    `pDepthStencilResolveAttachment` is not `NULL`, then the
    depth/stencil resolve attachment must be `VK_ATTACHMENT_UNUSED`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, then the subpass
    must be the last subpass in a subpass dependency chain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBPASS_DESCRIPTION_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkRenderPassCreationControlEXT](VkRenderPassCreationControlEXT.md), [VkRenderPassSubpassFeedbackCreateInfoEXT](VkRenderPassSubpassFeedbackCreateInfoEXT.md), or [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkSubpassDescriptionFlagBits](VkSubpassDescriptionFlagBits.md) values
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  If `inputAttachmentCount` is not `0`, `pInputAttachments` must be a valid pointer to an array of `inputAttachmentCount` valid [VkAttachmentReference2](VkAttachmentReference2.md) structures
*  If `colorAttachmentCount` is not `0`, `pColorAttachments` must be a valid pointer to an array of `colorAttachmentCount` valid [VkAttachmentReference2](VkAttachmentReference2.md) structures
*  If `colorAttachmentCount` is not `0`, and `pResolveAttachments` is not `NULL`, `pResolveAttachments` must be a valid pointer to an array of `colorAttachmentCount` valid [VkAttachmentReference2](VkAttachmentReference2.md) structures
*  If `pDepthStencilAttachment` is not `NULL`, `pDepthStencilAttachment` must be a valid pointer to a valid [VkAttachmentReference2](VkAttachmentReference2.md) structure
*  If `preserveAttachmentCount` is not `0`, `pPreserveAttachments` must be a valid pointer to an array of `preserveAttachmentCount` `uint32_t` values

## See Also

reflink:VK_KHR_create_renderpass2, reflink:VK_VERSION_1_2, [VkAttachmentReference2](VkAttachmentReference2.md), `VkPipelineBindPoint`, [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkStructureType](VkStructureType.md), tlink:VkSubpassDescriptionFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassDescription2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentReference2](VkAttachmentReference2.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkPhysicalDeviceExternalFormatResolvePropertiesANDROID](VkPhysicalDeviceExternalFormatResolvePropertiesANDROID.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderPassCreationControlEXT](VkRenderPassCreationControlEXT.md), [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md), [VkRenderPassSubpassFeedbackCreateInfoEXT](VkRenderPassSubpassFeedbackCreateInfoEXT.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription](VkSubpassDescription.md), [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md), [VkSubpassDescriptionFlagBits](VkSubpassDescriptionFlagBits.md).
