---
title: "VkPhysicalDeviceShaderEnqueuePropertiesAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceShaderEnqueuePropertiesAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceShaderEnqueuePropertiesAMDX - Structure describing shader enqueue limits of an implementation

## C Specification

The `VkPhysicalDeviceShaderEnqueuePropertiesAMDX` structure is defined
as:

```c
typedef struct VkPhysicalDeviceShaderEnqueuePropertiesAMDX {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxExecutionGraphDepth;
    uint32_t           maxExecutionGraphShaderOutputNodes;
    uint32_t           maxExecutionGraphShaderPayloadSize;
    uint32_t           maxExecutionGraphShaderPayloadCount;
    uint32_t           executionGraphDispatchAddressAlignment;
    uint32_t           maxExecutionGraphWorkgroupCount[3];
    uint32_t           maxExecutionGraphWorkgroups;
} VkPhysicalDeviceShaderEnqueuePropertiesAMDX;
```

## Members

The members of the `VkPhysicalDeviceShaderEnqueuePropertiesAMDX`
structure describe the following limits:

## Description

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `maxExecutionGraphDepth` defines
    the maximum node chain depth in the graph.
    The dispatched node is at depth 1 and the node enqueued by it is at
    depth 2, and so on.
    If a node enqueues itself, each recursive enqueue increases the depth by
    1 as well.
  * 
    `maxExecutionGraphShaderOutputNodes` specifies the maximum number of
    unique nodes that can be dispatched from a single shader, and must be
    at least 256.
  * 
    `maxExecutionGraphShaderPayloadSize` specifies the maximum total
    size of payload declarations in a shader.
    For any payload declarations that share resources, indicated by
    `NodeSharesPayloadLimitsWithAMDX` decorations, the maximum size of
    each set of shared payload declarations is taken.
    The sum of each shared set's maximum size and the size of each unshared
    payload is counted against this limit.
  * 
    `maxExecutionGraphShaderPayloadCount` specifies the maximum number
    of output payloads that can be initialized in a single workgroup.
  * 
    `executionGraphDispatchAddressAlignment` specifies the alignment of
    non-scratch `VkDeviceAddress` arguments consumed by graph
    dispatch commands.
  * 
    `maxExecutionGraphWorkgroupCount`[3] is the maximum number of local
    workgroups that a shader can be dispatched with in X, Y, and Z
    dimensions, respectively.
  *  `maxExecutionGraphWorkgroups`
    is the total number of local workgroups that a shader can be dispatched
    with.

If the `VkPhysicalDeviceShaderEnqueuePropertiesAMDX` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ENQUEUE_PROPERTIES_AMDX`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_AMDX_shader_enqueue, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceShaderEnqueuePropertiesAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
