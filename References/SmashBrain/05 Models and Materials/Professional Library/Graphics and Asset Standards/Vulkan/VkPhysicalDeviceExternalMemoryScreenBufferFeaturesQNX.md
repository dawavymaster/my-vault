---
title: "VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX - Structure describing QNX Screen Buffer features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX` structure is
defined as:

```c
typedef struct VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           screenBufferImport;
} VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX;
```

## Members

The members of the
`VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX` structure
describe the following features:

## Description

  *  `screenBufferImport` indicates
    whether QNX Screen buffer import functionality is supported.
    If `screenBufferImport` is `VK_TRUE`, `VkDeviceMemory`
    supports importing `_screen_buffer` from applications.
    In this case, the application is responsible for the resource management
    of the `_screen_buffer`.

### Functionality Supported for QNX Screen Buffer Features
```text
| Features            | Functionality
| `screenBufferImport`  | [VkImportScreenBufferInfoQNX](VkImportScreenBufferInfoQNX.md)
| Always supported^1^ | `vkGetScreenBufferPropertiesQNX`, `VkScreenBufferPropertiesQNX`, [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md),
[VkExternalFormatQNX](VkExternalFormatQNX.md)
```

1::
    Functionality in this row is always available.

The [Functionality supported for QNX
Screen buffer features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalscreenbuffer-table) table summarizes the functionality enabled by the
`VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX` structure.
Each entry in the body of the table summarizes the functionality that can
be used when the given features are supported and enabled.
This summarizes Valid Usage statements that are added elsewhere in this
specification.

If the `VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_MEMORY_SCREEN_BUFFER_FEATURES_QNX`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_QNX_external_memory_screen_buffer, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), [VkImportScreenBufferInfoQNX](VkImportScreenBufferInfoQNX.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
