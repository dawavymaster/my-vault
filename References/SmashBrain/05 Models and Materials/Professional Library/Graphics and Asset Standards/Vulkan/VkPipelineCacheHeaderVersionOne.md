---
title: "VkPipelineCacheHeaderVersionOne"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCacheHeaderVersionOne

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCacheHeaderVersionOne - Structure describing the layout of the pipeline cache header

## C Specification

Version one of the pipeline cache header is defined as:

```c
typedef struct VkPipelineCacheHeaderVersionOne {
    uint32_t                        headerSize;
    VkPipelineCacheHeaderVersion    headerVersion;
    uint32_t                        vendorID;
    uint32_t                        deviceID;
    uint8_t                         pipelineCacheUUID[VK_UUID_SIZE];
} VkPipelineCacheHeaderVersionOne;
```

## Members

  * `headerSize` is the length in bytes of the pipeline cache header.
  * `headerVersion` is a `VkPipelineCacheHeaderVersion` value
    specifying the version of the header.
    A consumer of the pipeline cache should use the cache version to
    interpret the remainder of the cache header.
    `headerVersion` must be written as exactly 4 bytes.
  * `vendorID` is the [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`vendorID`
    of the implementation.
  * `deviceID` is the [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`deviceID`
    of the implementation.
  * `pipelineCacheUUID` is the
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`pipelineCacheUUID` of the
    implementation.

## Description

Unlike most structures declared by the Vulkan API, all fields of this
structure are written with the least significant byte first, regardless of
host byte-order.

The C language specification does not define the packing of structure
members.
This layout assumes tight structure member packing, with members laid out in
the order listed in the structure, and the intended size of the structure is
32 bytes.
If a compiler produces code that diverges from that pattern, applications
must employ another method to set values at the correct offsets.

### Valid Usage
  * 
    `headerSize` must be 32
  * 
    `headerVersion` must be `VK_PIPELINE_CACHE_HEADER_VERSION_ONE`
  * 
    `headerSize` must not exceed the size of the pipeline cache

### Valid Usage (Implicit)
*  `headerVersion` must be a valid `VkPipelineCacheHeaderVersion` value

## See Also

reflink:VK_VERSION_1_0, `VkPipelineCacheHeaderVersion`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCacheHeaderVersionOne).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md).
