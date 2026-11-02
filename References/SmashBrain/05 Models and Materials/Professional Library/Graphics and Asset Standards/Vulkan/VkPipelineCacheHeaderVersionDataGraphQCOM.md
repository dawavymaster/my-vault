---
title: "VkPipelineCacheHeaderVersionDataGraphQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCacheHeaderVersionDataGraphQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCacheHeaderVersionDataGraphQCOM - Structure describing the layout of the pipeline cache header for data graphs

## C Specification

The data graph pipeline cache header is defined as:

```c
typedef struct VkPipelineCacheHeaderVersionDataGraphQCOM {
    uint32_t                         headerSize;
    VkPipelineCacheHeaderVersion     headerVersion;
    VkDataGraphModelCacheTypeQCOM    cacheType;
    uint32_t                         cacheVersion;
    uint32_t                         toolchainVersion[VK_DATA_GRAPH_MODEL_TOOLCHAIN_VERSION_LENGTH_QCOM];
} VkPipelineCacheHeaderVersionDataGraphQCOM;
```

## Members

  * `headerSize` is the length in bytes of the pipeline cache header.
  * `headerVersion` is a `VkPipelineCacheHeaderVersion` value
    specifying the version of the header.
    A consumer of the pipeline cache should use the cache version to
    interpret the remainder of the cache header.
    `headerVersion` must be written as exactly 4 bytes.
  * `cacheType` is the `VkDataGraphModelCacheTypeQCOM` type of data
    graph cache encoded in the data.
  * `cacheVersion` is the version of the encoding of the data graph
    cache.
  * `toolchainVersion` is a null-terminated UTF-8 string specifying the
    version of the compiler that built the data graph cache.

## Description

The application should verify that the header info is compatible with the
`VkDataGraphProcessingEngineCreateInfoARM` passed during pipeline
creation.
Implementations may return `VK_PIPELINE_COMPILE_REQUIRED_EXT` from
[vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md) if the cache is not compatible.

**NOTE**
This cache type is built using offline compilation, therefore Vulkan does
not define engine compatibility.
The application should refer to the offline compiler used to create the
cache for guidance on compatibility.

Unlike most structures declared by the Vulkan API, all fields of this
structure are written with the least significant byte first, regardless of
host byte-order.

The C language specification does not define the packing of structure
members.
This layout assumes tight structure member packing, with members laid out in
the order listed in the structure, and the intended size of the structure is
28 bytes.
If a compiler produces code that diverges from that pattern, applications
must employ another method to set values at the correct offsets.

### Valid Usage
  * 
    The [dataGraphModel](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphModelQCOM) feature must be
    enabled
  * 
    `headerSize` must be 28
  * 
    `headerVersion` must be
    `VK_PIPELINE_CACHE_HEADER_VERSION_DATA_GRAPH_QCOM`
  * 
    `headerSize` must not exceed the size of the pipeline cache

### Valid Usage (Implicit)
*  `headerVersion` must be a valid `VkPipelineCacheHeaderVersion` value
*  `cacheType` must be a valid `VkDataGraphModelCacheTypeQCOM` value

## See Also

reflink:VK_QCOM_data_graph_model, `VkDataGraphModelCacheTypeQCOM`, `VkPipelineCacheHeaderVersion`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCacheHeaderVersionDataGraphQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md).
