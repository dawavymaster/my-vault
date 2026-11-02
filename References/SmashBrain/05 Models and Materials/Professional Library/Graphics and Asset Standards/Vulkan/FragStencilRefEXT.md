---
title: "FragStencilRefEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# FragStencilRefEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
FragStencilRefEXT - Application-specified stencil reference value used in stencil tests

## Description

`FragStencilRefEXT`::

Decorating a variable with the `FragStencilRefEXT` built-in decoration
will make that variable contain the new stencil reference value for all
samples covered by the fragment.
This value will be used as the stencil reference value used in stencil
testing.
To write to `FragStencilRefEXT`, a shader must declare the
`StencilRefReplacingEXT` execution mode.
If a shader declares the `StencilRefReplacingEXT` execution mode and
there is an execution path through the shader that does not set
`FragStencilRefEXT`, then the fragment's stencil reference value is
undefined: for executions of the shader that take that path.
Only the least significant *s* bits of the integer value of the variable
decorated with `FragStencilRefEXT` are considered for stencil testing,
where *s* is the number of bits in the stencil framebuffer attachment, and
higher order bits are discarded.
See [fragment shader stencil
reference replacement](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-shader-stencilrefreplacement) for more details.

### Valid Usage
  * 
    The `FragStencilRefEXT` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `FragStencilRefEXT` must be declared
    using the `Output` {StorageClass}
  * 
    The variable decorated with `FragStencilRefEXT` must be declared as
    a scalar integer value

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#FragStencilRefEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
