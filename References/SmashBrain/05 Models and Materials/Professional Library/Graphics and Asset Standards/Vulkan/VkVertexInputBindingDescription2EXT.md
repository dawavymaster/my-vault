---
title: "VkVertexInputBindingDescription2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# VkVertexInputBindingDescription2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVertexInputBindingDescription2EXT - Structure specifying the extended vertex input binding description

## C Specification

The `VkVertexInputBindingDescription2EXT` structure is defined as:

```c
typedef struct VkVertexInputBindingDescription2EXT {
    VkStructureType      sType;
    void*                pNext;
    uint32_t             binding;
    uint32_t             stride;
    VkVertexInputRate    inputRate;
    uint32_t             divisor;
} VkVertexInputBindingDescription2EXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `binding` is the binding number that this structure describes.
  * `stride` is the byte stride between consecutive elements within the
    buffer.
  * `inputRate` is a `VkVertexInputRate` value specifying whether
    vertex attribute addressing is a function of the vertex index or of the
    instance index.
  * `divisor` is the number of successive instances that will use the
    same value of the vertex attribute when instanced rendering is enabled.
    This member can be a value other than `1` if the
    [`vertexAttributeInstanceRateDivisor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexAttributeInstanceRateDivisor) feature is enabled.
    For example, if the divisor is N, the same vertex attribute will be
    applied to N successive instances before moving on to the next vertex
    attribute.
    The maximum value of `divisor` is implementation-dependent and can
    be queried using
    `VkPhysicalDeviceVertexAttributeDivisorPropertiesEXT`::`maxVertexAttribDivisor`.
    A value of `0` can be used for the divisor if the
    [`vertexAttributeInstanceRateZeroDivisor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexAttributeInstanceRateZeroDivisor) feature is enabled.
    In this case, the same vertex attribute will be applied to all
    instances.

## Description

### Valid Usage
  * 
    `binding` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    `stride` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindingStride`
  * 
    If the [`vertexAttributeInstanceRateZeroDivisor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexAttributeInstanceRateZeroDivisor) feature is not enabled,
    `divisor` must not be `0`
  * 
    If the [`vertexAttributeInstanceRateDivisor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexAttributeInstanceRateDivisor) feature is not enabled,
    `divisor` must be `1`
  * 
    `divisor` must be a value between `0` and
    `VkPhysicalDeviceVertexAttributeDivisorPropertiesEXT`::`maxVertexAttribDivisor`,
    inclusive
  * 
    If `divisor` is not `1` then `inputRate` must be of type
    `VK_VERTEX_INPUT_RATE_INSTANCE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VERTEX_INPUT_BINDING_DESCRIPTION_2_EXT`
*  `inputRate` must be a valid `VkVertexInputRate` value

## See Also

reflink:VK_EXT_shader_object, reflink:VK_EXT_vertex_input_dynamic_state, [VkStructureType](VkStructureType.md), `VkVertexInputRate`, [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVertexInputBindingDescription2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkStructureType](VkStructureType.md), [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md).
