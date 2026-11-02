---
title: "gl_FragDepth"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_FragDepth.xml"
license: "OPUBL-1.0"
---

# gl_FragDepth

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_FragDepth.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

gl_FragDepth — 
 establishes a depth value for the current fragment

## Declaration

 out
 `float`
 gl_FragDepth

## Description

Available only in the fragment language, gl_FragDepth is an output variable
 that is used to establish the depth value for the current fragment. If depth buffering is enabled
 and no shader writes to gl_FragDepth, then the fixed function value for
 depth will be used (this value is contained in the z component of gl_FragCoord)
 otherwise, the value written to gl_FragDepth is used.
 If a shader statically assigns to gl_FragDepth, then the value of the fragment's depth
 may be undefined for executions of the shader that don't take that path. That is, if the set of linked fragment
 shaders statically contain a write to gl_FragDepth, then it is responsible for always
 writing it.

## Version Support

```text
 | OpenGL Shading Language Version
Variable Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
gl_FragDepth | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

gl_FragCoord

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [gl_FragCoord](gl_FragCoord.md).
