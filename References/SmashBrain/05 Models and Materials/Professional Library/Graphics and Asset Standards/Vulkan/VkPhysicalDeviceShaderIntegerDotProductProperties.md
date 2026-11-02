---
title: "VkPhysicalDeviceShaderIntegerDotProductProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceShaderIntegerDotProductProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceShaderIntegerDotProductProperties - Structure containing information about integer dot product support for a physical device

## C Specification

The `VkPhysicalDeviceShaderIntegerDotProductProperties` structure is
defined as:

```c
typedef struct VkPhysicalDeviceShaderIntegerDotProductProperties {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           integerDotProduct8BitUnsignedAccelerated;
    VkBool32           integerDotProduct8BitSignedAccelerated;
    VkBool32           integerDotProduct8BitMixedSignednessAccelerated;
    VkBool32           integerDotProduct4x8BitPackedUnsignedAccelerated;
    VkBool32           integerDotProduct4x8BitPackedSignedAccelerated;
    VkBool32           integerDotProduct4x8BitPackedMixedSignednessAccelerated;
    VkBool32           integerDotProduct16BitUnsignedAccelerated;
    VkBool32           integerDotProduct16BitSignedAccelerated;
    VkBool32           integerDotProduct16BitMixedSignednessAccelerated;
    VkBool32           integerDotProduct32BitUnsignedAccelerated;
    VkBool32           integerDotProduct32BitSignedAccelerated;
    VkBool32           integerDotProduct32BitMixedSignednessAccelerated;
    VkBool32           integerDotProduct64BitUnsignedAccelerated;
    VkBool32           integerDotProduct64BitSignedAccelerated;
    VkBool32           integerDotProduct64BitMixedSignednessAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating8BitUnsignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating8BitSignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating8BitMixedSignednessAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating4x8BitPackedUnsignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating4x8BitPackedSignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating4x8BitPackedMixedSignednessAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating16BitUnsignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating16BitSignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating16BitMixedSignednessAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating32BitUnsignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating32BitSignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating32BitMixedSignednessAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating64BitUnsignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating64BitSignedAccelerated;
    VkBool32           integerDotProductAccumulatingSaturating64BitMixedSignednessAccelerated;
} VkPhysicalDeviceShaderIntegerDotProductProperties;
```

```c
typedef VkPhysicalDeviceShaderIntegerDotProductProperties VkPhysicalDeviceShaderIntegerDotProductPropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * `integerDotProduct8BitUnsignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 8-bit unsigned dot product operations
    using the `OpUDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct8BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 8-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct8BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 8-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated [as defined
    below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct4x8BitPackedUnsignedAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 8-bit unsigned dot product
    operations from operands packed into 32-bit integers using the
    `OpUDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct4x8BitPackedSignedAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 8-bit signed dot product
    operations from operands packed into 32-bit integers using the
    `OpSDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct4x8BitPackedMixedSignednessAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 8-bit mixed
    signedness dot product operations from operands packed into 32-bit
    integers using the `OpSUDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct16BitUnsignedAccelerated` is a boolean that will
    be `VK_TRUE` if the support for 16-bit unsigned dot product
    operations using the `OpUDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct16BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 16-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct16BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 16-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated [as defined
    below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct32BitUnsignedAccelerated` is a boolean that will
    be `VK_TRUE` if the support for 32-bit unsigned dot product
    operations using the `OpUDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct32BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 32-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct32BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 32-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated [as defined
    below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct64BitUnsignedAccelerated` is a boolean that will
    be `VK_TRUE` if the support for 64-bit unsigned dot product
    operations using the `OpUDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct64BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 64-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProduct64BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 64-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated [as defined
    below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating8BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 8-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating8BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 8-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating8BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating4x8BitPackedUnsignedAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit
    unsigned accumulating saturating dot product operations from operands
    packed into 32-bit integers using the `OpUDotAccSatKHR` SPIR-V
    instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating4x8BitPackedSignedAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit signed
    accumulating saturating dot product operations from operands packed into
    32-bit integers using the `OpSDotAccSatKHR` SPIR-V instruction is
    accelerated [as defined
    below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating4x8BitPackedMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit mixed
    signedness accumulating saturating dot product operations from operands
    packed into 32-bit integers using the `OpSUDotAccSatKHR` SPIR-V
    instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating16BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 16-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating16BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 16-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating16BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 16-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating32BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 32-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating32BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 32-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating32BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 32-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating64BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 64-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating64BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 64-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).
  * `integerDotProductAccumulatingSaturating64BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 64-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    [as defined below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-integer-dot-product-accelerated).

If the `VkPhysicalDeviceShaderIntegerDotProductProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

These are properties of the integer dot product acceleration information of
a physical device.

**NOTE**
A dot product operation is deemed accelerated if its implementation provides
a performance advantage over application-provided code composed from
elementary instructions and/or other dot product instructions, either
because the implementation uses optimized machine code sequences whose
generation from application-provided code cannot be guaranteed or because it
uses hardware features that cannot otherwise be targeted from
application-provided code.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_INTEGER_DOT_PRODUCT_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_shader_integer_dot_product, reflink:VK_VERSION_1_3, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceShaderIntegerDotProductProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
