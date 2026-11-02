---
title: "VkHostImageLayoutTransitionInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkHostImageLayoutTransitionInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkHostImageLayoutTransitionInfo - Structure specifying the parameters of a host-side image layout transition

## C Specification

The `VkHostImageLayoutTransitionInfo` structure is defined as:

```c
typedef struct VkHostImageLayoutTransitionInfo {
    VkStructureType            sType;
    const void*                pNext;
    VkImage                    image;
    VkImageLayout              oldLayout;
    VkImageLayout              newLayout;
    VkImageSubresourceRange    subresourceRange;
} VkHostImageLayoutTransitionInfo;
```

```c
typedef VkHostImageLayoutTransitionInfo VkHostImageLayoutTransitionInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `image` is a handle to the image affected by this layout transition.
  * `oldLayout` is the old layout in an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).
  * `newLayout` is the new layout in an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).
  * `subresourceRange` describes the [image
    subresource range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views) within `image` that is affected by this layout
    transition.

## Description

`vkTransitionImageLayout` does not check whether the device memory
associated with an image is currently in use before performing the layout
transition.
The application must guarantee that any previously submitted command that
reads from or writes to this subresource has completed before the host
performs the layout transition.
The memory of `image` is accessed by the host as if [coherent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-coherent).

If `image` is a 3D image created with
`VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` and the
[`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is enabled, the
`baseArrayLayer` and `layerCount` members of `subresourceRange`
specify the subset of slices of the 3D image affected by the memory barrier,
including the layout transition.
Any slices of a 3D image not included in `subresourceRange` are not
affected by the memory barrier and remain in their existing layout.

**NOTE**
Image layout transitions performed on the host do not require queue family
ownership transfers as the physical layout of the image will not vary
between queue families for the layouts supported by this function.

**NOTE**
If the device has written to the image memory, it is not automatically made
available to the host.
Before this command can be called, a memory barrier for this image must
have been issued on the device with the second
[synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) including
`VK_PIPELINE_STAGE_HOST_BIT` and `VK_ACCESS_HOST_READ_BIT`.

Because queue submissions [automatically make host memory visible to the device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-host-writes), there would not be a
need for a memory barrier before using the results of this layout transition
on the device.

