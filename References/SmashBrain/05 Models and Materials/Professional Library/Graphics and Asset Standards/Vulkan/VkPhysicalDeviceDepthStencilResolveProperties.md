---
title: "VkPhysicalDeviceDepthStencilResolveProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDepthStencilResolveProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceDepthStencilResolveProperties - Structure describing depth/stencil resolve properties that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDepthStencilResolveProperties` structure is defined
as:

```c
typedef struct VkPhysicalDeviceDepthStencilResolveProperties {
    VkStructureType       sType;
    void*                 pNext;
    VkResolveModeFlags    supportedDepthResolveModes;
    VkResolveModeFlags    supportedStencilResolveModes;
    VkBool32              independentResolveNone;
    VkBool32              independentResolve;
} VkPhysicalDeviceDepthStencilResolveProperties;
```

```c
typedef VkPhysicalDeviceDepthStencilResolveProperties VkPhysicalDeviceDepthStencilResolvePropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}features-depthResolveModes]]
    `supportedDepthResolveModes` is a bitmask of
    [VkResolveModeFlagBits](VkResolveModeFlagBits.md) indicating the set of supported depth
    resolve modes.
    `VK_RESOLVE_MODE_SAMPLE_ZERO_BIT` must be included in the set but
    implementations may support additional modes.
  * [[{anchor-prefix}features-stencilResolveModes]]
    `supportedStencilResolveModes` is a bitmask of
    [VkResolveModeFlagBits](VkResolveModeFlagBits.md) indicating the set of supported stencil
    resolve modes.
    `VK_RESOLVE_MODE_SAMPLE_ZERO_BIT` must be included in the set but
    implementations may support additional modes.
    `VK_RESOLVE_MODE_AVERAGE_BIT` must not be included in the set.
  * [[{anchor-prefix}features-independentResolveNone]]
    `independentResolveNone` is `VK_TRUE` if the implementation
    supports setting the depth and stencil resolve modes to different values
    when one of those modes is `VK_RESOLVE_MODE_NONE`.
    Otherwise the implementation only supports setting both modes to the
    same value.
  * [[{anchor-prefix}features-independentResolve]] `independentResolve`
    is `VK_TRUE` if the implementation supports all combinations of the
    supported depth and stencil resolve modes, including setting either
    depth or stencil resolve mode to `VK_RESOLVE_MODE_NONE`.
    An implementation that supports `independentResolve` must also
    support `independentResolveNone`.

If the `VkPhysicalDeviceDepthStencilResolveProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEPTH_STENCIL_RESOLVE_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_depth_stencil_resolve, reflink:VK_VERSION_1_2, `VkBool32`, tlink:VkResolveModeFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDepthStencilResolveProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md).
