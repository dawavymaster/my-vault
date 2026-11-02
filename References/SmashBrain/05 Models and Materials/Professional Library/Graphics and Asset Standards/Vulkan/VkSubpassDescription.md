---
title: "VkSubpassDescription"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassDescription

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubpassDescription - Structure specifying a subpass description

## C Specification

The `VkSubpassDescription` structure is defined as:

WARNING: This functionality is superseded by VkSubpassDescription2. See Legacy Functionality for more information.

```c
typedef struct VkSubpassDescription {
    VkSubpassDescriptionFlags       flags;
    VkPipelineBindPoint             pipelineBindPoint;
    uint32_t                        inputAttachmentCount;
    const VkAttachmentReference*    pInputAttachments;
    uint32_t                        colorAttachmentCount;
    const VkAttachmentReference*    pColorAttachments;
    const VkAttachmentReference*    pResolveAttachments;
    const VkAttachmentReference*    pDepthStencilAttachment;
    uint32_t                        preserveAttachmentCount;
    const uint32_t*                 pPreserveAttachments;
} VkSubpassDescription;
```

## Members

  * `flags` is a bitmask of [VkSubpassDescriptionFlagBits](VkSubpassDescriptionFlagBits.md)
    specifying usage of the subpass.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` value specifying
    the pipeline type supported for this subpass.
  * `inputAttachmentCount` is the number of input attachments.
  * `pInputAttachments` is a pointer to an array of
    `VkAttachmentReference` structures defining the input attachments
    for this subpass and their layouts.
  * `colorAttachmentCount` is the number of color attachments.
  * `pColorAttachments` is a pointer to an array of
    `colorAttachmentCount` `VkAttachmentReference` structures
    defining the color attachments for this subpass and their layouts.
  * `pResolveAttachments` is `NULL` or a pointer to an array of
    `colorAttachmentCount` `VkAttachmentReference` structures
    defining the resolve attachments for this subpass and their layouts.
  * `pDepthStencilAttachment` is a pointer to a
    `VkAttachmentReference` structure specifying the depth/stencil
    attachment for this subpass and its layout.
  * `preserveAttachmentCount` is the number of preserved attachments.
  * `pPreserveAttachments` is a pointer to an array of
    `preserveAttachmentCount` render pass attachment indices identifying
    attachments that are not used by this subpass, but whose contents must
    be preserved throughout the subpass.

## Description

Each element of the `pInputAttachments` array corresponds to an input
attachment index in a fragment shader, i.e. if a shader declares an image
variable decorated with a `InputAttachmentIndex` value of *X*, then it
uses the attachment provided in `pInputAttachments`[*X*].
Input attachments must also be bound to the pipeline in a descriptor set.
If the `attachment` member of any element of `pInputAttachments` is
`VK_ATTACHMENT_UNUSED`, the application must not read from the
corresponding input attachment index.
Fragment shaders can use subpass input variables to access the contents of
an input attachment at the fragment's $(x~f~,y~f~)$ framebuffer
coordinates and layer.
Input attachments must not be used by any subpasses within a render pass
that enables [render pass transform](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-renderpass-transform).

Each element of the `pColorAttachments` array corresponds to an output
location in the shader, i.e. if the shader declares an output variable
decorated with a `Location` value of *X*, then it uses the attachment
provided in `pColorAttachments`[*X*].
If the `attachment` member of any element of `pColorAttachments` is
`VK_ATTACHMENT_UNUSED`,
or if [Color Write Enable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-color-write-enable) has been
disabled for the corresponding attachment index,
then writes to the corresponding location by a fragment shader are
discarded.

If
`flags` does not include
`VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, and if
`pResolveAttachments` is not `NULL`, each of its elements corresponds to
a color attachment (the element in `pColorAttachments` at the same
index), and a [multisample resolve
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations) is defined for each attachment unless the resolve attachment
index is `VK_ATTACHMENT_UNUSED`.

