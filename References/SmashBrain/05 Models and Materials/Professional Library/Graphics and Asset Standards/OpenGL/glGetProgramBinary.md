---
title: "glGetProgramBinary"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml"
license: "OPUBL-1.0"
---

# glGetProgramBinary

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetProgramBinary — 
 return a binary representation of a program object's compiled and linked executable source

## C Specification

```c
void glGetProgramBinary(GLuint program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void *binary);
```

## Parameters

**program**

Specifies the name of a program object whose binary representation to retrieve.

**bufSize**

Specifies the size of the buffer whose address is given by `binary`.

**length**

Specifies the address of a variable to receive the number of bytes written into `binary`.

**binaryFormat**

Specifies the address of a variable to receive a token indicating the format of the binary data returned by the GL.

**binary**

Specifies the address an array into which the GL will return `program`'s binary representation.

## Description

`glGetProgramBinary` returns a binary representation of the compiled
 and linked executable for `program` into the array of bytes whose
 address is specified in `binary`. The maximum number of bytes that
 may be written into `binary` is specified by `bufSize`.
 If the program binary is greater in size than `bufSize` bytes,
 then an error is generated, otherwise the actual number of bytes written into `binary`
 is returned in the variable whose address is given by `length`. If
 `length` is `NULL`, then no length is returned.

The format of the program binary written into `binary` is returned in
 the variable whose address is given by `binaryFormat`, and may be implementation dependent. The binary produced
 by the GL may subsequently be returned to the GL by calling glProgramBinary,
 with `binaryFormat` and `length` set to the values
 returned by `glGetProgramBinary`, and passing the returned binary data
 in the `binary` parameter.

## Errors

`GL_INVALID_OPERATION` is generated if `bufSize` is less than
 the size of `GL_PROGRAM_BINARY_LENGTH` for `program`.

`GL_INVALID_OPERATION` is generated if `GL_LINK_STATUS` for the
 program object is false.

## Associated Gets

glGetProgram with argument `GL_PROGRAM_BINARY_LENGTH`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetProgramBinary | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetProgram,
 glProgramBinary

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGetProgram](glGetProgram.md), [glProgramBinary](glProgramBinary.md).
