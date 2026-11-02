---
title: "VkSamplerCreateFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerCreateFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSamplerCreateFlagBits - Bitmask specifying additional parameters of sampler

## C Specification

Bits which can be set in [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`flags`, specifying
additional parameters of a sampler, are:

```c
typedef enum VkSamplerCreateFlagBits {
  // Provided by VK_EXT_fragment_density_map
    VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT = 0x00000001,
  // Provided by VK_EXT_fragment_density_map
    VK_SAMPLER_CREATE_SUBSAMPLED_COARSE_RECONSTRUCTION_BIT_EXT = 0x00000002,
  // Provided by VK_EXT_descriptor_buffer
    VK_SAMPLER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT = 0x00000008,
  // Provided by VK_EXT_non_seamless_cube_map
    VK_SAMPLER_CREATE_NON_SEAMLESS_CUBE_MAP_BIT_EXT = 0x00000004,
  // Provided by VK_QCOM_image_processing
    VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM = 0x00000010,
} VkSamplerCreateFlagBits;
```

## Description

  *  `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`
    specifies that the sampler will read from an image created with
    `flags` containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`.
  * `VK_SAMPLER_CREATE_SUBSAMPLED_COARSE_RECONSTRUCTION_BIT_EXT`
    specifies that the implementation may use approximations when
    reconstructing a full color value for texture access from a subsampled
    image.
  * `VK_SAMPLER_CREATE_NON_SEAMLESS_CUBE_MAP_BIT_EXT` specifies that
    [cube map edge handling](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-cubemapedge) is not performed.
  * 
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM` specifies that the
    sampler will read from images using only `OpImageSampleWeightedQCOM`,
    `OpImageBoxFilterQCOM`,
    `OpImageBlockMatchGatherSSDQCOM`,
    `OpImageBlockMatchGatherSADQCOM`,
    `OpImageBlockMatchWindowSSDQCOM`,
    `OpImageBlockMatchWindowSADQCOM`,
    `OpImageBlockMatchSSDQCOM`, or `OpImageBlockMatchSADQCOM`.

**NOTE**
The approximations used when
`VK_SAMPLER_CREATE_SUBSAMPLED_COARSE_RECONSTRUCTION_BIT_EXT` is
specified are implementation defined.
Some implementations may interpolate between fragment density levels in a
subsampled image.
In that case, this bit may be used to decide whether the interpolation
factors are calculated per fragment or at a coarser granularity.
  * `VK_SAMPLER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
    specifies that the sampler can be used with descriptor buffers when
    capturing and replaying (e.g. for trace capture and replay), see
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) for more detail.

## See Also

reflink:VK_VERSION_1_0, tlink:VkSamplerCreateFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerCreateFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md).
