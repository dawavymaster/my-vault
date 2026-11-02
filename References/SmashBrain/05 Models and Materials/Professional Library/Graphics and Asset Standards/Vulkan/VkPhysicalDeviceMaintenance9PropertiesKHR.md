---
title: "VkPhysicalDeviceMaintenance9PropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMaintenance9PropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceMaintenance9PropertiesKHR - Structure describing various implementation-defined properties introduced with VK_KHR_maintenance9

## C Specification

The `VkPhysicalDeviceMaintenance9PropertiesKHR` structure is defined as:

```c
typedef struct VkPhysicalDeviceMaintenance9PropertiesKHR {
    VkStructureType                     sType;
    void*                               pNext;
    VkBool32                            image2DViewOf3DSparse;
    VkDefaultVertexAttributeValueKHR    defaultVertexAttributeValue;
} VkPhysicalDeviceMaintenance9PropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  If the [`image2DViewOf3D`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-image2DViewOf3D) feature is enabled, `image2DViewOf3DSparse`
    indicates whether the implementation supports binding a slice of a
    sparse 3D image to a 2D image view.
  *  `defaultVertexAttributeValue`
    is a `VkDefaultVertexAttributeValueKHR` that indicates what value
    the implementation will return when the vertex shader reads unbound
    vertex attributes.
    Unbound attributes are those that have no corresponding
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`location` defined in the
    bound graphics pipeline
    or no corresponding
    [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md)::`location` set by the
    most recent call to [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) when the state is
    dynamic
    .

## Description

If the `VkPhysicalDeviceMaintenance9PropertiesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_9_PROPERTIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_maintenance9, `VkBool32`, `VkDefaultVertexAttributeValueKHR`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMaintenance9PropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md), [VkVertexInputAttributeDescription2EXT](VkVertexInputAttributeDescription2EXT.md), [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md).
