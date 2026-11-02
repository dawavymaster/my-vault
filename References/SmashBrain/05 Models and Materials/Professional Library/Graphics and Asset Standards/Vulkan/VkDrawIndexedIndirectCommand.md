---
title: "VkDrawIndexedIndirectCommand"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkDrawIndexedIndirectCommand

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDrawIndexedIndirectCommand - Structure specifying an indexed indirect drawing command

## C Specification

The `VkDrawIndexedIndirectCommand` structure is defined as:

```c
typedef struct VkDrawIndexedIndirectCommand {
    uint32_t    indexCount;
    uint32_t    instanceCount;
    uint32_t    firstIndex;
    int32_t     vertexOffset;
    uint32_t    firstInstance;
} VkDrawIndexedIndirectCommand;
```

## Members

  * `indexCount` is the number of vertices to draw.
  * `instanceCount` is the number of instances to draw.
  * `firstIndex` is the base index within the index buffer.
  * `vertexOffset` is the value added to the vertex index before
    indexing into the vertex buffer.
  * `firstInstance` is the instance ID of the first instance to draw.

## Description

The members of `VkDrawIndexedIndirectCommand` have the same meaning as
the similarly named parameters of [vkCmdDrawIndexed](vkCmdDrawIndexed.md).

### Valid Usage

  * 
    If the bound graphics pipeline state was created with
    [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md) in the `pNext`
    chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pVertexInputState`,
    any member of
    [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md)::`pVertexBindingDivisors`
    has a value other than `1` in `divisor`, and
    [VkPhysicalDeviceVertexAttributeDivisorProperties](VkPhysicalDeviceVertexAttributeDivisorProperties.md)::`supportsNonZeroFirstInstance`
    is `VK_FALSE`, then `firstInstance` must be `0`
  * 
    If
    shader objects are used for drawing or
    the bound graphics pipeline state was created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state enabled, any
    member of the `pVertexBindingDescriptions` parameter to the
    [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md) call that sets this dynamic state has a
    value other than `1` in `divisor`, and
    [VkPhysicalDeviceVertexAttributeDivisorProperties](VkPhysicalDeviceVertexAttributeDivisorProperties.md)::`supportsNonZeroFirstInstance`
    is `VK_FALSE`, then `firstInstance` must be `0`

  * 
    If the `robustBufferAccess2`
    feature is not enabled, $(`indexSize` {times} (`firstIndex`
    {plus} `indexCount`))$ must be less than or equal to the size of
    the bound index buffer range, with `indexSize`
    being based on the type specified by `indexType`, and the other
    parameters sourced from this command
  * 
    If the [`drawIndirectFirstInstance`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-drawIndirectFirstInstance) feature is not enabled,
    `firstInstance` must be `0`

## See Also

reflink:VK_VERSION_1_0, [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDrawIndexedIndirectCommand).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDeviceVertexAttributeDivisorProperties](VkPhysicalDeviceVertexAttributeDivisorProperties.md), [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md), [vkCmdDrawIndexed](vkCmdDrawIndexed.md), [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md), [vkCmdSetVertexInputEXT](vkCmdSetVertexInputEXT.md).
