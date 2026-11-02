---
title: "glProgramBinary"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml"
license: "OPUBL-1.0"
---

# glProgramBinary

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glProgramBinary — 
 load a program object with a program binary

## C Specification

```c
void glProgramBinary(GLuint program, GLenum binaryFormat, const void *binary, GLsizei length);
```

## Parameters

**program**

Specifies the name of a program object into which to load a program binary.

**binaryFormat**

Specifies the format of the binary data in binary.

**binary**

Specifies the address an array containing the binary to be loaded into `program`.

**length**

Specifies the number of bytes contained in `binary`.

## Description

`glProgramBinary` loads a program object with a program binary previously
 returned from glGetProgramBinary.
 `binaryFormat` and `binary` must be those returned
 by a previous call to glGetProgramBinary,
 and `length` must be the length returned by
 glGetProgramBinary, or by
 glGetProgram when called with
 `pname` set to `GL_PROGRAM_BINARY_LENGTH`.
 If these conditions are not met, loading the program binary will fail and `program`'s
 `GL_LINK_STATUS` will be set to `GL_FALSE`.

A program object's program binary is replaced by calls to
 glLinkProgram or
 `glProgramBinary`. When linking success or failure is concerned, `glProgramBinary`
 can be considered to perform an implicit linking operation.
 glLinkProgram and `glProgramBinary`
 both set the program object's `GL_LINK_STATUS` to `GL_TRUE`
 or `GL_FALSE`.

A successful call to `glProgramBinary` will reset all uniform variables to their
 initial values. The initial value is either the value of the variable's initializer as specified in the
 original shader source, or zero if no initializer was present. Additionally, all vertex shader input
 and fragment shader output assignments that were in effect when the program was linked before saving are
 restored with `glProgramBinary` is called.

## Errors

`GL_INVALID_OPERATION` is generated if `program` is not the
 name of an existing program object.

`GL_INVALID_ENUM` is generated if `binaryFormat` is not a
 value recognized by the implementation.

## Notes

A program binary may fail to load if the implementation determines that there has been a
 change in hardware or software configuration from when the program binary was produced such
 as having been compiled with an incompatible or outdated version of the compiler.

## Associated Gets

glGetProgram with argument `GL_PROGRAM_BINARY_LENGTH`

glGet with argument `GL_NUM_PROGRAM_BINARY_FORMATS`

glGet with argument `GL_PROGRAM_BINARY_FORMATS`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glProgramBinary | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetProgram,
 glGetProgramBinary

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md), [glGetProgram](glGetProgram.md), [glGetProgramBinary](glGetProgramBinary.md), [glLinkProgram](glLinkProgram.md).
