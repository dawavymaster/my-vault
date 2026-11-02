---
title: "vkCmdClearDepthStencilImage"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc"
license: "CC-BY-4.0"
---

# vkCmdClearDepthStencilImage

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdClearDepthStencilImage - Fill regions of a combined depth/stencil image

## C Specification

To clear one or more subranges of a depth/stencil image, call:

```c
void vkCmdClearDepthStencilImage(
    VkCommandBuffer                             commandBuffer,
    VkImage                                     image,
    VkImageLayout                               imageLayout,
    const VkClearDepthStencilValue*             pDepthStencil,
    uint32_t                                    rangeCount,
    const VkImageSubresourceRange*              pRanges);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `image` is the image to be cleared.
  * `imageLayout` specifies the current layout of the image subresource
    ranges to be cleared, and must be `VK_IMAGE_LAYOUT_GENERAL` or
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`.
  * `pDepthStencil` is a pointer to a `VkClearDepthStencilValue`
    structure containing the values that the depth and stencil image
    subresource ranges will be cleared to (see [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears-values](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears-values) below).
  * `rangeCount` is the number of image subresource range structures in
    `pRanges`.
  * `pRanges` is a pointer to an array of [VkImageSubresourceRange](VkImageSubresourceRange.md)
    structures describing a range of mipmap levels, array layers, and
    aspects to be cleared, as described in [Image
    Views](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views).

## Description

### Valid Usage
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-format-features) of `image`
    must contain `VK_FORMAT_FEATURE_TRANSFER_DST_BIT`
  * 
    If the `aspectMask` member of any element of `pRanges` includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`, and `image` was created with
    link:VkImageStencilUsageCreateInfo.html[separate stencil usage^], it must have
    been created with the `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag
    set
  * 
    If the `aspectMask` member of any element of `pRanges` includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`,
    and `image` was not created with
    link:VkImageStencilUsageCreateInfo.html[separate stencil usage^],
    the `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag must have been set
    in the [VkImageCreateInfo](VkImageCreateInfo.md)::`usage` used to create `image`
  * 
    If the `aspectMask` member of any element of `pRanges` includes
    `VK_IMAGE_ASPECT_DEPTH_BIT`, `image` must have been created
    with the `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If `image` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `imageLayout` must specify the layout of the image subresource
    ranges of `image` specified in `pRanges` at the time this
    command is executed on a `VkDevice`
  * 
    `imageLayout` must be either of
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL` or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    The [VkImageSubresourceRange](VkImageSubresourceRange.md)::`aspectMask` member of each
    element of the `pRanges` array must not include bits other than
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the `image`'s format does not have a stencil component, then the
    [VkImageSubresourceRange](VkImageSubresourceRange.md)::`aspectMask` member of each element
    of the `pRanges` array must not include the
    `VK_IMAGE_ASPECT_STENCIL_BIT` bit
  * 
    If the `image`'s format does not have a depth component, then the
    [VkImageSubresourceRange](VkImageSubresourceRange.md)::`aspectMask` member of each element
    of the `pRanges` array must not include the
    `VK_IMAGE_ASPECT_DEPTH_BIT` bit
  * 
    The [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseMipLevel` members of the
    elements of the `pRanges` array must each be less than the
    `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    For each [VkImageSubresourceRange](VkImageSubresourceRange.md) element of `pRanges`, if the
    `levelCount` member is not `VK_REMAINING_MIP_LEVELS`, then
    $`baseMipLevel` {plus} `levelCount`$ must be less than or
    equal to the `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when
    `image` was created
  * 
    The [VkImageSubresourceRange](VkImageSubresourceRange.md)::`baseArrayLayer` members of the
    elements of the `pRanges` array must each be less than the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    For each [VkImageSubresourceRange](VkImageSubresourceRange.md) element of `pRanges`, if the
    `layerCount` member is not `VK_REMAINING_ARRAY_LAYERS`, then
    $`baseArrayLayer` {plus} `layerCount`$ must be less than or
    equal to the `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when
    `image` was created
  * 
    `image` must have a depth/stencil format
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    `image` must not be a protected image
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    `image` must not be an unprotected image

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `image` must be a valid `VkImage` handle
*  `imageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pDepthStencil` must be a valid pointer to a valid `VkClearDepthStencilValue` structure
*  `pRanges` must be a valid pointer to an array of `rangeCount` valid [VkImageSubresourceRange](VkImageSubresourceRange.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `rangeCount` must be greater than `0`
*  Both of `commandBuffer`, and `image` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdClearDepthStencilImage is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, `VkClearDepthStencilValue`, [VkCommandBuffer](VkCommandBuffer.md), `VkImage`, [VkImageLayout](VkImageLayout.md), [VkImageSubresourceRange](VkImageSubresourceRange.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdClearDepthStencilImage).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageSubresourceRange](VkImageSubresourceRange.md).
