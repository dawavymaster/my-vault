---
title: "VkPipelineExecutableInternalRepresentationKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineExecutableInternalRepresentationKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineExecutableInternalRepresentationKHR - Structure describing the textual form of a pipeline executable internal representation

## C Specification

The `VkPipelineExecutableInternalRepresentationKHR` structure is defined
as:

```c
typedef struct VkPipelineExecutableInternalRepresentationKHR {
    VkStructureType    sType;
    void*              pNext;
    char               name[VK_MAX_DESCRIPTION_SIZE];
    char               description[VK_MAX_DESCRIPTION_SIZE];
    VkBool32           isText;
    size_t             dataSize;
    void*              pData;
} VkPipelineExecutableInternalRepresentationKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `name` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a short human
    readable name for this internal representation.
  * `description` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a human readable
    description for this internal representation.
  * `isText` specifies whether the returned data is text or opaque data.
    If `isText` is `VK_TRUE` then the data returned in `pData`
    is text and is guaranteed to be a null-terminated UTF-8 string.
  * `dataSize` is an integer related to the size, in bytes, of the
    internal representation's data, as described below.
  * `pData` is either `NULL` or a pointer to a block of data into which
    the implementation will write the internal representation.

## Description

If `pData` is `NULL`, then the size, in bytes, of the internal
representation data is returned in `dataSize`.
Otherwise, `dataSize` must be the size of the buffer, in bytes, pointed
to by `pData` and on return `dataSize` is overwritten with the
number of bytes of data actually written to `pData` including any
trailing null character.
If `dataSize` is less than the size, in bytes, of the internal
representation's data, at most `dataSize` bytes of data will be written
to `pData`, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available representation was
returned.

If `isText` is `VK_TRUE` and `pData` is not `NULL` and
`dataSize` is not zero, the last byte written to `pData` will be a
null character.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_EXECUTABLE_INTERNAL_REPRESENTATION_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_pipeline_executable_properties, `VkBool32`, [VkStructureType](VkStructureType.md), [vkGetPipelineExecutableInternalRepresentationsKHR](vkGetPipelineExecutableInternalRepresentationsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineExecutableInternalRepresentationKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetPipelineExecutableInternalRepresentationsKHR](vkGetPipelineExecutableInternalRepresentationsKHR.md).
