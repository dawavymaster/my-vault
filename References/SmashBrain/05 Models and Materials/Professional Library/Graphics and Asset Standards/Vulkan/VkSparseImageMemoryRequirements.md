---
title: "VkSparseImageMemoryRequirements"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkSparseImageMemoryRequirements

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSparseImageMemoryRequirements - Structure specifying sparse image memory requirements

## C Specification

The `VkSparseImageMemoryRequirements` structure is defined as:

```c
typedef struct VkSparseImageMemoryRequirements {
    VkSparseImageFormatProperties    formatProperties;
    uint32_t                         imageMipTailFirstLod;
    VkDeviceSize                     imageMipTailSize;
    VkDeviceSize                     imageMipTailOffset;
    VkDeviceSize                     imageMipTailStride;
} VkSparseImageMemoryRequirements;
```

## Members

  * `formatProperties` is a `VkSparseImageFormatProperties`
    structure specifying properties of the image format.
  * `imageMipTailFirstLod` is the first mip level at which image
    subresources are included in the mip tail region.
  * `imageMipTailSize` is the memory size (in bytes) of the mip tail
    region.
    If `formatProperties`.flags contains
    `VK_SPARSE_IMAGE_FORMAT_SINGLE_MIPTAIL_BIT`, this is the size of the
    whole mip tail, otherwise this is the size of the mip tail of a single
    array layer.
    This value is guaranteed to be a multiple of the sparse block size in
    bytes.
  * `imageMipTailOffset` is the opaque memory offset used with
    [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md) to bind the mip tail region(s).
  * `imageMipTailStride` is the offset stride between each array-layer's
    mip tail, if `formatProperties`.flags does not contain
    `VK_SPARSE_IMAGE_FORMAT_SINGLE_MIPTAIL_BIT` (otherwise the value is
    undefined:).

## Description

## See Also

reflink:VK_VERSION_1_0, `VkDeviceSize`, `VkSparseImageFormatProperties`, `VkSparseImageMemoryRequirements2`, [vkGetImageSparseMemoryRequirements](vkGetImageSparseMemoryRequirements.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSparseImageMemoryRequirements).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md), [vkGetImageSparseMemoryRequirements](vkGetImageSparseMemoryRequirements.md).
