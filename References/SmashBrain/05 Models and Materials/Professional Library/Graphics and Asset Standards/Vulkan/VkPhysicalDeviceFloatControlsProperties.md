---
title: "VkPhysicalDeviceFloatControlsProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceFloatControlsProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceFloatControlsProperties - Structure describing properties supported by VK_KHR_shader_float_controls

## C Specification

The `VkPhysicalDeviceFloatControlsProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceFloatControlsProperties {
    VkStructureType                      sType;
    void*                                pNext;
    VkShaderFloatControlsIndependence    denormBehaviorIndependence;
    VkShaderFloatControlsIndependence    roundingModeIndependence;
    VkBool32                             shaderSignedZeroInfNanPreserveFloat16;
    VkBool32                             shaderSignedZeroInfNanPreserveFloat32;
    VkBool32                             shaderSignedZeroInfNanPreserveFloat64;
    VkBool32                             shaderDenormPreserveFloat16;
    VkBool32                             shaderDenormPreserveFloat32;
    VkBool32                             shaderDenormPreserveFloat64;
    VkBool32                             shaderDenormFlushToZeroFloat16;
    VkBool32                             shaderDenormFlushToZeroFloat32;
    VkBool32                             shaderDenormFlushToZeroFloat64;
    VkBool32                             shaderRoundingModeRTEFloat16;
    VkBool32                             shaderRoundingModeRTEFloat32;
    VkBool32                             shaderRoundingModeRTEFloat64;
    VkBool32                             shaderRoundingModeRTZFloat16;
    VkBool32                             shaderRoundingModeRTZFloat32;
    VkBool32                             shaderRoundingModeRTZFloat64;
} VkPhysicalDeviceFloatControlsProperties;
```

