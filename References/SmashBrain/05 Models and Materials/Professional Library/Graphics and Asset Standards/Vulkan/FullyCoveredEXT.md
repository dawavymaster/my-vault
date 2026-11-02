---
title: "FullyCoveredEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# FullyCoveredEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
FullyCoveredEXT - Indication of whether a fragment is fully covered

## Description

`FullyCoveredEXT`::

Decorating a variable with the `FullyCoveredEXT` built-in decoration will
make that variable indicate whether the [fragment
area](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-fragment-area) is fully covered by the generating primitive.
This variable is non-zero if conservative rasterization is enabled and the
current fragment area is fully covered by the generating primitive, and is
zero if the fragment is not covered or partially covered, or conservative
rasterization is disabled.

### Valid Usage
  * 
    The `FullyCoveredEXT` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `FullyCoveredEXT` must be declared using
    the `Input` {StorageClass}
  * 
    The variable decorated with `FullyCoveredEXT` must be declared as a
    boolean value
  * 
    If
    [VkPhysicalDeviceConservativeRasterizationPropertiesEXT](VkPhysicalDeviceConservativeRasterizationPropertiesEXT.md)::`conservativeRasterizationPostDepthCoverage`
    is not supported, the `PostDepthCoverage` {ExecutionMode} must not
    be declared, when a variable with the `FullyCoveredEXT` decoration is
    declared

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#FullyCoveredEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceConservativeRasterizationPropertiesEXT](VkPhysicalDeviceConservativeRasterizationPropertiesEXT.md).
