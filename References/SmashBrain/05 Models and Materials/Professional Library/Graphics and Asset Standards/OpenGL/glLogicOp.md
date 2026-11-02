---
title: "glLogicOp"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLogicOp.xml"
license: "SGI-B-2.0"
---

# glLogicOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLogicOp.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glLogicOp — 
 specify a logical pixel operation for rendering

## C Specification

```c
void glLogicOp(GLenum opcode);
```

## Parameters

**opcode**

Specifies a symbolic constant that selects a logical operation.
 The following symbols are accepted:
 `GL_CLEAR`,
 `GL_SET`,
 `GL_COPY`,
 `GL_COPY_INVERTED`,
 `GL_NOOP`,
 `GL_INVERT`,
 `GL_AND`,
 `GL_NAND`,
 `GL_OR`,
 `GL_NOR`,
 `GL_XOR`,
 `GL_EQUIV`,
 `GL_AND_REVERSE`,
 `GL_AND_INVERTED`,
 `GL_OR_REVERSE`, and
 `GL_OR_INVERTED`. The initial value is `GL_COPY`.

## Description

`glLogicOp` specifies a logical operation that,
 when enabled,
 is applied between the incoming RGBA color
 and the RGBA color at the corresponding location in the
 frame buffer.
 To enable or disable the logical operation, call
 glEnable and `glDisable`
 using the symbolic constant `GL_COLOR_LOGIC_OP`. The initial value is
 disabled.

```text
Opcode | Resulting Operation
GL_CLEAR | 0
GL_SET | 1
GL_COPY | s
GL_COPY_INVERTED | ~s
GL_NOOP | d
GL_INVERT | ~d
GL_AND | s & d
GL_NAND | ~(s & d)
GL_OR | s | d
GL_NOR | ~(s | d)
GL_XOR | s ^ d
GL_EQUIV | ~(s ^ d)
GL_AND_REVERSE | s & ~d
GL_AND_INVERTED | ~s & d
GL_OR_REVERSE | s | ~d
GL_OR_INVERTED | ~s | d
```

`opcode` is a symbolic constant chosen from the list above.
 In the explanation of the logical operations,
 s represents the incoming color and
 d represents the color in the frame buffer.
 Standard C-language operators are used.
 As these bitwise operators suggest,
 the logical operation is applied independently to each bit pair of the
 source and destination colors.

## Notes

When more than one RGBA color buffer is enabled for drawing,
 logical operations are performed separately for each enabled buffer,
 using for the destination value the contents of that buffer
 (see glDrawBuffer).

Logic operations have no effect on floating point draw buffers. However, if
 `GL_COLOR_LOGIC_OP` is enabled, blending is still disabled
 in this case.

## Errors

`GL_INVALID_ENUM` is generated if `opcode` is not an accepted value.

## Associated Gets

glGet with argument `GL_LOGIC_OP_MODE`.

glIsEnabled with argument `GL_COLOR_LOGIC_OP`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glLogicOp | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glBlendFunc,
 glDrawBuffer,
 glEnable,
 glStencilOp

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBlendFunc](glBlendFunc.md), [glDrawBuffer](glDrawBuffer.md), [glEnable](glEnable.md), [glGet](glGet.md), [glIsEnabled](glIsEnabled.md), [glStencilOp](glStencilOp.md).
