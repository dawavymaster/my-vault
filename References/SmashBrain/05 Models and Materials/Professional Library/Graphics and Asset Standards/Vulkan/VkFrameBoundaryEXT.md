---
title: "VkFrameBoundaryEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkFrameBoundaryEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFrameBoundaryEXT - Add frame boundary information to queue submissions

## C Specification

The `VkFrameBoundaryEXT` structure is defined as:

```c
typedef struct VkFrameBoundaryEXT {
    VkStructureType            sType;
    const void*                pNext;
    VkFrameBoundaryFlagsEXT    flags;
    uint64_t                   frameID;
    uint32_t                   imageCount;
    const VkImage*             pImages;
    uint32_t                   bufferCount;
    const VkBuffer*            pBuffers;
    uint64_t                   tagName;
    size_t                     tagSize;
    const void*                pTag;
} VkFrameBoundaryEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkFrameBoundaryFlagBitsEXT` that can
    flag the last submission of a frame identifier.
  * `frameID` is the frame identifier.
  * `imageCount` is the number of images that store frame results.
  * `pImages` is a pointer to an array of VkImage objects with
    imageCount entries.
  * `bufferCount` is the number of buffers that store the frame results.
  * `pBuffers` is a pointer to an array of VkBuffer objects with
    bufferCount entries.
  * `tagName` is a numerical identifier for tag data.
  * `tagSize` is the number of bytes of tag data.
  * `pTag` is a pointer to an array of `tagSize` bytes containing
    tag data.

## Description

The application can associate frame boundary information to a queue
submission call by adding a `VkFrameBoundaryEXT` structure to the
`pNext` chain of [queue submission](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission),
[VkPresentInfoKHR](VkPresentInfoKHR.md),
or [VkBindSparseInfo](VkBindSparseInfo.md).

**NOTE**
The frame identifier is used to associate one or more queue submissions to a
frame.
It is meant to be unique within a frame lifetime, i.e. it is possible
(though not recommended) to reuse frame identifiers, as long as any two
frames that may have overlapping queue submissions (as in the example above)
use different frame identifiers.

Since the concept of frame is application-dependent, there is no way to
validate the use of frame identifier.
It is good practice to use a monotonically increasing counter as the frame
identifier and not reuse identifiers between frames.

The `pImages` and `pBuffers` arrays contain a list of images and
buffers which store the "`end result`" of the frame.
As the concept of frame is application-dependent, not all frames may
produce their results in images or buffers, yet this is a sufficiently
common case to be handled by `VkFrameBoundaryEXT`.
Note that no extra information, such as image layout is being provided,
since the images are meant to be used by tools which would already be
tracking this required information.
Having the possibility of passing a list of end-result images makes
`VkFrameBoundaryEXT` as expressive as [vkQueuePresentKHR](vkQueuePresentKHR.md), which is
often the default frame boundary delimiter.

The application can also associate arbitrary extra information via tag data
using `tagName`, `tagSize` and `pTag`.
This extra information is typically tool-specific.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FRAME_BOUNDARY_EXT`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkFrameBoundaryFlagBitsEXT` values
*  If `imageCount` is not `0`, and `pImages` is not `NULL`, `pImages` must be a valid pointer to an array of `imageCount` valid `VkImage` handles
*  If `bufferCount` is not `0`, and `pBuffers` is not `NULL`, `pBuffers` must be a valid pointer to an array of `bufferCount` valid `VkBuffer` handles
*  If `tagSize` is not `0`, and `pTag` is not `NULL`, `pTag` must be a valid pointer to an array of `tagSize` bytes
*  Both of the elements of `pBuffers`, and the elements of `pImages` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structures::
  * [VkBindSparseInfo](VkBindSparseInfo.md)
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)
  * [VkSubmitInfo](VkSubmitInfo.md)
  * [VkSubmitInfo2](VkSubmitInfo2.md)

## See Also

reflink:VK_EXT_frame_boundary, `VkBuffer`, tlink:VkFrameBoundaryFlagsEXT, `VkImage`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFrameBoundaryEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo](VkSubmitInfo.md), [VkSubmitInfo2](VkSubmitInfo2.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
