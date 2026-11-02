---
title: "glTextureBarrier"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureBarrier.xml"
license: "OPUBL-1.0"
---

# glTextureBarrier

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureBarrier.xml). Copyright Copyright 2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glTextureBarrier — 
 controls the ordering of reads and writes to rendered fragments across drawing commands

## C Specification

```c
void glTextureBarrier(void);
```

## Description

The values of rendered fragments are undefined when a shader
 stage fetches texels and the same texels are written via
 fragment shader outputs, even if the reads and writes are not in
 the same drawing command. To safely read the result of a written
 texel via a texel fetch in a subsequent drawing command, call
 `glTextureBarrier` between the two drawing
 commands to guarantee that writes have completed and caches have
 been invalidated before subsequent drawing commands are
 executed.

## Notes

The situation described above is referred to as a
 rendering feedback loop and is discussed in
 more detail in section 9.3 of the OpenGL 4.5 Specification.

## Errors

None.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glTextureBarrier | - | - | - | - | - | - | - | - | - | - | - | ✔ | ✔
```

## See Also

glMemoryBarrier

## Copyright

Copyright 2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glMemoryBarrier](glMemoryBarrier.md).
