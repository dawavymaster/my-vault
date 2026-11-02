---
title: "VkSpecializationMapEntry"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkSpecializationMapEntry

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSpecializationMapEntry - Structure specifying a specialization map entry

## C Specification

The `VkSpecializationMapEntry` structure is defined as:

```c
typedef struct VkSpecializationMapEntry {
    uint32_t    constantID;
    uint32_t    offset;
    size_t      size;
} VkSpecializationMapEntry;
```

## Members

  * `constantID` is the ID of the specialization constant in SPIR-V.
  * `offset` is the byte offset of the specialization constant value
    within the supplied data buffer.
  * `size` is the byte size of the specialization constant value within
    the supplied data buffer.

## Description

If a `constantID` value is not a specialization constant ID used in the
shader, that map entry does not affect the behavior of the pipeline.

### Valid Usage
  * 
    For a `constantID` specialization constant declared in a shader,
    `size` must match the byte size of the `constantID`.
    If the specialization constant is of type `boolean`, `size` must
    be the byte size of `VkBool32`

## See Also

reflink:VK_VERSION_1_0, `VkSpecializationInfo`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSpecializationMapEntry).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
