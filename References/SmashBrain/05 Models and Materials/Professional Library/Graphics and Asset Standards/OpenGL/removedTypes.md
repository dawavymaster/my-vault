---
title: "removedTypes"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/removedTypes.xml"
license: "OPUBL-1.0"
---

# removedTypes

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/removedTypes.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

removedTypes — 
 Describes types removed and replaced in the OpenGL API in OpenGL 4.2

## Description

In the May, 2012 update of the OpenGL 4.2 Specification, all
 APIs using the types GLclampf and GLclampd were modified to
 use GLfloat and GLdouble, respectively, instead. Language
 was added to the Specification requiring that these
 parameters be clamped, when required, at use time rather
 than at specification time.

This change allows specifying parameters in ranges
 appropriate for non-fixed-point framebuffers (integer and
 floating-point formats). The change does not require any
 changes to user code calling these functions, because the
 actual underlying types are identical, the behavior is
 externally unchanged, and the header files continue to
 define the old types for compatibility with older code.

## See Also

glBlendColor,
 glClearColor,
 glClearDepth,
 glDepthRange,
 glDepthRangeArray,
 glDepthRangeIndexed,
 glMinSampleShading,
 glSampleCoverage

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthRange](glDepthRange.md), [glDepthRangeArray](glDepthRangeArray.md), [glDepthRangeIndexed](glDepthRangeIndexed.md), [glMinSampleShading](glMinSampleShading.md), [glSampleCoverage](glSampleCoverage.md).
