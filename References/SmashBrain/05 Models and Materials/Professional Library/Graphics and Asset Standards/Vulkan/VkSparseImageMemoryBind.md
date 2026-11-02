---
title: "VkSparseImageMemoryBind"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkSparseImageMemoryBind

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSparseImageMemoryBind - Structure specifying sparse image memory bind

## C Specification

The `VkSparseImageMemoryBind` structure is defined as:

```c
typedef struct VkSparseImageMemoryBind {
    VkImageSubresource         subresource;
    VkOffset3D                 offset;
    VkExtent3D                 extent;
    VkDeviceMemory             memory;
    VkDeviceSize               memoryOffset;
    VkSparseMemoryBindFlags    flags;
} VkSparseImageMemoryBind;
```

## Members

  * `subresource` is the image _aspect_ and region of interest in the
    image.
  * `offset` are the coordinates of the first texel within the image
    subresource to bind.
  * `extent` is the size in texels of the region within the image
    subresource to bind.
    The extent must be a multiple of the sparse image block dimensions,
    except when binding sparse image blocks along the edge of an image
    subresource it can instead be such that any coordinate of
    $`offset` {plus} `extent`$ equals the corresponding
    dimensions of the image subresource.
  * `memory` is the `VkDeviceMemory` object that the sparse image
    blocks of the image are bound to.
    If `memory` is dlink:VK_NULL_HANDLE, the sparse image blocks are
    unbound.
  * `memoryOffset` is an offset into the `VkDeviceMemory` object.
    If `memory` is dlink:VK_NULL_HANDLE, this value is ignored.
  * `flags` are sparse memory binding flags.

## Description

### Valid Usage
  * 
    If the [`sparseResidencyAliased`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidencyAliased)
    feature is not enabled, and if any other resources are bound to ranges
    of `memory`, the range of `memory` being bound must not overlap
    with those bound ranges
  * 
    `memory` and `memoryOffset` must match the memory requirements
    of the calling command's `image`, as described in section
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-association](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-association)
  * 
    `offset`.x must be a multiple of the sparse image block width
    (`VkSparseImageFormatProperties`::`imageGranularity`.width) of
    the image
  * 
    `extent`.width must be greater than `0`
  * 
    `extent`.width must either be a multiple of the sparse image block
    width of the image, or else $(`extent`.width {plus}
    `offset`.x)$ must equal the width of the image subresource
  * 
    `offset`.y must be a multiple of the sparse image block height
    (`VkSparseImageFormatProperties`::`imageGranularity`.height) of
    the image
  * 
    `extent`.height must be greater than `0`
  * 
    `extent`.height must either be a multiple of the sparse image block
    height of the image, or else $(`extent`.height {plus}
    `offset`.y)$ must equal the height of the image subresource
  * 
    `offset`.z must be a multiple of the sparse image block depth
    (`VkSparseImageFormatProperties`::`imageGranularity`.depth) of
    the image
  * 
    `extent`.depth must be greater than `0`
  * 
    `extent`.depth must either be a multiple of the sparse image block
    depth of the image, or else $(`extent`.depth {plus}
    `offset`.z)$ must equal the depth of the image subresource
  * 
    If `memory` was created with
    [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` not equal to `0`, at
    least one handle type it contained must also have been set in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when the image
    was created
  * 
    If `memory` was created by a memory import operation, the external
    handle type of the imported memory must also have been set in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when
    `image` was created

### Valid Usage (Implicit)
*  `subresource` must be a valid `VkImageSubresource` structure
*  If `memory` is not dlink:VK_NULL_HANDLE, `memory` must be a valid `VkDeviceMemory` handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSparseMemoryBindFlagBits` values

## See Also

reflink:VK_VERSION_1_0, `VkDeviceMemory`, `VkDeviceSize`, `VkExtent3D`, `VkImageSubresource`, `VkOffset3D`, `VkSparseImageMemoryBindInfo`, tlink:VkSparseMemoryBindFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSparseImageMemoryBind).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md).
