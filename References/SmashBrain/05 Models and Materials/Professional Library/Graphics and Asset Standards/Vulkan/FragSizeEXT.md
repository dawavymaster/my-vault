---
title: "FragSizeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# FragSizeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
FragSizeEXT - Size of the screen-space area covered by the fragment

## Description

`FragSizeEXT`::

Decorating a variable with the `FragSizeEXT` built-in decoration will
make that variable contain the dimensions in pixels of the
[area](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-fragment-area) that the fragment covers for that
invocation.
**NOTE**
When used in a custom resolve operation and the [`customResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customResolve) feature is enabled, the dimensions in pixels returned
may be $(1,1)$ if the fragment area was reduced.
If fragment density map is not enabled, `FragSizeEXT` will be filled with
a value of $(1,1)$.

### Valid Usage
  * 
    The `FragSizeEXT` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `FragSizeEXT` must be declared using the
    `Input` {StorageClass}
  * 
    The variable decorated with `FragSizeEXT` must be declared as a
    two-component vector of 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#FragSizeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
