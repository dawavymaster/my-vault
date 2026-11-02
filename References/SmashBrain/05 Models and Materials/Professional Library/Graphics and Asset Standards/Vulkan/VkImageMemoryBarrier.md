---
title: "VkImageMemoryBarrier"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkImageMemoryBarrier

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageMemoryBarrier - Structure specifying the parameters of an image memory barrier

## C Specification

The `VkImageMemoryBarrier` structure is defined as:

WARNING: This functionality is superseded by VkImageMemoryBarrier2. See Legacy Functionality for more information.

```c
typedef struct VkImageMemoryBarrier {
    VkStructureType            sType;
    const void*                pNext;
    VkAccessFlags              srcAccessMask;
    VkAccessFlags              dstAccessMask;
    VkImageLayout              oldLayout;
    VkImageLayout              newLayout;
    uint32_t                   srcQueueFamilyIndex;
    uint32_t                   dstQueueFamilyIndex;
    VkImage                    image;
    VkImageSubresourceRange    subresourceRange;
} VkImageMemoryBarrier;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `dstAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [destination access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `oldLayout` is the old layout in an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).
  * `newLayout` is the new layout in an
    [image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).
  * `srcQueueFamilyIndex` is the source queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `dstQueueFamilyIndex` is the destination queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `image` is a handle to the image affected by this barrier.
  * `subresourceRange` describes the [image
    subresource range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views) within `image` that is affected by this barrier.

## Description

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to access to memory through the specified image subresource range,
via access types in the [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks)
specified by `srcAccessMask`.
If `srcAccessMask` includes `VK_ACCESS_HOST_WRITE_BIT`, memory
writes performed by that access type are also made visible, as that access
type is not performed through a resource.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to access to memory through the specified image subresource range,
via access types in the [destination access
mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks) specified by `dstAccessMask`.
If `dstAccessMask` includes `VK_ACCESS_HOST_WRITE_BIT` or
`VK_ACCESS_HOST_READ_BIT`, available memory writes are also made visible
to accesses of those types, as those access types are not performed through
a resource.

If `srcQueueFamilyIndex` is not equal to `dstQueueFamilyIndex`, and
`srcQueueFamilyIndex` is equal to the current queue family, then the
memory barrier defines a [queue
family release operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release) for the specified image subresource range, and
if `dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the second synchronization scope of the calling command does not apply to
this operation.

If `dstQueueFamilyIndex` is not equal to `srcQueueFamilyIndex`, and
`dstQueueFamilyIndex` is equal to the current queue family, then the
memory barrier defines a [queue
family acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire) for the specified image subresource range, and
if `dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the first synchronization scope of the calling command does not apply to
this operation.

If the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
enabled or `oldLayout` is not equal to `newLayout`,
`oldLayout` and `newLayout` define an
[image layout transition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions) for
the specified image subresource range.

If the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is
enabled, `srcQueueFamilyIndex` and `dstQueueFamilyIndex` are equal,
and `oldLayout` and `newLayout` are also equal, the layout values
are ignored and the image contents are preserved regardless of the values of
`oldLayout`, `newLayout`, and the current layout of the image.

If `image` is a 3D image created with
`VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` and the
[`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is enabled, the
`baseArrayLayer` and `layerCount` members of `subresourceRange`
specify the subset of slices of the 3D image affected by the memory barrier,
including the layout transition.
Any slices of a 3D image not included in `subresourceRange` are not
affected by the memory barrier and remain in their existing layout.

If `image` has a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and the
image is _disjoint_, then including `VK_IMAGE_ASPECT_COLOR_BIT` in the
`aspectMask` member of `subresourceRange` is equivalent to including
`VK_IMAGE_ASPECT_PLANE_0_BIT`, `VK_IMAGE_ASPECT_PLANE_1_BIT`, and
(for three-plane formats only) `VK_IMAGE_ASPECT_PLANE_2_BIT`.

### Valid Usage

  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` must be
    `VK_IMAGE_LAYOUT_UNDEFINED` or the current layout of the image
    subresources affected by the barrier
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `newLayout` must not be
    `VK_IMAGE_LAYOUT_UNDEFINED` or
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT` or
    `VK_IMAGE_LAYOUT_PREINITIALIZED`
  * 
    If `image` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `srcQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family
  * 
    If `image` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `dstQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family

  * 
    {empty}
If
    the `VK_KHR_external_memory` extension is not enabled,
and
    the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
    the `VkInstance` is not greater than or equal to Version 1.1,
    `srcQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    {empty}
If
    the `VK_KHR_external_memory` extension is not enabled,
and
    the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
    the `VkInstance` is not greater than or equal to Version 1.1,
    `dstQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    If the `VK_EXT_queue_family_foreign` extension is not enabled,
    `srcQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_FOREIGN_EXT`
  * 
    If the `VK_EXT_queue_family_foreign` extension is not enabled,
    `dstQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_FOREIGN_EXT`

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
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL` then `image` must
    have been created with the `VK_IMAGE_USAGE_SAMPLED_BIT` or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` then `image` must have
    been created with the `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag
    set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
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
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` then `image` must
    have been created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` then `image` must
    have been created with the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL` then `image` must
    have been created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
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
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL`, `image` must have been
    created with the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL`, `image` must have been
    created with at least one of the
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`,
    `VK_IMAGE_USAGE_SAMPLED_BIT`, or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR` then
    `image` must have been created with the
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage flag
    set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_SRC_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DST_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR` then `image` must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`
    usage flag set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR` then `image`
    must have been created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` usage flags set
  * 
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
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
    If [layouts are not ignored](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-barrier-ignored-layout), `oldLayout` or `newLayout` is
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
    If
    the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
    enabled, and
    `image` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, at least one of
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` must be
    `VK_QUEUE_FAMILY_IGNORED`
  * 
    If
    the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
    enabled, and
    `image` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, `srcQueueFamilyIndex` must be
    `VK_QUEUE_FAMILY_IGNORED`
    or `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    If
    the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
    enabled, and
    `image` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, `dstQueueFamilyIndex` must be
    `VK_QUEUE_FAMILY_IGNORED`
    or `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    If `dstQueueFamilyIndex` is `VK_QUEUE_FAMILY_EXTERNAL` and
    `image` was created with
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_BIT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_KMT_BIT` in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes`,
    `newLayout` must be `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If `srcQueueFamilyIndex` is `VK_QUEUE_FAMILY_EXTERNAL` and
    `image` was created with
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_BIT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_KMT_BIT` in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes`,
    `oldLayout` must be `VK_IMAGE_LAYOUT_GENERAL` or
    `VK_IMAGE_LAYOUT_UNDEFINED`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md) or [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `oldLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `newLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `image` must be a valid `VkImage` handle
*  `subresourceRange` must be a valid [VkImageSubresourceRange](VkImageSubresourceRange.md) structure

## See Also

reflink:VK_VERSION_1_0, tlink:VkAccessFlags, `VkImage`, [VkImageLayout](VkImageLayout.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkStructureType](VkStructureType.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdWaitEvents](vkCmdWaitEvents.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageMemoryBarrier).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdWaitEvents](vkCmdWaitEvents.md).
