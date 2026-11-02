---
title: "VkDeviceMemoryReportCallbackDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceMemoryReportCallbackDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceMemoryReportCallbackDataEXT - Structure specifying parameters returned to the callback

## C Specification

The definition of `VkDeviceMemoryReportCallbackDataEXT` is:

```c
typedef struct VkDeviceMemoryReportCallbackDataEXT {
    VkStructureType                     sType;
    void*                               pNext;
    VkDeviceMemoryReportFlagsEXT        flags;
    VkDeviceMemoryReportEventTypeEXT    type;
    uint64_t                            memoryObjectId;
    VkDeviceSize                        size;
    VkObjectType                        objectType;
    uint64_t                            objectHandle;
    uint32_t                            heapIndex;
} VkDeviceMemoryReportCallbackDataEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is 0 and reserved for future use.
  * `type` is a `VkDeviceMemoryReportEventTypeEXT` type specifying
    the type of event reported in this
    `VkDeviceMemoryReportCallbackDataEXT` structure.
  * `memoryObjectId` is the unique id for the underlying memory object
    as described below.
  * `size` is the size of the memory object in bytes.
    If `type` is `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATE_EXT`,
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_IMPORT_EXT` or
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATION_FAILED_EXT`,
    `size` is a valid `VkDeviceSize` value.
    Otherwise, `size` is undefined:.
  * `objectType` is a `VkObjectType` value specifying the type of
    the object associated with this device memory report event.
    If `type` is `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATE_EXT`,
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_FREE_EXT`,
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_IMPORT_EXT`,
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_UNIMPORT_EXT` or
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATION_FAILED_EXT`,
    `objectType` is a valid `VkObjectType` enum.
    Otherwise, `objectType` is undefined:.
  * `objectHandle` is the object this device memory report event is
    attributed to.
    If `type` is `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATE_EXT`,
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_FREE_EXT`,
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_IMPORT_EXT` or
    `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_UNIMPORT_EXT`,
    `objectHandle` is a valid Vulkan handle of the type associated with
    `objectType` as defined in the [`VkObjectType` and Vulkan Handle Relationship](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-object-types) table.
    Otherwise, `objectHandle` is undefined:.
  * `heapIndex` describes which memory heap this device memory
    allocation is made from.
    If `type` is `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATE_EXT`
    or `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATION_FAILED_EXT`,
    `heapIndex` corresponds to one of the valid heaps from the
    [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md) structure.
    Otherwise, `heapIndex` is undefined:.

## Description

`memoryObjectId` is used to avoid double-counting on the same memory
object.

If an internally-allocated device memory object or a `VkDeviceMemory`
cannot be exported, `memoryObjectId` must be unique in the
`VkDevice`.

If an internally-allocated device memory object or a `VkDeviceMemory`
supports being exported via
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
`memoryObjectId` must be unique system wide.

If an internal device memory object or a `VkDeviceMemory` is backed by
an external memory object imported via
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
`memoryObjectId` must be unique system wide.

**NOTE**
This structure should only be considered valid during the lifetime of the
triggered callback.

For `VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_ALLOCATE_EXT` and
`VK_DEVICE_MEMORY_REPORT_EVENT_TYPE_IMPORT_EXT` events,
`objectHandle` usually will not yet exist when the application or tool
receives the callback.
`objectHandle` will only exist when the create or allocate call that
triggered the event returns, and if the allocation or import ends up failing
`objectHandle` will not ever exist.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_MEMORY_REPORT_CALLBACK_DATA_EXT`
*  `pNext` must be `NULL`

## See Also

tlink:PFN_vkDeviceMemoryReportCallbackEXT, reflink:VK_EXT_device_memory_report, `VkDeviceMemoryReportEventTypeEXT`, tlink:VkDeviceMemoryReportFlagsEXT, `VkDeviceSize`, `VkObjectType`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceMemoryReportCallbackDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md), [VkStructureType](VkStructureType.md).
