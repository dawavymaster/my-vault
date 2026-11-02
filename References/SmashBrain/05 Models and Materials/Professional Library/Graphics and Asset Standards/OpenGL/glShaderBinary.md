---
title: "glShaderBinary"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderBinary.xml"
license: "OPUBL-1.0"
---

# glShaderBinary

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderBinary.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glShaderBinary — 
 load pre-compiled shader binaries

## C Specification

```c
void glShaderBinary(GLsizei count, const GLuint *shaders, GLenum binaryFormat, const void *binary, GLsizei length);
```

## Parameters

**count**

Specifies the number of shader object handles contained in `shaders`.

**shaders**

Specifies the address of an array of shader handles into which to load pre-compiled shader binaries.

**binaryFormat**

Specifies the format of the shader binaries contained in `binary`.

**binary**

Specifies the address of an array of bytes containing pre-compiled binary shader code.

**length**

Specifies the length of the array whose address is given in `binary`.

## Description

`glShaderBinary` loads pre-compiled shader binary code into the `count`
 shader objects whose handles are given in `shaders`. `binary`
 points to `length` bytes of binary shader code stored in client memory.
 `binaryFormat` specifies the format of the pre-compiled code.

The binary image contained in `binary` will be decoded according to the extension
 specification defining the specified `binaryFormat` token. OpenGL
 does not define any specific binary formats, but it does provide a mechanism to obtain token
 vaues for such formats provided by such extensions.

Depending on the types of the shader objects in `shaders`, `glShaderBinary`
 will individually load binary vertex or fragment shaders, or load an executable binary that contains an optimized
 pair of vertex and fragment shaders stored in the same binary.

## Errors

`GL_INVALID_OPERATION` is generated if more than one of the handles in
 `shaders` refers to the same shader object.

`GL_INVALID_ENUM` is generated if `binaryFormat` is not an
 accepted value.

`GL_INVALID_VALUE` is generated if the data pointed to by `binary`
 does not match the format specified by `binaryFormat`.

## Associated Gets

glGet with parameter `GL_NUM_SHADER_BINARY_FORMATS`.

glGet with parameter `GL_SHADER_BINARY_FORMATS`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glShaderBinary | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetProgram,
 glGetProgramBinary,
 glProgramBinary

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md), [glGetProgram](glGetProgram.md), [glGetProgramBinary](glGetProgramBinary.md), [glProgramBinary](glProgramBinary.md).
