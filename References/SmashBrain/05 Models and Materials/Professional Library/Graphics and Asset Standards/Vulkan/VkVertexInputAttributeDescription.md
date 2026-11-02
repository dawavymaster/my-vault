---
title: "VkVertexInputAttributeDescription"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# VkVertexInputAttributeDescription

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVertexInputAttributeDescription - Structure specifying vertex input attribute description

## C Specification

Each vertex input attribute is specified by the
`VkVertexInputAttributeDescription` structure, defined as:

```c
typedef struct VkVertexInputAttributeDescription {
    uint32_t    location;
    uint32_t    binding;
    VkFormat    format;
    uint32_t    offset;
} VkVertexInputAttributeDescription;
```

## Members

  * `location` is the shader input location number for this attribute.
  * `binding` is the binding number which this attribute takes its data
    from.
  * `format` is the size and type of the vertex attribute data.
  * `offset` is a byte offset of this attribute relative to the start of
    an element in the vertex input binding.

## Description

### Valid Usage
  * 
    `location` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputAttributes`
  * 
    `binding` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    `offset` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputAttributeOffset`
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `format` must contain `VK_FORMAT_FEATURE_VERTEX_BUFFER_BIT`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`vertexAttributeAccessBeyondStride`
    is `VK_FALSE`, the sum of `offset` plus the size of the vertex
    attribute data described by `format` must not be greater than
    `stride` in the `VkVertexInputBindingDescription` referenced in
    `binding`

### Valid Usage (Implicit)
*  `format` must be a valid [VkFormat](VkFormat.md) value

## See Also

reflink:VK_VERSION_1_0, [VkFormat](VkFormat.md), [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVertexInputAttributeDescription).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md).
