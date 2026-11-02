---
title: "VkPhysicalDeviceTransformFeedbackPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTransformFeedbackPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceTransformFeedbackPropertiesEXT - Structure describing transform feedback properties that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceTransformFeedbackPropertiesEXT` structure is
defined as:

```c
typedef struct VkPhysicalDeviceTransformFeedbackPropertiesEXT {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxTransformFeedbackStreams;
    uint32_t           maxTransformFeedbackBuffers;
    VkDeviceSize       maxTransformFeedbackBufferSize;
    uint32_t           maxTransformFeedbackStreamDataSize;
    uint32_t           maxTransformFeedbackBufferDataSize;
    uint32_t           maxTransformFeedbackBufferDataStride;
    VkBool32           transformFeedbackQueries;
    VkBool32           transformFeedbackStreamsLinesTriangles;
    VkBool32           transformFeedbackRasterizationStreamSelect;
    VkBool32           transformFeedbackDraw;
} VkPhysicalDeviceTransformFeedbackPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `maxTransformFeedbackStreams`
    is the maximum number of vertex streams that can be output from geometry
    shaders declared with the `GeometryStreams` capability.
    If the implementation does not support
    `VkPhysicalDeviceTransformFeedbackFeaturesEXT`::`geometryStreams`
    then `maxTransformFeedbackStreams` must be `1`.
  *  `maxTransformFeedbackBuffers`
    is the maximum number of transform feedback buffers that can be bound
    for capturing shader outputs from the last
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization).
  * 
    `maxTransformFeedbackBufferSize` is the maximum size that can be
    specified when binding a buffer for transform feedback in
    [vkCmdBindTransformFeedbackBuffersEXT](vkCmdBindTransformFeedbackBuffersEXT.md).
  * 
    `maxTransformFeedbackStreamDataSize` is the maximum amount of data
    in bytes for each vertex that is captured to one or more transform
    feedback buffers associated with a specific vertex stream.
  * 
    `maxTransformFeedbackBufferDataSize` is the maximum amount of data
    in bytes for each vertex that can be captured to a specific transform
    feedback buffer.
  * 
    `maxTransformFeedbackBufferDataStride` is the maximum stride between
    each capture of vertex data to the buffer.
  *  `transformFeedbackQueries` is
    `VK_TRUE` if the implementation supports the
    `VK_QUERY_TYPE_TRANSFORM_FEEDBACK_STREAM_EXT` query type.
    `transformFeedbackQueries` is `VK_FALSE` if queries of this type
    cannot be created.
  * 
    `transformFeedbackStreamsLinesTriangles` is `VK_TRUE` if the
    implementation supports the geometry shader `OpExecutionMode` of
    `OutputLineStrip` and `OutputTriangleStrip` in addition to
    `OutputPoints` when more than one vertex stream is output.
    If `transformFeedbackStreamsLinesTriangles` is `VK_FALSE` the
    implementation only supports an `OpExecutionMode` of
    `OutputPoints` when more than one vertex stream is output from the
    geometry shader.
  * 
    `transformFeedbackRasterizationStreamSelect` is `VK_TRUE` if the
    implementation supports the `GeometryStreams` SPIR-V capability and
    the application can use
    [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md) to modify which
    vertex stream output is used for rasterization.
    Otherwise vertex stream `0` must always be used for rasterization.
  *  `transformFeedbackDraw` is
    `VK_TRUE` if the implementation supports the
    [vkCmdDrawIndirectByteCountEXT](vkCmdDrawIndirectByteCountEXT.md) function otherwise the function
    must not be called.

## Description

If the `VkPhysicalDeviceTransformFeedbackPropertiesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TRANSFORM_FEEDBACK_PROPERTIES_EXT`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_transform_feedback, `VkBool32`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTransformFeedbackPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCmdBindTransformFeedbackBuffersEXT](vkCmdBindTransformFeedbackBuffersEXT.md), [vkCmdDrawIndirectByteCountEXT](vkCmdDrawIndirectByteCountEXT.md).
