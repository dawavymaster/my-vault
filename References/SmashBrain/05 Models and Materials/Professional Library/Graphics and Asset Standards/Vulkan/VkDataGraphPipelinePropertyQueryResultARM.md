---
title: "VkDataGraphPipelinePropertyQueryResultARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelinePropertyQueryResultARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelinePropertyQueryResultARM - Structure describing a data graph pipeline property query or result

## C Specification

The `VkDataGraphPipelinePropertyQueryResultARM` structure is defined as:

```c
typedef struct VkDataGraphPipelinePropertyQueryResultARM {
    VkStructureType                   sType;
    void*                             pNext;
    VkDataGraphPipelinePropertyARM    property;
    VkBool32                          isText;
    size_t                            dataSize;
    void*                             pData;
} VkDataGraphPipelinePropertyQueryResultARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `property` is a [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md) specifying the
    property of the data graph pipeline being queried.
  * `isText` specifies whether the returned data is text or opaque data.
    If `isText` is `VK_TRUE` then the data returned in `pData`
    is text and guaranteed to be a null-terminated UTF-8 string.
  * `dataSize` is an integer related to the size, in bytes, of the data,
    as described below.
  * `pData` is either `NULL` or a pointer to a block of memory into
    which the implementation will return the property data.

## Description

If `pData` is `NULL`, then the size, in bytes, of the property data is
returned in `dataSize`.
Otherwise, `dataSize` must be the size of the buffer, in bytes, pointed
to by `pData` and on return `dataSize` is overwritten with the
number of bytes of data actually written to `pData` including any
trailing NUL character.
If `dataSize` is less than the size, in bytes, of the property data, at
most `dataSize` bytes of data will be written to `pData`, and
`VK_INCOMPLETE` will be returned by
`vkGetDataGraphPipelinePropertiesARM` instead of `VK_SUCCESS`, to
indicate that not all the available property data was returned.
If `isText` is `VK_TRUE` and `pData` is not `NULL` and
`dataSize` is not zero, the last byte written to `pData` will be a
NUL character.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_PROPERTY_QUERY_RESULT_ARM`
*  `pNext` must be `NULL`
*  `property` must be a valid [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md) value
*  If `dataSize` is not `0`, and `pData` is not `NULL`, `pData` must be a valid pointer to an array of `dataSize` bytes

## See Also

reflink:VK_ARM_data_graph, `VkBool32`, [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md), [VkStructureType](VkStructureType.md), `vkGetDataGraphPipelinePropertiesARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelinePropertyQueryResultARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md), [VkStructureType](VkStructureType.md).
