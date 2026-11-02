---
title: "VkSemaphoreTypeCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkSemaphoreTypeCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSemaphoreTypeCreateInfo - Structure specifying the type of a newly created semaphore

## C Specification

The `VkSemaphoreTypeCreateInfo` structure is defined as:

```c
typedef struct VkSemaphoreTypeCreateInfo {
    VkStructureType    sType;
    const void*        pNext;
    VkSemaphoreType    semaphoreType;
    uint64_t           initialValue;
} VkSemaphoreTypeCreateInfo;
```

```c
typedef VkSemaphoreTypeCreateInfo VkSemaphoreTypeCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `semaphoreType` is a `VkSemaphoreType` value specifying the type
    of the semaphore.
  * `initialValue` is the initial payload value if `semaphoreType`
    is `VK_SEMAPHORE_TYPE_TIMELINE`.

## Description

To create a semaphore of a specific type, add a
`VkSemaphoreTypeCreateInfo` structure to the
`VkSemaphoreCreateInfo`::`pNext` chain.

If no `VkSemaphoreTypeCreateInfo` structure is included in the
`pNext` chain of `VkSemaphoreCreateInfo`, then the created semaphore
will have a default `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_BINARY`.

### Valid Usage
  * 
    If the [`timelineSemaphore`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-timelineSemaphore) feature
    is not enabled, `semaphoreType` must not equal
    `VK_SEMAPHORE_TYPE_TIMELINE`
  * 
    If `semaphoreType` is `VK_SEMAPHORE_TYPE_BINARY`,
    `initialValue` must be zero

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SEMAPHORE_TYPE_CREATE_INFO`
*  `semaphoreType` must be a valid `VkSemaphoreType` value

### Structure Chaining
Extends the structures::
  * `VkPhysicalDeviceExternalSemaphoreInfo`
  * `VkSemaphoreCreateInfo`

## See Also

reflink:VK_KHR_timeline_semaphore, reflink:VK_VERSION_1_2, `VkSemaphoreType`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSemaphoreTypeCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
