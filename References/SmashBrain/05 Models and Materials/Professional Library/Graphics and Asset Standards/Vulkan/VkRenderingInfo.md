---
title: "VkRenderingInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderingInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderingInfo - Structure specifying render pass instance begin info

## C Specification

The `VkRenderingInfo` structure is defined as:

```c
typedef struct VkRenderingInfo {
    VkStructureType                     sType;
    const void*                         pNext;
    VkRenderingFlags                    flags;
    VkRect2D                            renderArea;
    uint32_t                            layerCount;
    uint32_t                            viewMask;
    uint32_t                            colorAttachmentCount;
    const VkRenderingAttachmentInfo*    pColorAttachments;
    const VkRenderingAttachmentInfo*    pDepthAttachment;
    const VkRenderingAttachmentInfo*    pStencilAttachment;
} VkRenderingInfo;
```

```c
typedef VkRenderingInfo VkRenderingInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkRenderingFlagBits](VkRenderingFlagBits.md).
  * `renderArea` is the render area that is affected by the render pass
    instance.
  * `layerCount` is the number of layers rendered to in each attachment
    when `viewMask` is `0`.
  * `viewMask` is a bitfield of view indices describing which views are
    active during rendering, when it is not `0`.
  * `colorAttachmentCount` is the number of elements in
    `pColorAttachments`.
  * `pColorAttachments` is a pointer to an array of
    `colorAttachmentCount` [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md) structures
    describing any color attachments used.
  * `pDepthAttachment` is a pointer to a [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md)
    structure describing a depth attachment.
  * `pStencilAttachment` is a pointer to a
    [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md) structure describing a stencil
    attachment.

## Description

If `viewMask` is not `0`, multiview is enabled.

If there is an instance of [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) included
in the `pNext` chain and its `deviceRenderAreaCount` member is not
`0`, then `renderArea` is ignored, and the render area is defined
per-device by that structure.

If multiview is enabled, and the [`multiviewPerViewRenderAreas`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewRenderAreas) feature is enabled, and there is an
instance of [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md)
included in the `pNext` chain with `perViewRenderAreaCount` not
equal to `0`, then the elements of
[VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md)::`pPerViewRenderAreas`
override `renderArea` and define a render area for each view.
In this case, `renderArea` must be an area at least as large as the
union of all the per-view render areas.

Each element of the `pColorAttachments` array corresponds to an output
location in the shader, i.e. if the shader declares an output variable
decorated with a `Location` value of *X*, then it uses the attachment
provided in `pColorAttachments`[*X*].
If the `imageView` member of any element of `pColorAttachments` is
dlink:VK_NULL_HANDLE,
and `resolveMode` is not
`VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
writes to the corresponding location by a fragment are discarded.

The `aspectMask` of any image view specified for `pDepthAttachment`
or `pStencilAttachment` is ignored.
Instead, depth attachments are automatically treated as if
`VK_IMAGE_ASPECT_DEPTH_BIT` was specified for their aspect masks, and
stencil attachments are automatically treated as if
`VK_IMAGE_ASPECT_STENCIL_BIT` was specified for their aspect masks.