Similarly, if
`flags` does not include
`VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, and
[VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)::`pDepthStencilResolveAttachment`
is not `NULL` and does not have the value `VK_ATTACHMENT_UNUSED`, it
corresponds to the depth/stencil attachment in
`pDepthStencilAttachment`, and
[multisample resolve operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations) for depth
and stencil are defined by
[VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)::`depthResolveMode` and
[VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)::`stencilResolveMode`,
respectively.
If [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)::`depthResolveMode` is
`VK_RESOLVE_MODE_NONE` or the `pDepthStencilResolveAttachment` does
not have a depth aspect, no resolve operation is performed for the depth
attachment.
If [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)::`stencilResolveMode`
is `VK_RESOLVE_MODE_NONE` or the `pDepthStencilResolveAttachment`
does not have a stencil aspect, no resolve operation is performed for the
stencil attachment.

If the image subresource range referenced by the depth/stencil attachment is
created with
`VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT`, then the
[multisample resolve operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations) uses the
sample locations state specified in the `sampleLocationsInfo` member of
the element of the
[VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md)::`pPostSubpassSampleLocations`
for the subpass.

If `pDepthStencilAttachment` is `NULL`, or if its attachment index is
`VK_ATTACHMENT_UNUSED`, it indicates that no depth/stencil attachment
will be used in the subpass.

Following this call, if the [`customResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customResolve)
feature is enabled the fragment area may be reduced to $(1,1)$ if a
fragment density map is attached to the render pass.
If this occurs, reads of input attachments may return the value for the
original larger fragment containing the smaller fragment or use the new
fragment area.

The contents of an attachment within the render area become undefined: at
the start of a subpass *S* if all of the following conditions are true:

  * The attachment is used as a color, depth/stencil, or resolve attachment
    in any subpass in the render pass.
  * There is a subpass *S~1~* that uses or preserves the attachment, and a
    subpass dependency from *S~1~* to *S*.
  * The attachment is not used or preserved in subpass *S*.

In addition, the contents of an attachment within the render area become
undefined: at the start of a subpass *S* if all of the following conditions
are true:

  * `VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT` is set.
  * The attachment is used as a color or depth/stencil attachment in the
    subpass.

For color attachments, this operation will be performed in the
`VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT` pipeline stage, with any
image accesses performed via `VK_ACCESS_INPUT_ATTACHMENT_READ_BIT`,
`VK_ACCESS_COLOR_ATTACHMENT_READ_BIT`, and
`VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT`.
For depth/stencil attachments, this operation may be performed in either
the `VK_PIPELINE_STAGE_EARLY_FRAGMENT_TESTS_BIT` or
`VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT` pipeline stage, with any
image accesses performed via `VK_ACCESS_INPUT_ATTACHMENT_READ_BIT`,
`VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_READ_BIT`, and
`VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`.

Once the contents of an attachment become undefined: in subpass *S*, they
remain undefined: for subpasses in subpass dependency chains starting with
subpass *S* until they are written again.
However, they remain valid for subpasses in other subpass dependency chains
starting with subpass *S~1~* if all subpasses in each chain use or preserve
the attachment.

