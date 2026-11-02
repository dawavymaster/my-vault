---
title: "VkPhysicalDeviceLayeredApiPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceLayeredApiPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceLayeredApiPropertiesKHR - Structure describing a single layered implementation underneath the Vulkan physical device

## C Specification

The `VkPhysicalDeviceLayeredApiPropertiesKHR` structure is defined as:

```c
typedef struct VkPhysicalDeviceLayeredApiPropertiesKHR {
    VkStructureType                  sType;
    void*                            pNext;
    uint32_t                         vendorID;
    uint32_t                         deviceID;
    VkPhysicalDeviceLayeredApiKHR    layeredAPI;
    char                             deviceName[VK_MAX_PHYSICAL_DEVICE_NAME_SIZE];
} VkPhysicalDeviceLayeredApiPropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vendorID` is a unique identifier for the vendor of the layered
    implementation.
  * `deviceID` is a unique identifier for the layered implementation
    among devices available from the vendor.
  * `layeredAPI` is a `VkPhysicalDeviceLayeredApiKHR` specifying the
    API implemented by the layered implementation.
  * `deviceName` is an array of `VK_MAX_PHYSICAL_DEVICE_NAME_SIZE`
    `char` containing a null-terminated UTF-8 string which is the name of
    the device.

## Description

If `layeredAPI` is `VK_PHYSICAL_DEVICE_LAYERED_API_VULKAN_KHR`,
additional Vulkan-specific information can be queried by including the
`VkPhysicalDeviceLayeredApiVulkanPropertiesKHR` structure in the
`pNext` chain.
Otherwise if such a structure is included in the `pNext` chain, it is
ignored.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_LAYERED_API_PROPERTIES_KHR`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkPhysicalDeviceLayeredApiVulkanPropertiesKHR`
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_maintenance7, `VkPhysicalDeviceLayeredApiKHR`, [VkPhysicalDeviceLayeredApiPropertiesListKHR](VkPhysicalDeviceLayeredApiPropertiesListKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceLayeredApiPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLayeredApiPropertiesListKHR](VkPhysicalDeviceLayeredApiPropertiesListKHR.md), [VkStructureType](VkStructureType.md).
