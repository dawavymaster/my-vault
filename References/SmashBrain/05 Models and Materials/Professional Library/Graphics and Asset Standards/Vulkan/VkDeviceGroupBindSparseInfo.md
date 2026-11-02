---
title: "VkDeviceGroupBindSparseInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupBindSparseInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceGroupBindSparseInfo - Structure indicating which instances are bound

## C Specification

If the `pNext` chain of [VkBindSparseInfo](VkBindSparseInfo.md) includes a
`VkDeviceGroupBindSparseInfo` structure, then that structure includes
device indices specifying which instance of the resources and memory are
bound.

The `VkDeviceGroupBindSparseInfo` structure is defined as:

```c
typedef struct VkDeviceGroupBindSparseInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           resourceDeviceIndex;
    uint32_t           memoryDeviceIndex;
} VkDeviceGroupBindSparseInfo;
```

```c
typedef VkDeviceGroupBindSparseInfo VkDeviceGroupBindSparseInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `resourceDeviceIndex` is a device index indicating which instance of
    the resource is bound.
  * `memoryDeviceIndex` is a device index indicating which instance of
    the memory the resource instance is bound to.

## Description

These device indices apply to all buffer and image memory binds included in
the batch pointing to this structure.
The semaphore waits and signals for the batch are executed only by the
physical device specified by the `resourceDeviceIndex`.

If this structure is not present, `resourceDeviceIndex` and
`memoryDeviceIndex` are assumed to be zero.

### Valid Usage
  * 
    `resourceDeviceIndex` and `memoryDeviceIndex` must both be
    valid device indices
  * 
    Each memory allocation bound in this batch must have allocated an
    instance for `memoryDeviceIndex`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_BIND_SPARSE_INFO`

### Structure Chaining
Extends the structure::
  * [VkBindSparseInfo](VkBindSparseInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupBindSparseInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkStructureType](VkStructureType.md).
