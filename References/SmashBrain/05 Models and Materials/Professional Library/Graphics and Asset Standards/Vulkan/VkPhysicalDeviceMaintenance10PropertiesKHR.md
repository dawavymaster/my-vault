---
title: "VkPhysicalDeviceMaintenance10PropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMaintenance10PropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceMaintenance10PropertiesKHR - Structure describing various implementation-defined properties introduced with VK_KHR_maintenance10

## C Specification

The `VkPhysicalDeviceMaintenance10PropertiesKHR` structure is defined
as:

```c
typedef struct VkPhysicalDeviceMaintenance10PropertiesKHR {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           rgba4OpaqueBlackSwizzled;
    VkBool32           resolveSrgbFormatAppliesTransferFunction;
    VkBool32           resolveSrgbFormatSupportsTransferFunctionControl;
} VkPhysicalDeviceMaintenance10PropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `rgba4OpaqueBlackSwizzled`
    indicates whether correct swizzling is applied to the opaque black
    border color when using either the `VK_FORMAT_B4G4R4A4_UNORM_PACK16`
    or `VK_FORMAT_R4G4B4A4_UNORM_PACK16` format.
    If it is `VK_TRUE`, the implementation will correctly produce an
    opaque black border color with these formats.
    If it is `VK_FALSE`, the implementation may swap the first channel
    with the alpha channel for the border color when sampling.
  * 
    `resolveSrgbFormatAppliesTransferFunction` indicates whether
    resolving a multi-sampled sRGB format to single-sampled sRGB by a
    weighted average converts the samples to linear before averaging.
    This applies to both attachment resolves in a render pass and standalone
    resolve commands.
    If `VK_TRUE`, implementation always converts to linear before
    averaging unless overridden.
    If `VK_FALSE`, implementation never converts to linear before
    averaging unless overridden.
  * 
    `resolveSrgbFormatSupportsTransferFunctionControl` indicates whether
    the implementation supports overriding the default behavior in
    `resolveSrgbFormatAppliesTransferFunction` in
    render passes and `vkCmdResolveImage2`.

## Description

Implementations supporting [`maintenance10`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance10)
should set `resolveSrgbFormatAppliesTransferFunction` to `VK_TRUE`.

If the `VkPhysicalDeviceMaintenance10PropertiesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_10_PROPERTIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_maintenance10, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMaintenance10PropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