**NOTE**
If a subpass has multiple dependency chains where some of the chains
preserve the attachment, and others do not, the contents of the attachment
are undefined: for that subpass.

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
    `pipelineBindPoint` must be `VK_PIPELINE_BIND_POINT_GRAPHICS`
    or `VK_PIPELINE_BIND_POINT_SUBPASS_SHADING_HUAWEI`
  * 
    If `pResolveAttachments` is not `NULL`, for each resolve attachment
    that is not `VK_ATTACHMENT_UNUSED`, the corresponding color
    attachment must not be `VK_ATTACHMENT_UNUSED`
  * 
    If `pResolveAttachments` is not `NULL`, for each resolve attachment
    that is not `VK_ATTACHMENT_UNUSED`, the corresponding color
    attachment must not have a sample count of `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `pResolveAttachments` is not `NULL`, each resolve attachment that
    is not `VK_ATTACHMENT_UNUSED` must have a sample count of
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `pResolveAttachments` is not `NULL`, each resolve attachment that
    is not `VK_ATTACHMENT_UNUSED` must have the same [VkFormat](VkFormat.md) as
    its corresponding color attachment
  * 
    All attachments in `pColorAttachments` that are not
    `VK_ATTACHMENT_UNUSED` must have the same sample count
  * 
    All attachments in `pInputAttachments` that are not
    `VK_ATTACHMENT_UNUSED` must have image formats whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain at
    least `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` or
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    All attachments in `pColorAttachments` that are not
    `VK_ATTACHMENT_UNUSED` must have image formats whose
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
  * 
    All attachments in `pResolveAttachments` that are not
    `VK_ATTACHMENT_UNUSED` must have image formats whose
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
    If none of the following are enabled:
    * The ``VK_AMD_mixed_attachment_samples`` extension
    * The ``VK_NV_framebuffer_mixed_samples`` extension

all attachments in `pDepthStencilAttachment` and `pColorAttachments`
that are not `VK_ATTACHMENT_UNUSED` must have the same sample count
  * 
    Each element of `pPreserveAttachments` must not be
    `VK_ATTACHMENT_UNUSED`
  * 
    Each element of `pPreserveAttachments` must not also be an element
    of any other member of the subpass description
  * 
    If any attachment is used by more than one `VkAttachmentReference`
    member, then each use must use the same `layout`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_PER_VIEW_POSITION_X_ONLY_BIT_NVX`, it must
    also include `VK_SUBPASS_DESCRIPTION_PER_VIEW_ATTRIBUTES_BIT_NVX`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, and if
    `pResolveAttachments` is not `NULL`, then each resolve attachment
    must be `VK_ATTACHMENT_UNUSED`
  * 
    If `flags` includes
    `VK_SUBPASS_DESCRIPTION_CUSTOM_RESOLVE_BIT_EXT`, then the subpass
    must be the last subpass in a subpass dependency chain
  * 
    If the render pass is created with
    `VK_RENDER_PASS_CREATE_TRANSFORM_BIT_QCOM` each of the elements of
    `pInputAttachments` must be `VK_ATTACHMENT_UNUSED`
  * 
    `pDepthStencilAttachment` and `pColorAttachments` must not
    contain references to the same attachment

### Valid Usage (Implicit)
*  If `flags` is not `0`, `flags` must be a valid combination of [VkSubpassDescriptionFlagBits](VkSubpassDescriptionFlagBits.md) values
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  If `inputAttachmentCount` is not `0`, `pInputAttachments` must be a valid pointer to an array of `inputAttachmentCount` valid `VkAttachmentReference` structures
*  If `colorAttachmentCount` is not `0`, `pColorAttachments` must be a valid pointer to an array of `colorAttachmentCount` valid `VkAttachmentReference` structures
*  If `colorAttachmentCount` is not `0`, and `pResolveAttachments` is not `NULL`, `pResolveAttachments` must be a valid pointer to an array of `colorAttachmentCount` valid `VkAttachmentReference` structures
*  If `pDepthStencilAttachment` is not `NULL`, `pDepthStencilAttachment` must be a valid pointer to a valid `VkAttachmentReference` structure
*  If `preserveAttachmentCount` is not `0`, `pPreserveAttachments` must be a valid pointer to an array of `preserveAttachmentCount` `uint32_t` values

## See Also

reflink:VK_VERSION_1_0, `VkAttachmentReference`, `VkPipelineBindPoint`, [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), tlink:VkSubpassDescriptionFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassDescription).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkSubpassDescription2](VkSubpassDescription2.md), [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md), [VkSubpassDescriptionFlagBits](VkSubpassDescriptionFlagBits.md).