```c
typedef VkPhysicalDeviceFloatControlsProperties VkPhysicalDeviceFloatControlsPropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}features-denormBehaviorIndependence]]
    `denormBehaviorIndependence` is a
    `VkShaderFloatControlsIndependence` value indicating whether, and
    how, denorm behavior can be set independently for different bit widths.
  * [[{anchor-prefix}features-roundingModeIndependence]]
    `roundingModeIndependence` is a
    `VkShaderFloatControlsIndependence` value indicating whether, and
    how, rounding modes can be set independently for different bit widths.
  * [[{anchor-prefix}limits-shaderSignedZeroInfNanPreserveFloat16]]
    `shaderSignedZeroInfNanPreserveFloat16` is a boolean value
    indicating whether sign of a zero, [eq]##Nan##s and
    $\pm\infty$ can be preserved in 16-bit floating-point
    computations.
    It also indicates whether the `SignedZeroInfNanPreserve` execution
    mode can be used for 16-bit floating-point types.
  * [[{anchor-prefix}limits-shaderSignedZeroInfNanPreserveFloat32]]
    `shaderSignedZeroInfNanPreserveFloat32` is a boolean value
    indicating whether sign of a zero, [eq]##Nan##s and
    $\pm\infty$ can be preserved in 32-bit floating-point
    computations.
    It also indicates whether the `SignedZeroInfNanPreserve` execution
    mode can be used for 32-bit floating-point types.
  * [[{anchor-prefix}limits-shaderSignedZeroInfNanPreserveFloat64]]
    `shaderSignedZeroInfNanPreserveFloat64` is a boolean value
    indicating whether sign of a zero, [eq]##Nan##s and
    $\pm\infty$ can be preserved in 64-bit floating-point
    computations.
    It also indicates whether the `SignedZeroInfNanPreserve` execution
    mode can be used for 64-bit floating-point types.
  * [[{anchor-prefix}limits-shaderDenormPreserveFloat16]]
    `shaderDenormPreserveFloat16` is a boolean value indicating whether
    denormals can be preserved in 16-bit floating-point computations.
    It also indicates whether the `DenormPreserve` execution mode can be
    used for 16-bit floating-point types.
  * [[{anchor-prefix}limits-shaderDenormPreserveFloat32]]
    `shaderDenormPreserveFloat32` is a boolean value indicating whether
    denormals can be preserved in 32-bit floating-point computations.
    It also indicates whether the `DenormPreserve` execution mode can be
    used for 32-bit floating-point types.
  * [[{anchor-prefix}limits-shaderDenormPreserveFloat64]]
    `shaderDenormPreserveFloat64` is a boolean value indicating whether
    denormals can be preserved in 64-bit floating-point computations.
    It also indicates whether the `DenormPreserve` execution mode can be
    used for 64-bit floating-point types.
  * [[{anchor-prefix}limits-shaderDenormFlushToZeroFloat16]]
    `shaderDenormFlushToZeroFloat16` is a boolean value indicating
    whether denormals can be flushed to zero in 16-bit floating-point
    computations.
    It also indicates whether the `DenormFlushToZero` execution mode can
    be used for 16-bit floating-point types.
  * [[{anchor-prefix}limits-shaderDenormFlushToZeroFloat32]]
    `shaderDenormFlushToZeroFloat32` is a boolean value indicating
    whether denormals can be flushed to zero in 32-bit floating-point
    computations.
    It also indicates whether the `DenormFlushToZero` execution mode can
    be used for 32-bit floating-point types.
  * [[{anchor-prefix}limits-shaderDenormFlushToZeroFloat64]]
    `shaderDenormFlushToZeroFloat64` is a boolean value indicating
    whether denormals can be flushed to zero in 64-bit floating-point
    computations.
    It also indicates whether the `DenormFlushToZero` execution mode can
    be used for 64-bit floating-point types.
  * [[{anchor-prefix}limits-shaderRoundingModeRTEFloat16]]
    `shaderRoundingModeRTEFloat16` is a boolean value indicating whether
    an implementation supports the round-to-nearest-even rounding mode for
    16-bit floating-point arithmetic and conversion instructions.
    It also indicates whether the `RoundingModeRTE` execution mode can
    be used for 16-bit floating-point types.
  * [[{anchor-prefix}limits-shaderRoundingModeRTEFloat32]]
    `shaderRoundingModeRTEFloat32` is a boolean value indicating whether
    an implementation supports the round-to-nearest-even rounding mode for
    32-bit floating-point arithmetic and conversion instructions.
    It also indicates whether the `RoundingModeRTE` execution mode can
    be used for 32-bit floating-point types.
  * [[{anchor-prefix}limits-shaderRoundingModeRTEFloat64]]
    `shaderRoundingModeRTEFloat64` is a boolean value indicating whether
    an implementation supports the round-to-nearest-even rounding mode for
    64-bit floating-point arithmetic and conversion instructions.
    It also indicates whether the `RoundingModeRTE` execution mode can
    be used for 64-bit floating-point types.
  * [[{anchor-prefix}limits-shaderRoundingModeRTZFloat16]]
    `shaderRoundingModeRTZFloat16` is a boolean value indicating whether
    an implementation supports the round-towards-zero rounding mode for
    16-bit floating-point arithmetic and conversion instructions.
    It also indicates whether the `RoundingModeRTZ` execution mode can
    be used for 16-bit floating-point types.
  * [[{anchor-prefix}limits-shaderRoundingModeRTZFloat32]]
    `shaderRoundingModeRTZFloat32` is a boolean value indicating whether
    an implementation supports the round-towards-zero rounding mode for
    32-bit floating-point arithmetic and conversion instructions.
    It also indicates whether the `RoundingModeRTZ` execution mode can
    be used for 32-bit floating-point types.
  * [[{anchor-prefix}limits-shaderRoundingModeRTZFloat64]]
    `shaderRoundingModeRTZFloat64` is a boolean value indicating whether
    an implementation supports the round-towards-zero rounding mode for
    64-bit floating-point arithmetic and conversion instructions.
    It also indicates whether the `RoundingModeRTZ` execution mode can
    be used for 64-bit floating-point types.

If the `VkPhysicalDeviceFloatControlsProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FLOAT_CONTROLS_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_shader_float_controls, reflink:VK_VERSION_1_2, `VkBool32`, `VkShaderFloatControlsIndependence`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceFloatControlsProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
