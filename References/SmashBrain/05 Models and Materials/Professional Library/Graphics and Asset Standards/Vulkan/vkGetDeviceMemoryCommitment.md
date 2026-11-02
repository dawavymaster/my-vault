---
title: "vkGetDeviceMemoryCommitment"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceMemoryCommitment

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeviceMemoryCommitment - Query the current commitment for a VkDeviceMemory

## C Specification

To determine the amount of lazily-allocated memory that is currently
committed for a memory object, call:

```c
void vkGetDeviceMemoryCommitment(
    VkDevice                                    device,
    VkDeviceMemory                              memory,
    VkDeviceSize*                               pCommittedMemoryInBytes);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `memory` is the memory object being queried.
  * `pCommittedMemoryInBytes` is a pointer to a `VkDeviceSize`
    value in which the number of bytes currently committed is returned, on
    success.

## Description

The implementation may update the commitment at any time, and the value
returned by this query may be out of date.

The implementation guarantees to allocate any committed memory from the
`heapIndex` indicated by the memory type that the memory object was
created with.

### Valid Usage
  * 
    `memory` must have been created with a memory type that reports
    `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  `pCommittedMemoryInBytes` must be a valid pointer to a `VkDeviceSize` value
*  `memory` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkDeviceMemory`, `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceMemoryCommitment).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
