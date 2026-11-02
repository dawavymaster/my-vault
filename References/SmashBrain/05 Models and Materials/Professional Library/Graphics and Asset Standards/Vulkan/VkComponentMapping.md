---
title: "VkComponentMapping"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkComponentMapping

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkComponentMapping - Structure specifying a color component mapping

## C Specification

The `VkComponentMapping` structure is defined as:

```c
typedef struct VkComponentMapping {
    VkComponentSwizzle    r;
    VkComponentSwizzle    g;
    VkComponentSwizzle    b;
    VkComponentSwizzle    a;
} VkComponentMapping;
```

## Members

  * `r` is a [VkComponentSwizzle](VkComponentSwizzle.md) specifying the component value
    placed in the R component of the output vector.
  * `g` is a [VkComponentSwizzle](VkComponentSwizzle.md) specifying the component value
    placed in the G component of the output vector.
  * `b` is a [VkComponentSwizzle](VkComponentSwizzle.md) specifying the component value
    placed in the B component of the output vector.
  * `a` is a [VkComponentSwizzle](VkComponentSwizzle.md) specifying the component value
    placed in the A component of the output vector.

## Description

### Valid Usage (Implicit)
*  `r` must be a valid [VkComponentSwizzle](VkComponentSwizzle.md) value
*  `g` must be a valid [VkComponentSwizzle](VkComponentSwizzle.md) value
*  `b` must be a valid [VkComponentSwizzle](VkComponentSwizzle.md) value
*  `a` must be a valid [VkComponentSwizzle](VkComponentSwizzle.md) value

## See Also

reflink:VK_VERSION_1_0, [VkAndroidHardwareBufferFormatProperties2ANDROID](VkAndroidHardwareBufferFormatProperties2ANDROID.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkComponentSwizzle](VkComponentSwizzle.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkNativeBufferFormatPropertiesOHOS](VkNativeBufferFormatPropertiesOHOS.md), [VkSamplerBorderColorComponentMappingCreateInfoEXT](VkSamplerBorderColorComponentMappingCreateInfoEXT.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md), [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkComponentMapping).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatProperties2ANDROID](VkAndroidHardwareBufferFormatProperties2ANDROID.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkComponentSwizzle](VkComponentSwizzle.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkNativeBufferFormatPropertiesOHOS](VkNativeBufferFormatPropertiesOHOS.md), [VkSamplerBorderColorComponentMappingCreateInfoEXT](VkSamplerBorderColorComponentMappingCreateInfoEXT.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md), [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md).