### Valid Usage
  * 
    If `viewMask` is `0`, `layerCount` must not be `0`
  * 
    If none of the following are enabled:
    * The ``VK_AMD_mixed_attachment_samples`` extension
    * The ``VK_NV_framebuffer_mixed_samples`` extension
    * The [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature

`imageView` members of `pDepthAttachment`, `pStencilAttachment`,
and elements of `pColorAttachments` that are not dlink:VK_NULL_HANDLE
must have been created with the same `sampleCount`
  * 
    `imageView` members of elements of `pColorAttachments` that are
    not dlink:VK_NULL_HANDLE must have been created with the same
    `sampleCount`
    , if the [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature is not enabled
  * 
    If [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md)::`deviceRenderAreaCount`
    is 0,
    `renderArea`.extent.width must be greater than 0
  * 
    If [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md)::`deviceRenderAreaCount`
    is 0,
    `renderArea`.extent.height must be greater than 0
  * 
    If
    [multisampled-render-to-single-sampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#subpass-multisampledrendertosinglesampled)
    is enabled, then all attachments referenced by `imageView` members
    of `pDepthAttachment`, `pStencilAttachment`, and elements of
    `pColorAttachments` that are not dlink:VK_NULL_HANDLE must have a
    sample count that is either `VK_SAMPLE_COUNT_1_BIT` or equal to
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md)::`rasterizationSamples`
  * 
    If
    [multisampled-render-to-single-sampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#subpass-multisampledrendertosinglesampled)
    is enabled, then all attachments referenced by `imageView` members
    of `pDepthAttachment`, `pStencilAttachment`, and elements of
    `pColorAttachments` that are not dlink:VK_NULL_HANDLE and have a
    sample count of `VK_SAMPLE_COUNT_1_BIT` must have been created with
    `VK_IMAGE_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT` in
    their [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`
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
    the sum of `renderArea`.extent.width and `renderArea`.offset.x
    must be less than or equal to
    [`maxFramebufferWidth`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferWidth)
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    the sum of `renderArea`.extent.height and `renderArea`.offset.y
    must be less than or equal to
    [`maxFramebufferHeight`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferHeight)
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    the width of the `imageView` member of each element of
    `pColorAttachments`, `pDepthAttachment`, or
    `pStencilAttachment` that is not dlink:VK_NULL_HANDLE must be
    greater than or equal to $`renderArea`.offset.x {plus}
    `renderArea`.extent.width$
  * 
    If the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0,
    the height of the `imageView` member of each element of
    `pColorAttachments`, `pDepthAttachment`, or
    `pStencilAttachment` that is not dlink:VK_NULL_HANDLE must be
    greater than or equal to $`renderArea`.offset.y {plus}
    `renderArea`.extent.height$
  * 
    If the `pNext` chain contains
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), the width of the `imageView`
    member of any element of `pColorAttachments`,
    `pDepthAttachment`, or `pStencilAttachment` that is not
    dlink:VK_NULL_HANDLE must be greater than or equal to the sum of the
    `offset`.x and `extent`.width members of each element of
    `pDeviceRenderAreas`
  * 
    If the `pNext` chain contains
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), the height of the
    `imageView` member of any element of `pColorAttachments`,
    `pDepthAttachment`, or `pStencilAttachment` that is not
    dlink:VK_NULL_HANDLE must be greater than or equal to the sum of the
    `offset`.y and `extent`.height members of each element of
    `pDeviceRenderAreas`
  * 
    If neither `pDepthAttachment` nor `pStencilAttachment` are
    `NULL` and the `imageView` member of either structure is not
    dlink:VK_NULL_HANDLE, the `imageView` member of each structure must
    be the same
  * 
    If neither `pDepthAttachment` nor `pStencilAttachment` are
    `NULL`, and the `resolveMode` member of each is not
    `VK_RESOLVE_MODE_NONE`, the `resolveImageView` member of each
    structure must be the same
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE,
    that `imageView` must have been created with the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` usage flag set
  * 
    If `colorAttachmentCount` is not `0` and there is an element of
    `pColorAttachments` with
    either its `resolveMode` member set to
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, or
    its `imageView` member not dlink:VK_NULL_HANDLE, its
    `resolveMode` member not set to `VK_RESOLVE_MODE_NONE`, and
    `resolveImageView` is not dlink:VK_NULL_HANDLE, then the
    `resolveImageView` member of that element of `pColorAttachments`
    must have been created with the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` usage flag set
  * 
    If `pDepthAttachment` is not `NULL` and
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->imageView must have been created with a format
    that includes a depth component
  * 
    If `pDepthAttachment` is not `NULL` and
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->imageView must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If `pDepthAttachment` is not `NULL`,
    `pDepthAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    and `pDepthAttachment`->resolveImageView is not
    dlink:VK_NULL_HANDLE, then `pDepthAttachment`->resolveImageView
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If `pStencilAttachment` is not `NULL` and
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->imageView must have been created with a
    format that includes a stencil aspect
  * 
    If `pStencilAttachment` is not `NULL` and
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->imageView must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If `pStencilAttachment` is not `NULL`,
    `pStencilAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    and `pStencilAttachment`->resolveImageView is not
    dlink:VK_NULL_HANDLE, then `pStencilAttachment`->resolveImageView
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE,
    the `imageLayout` member of that element of `pColorAttachments`
    must not be `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE, if
    the `resolveMode` member of that element of `pColorAttachments`
    is not `VK_RESOLVE_MODE_NONE`, its `resolveImageLayout` member
    must not be `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `pDepthAttachment` is not `NULL` and
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->imageLayout must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
  * 
    If `pDepthAttachment` is not `NULL`,
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE, and
    `pDepthAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    `pDepthAttachment`->resolveImageLayout must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
  * 
    If `pStencilAttachment` is not `NULL` and
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->imageLayout must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
  * 
    If `flags` contains `VK_RENDERING_CUSTOM_RESOLVE_BIT_EXT` or
    `VK_RENDERING_FRAGMENT_REGION_BIT_EXT`, then the
    [`customResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customResolve) feature must be enabled
  * 
    For any element of `pColorAttachments`, `pDepthAttachment`, or
    `pStencilAttachment`, if `resolveMode` contains
    `VK_RESOLVE_MODE_CUSTOM_BIT_EXT`, then `flags` must contain
    `VK_RENDERING_CUSTOM_RESOLVE_BIT_EXT`
  * 
    If `flags` contains `VK_RENDERING_CUSTOM_RESOLVE_BIT_EXT`, then
    for any element of `pColorAttachments`, `pDepthAttachment`, or
    `pStencilAttachment`, `resolveMode` must be
    `VK_RESOLVE_MODE_CUSTOM_BIT_EXT` or `VK_RESOLVE_MODE_NONE`
  * 
    If `pStencilAttachment` is not `NULL`,
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE, and
    `pStencilAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    `pStencilAttachment`->resolveImageLayout must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
  * 
    `layerCount` must be less than or equal to
    [`maxFramebufferLayers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFramebufferLayers)
  * 
    If `viewMask` is `0`, each `pColorAttachment`->imageView and
    `pColorAttachment`->resolveImageView that is not
    dlink:VK_NULL_HANDLE must have a `layerCount` that is greater than
    or equal to `VkRenderingInfo`::`layerCount`
  * 
    If `viewMask` is `0`, each `pDepthAttachment`->imageView and
    `pDepthAttachment`->resolveImageView that is not
    dlink:VK_NULL_HANDLE must have a `layerCount` that is greater than
    or equal to `VkRenderingInfo`::`layerCount`
  * 
    If `viewMask` is `0`, each `pStencilAttachment`->imageView and
    `pStencilAttachment`->resolveImageView that is not
    dlink:VK_NULL_HANDLE must have a `layerCount` that is greater than
    or equal to `VkRenderingInfo`::`layerCount`
  * 
    If `viewMask` is not `0`, each `pColorAttachment`->imageView and
    `pColorAttachment`->resolveImageView that is not
    dlink:VK_NULL_HANDLE must have a `layerCount` that is greater than
    the index of the most significant bit in `viewMask`
  * 
    If `viewMask` is not `0`, each `pDepthAttachment`->imageView and
    `pDepthAttachment`->resolveImageView that is not
    dlink:VK_NULL_HANDLE must have a `layerCount` that is greater than
    the index of the most significant bit in `viewMask`
  * 
    If `viewMask` is not `0`, each `pStencilAttachment`->imageView
    and `pStencilAttachment`->resolveImageView that is not
    dlink:VK_NULL_HANDLE must have a `layerCount` that is greater than
    the index of the most significant bit in `viewMask`
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE,
    the `imageLayout` member of that element of `pColorAttachments`
    must not be
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE, if
    the `resolveMode` member of that element of `pColorAttachments`
    is not `VK_RESOLVE_MODE_NONE`, its `resolveImageLayout` member
    must not be
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `pDepthAttachment` is not `NULL`,
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE, and
    `pDepthAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    `pDepthAttachment`->resolveImageLayout must not be
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If `pStencilAttachment` is not `NULL`,
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE, and
    `pStencilAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    `pStencilAttachment`->resolveImageLayout must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE,
    the `imageLayout` member of that element of `pColorAttachments`
    must not be `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE, if
    the `resolveMode` member of that element of `pColorAttachments`
    is not `VK_RESOLVE_MODE_NONE`, its `resolveImageLayout` member
    must not be `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `pDepthAttachment` is not `NULL` and
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->imageLayout must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `pDepthAttachment` is not `NULL`,
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE, and
    `pDepthAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    `pDepthAttachment`->resolveImageLayout must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `pStencilAttachment` is not `NULL` and
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->imageLayout must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If `pStencilAttachment` is not `NULL`,
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE, and
    `pStencilAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    `pStencilAttachment`->resolveImageLayout must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If `pDepthAttachment` is not `NULL` and
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->resolveMode must be one of the bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedDepthResolveModes`
  * 
    If `pStencilAttachment` is not `NULL` and
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->resolveMode must be one of the bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedStencilResolveModes`
  * 
    If `pDepthAttachment` and `pStencilAttachment` are both not
    `NULL`, `pDepthAttachment`->imageView and
    `pStencilAttachment`->imageView are both not dlink:VK_NULL_HANDLE,
    and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolveNone`
    is `VK_FALSE`, the `resolveMode` of both structures must be the
    same value
  * 
    If `pDepthAttachment` and `pStencilAttachment` are both not
    `NULL`, `pDepthAttachment`->imageView and
    `pStencilAttachment`->imageView are both not dlink:VK_NULL_HANDLE,
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolve`
    is `VK_FALSE`, and the `resolveMode` of neither structure is
    `VK_RESOLVE_MODE_NONE`, the `resolveMode` of both structures
    must be the same value
  * 
    `colorAttachmentCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxColorAttachments`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, and the
    [`fragmentDensityMapNonSubsampledImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapNonSubsampledImages) feature is not enabled,
    valid `imageView` and `resolveImageView` members of
    `pDepthAttachment`, `pStencilAttachment`, and each element of
    `pColorAttachments` must be a `VkImageView` created with
    `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, and `viewMask`
    is not `0`, `imageView` must have a `layerCount` greater than
    the index of the most significant bit in `viewMask`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, and `viewMask`
    is `0`, `imageView` must have a `layerCount` equal to `1`
  * 
    If
    the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0 and
    the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, `imageView`
    must have a width greater than or equal to
    $\left\lceil{\frac{renderArea_{x}+renderArea_{width}}{maxFragmentDensityTexelSize_{width}}}\right\rceil$
  * 
    If
    the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0 and
    the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, `imageView`
    must have a height greater than or equal to
    $\left\lceil{\frac{renderArea_{y}+renderArea_{height}}{maxFragmentDensityTexelSize_{height}}}\right\rceil$
  * 
    If the `pNext` chain contains a
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) structure, its
    `deviceRenderAreaCount` member is not 0, and the `imageView`
    member of a [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md)
    structure included in the `pNext` chain is not dlink:VK_NULL_HANDLE,
    `imageView` must have a width greater than or equal to
    $\left\lceil{\frac{pDeviceRenderAreas_{x}+pDeviceRenderAreas_{width}}{maxFragmentDensityTexelSize_{width}}}\right\rceil$
    for each element of `pDeviceRenderAreas`
  * 
    If the `pNext` chain contains a
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) structure, its
    `deviceRenderAreaCount` member is not 0, and the `imageView`
    member of a [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md)
    structure included in the `pNext` chain is not dlink:VK_NULL_HANDLE,
    `imageView` must have a height greater than or equal to
    $\left\lceil{\frac{pDeviceRenderAreas_{y}+pDeviceRenderAreas_{height}}{maxFragmentDensityTexelSize_{height}}}\right\rceil$
    for each element of `pDeviceRenderAreas`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, it must not be
    equal to the `imageView` or `resolveImageView` member of
    `pDepthAttachment`, `pStencilAttachment`, or any element of
    `pColorAttachments`
  * 
    If `flags` contains
    `VK_RENDERING_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE`, then
    `layerCount` must be less than or equal to
    [`maxFragmentDensityMapLayers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentDensityMapLayers)
  * 
    If the [`fragmentDensityMapLayered`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapLayered) feature is not enabled, `flags`
    must not contain
    `VK_RENDERING_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE`
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0,
    the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0, and
    the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, `imageView`
    must have a width greater than or equal to
    $\left\lceil{\frac{renderArea_{x}+renderArea_{width}}{shadingRateAttachmentTexelSize_{width}}}\right\rceil$
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0,
    the `pNext` chain does not contain
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) or its
    `deviceRenderAreaCount` member is equal to 0 and
    the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, `imageView`
    must have a height greater than or equal to
    $\left\lceil{\frac{renderArea_{y}+renderArea_{height}}{shadingRateAttachmentTexelSize_{height}}}\right\rceil$
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0,
    the `pNext` chain contains a [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md)
    structure, its `deviceRenderAreaCount` member is not 0, and the
    `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, `imageView`
    must have a width greater than or equal to
    $\left\lceil{\frac{pDeviceRenderAreas_{x}+pDeviceRenderAreas_{width}}{shadingRateAttachmentTexelSize_{width}}}\right\rceil$
    for each element of `pDeviceRenderAreas`
  * 
    If
    the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not enabled
    or the [`robustFragmentShadingRateAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustFragmentShadingRateAttachmentAccess) limit is
    `VK_FALSE` or the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure was
    created with [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` greater
    than 0,
    the `pNext` chain contains a [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md)
    structure, its `deviceRenderAreaCount` member is not 0, and the
    `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, `imageView`
    must have a height greater than or equal to
    $\left\lceil{\frac{pDeviceRenderAreas_{y}+pDeviceRenderAreas_{height}}{shadingRateAttachmentTexelSize_{height}}}\right\rceil$
    for each element of `pDeviceRenderAreas`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, and `viewMask`
    is `0`, `imageView` must have a `layerCount` that is either
    equal to `1` or greater than or equal to
    `VkRenderingInfo`::`layerCount`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, and `viewMask`
    is not `0`, `imageView` must have a `layerCount` that is either
    equal to `1` or greater than the index of the most significant bit in
    `viewMask`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, it must not be
    equal to the `imageView` or `resolveImageView` member of
    `pDepthAttachment`, `pStencilAttachment`, or any element of
    `pColorAttachments`
  * 
    If the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, it must not be
    equal to the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain
  * 
    If the [`multiview`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview) feature is not enabled,
    `viewMask` must be `0`
  * 
    The index of the most significant bit in `viewMask` must be less
    than [`maxMultiviewViewCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMultiviewViewCount)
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
    Valid attachments specified by this structure must not be bound to
    memory locations that are bound to any other valid attachments specified
    by this structure
  * 
    If `flags` includes `VK_RENDERING_CONTENTS_INLINE_BIT_KHR` then
    at least one of the following features must be enabled
    * [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)
    * [`nestedCommandBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nestedCommandBuffer)
  * 
    `pDepthAttachment`->resolveMode must not be
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`
  * 
    `pStencilAttachment`->resolveMode must not be
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`
  * 
    If `colorAttachmentCount` is not `1`, the `resolveMode` member
    of any element of `pColorAttachments` must not be
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`
  * 
    If the `resolveMode` of any element of `pColorAttachments` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md)::`imageView`
    must be dlink:VK_NULL_HANDLE
  * 
    If the `resolveMode` of any element of `pColorAttachments` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md)::`imageView`
    must be dlink:VK_NULL_HANDLE
  * 
    If the `pNext` chain contains a [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md)
    structure, the union of stripe areas defined by the elements of
    [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md)::`pStripeInfos` must cover the
    `renderArea`
  * 
    If `colorAttachmentCount` is not `0` and the `imageView` member
    of an element of `pColorAttachments` is not dlink:VK_NULL_HANDLE,
    that `imageView` must have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `colorAttachmentCount` is not `0`, and there is an element of
    `pColorAttachments` with
    either its `resolveMode` member set to
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`, or
    its `imageView` member not set to dlink:VK_NULL_HANDLE, its
    `resolveMode` member not set to `VK_RESOLVE_MODE_NONE`, and
    `resolveImageView` is not dlink:VK_NULL_HANDLE, then the
    `resolveImageView` member of that element of `pColorAttachments`
    must have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `pDepthAttachment` is not `NULL` and
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->imageView must have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `pDepthAttachment` is not `NULL`,
    `pDepthAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pDepthAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    and `pDepthAttachment`->resolveImageView is not
    dlink:VK_NULL_HANDLE, `pDepthAttachment`->resolveImageView must
    have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `pStencilAttachment` is not `NULL` and
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->imageView must have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `pStencilAttachment` is not `NULL`,
    `pStencilAttachment`->imageView is not dlink:VK_NULL_HANDLE,
    `pStencilAttachment`->resolveMode is not `VK_RESOLVE_MODE_NONE`,
    and `pStencilAttachment`->resolveImageView is not
    dlink:VK_NULL_HANDLE, `pStencilAttachment`->resolveImageView must
    have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If the `imageView` member of a
    [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, it must have been
    created with the [identity
    swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE, it must have been
    created with the [identity
    swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If the `imageView` member of a
    [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md) structure included
    in the `pNext` chain is not dlink:VK_NULL_HANDLE,
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` must not be included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`
  * 
    If the `resolveMode` of any element of `pColorAttachments` is
    `VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID`,
    `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM` must not be included
    in [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`flags`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDERING_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md), [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md), [VkRenderPassPerformanceCountersByRegionBeginInfoARM](VkRenderPassPerformanceCountersByRegionBeginInfoARM.md), [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md), [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md), or [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkRenderingFlagBits](VkRenderingFlagBits.md) values
*  If `colorAttachmentCount` is not `0`, `pColorAttachments` must be a valid pointer to an array of `colorAttachmentCount` valid [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md) structures
*  If `pDepthAttachment` is not `NULL`, `pDepthAttachment` must be a valid pointer to a valid [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md) structure
*  If `pStencilAttachment` is not `NULL`, `pStencilAttachment` must be a valid pointer to a valid [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md) structure

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_QCOM_tile_properties, reflink:VK_VERSION_1_3, `VkRect2D`, [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md), tlink:VkRenderingFlags, [VkStructureType](VkStructureType.md), [vkCmdBeginRendering](vkCmdBeginRendering.md), [vkCmdBeginRendering](vkCmdBeginRendering.md), `vkGetDynamicRenderingTilePropertiesQCOM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderingInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md), [VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM](VkMultiviewPerViewRenderAreasRenderPassBeginInfoQCOM.md), [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkRenderPassPerformanceCountersByRegionBeginInfoARM](VkRenderPassPerformanceCountersByRegionBeginInfoARM.md), [VkRenderPassStripeBeginInfoARM](VkRenderPassStripeBeginInfoARM.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md), [VkRenderingFlagBits](VkRenderingFlagBits.md), [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md), [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md), [VkStructureType](VkStructureType.md), [VkTileMemorySizeInfoQCOM](VkTileMemorySizeInfoQCOM.md), [vkCmdBeginRendering](vkCmdBeginRendering.md).
