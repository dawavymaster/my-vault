---
title: "VkSparseMemoryBind"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkSparseMemoryBind

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSparseMemoryBind - Structure specifying a sparse memory bind operation

## C Specification

The `VkSparseMemoryBind` structure is defined as:

```c
typedef struct VkSparseMemoryBind {
    VkDeviceSize               resourceOffset;
    VkDeviceSize               size;
    VkDeviceMemory             memory;
    VkDeviceSize               memoryOffset;
    VkSparseMemoryBindFlags    flags;
} VkSparseMemoryBind;
```

## Members

  * `resourceOffset` is the offset into the resource.
  * `size` is the size of the memory region to be bound.
  * `memory` is the `VkDeviceMemory` object that the range of the
    resource is bound to.
    If `memory` is dlink:VK_NULL_HANDLE, the range is unbound.
  * `memoryOffset` is the offset into the `VkDeviceMemory` object to
    bind the resource range to.
    If `memory` is dlink:VK_NULL_HANDLE, this value is ignored.
  * `flags` is a bitmask of `VkSparseMemoryBindFlagBits` specifying
    usage of the binding operation.

## Description

The _binding range_ $[`resourceOffset`, `resourceOffset` {plus}
`size`)$ has different constraints based on `flags`.
If `flags` contains `VK_SPARSE_MEMORY_BIND_METADATA_BIT`, the
binding range must be within the mip tail region of the metadata aspect.
This metadata region is defined by:

  {empty}:: $metadataRegion = [base, base {plus}
            `imageMipTailSize`)$
  {empty}:: $base = `imageMipTailOffset` {plus}
            `imageMipTailStride` {times} n$

and `imageMipTailOffset`, `imageMipTailSize`, and
`imageMipTailStride` values are from the
[VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md) corresponding to the metadata aspect
of the image, and $n$ is a valid array layer index for the image.

`imageMipTailStride` is considered to be zero for aspects where
[VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md)::`formatProperties`.flags contains
`VK_SPARSE_IMAGE_FORMAT_SINGLE_MIPTAIL_BIT`.

If `flags` does not contain `VK_SPARSE_MEMORY_BIND_METADATA_BIT`,
the binding range must be within the range
$[0,`VkMemoryRequirements`::`size`)$.

### Valid Usage
  * 
    If `memory` is not dlink:VK_NULL_HANDLE, `memory` and
    `memoryOffset` must match the memory requirements of the resource,
    as described in section [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-association](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-association)
  * 
    If the resource being bound is a `VkBuffer`, `resourceOffset`,
    `memoryOffset` and `size` must be an integer multiple of the
    `alignment` of the `VkMemoryRequirements` structure returned
    from a call to `vkGetBufferMemoryRequirements` with the buffer
    resource
  * 
    If the resource being bound is a `VkImage`, `resourceOffset` and
    `memoryOffset` must be an integer multiple of the `alignment`
    of the `VkMemoryRequirements` structure returned from a call to
    [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md) with the image resource
  * 
    If `memory` is not dlink:VK_NULL_HANDLE, `memory` must not have
    been created with a memory type that reports
    `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT` bit set
  * 
    `size` must be greater than `0`
  * 
    `resourceOffset` must be less than the size of the resource
  * 
    `size` must be less than or equal to the size of the resource minus
    `resourceOffset`
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    `size` must be less than or equal to the size of `memory` minus
    `memoryOffset`
  * 
    If `memory` was created with
    [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` not equal to `0`, at
    least one handle type it contained must also have been set in
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes` or
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when the
    resource was created
  * 
    If `memory` was created by a memory import operation, the external
    handle type of the imported memory must also have been set in
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes` or
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when the
    resource was created

### Valid Usage (Implicit)
*  If `memory` is not dlink:VK_NULL_HANDLE, `memory` must be a valid `VkDeviceMemory` handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSparseMemoryBindFlagBits` values

## See Also

reflink:VK_VERSION_1_0, `VkDeviceMemory`, `VkDeviceSize`, `VkSparseBufferMemoryBindInfo`, [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md), tlink:VkSparseMemoryBindFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSparseMemoryBind).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), [VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md), [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md), [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md).
