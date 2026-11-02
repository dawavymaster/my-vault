---
title: "VkBufferCollectionConstraintsInfoFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferCollectionConstraintsInfoFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferCollectionConstraintsInfoFUCHSIA - Structure of general buffer collection constraints

## C Specification

The `VkBufferCollectionConstraintsInfoFUCHSIA` structure is defined as:

```c
typedef struct VkBufferCollectionConstraintsInfoFUCHSIA {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           minBufferCount;
    uint32_t           maxBufferCount;
    uint32_t           minBufferCountForCamping;
    uint32_t           minBufferCountForDedicatedSlack;
    uint32_t           minBufferCountForSharedSlack;
} VkBufferCollectionConstraintsInfoFUCHSIA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure
  * `minBufferCount` is the minimum number of buffers available in the
    collection
  * `maxBufferCount` is the maximum number of buffers allowed in the
    collection
  * `minBufferCountForCamping` is the per-participant minimum buffers
    for camping
  * `minBufferCountForDedicatedSlack` is the per-participant minimum
    buffers for dedicated slack
  * `minBufferCountForSharedSlack` is the per-participant minimum
    buffers for shared slack

## Description

Sysmem uses all buffer count parameters in combination to determine the
number of buffers it will allocate.
Sysmem defines buffer count constraints in
`fuchsia.sysmem/constraints.fidl`.

_Camping_ as referred to by `minBufferCountForCamping`, is the number of
buffers that should be available for the participant that are not for
transient use.
This number of buffers is required for the participant to logically operate.

_Slack_ as referred to by `minBufferCountForDedicatedSlack` and
`minBufferCountForSharedSlack`, refers to the number of buffers desired
by participants for optimal performance.
`minBufferCountForDedicatedSlack` refers to the current participant.
`minBufferCountForSharedSlack` refers to buffer slack for all
participants in the collection.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_COLLECTION_CONSTRAINTS_INFO_FUCHSIA`
*  `pNext` must be `NULL`

## See Also

reflink:VK_FUCHSIA_buffer_collection, [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md), [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferCollectionConstraintsInfoFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md), [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkStructureType](VkStructureType.md).
