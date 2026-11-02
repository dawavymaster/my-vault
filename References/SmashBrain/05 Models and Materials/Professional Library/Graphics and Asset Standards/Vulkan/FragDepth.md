---
title: "FragDepth"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# FragDepth

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
FragDepth - Application-specified depth for depth testing

## Description

`FragDepth`::

To have a shader supply a fragment-depth value, the shader must declare the
`DepthReplacing` execution mode.
Such a shader's fragment-depth value will come from the variable decorated
with the `FragDepth` built-in decoration.
This value will be used for any subsequent depth testing performed by the
implementation or writes to the depth attachment.
See [fragment shader depth replacement](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-shader-depthreplacement)
for details.

### Valid Usage
  * 
    The `FragDepth` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `FragDepth` must be declared using the
    `Output` {StorageClass}
  * 
    The variable decorated with `FragDepth` must be declared as a scalar
    32-bit floating-point value
  * 
    If the shader dynamically writes to the variable decorated with
    `FragDepth`, the `DepthReplacing` {ExecutionMode} must be
    declared

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#FragDepth).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
