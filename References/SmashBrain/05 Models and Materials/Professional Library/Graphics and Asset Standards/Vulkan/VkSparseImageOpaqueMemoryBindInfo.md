---
title: "VkSparseImageOpaqueMemoryBindInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkSparseImageOpaqueMemoryBindInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSparseImageOpaqueMemoryBindInfo - Structure specifying sparse image opaque memory bind information

## C Specification

Memory is bound to opaque regions of `VkImage` objects created with the
`VK_IMAGE_CREATE_SPARSE_BINDING_BIT` flag using the following structure:

```c
typedef struct VkSparseImageOpaqueMemoryBindInfo {
    VkImage                      image;
    uint32_t                     bindCount;
    const VkSparseMemoryBind*    pBinds;
} VkSparseImageOpaqueMemoryBindInfo;
```

## Members

  * `image` is the `VkImage` object to be bound.
  * `bindCount` is the number of [VkSparseMemoryBind](VkSparseMemoryBind.md) structures in
    the `pBinds` array.
  * `pBinds` is a pointer to an array of [VkSparseMemoryBind](VkSparseMemoryBind.md)
    structures.

## Description

**NOTE**
This structure is normally used to bind memory to fully-resident sparse
images or for mip tail regions of partially resident images.
However, it can also be used to bind memory for the entire binding range of
partially resident images.

If the `pBinds`[i].flags of an element _i_ of `pBinds` does not
contain `VK_SPARSE_MEMORY_BIND_METADATA_BIT`, the `resourceOffset`
is in the range $[0, `VkMemoryRequirements`::`size`)$.
This range includes data from all aspects of the image, including metadata.
For most implementations this will probably mean that the
`resourceOffset` is a simple device address offset within the resource.
It is possible for an application to bind a range of memory that includes
both resource data and metadata.
However, the application would not know what part of the image the memory is
used for, or if any range is being used for metadata.

If the `pBinds`[i].flags of an element _i_ of `pBinds` contains
`VK_SPARSE_MEMORY_BIND_METADATA_BIT`, the binding range specified must
be within the mip tail region of the metadata aspect.
In this case the `resourceOffset` is not required: to be a simple device
address offset within the resource.
However, it _is_ defined to be within $[`imageMipTailOffset`,
`imageMipTailOffset` {plus} `imageMipTailSize`)$ for the metadata
aspect.
See [VkSparseMemoryBind](VkSparseMemoryBind.md) for the full constraints on binding region with
this flag present.

### Valid Usage
  * 
    If the `flags` member of any element of `pBinds` contains
    `VK_SPARSE_MEMORY_BIND_METADATA_BIT`, the binding range defined
    must be within the mip tail region of the metadata aspect of
    `image`

### Valid Usage (Implicit)
*  `image` must be a valid `VkImage` handle
*  `pBinds` must be a valid pointer to an array of `bindCount` valid [VkSparseMemoryBind](VkSparseMemoryBind.md) structures
*  `bindCount` must be greater than `0`

## See Also

reflink:VK_VERSION_1_0, [VkBindSparseInfo](VkBindSparseInfo.md), `VkImage`, [VkSparseMemoryBind](VkSparseMemoryBind.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSparseImageOpaqueMemoryBindInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkSparseMemoryBind](VkSparseMemoryBind.md).
