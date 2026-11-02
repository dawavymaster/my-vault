---
title: "VkCopyMicromapModeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# VkCopyMicromapModeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyMicromapModeEXT - Micromap copy mode

## C Specification

Possible values of `mode` specifying additional operations to perform
during the copy, are:

```c
typedef enum VkCopyMicromapModeEXT {
    VK_COPY_MICROMAP_MODE_CLONE_EXT = 0,
    VK_COPY_MICROMAP_MODE_SERIALIZE_EXT = 1,
    VK_COPY_MICROMAP_MODE_DESERIALIZE_EXT = 2,
    VK_COPY_MICROMAP_MODE_COMPACT_EXT = 3,
} VkCopyMicromapModeEXT;
```

## Description

  * `VK_COPY_MICROMAP_MODE_CLONE_EXT` creates a direct copy of the
    micromap specified in `src` into the one specified by `dst`.
    The `dst` micromap must have been created with the same parameters
    as `src`.
  * `VK_COPY_MICROMAP_MODE_SERIALIZE_EXT` serializes the micromap to a
    semi-opaque format which can be reloaded on a compatible implementation.
  * `VK_COPY_MICROMAP_MODE_DESERIALIZE_EXT` deserializes the semi-opaque
    serialization format in the buffer to the micromap.
  * `VK_COPY_MICROMAP_MODE_COMPACT_EXT` creates a more compact version
    of a micromap `src` into `dst`.
    The micromap `dst` must have been created with a size at least as
    large as that returned by [vkCmdWriteMicromapsPropertiesEXT](vkCmdWriteMicromapsPropertiesEXT.md) after
    the build of the micromap specified by `src`.

## See Also

reflink:VK_EXT_opacity_micromap, [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md), `VkCopyMicromapInfoEXT`, `VkCopyMicromapToMemoryInfoEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyMicromapModeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md), [vkCmdWriteMicromapsPropertiesEXT](vkCmdWriteMicromapsPropertiesEXT.md).