### Valid Usage
  * 
    `image` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set

  * 
    `subresourceRange`.baseMipLevel must be less than the
    `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If `subresourceRange`.levelCount is not
    `VK_REMAINING_MIP_LEVELS`, $`subresourceRange`.baseMipLevel
    {plus} `subresourceRange`.levelCount$ must be less than or equal to
    the `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when
    `image` was created
  * 
    If `image` is not a 3D image or was created without
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set, or the
    `maintenance9` feature is not enabled,
    `subresourceRange`.baseArrayLayer must be less than the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If the `maintenance9` feature is enabled
    and `image` is a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set,
    `subresourceRange`.baseArrayLayer must be less than the depth
    computed from `baseMipLevel` and `extent`.depth specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created, according to the
    formula defined in Image Mip Level     Sizing
  * 
    If the `maintenance9` feature is enabled
    and `image` is a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set and either
    `subresourceRange`.baseArrayLayer is not equal to 0 or
    `subresourceRange`.layerCount is not equal to
    `VK_REMAINING_ARRAY_LAYERS`, `subresourceRange`.levelCount must
    be 1
  * 
    If
    `image` is not a 3D image or was created without
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set, or the
    `maintenance9` feature is not enabled,
    and
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`subresourceRange`.baseArrayLayer {plus}
    `subresourceRange`.layerCount$ must be less than or equal to the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If the `maintenance9` feature is enabled,
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, and `image` is a 3D image created
    with `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set,
    $`subresourceRange`.baseArrayLayer {plus}
    `subresourceRange`.layerCount$ must be less than or equal to the
    depth computed from `baseMipLevel` and `extent`.depth specified
    in [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created, according to
    the formula defined in Image Mip     Level Sizing
  * 
    If `image` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    If `image` has a color format
    that is single-plane,
    then the `aspectMask` member of `subresourceRange` must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `image` has a color format and is not _disjoint_, then the
    `aspectMask` member of `subresourceRange` must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `image` has a multi-planar format and
    the image is _disjoint_, then the `aspectMask` member of
    `subresourceRange` must include at least one
    multi-planar aspect mask bit or
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `image` has a depth/stencil format with both depth and stencil
    and the `separateDepthStencilLayouts` feature is not enabled,
    then the `aspectMask` member of `subresourceRange` must include
    both `VK_IMAGE_ASPECT_DEPTH_BIT` and
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `image` has a depth/stencil format with both depth and stencil
    and the `separateDepthStencilLayouts` feature is enabled, then the
    `aspectMask` member of `subresourceRange` must include either
    or both `VK_IMAGE_ASPECT_DEPTH_BIT` and
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `image` has a depth-only format then the `aspectMask` member
    of `subresourceRange` must be `VK_IMAGE_ASPECT_DEPTH_BIT`
  * 
    If `image` has a stencil-only format then the `aspectMask`
    member of `subresourceRange` must be
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the `aspectMask` member of `subresourceRange` includes
    `VK_IMAGE_ASPECT_DEPTH_BIT`, `oldLayout` and `newLayout`
    must not be one of `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `aspectMask` member of `subresourceRange` includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`, `oldLayout` and `newLayout`
    must not be one of `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    `subresourceRange`.aspectMask must be valid for the `format`
    the `image` was created with

  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL` then `image` must
    have been created with the `VK_IMAGE_USAGE_SAMPLED_BIT` or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` then `image` must have
    been created with the `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag
    set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL` then `image` must have
    been created with the `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag
    set
  * 
    If the zeroInitializeDeviceMemory feature is not enabled, `oldLayout`
    must not be `VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`
  * 
    If `oldLayout` is `VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`, then
    all subresources must be included in the barrier
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` then `image` must
    have been created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL` then `image` must
    have been created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If the `synchronization2` feature is
    not enabled, `oldLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `newLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL`, `image` must have been
    created with the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL`, `image` must have been
    created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage flag
    set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_SRC_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DST_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`
    usage flag set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` usage flags set
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` then
    `image` must have been created with either the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set, and
    the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_SAMPLED_BIT` usage flags set, and the
    `VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` usage flag set
  * 
    If the `attachmentFeedbackLoopLayout` feature is not enabled,
    `newLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT`
  * 
    If  `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ` then `image` must have
    been created with either the `VK_IMAGE_USAGE_STORAGE_BIT` usage flag
    set, or with both the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage
    flag and either of the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled,
    `oldLayout` must not be `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled,
    `newLayout` must not be `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`

  * 
    `oldLayout` must be either `VK_IMAGE_LAYOUT_UNDEFINED` or the
    current layout of the image subresources as specified in
    `subresourceRange`
  * 
    If `oldLayout` is not `VK_IMAGE_LAYOUT_UNDEFINED`,
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`,
    or `VK_IMAGE_LAYOUT_PREINITIALIZED`, it must be one of the layouts
    in [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md)::`pCopySrcLayouts`
  * 
    `newLayout` must be one of the layouts in
    [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md)::`pCopyDstLayouts`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_HOST_IMAGE_LAYOUT_TRANSITION_INFO`
*  `pNext` must be `NULL`
*  `image` must be a valid `VkImage` handle
*  `oldLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `newLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `subresourceRange` must be a valid [VkImageSubresourceRange](VkImageSubresourceRange.md) structure

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, `VkImage`, [VkImageLayout](VkImageLayout.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkStructureType](VkStructureType.md), `vkTransitionImageLayout`, `vkTransitionImageLayout`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkHostImageLayoutTransitionInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md), [VkStructureType](VkStructureType.md).
