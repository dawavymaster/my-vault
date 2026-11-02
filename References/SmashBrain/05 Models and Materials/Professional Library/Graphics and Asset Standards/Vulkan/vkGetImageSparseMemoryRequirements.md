---
title: "vkGetImageSparseMemoryRequirements"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# vkGetImageSparseMemoryRequirements

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetImageSparseMemoryRequirements - Query the memory requirements for a sparse image

## C Specification

To query sparse memory requirements for an image, call:

```c
void vkGetImageSparseMemoryRequirements(
    VkDevice                                    device,
    VkImage                                     image,
    uint32_t*                                   pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements*            pSparseMemoryRequirements);
```

## Parameters

  * `device` is the logical device that owns the image.
  * `image` is the `VkImage` object to get the memory requirements
    for.
  * `pSparseMemoryRequirementCount` is a pointer to an integer related
    to the number of sparse memory requirements available or queried, as
    described below.
  * `pSparseMemoryRequirements` is either `NULL` or a pointer to an
    array of [VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md) structures.

## Description

If `pSparseMemoryRequirements` is `NULL`, then the number of sparse
memory requirements available is returned in
`pSparseMemoryRequirementCount`.
Otherwise, `pSparseMemoryRequirementCount` must point to a variable set
by the application to the number of elements in the
`pSparseMemoryRequirements` array, and on return the variable is
overwritten with the number of structures actually written to
`pSparseMemoryRequirements`.
If `pSparseMemoryRequirementCount` is less than the number of sparse
memory requirements available, at most `pSparseMemoryRequirementCount`
structures will be written.

If the image was not created with `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`
then `pSparseMemoryRequirementCount` will be zero and
`pSparseMemoryRequirements` will not be written to.

**NOTE**
It is legal for an implementation to report a larger value in
`VkMemoryRequirements`::`size` than would be obtained by adding
together memory sizes for all [VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md) returned
by `vkGetImageSparseMemoryRequirements`.
This may occur when the implementation requires unused padding in the
address range describing the resource.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `image` must be a valid `VkImage` handle
*  `pSparseMemoryRequirementCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pSparseMemoryRequirementCount` is not `0`, and `pSparseMemoryRequirements` is not `NULL`, `pSparseMemoryRequirements` must be a valid pointer to an array of `pSparseMemoryRequirementCount` [VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md) structures
*  `image` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkImage`, [VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetImageSparseMemoryRequirements).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSparseImageMemoryRequirements](VkSparseImageMemoryRequirements.md).
