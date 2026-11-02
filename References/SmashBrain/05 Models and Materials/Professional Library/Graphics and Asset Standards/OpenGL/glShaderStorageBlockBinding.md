---
title: "glShaderStorageBlockBinding"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderStorageBlockBinding.xml"
license: "OPUBL-1.0"
---

# glShaderStorageBlockBinding

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderStorageBlockBinding.xml). Copyright Copyright 2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glShaderStorageBlockBinding — 
 change an active shader storage block binding

## C Specification

```c
void glShaderStorageBlockBinding(GLuint program, GLuint storageBlockIndex, GLuint storageBlockBinding);
```

## Parameters

**program**

The name of the program containing the block whose binding to change.

**storageBlockIndex**

The index storage block within the program.

**storageBlockBinding**

The index storage block binding to associate with the specified storage block.

## Description

`glShaderStorageBlockBinding`, changes the active
 shader storage block with an assigned index of `storageBlockIndex`
 in program object `program`. `storageBlockIndex` must be an active shader storage block
 index in `program`. `storageBlockBinding` must be less than the value of `GL_MAX_SHADER_STORAGE_BUFFER_BINDINGS`.
 If successful, `glShaderStorageBlockBinding` specifies that `program` will use the data store of
 the buffer object bound to the binding point `storageBlockBinding` to read
 and write the values of the buffer variables in the shader storage block identified by `storageBlockIndex`.

## Errors

`GL_INVALID_VALUE` is generated if `program` is not the name of either a program or shader object.

`GL_INVALID_OPERATION` is generated if `program` is the name of a shader object.

`GL_INVALID_VALUE` is generated if `storageBlockIndex` is not an active shader storage block index in `program`, or if `storageBlockBinding` is greater than or equal to the value of `MAX_SHADER_STORAGE_BUFFER_BINDINGS`.

## Associated Gets

glGet with arguments `GL_SHADER_STORAGE_BUFFER_BINDING`,
 `GL_MAX_SHADER_STORAGE_BUFFER_BINDINGS`, `GL_MAX_VERTEX_SHADER_STORAGE_BLOCKS`,
 `GL_MAX_TESS_CONTROL_SHADER_STORAGE_BLOCKS`, `GL_MAX_TESS_EVALUATION_SHADER_STORAGE_BLOCKS`,
 `GL_MAX_GEOMETRY_SHADER_STORAGE_BLOCKS`, `GL_MAX_FRAGMENT_SHADER_STORAGE_BLOCKS`,
 `GL_MAX_COMPUTE_SHADER_STORAGE_BLOCKS` or `GL_MAX_COMBINED_SHADER_STORAGE_BLOCKS`,
 `GL_MAX_SHADER_STORAGE_BUFFER_BINDINGS`, or `GL_MAX_COMBINED_SHADER_OUTPUT_RESOURCES`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glShaderStorageBlockBinding | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

## Copyright

Copyright 2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md).
