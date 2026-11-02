---
title: "VkDrmFormatModifierPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkDrmFormatModifierPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDrmFormatModifierPropertiesEXT - Structure specifying properties of a format when combined with a DRM format modifier

## C Specification

The `VkDrmFormatModifierPropertiesEXT` structure describes properties of
a [VkFormat](VkFormat.md) when that format is combined with a
[Linux DRM format modifier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier).
These properties, like those of `VkFormatProperties2`, are independent
of any particular image.

The `VkDrmFormatModifierPropertiesEXT` structure is defined as:

```c
typedef struct VkDrmFormatModifierPropertiesEXT {
    uint64_t                drmFormatModifier;
    uint32_t                drmFormatModifierPlaneCount;
    VkFormatFeatureFlags    drmFormatModifierTilingFeatures;
} VkDrmFormatModifierPropertiesEXT;
```

## Members

  * `drmFormatModifier` is a _Linux DRM format modifier_.
  * `drmFormatModifierPlaneCount` is the number of _memory planes_ in
    any image created with `format` and `drmFormatModifier`.
    An image's _memory planecount_ is distinct from its _format planecount_,
    as explained below.
  * `drmFormatModifierTilingFeatures` is a bitmask of
    [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) that are supported by any image created
    with `format` and `drmFormatModifier`.

## Description

The returned `drmFormatModifierTilingFeatures` must contain at least
one bit.

The implementation must not return etext:DRM_FORMAT_MOD_INVALID in
`drmFormatModifier`.

An image's _memory planecount_ (as returned by
`drmFormatModifierPlaneCount`) is distinct from its _format planecount_
(in the sense of [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar)).
In tlink:VkImageAspectFlags, each
`VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT` represents a _memory plane_
and each `VK_IMAGE_ASPECT_PLANE__{ibit}__BIT` a _format plane_.

An image's set of _format planes_ is an ordered partition of the image's
*content* into separable groups of format components.
The ordered partition is encoded in the name of each [VkFormat](VkFormat.md).
For example, `VK_FORMAT_G8_B8R8_2PLANE_420_UNORM` contains two _format
planes_; the first plane contains the green component and the second plane
contains the blue component and red component.
If the format name does not contain `PLANE`, then the format contains a
single plane; for example, `VK_FORMAT_R8G8B8A8_UNORM`.
Some commands, such as [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md), do not operate on all
format components in the image, but instead operate only on the _format
planes_ explicitly chosen by the application and operate on each _format
plane_ independently.

An image's set of _memory planes_ is an ordered partition of the image's
*memory* rather than the image's *content*.
Each _memory plane_ is a contiguous range of memory.
The union of an image's _memory planes_ is not necessarily contiguous.

If an image is [linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource), then the partition is
the same for _memory planes_ and for _format planes_.
Therefore, if the returned `drmFormatModifier` is
`DRM_FORMAT_MOD_LINEAR`, then `drmFormatModifierPlaneCount` must
equal the _format planecount_, and `drmFormatModifierTilingFeatures`
must be identical to the
`VkFormatProperties2`::`formatProperties`.linearTilingFeatures
returned in the same `pNext` chain.

If an image is [non-linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource), then the partition
of the image's *memory* into _memory planes_ is implementation-specific and
may be unrelated to the partition of the image's *content* into _format
planes_.
For example, consider an image whose `format` is
`VK_FORMAT_G8_B8_R8_3PLANE_420_UNORM`, `tiling` is
`VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, whose `drmFormatModifier`
is not `DRM_FORMAT_MOD_LINEAR`, and `flags` lacks
`VK_IMAGE_CREATE_DISJOINT_BIT`.
The image has 3 _format planes_, and commands such
[vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md) act on each _format plane_ independently as if
the data of each _format plane_ were separable from the data of the other
planes.
In a straightforward implementation, the implementation may store the
image's content in 3 adjacent _memory planes_ where each _memory plane_
corresponds exactly to a _format plane_.
However, the implementation may also store the image's content in a single
_memory plane_ where all format components are combined using an
implementation-private block-compressed format; or the implementation may
store the image's content in a collection of 7 adjacent _memory planes_
using an implementation-private sharding technique.
Because the image is non-linear and non-disjoint, the implementation has
much freedom when choosing the image's placement in memory.

The _memory planecount_ applies to function parameters and structures only
when the API specifies an explicit requirement on
`drmFormatModifierPlaneCount`.
In all other cases, the _memory planecount_ is ignored.

## See Also

reflink:VK_EXT_image_drm_format_modifier, [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md), tlink:VkFormatFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDrmFormatModifierPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md), [VkFormat](VkFormat.md), [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md), [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md).
