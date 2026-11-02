---
title: "VkPhysicalDeviceMultiviewFeatures"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMultiviewFeatures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceMultiviewFeatures - Structure describing multiview features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceMultiviewFeatures` structure is defined as:

```c
typedef struct VkPhysicalDeviceMultiviewFeatures {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           multiview;
    VkBool32           multiviewGeometryShader;
    VkBool32           multiviewTessellationShader;
} VkPhysicalDeviceMultiviewFeatures;
```

```c
typedef VkPhysicalDeviceMultiviewFeatures VkPhysicalDeviceMultiviewFeaturesKHR;

```

## Members

This structure describes the following features:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}features-multiview]] `multiview` specifies whether
    the implementation supports multiview rendering within a render pass.
    If this feature is not enabled, the view mask of each subpass must
    always be zero.
  * [[{anchor-prefix}features-multiview-gs]] `multiviewGeometryShader`
    specifies whether the implementation supports multiview rendering within
    a render pass, with [geometry shaders](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#geometry).
    If this feature is not enabled, then a pipeline compiled against a
    subpass with a non-zero view mask must not include a geometry shader.
  * [[{anchor-prefix}features-multiview-tess]]
    `multiviewTessellationShader` specifies whether the implementation
    supports multiview rendering within a render pass, with
    [tessellation shaders](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#tessellation).
    If this feature is not enabled, then a pipeline compiled against a
    subpass with a non-zero view mask must not include any tessellation
    shaders.

If the `VkPhysicalDeviceMultiviewFeatures` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceMultiviewFeatures`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage
  * 
    If `multiviewGeometryShader` is enabled then `multiview` must
    also be enabled
  * 
    If `multiviewTessellationShader` is enabled then `multiview`
    must also be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MULTIVIEW_FEATURES`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_KHR_multiview, reflink:VK_VERSION_1_1, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMultiviewFeatures).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
