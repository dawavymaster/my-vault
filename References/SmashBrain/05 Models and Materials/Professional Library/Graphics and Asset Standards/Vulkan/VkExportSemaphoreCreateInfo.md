---
title: "VkExportSemaphoreCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkExportSemaphoreCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkExportSemaphoreCreateInfo - Structure specifying handle types that can be exported from a semaphore

## C Specification

To create a semaphore whose payload can be exported to external handles,
add a `VkExportSemaphoreCreateInfo` structure to the `pNext` chain
of the `VkSemaphoreCreateInfo` structure.
The `VkExportSemaphoreCreateInfo` structure is defined as:

```c
typedef struct VkExportSemaphoreCreateInfo {
    VkStructureType                       sType;
    const void*                           pNext;
    VkExternalSemaphoreHandleTypeFlags    handleTypes;
} VkExportSemaphoreCreateInfo;
```

```c
typedef VkExportSemaphoreCreateInfo VkExportSemaphoreCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `handleTypes` is a bitmask of
    [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) specifying one or more
    semaphore handle types the application can export from the resulting
    semaphore.
    The application can request multiple handle types for the same
    semaphore.

## Description

### Valid Usage
  * 
    The bits in `handleTypes` must be supported and compatible, as
    reported by [VkExternalSemaphoreProperties](VkExternalSemaphoreProperties.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_SEMAPHORE_CREATE_INFO`
*  If `handleTypes` is not `0`, `handleTypes` must be a valid combination of [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) values

### Structure Chaining
Extends the structure::
  * `VkSemaphoreCreateInfo`

## See Also

reflink:VK_KHR_external_semaphore, reflink:VK_VERSION_1_1, tlink:VkExternalSemaphoreHandleTypeFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportSemaphoreCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkExternalSemaphoreProperties](VkExternalSemaphoreProperties.md), [VkStructureType](VkStructureType.md).
