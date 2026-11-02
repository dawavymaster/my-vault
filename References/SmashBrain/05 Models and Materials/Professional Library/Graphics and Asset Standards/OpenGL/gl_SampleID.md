---
title: "gl_SampleID"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_SampleID.xml"
license: "OPUBL-1.0"
---

# gl_SampleID

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_SampleID.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

gl_SampleID — 
 contains the index of the sample currently being processed

## Declaration

 in
 `int`
 gl_SampleID

## Description

gl_SampleID is a fragment language input variable that contains
 the index of the sample currently being processed. This variable is in the range
 0 to gl_NumSamples - 1, where
 gl_NumSamples
 is the total number of samples in each fragment for the current framebuffer (and thus 1 if
 rendering to a non-multisample buffer). Any static use of this variable in a fragment
 shader causes the entire shader to be evaluated per-sample rather than per-fragment.

When rendering to a non-multisample buffer, or if multisample rasterization is disabled,
 gl_SampleID will always be zero. gl_NumSamples
 is the sample count of the framebuffer regardless of whether multisample rasterization is
 enabled or not.

## Version Support

```text
 | OpenGL Shading Language Version
Variable Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
gl_SampleID | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

gl_SamplePosition,
 gl_NumSamples

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [gl_SamplePosition](gl_SamplePosition.md).
