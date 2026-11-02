---
title: "glGetObjectLabel"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetObjectLabel.xml"
license: "OPUBL-1.0"
---

# glGetObjectLabel

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetObjectLabel.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetObjectLabel — 
 retrieve the label of a named object identified within a namespace

## C Specification

```c
void glGetObjectLabel(GLenum identifier, GLuint name, GLsizei bufSize, GLsizei * length, char * label);
```

## Parameters

**identifier**

The namespace from which the name of the object is allocated.

**name**

The name of the object whose label to retrieve.

**bufSize**

The length of the buffer whose address is in `label`.

**length**

The address of a variable to receive the length of the object label.

**label**

The address of a string that will receive the object label.

## Description

`glGetObjectLabel` retrieves the label of the object identified by
 `name` within the namespace given by `identifier`.
 `identifier` must be one of `GL_BUFFER`, `GL_SHADER`,
 `GL_PROGRAM`, `GL_VERTEX_ARRAY`, `GL_QUERY`,
 `GL_PROGRAM_PIPELINE`, `GL_TRANSFORM_FEEDBACK`, `GL_SAMPLER`,
 `GL_TEXTURE`, `GL_RENDERBUFFER`, `GL_FRAMEBUFFER`,
 to indicate the namespace containing the names of buffers, shaders, programs, vertex array objects, query objects,
 program pipelines, transform feedback objects, samplers, textures, renderbuffers and frame
 buffers, respectively.

`label` is the address of a string that will be used to store the object label.
 `bufSize` specifies the number of characters in the array identified by `label`.
 `length` contains the address of a variable which will receive the number of characters in the object label.
 If `length` is NULL, then it is ignored and no data is written. Likewise, if `label`
 is NULL, or if `bufSize` is zero then no data is written to `label`.

## Errors

`GL_INVALID_ENUM` is generated if `identifier`
 is not one of the accepted object types.

`GL_INVALID_OPERATION` is generated if `name`
 is not the name of an existing object of the type specified by `identifier`.

`GL_INVALID_VALUE` is generated if `bufSize` is
 zero.

If not NULL, `length` and `label` should be addresses
 to which the client has write access, otherwise undefined behavior, including process termination
 may occur.

## Associated Gets

glGet with argument `GL_MAX_LABEL_LENGTH`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetObjectLabel | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glPushDebugGroup,
 glPopDebugGroup,
 glObjectLabel,
 glGetObjectPtrLabel.

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md), [glGetObjectPtrLabel](glGetObjectPtrLabel.md), [glObjectLabel](glObjectLabel.md), [glPushDebugGroup](glPushDebugGroup.md).
