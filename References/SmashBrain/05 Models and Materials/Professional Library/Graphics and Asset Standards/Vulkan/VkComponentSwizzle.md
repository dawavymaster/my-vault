---
title: "VkComponentSwizzle"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkComponentSwizzle

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkComponentSwizzle - Specify how a component is swizzled

## C Specification

Possible values of the members of [VkComponentMapping](VkComponentMapping.md), specifying the
component values placed in each component of the output vector, are:

```c
typedef enum VkComponentSwizzle {
    VK_COMPONENT_SWIZZLE_IDENTITY = 0,
    VK_COMPONENT_SWIZZLE_ZERO = 1,
    VK_COMPONENT_SWIZZLE_ONE = 2,
    VK_COMPONENT_SWIZZLE_R = 3,
    VK_COMPONENT_SWIZZLE_G = 4,
    VK_COMPONENT_SWIZZLE_B = 5,
    VK_COMPONENT_SWIZZLE_A = 6,
} VkComponentSwizzle;
```

## Description

  * `VK_COMPONENT_SWIZZLE_IDENTITY` specifies that the component is set
    to the identity swizzle.
  * `VK_COMPONENT_SWIZZLE_ZERO` specifies that the component is set to
    zero.
  * `VK_COMPONENT_SWIZZLE_ONE` specifies that the component is set to
    either 1 or 1.0, depending on whether the type of the image view format
    is integer or floating-point respectively, as determined by the
    [Format Definition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-definition) section for each
    [VkFormat](VkFormat.md).
  * `VK_COMPONENT_SWIZZLE_R` specifies that the component is set to the
    value of the R component of the image.
  * `VK_COMPONENT_SWIZZLE_G` specifies that the component is set to the
    value of the G component of the image.
  * `VK_COMPONENT_SWIZZLE_B` specifies that the component is set to the
    value of the B component of the image.
  * `VK_COMPONENT_SWIZZLE_A` specifies that the component is set to the
    value of the A component of the image.

Setting the identity swizzle on a component is equivalent to setting the
identity mapping on that component.
That is:

### Component Mappings Equivalent To `VK_COMPONENT_SWIZZLE_IDENTITY`
```text
| Component          | Identity Mapping
| `components`.r | `VK_COMPONENT_SWIZZLE_R`
| `components`.g | `VK_COMPONENT_SWIZZLE_G`
| `components`.b | `VK_COMPONENT_SWIZZLE_B`
| `components`.a | `VK_COMPONENT_SWIZZLE_A`
```

## See Also

reflink:VK_VERSION_1_0, [VkComponentMapping](VkComponentMapping.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkComponentSwizzle).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md).
