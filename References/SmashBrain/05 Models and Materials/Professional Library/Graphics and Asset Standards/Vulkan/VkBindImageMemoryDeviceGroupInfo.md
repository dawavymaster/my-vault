---
title: "VkBindImageMemoryDeviceGroupInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindImageMemoryDeviceGroupInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBindImageMemoryDeviceGroupInfo - Structure specifying device within a group to bind to

## C Specification

The `VkBindImageMemoryDeviceGroupInfo` structure is defined as:

```c
typedef struct VkBindImageMemoryDeviceGroupInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           deviceIndexCount;
    const uint32_t*    pDeviceIndices;
    uint32_t           splitInstanceBindRegionCount;
    const VkRect2D*    pSplitInstanceBindRegions;
} VkBindImageMemoryDeviceGroupInfo;
```

```c
typedef VkBindImageMemoryDeviceGroupInfo VkBindImageMemoryDeviceGroupInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `deviceIndexCount` is the number of elements in
    `pDeviceIndices`.
  * `pDeviceIndices` is a pointer to an array of device indices.
  * `splitInstanceBindRegionCount` is the number of elements in
    `pSplitInstanceBindRegions`.
  * `pSplitInstanceBindRegions` is a pointer to an array of
    `VkRect2D` structures describing which regions of the image are
    attached to each instance of memory.

## Description

If the `pNext` chain of [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md) includes a
`VkBindImageMemoryDeviceGroupInfo` structure, then that structure
determines how memory is bound to images across multiple devices in a device
group.

If `deviceIndexCount` is greater than zero, then on device index $i$
`image` is attached to the instance of the memory on the physical device
with device index $`pDeviceIndices`[i]$.

Let $N$ be the number of physical devices in the logical device.
If `splitInstanceBindRegionCount` is greater than zero, then
`pSplitInstanceBindRegions` is a pointer to an array of $N^2^$
rectangles, where the image region specified by the rectangle at element
$i*N+j$ in resource instance $i$ is bound to the memory instance
$j$.
The blocks of the memory that are bound to each sparse image block region
use an offset in memory, relative to `memoryOffset`, computed as if the
whole image was being bound to a contiguous range of memory.
In other words, horizontally adjacent image blocks use consecutive blocks of
memory, vertically adjacent image blocks are separated by the number of
bytes per block multiplied by the width in blocks of `image`, and the
block at $(0,0)$ corresponds to memory starting at `memoryOffset`.

If `splitInstanceBindRegionCount` and `deviceIndexCount` are zero
and the memory comes from a memory heap with the
`VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` bit set, then it is as if
`pDeviceIndices` contains consecutive indices from zero to the number of
physical devices in the logical device, minus one.
In other words, by default each physical device attaches to its own instance
of the memory.

If `splitInstanceBindRegionCount` and `deviceIndexCount` are zero
and the memory comes from a memory heap without the
`VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` bit set, then it is as if
`pDeviceIndices` contains an array of zeros.
In other words, by default each physical device attaches to instance zero.

### Valid Usage
  * 
    At least one of `deviceIndexCount` and
    `splitInstanceBindRegionCount` must be zero
  * 
    `deviceIndexCount` must either be zero or equal to the number of
    physical devices in the logical device
  * 
    All elements of `pDeviceIndices` must be valid device indices
  * 
    `splitInstanceBindRegionCount` must either be zero or equal to the
    number of physical devices in the logical device squared
  * 
    Elements of `pSplitInstanceBindRegions` that correspond to the same
    instance of an image must not overlap
  * 
    The `offset`.x member of any element of
    `pSplitInstanceBindRegions` must be a multiple of the sparse image
    block width
    (`VkSparseImageFormatProperties`::`imageGranularity`.width) of
    all non-metadata aspects of the image
  * 
    The `offset`.y member of any element of
    `pSplitInstanceBindRegions` must be a multiple of the sparse image
    block height
    (`VkSparseImageFormatProperties`::`imageGranularity`.height) of
    all non-metadata aspects of the image
  * 
    The `extent`.width member of any element of
    `pSplitInstanceBindRegions` must either be a multiple of the sparse
    image block width of all non-metadata aspects of the image, or else
    `extent`.width {plus} `offset`.x must equal the width of the
    image subresource
  * 
    The `extent`.height member of any element of
    `pSplitInstanceBindRegions` must either be a multiple of the sparse
    image block height of all non-metadata aspects of the image, or else
    `extent`.height {plus} `offset`.y must equal the height of the
    image subresource

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_IMAGE_MEMORY_DEVICE_GROUP_INFO`
*  If `deviceIndexCount` is not `0`, `pDeviceIndices` must be a valid pointer to an array of `deviceIndexCount` `uint32_t` values
*  If `splitInstanceBindRegionCount` is not `0`, `pSplitInstanceBindRegions` must be a valid pointer to an array of `splitInstanceBindRegionCount` `VkRect2D` structures

### Structure Chaining
Extends the structure::
  * [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md)

## See Also

reflink:VK_KHR_bind_memory2, reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, `VkRect2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindImageMemoryDeviceGroupInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md), [VkStructureType](VkStructureType.md).
