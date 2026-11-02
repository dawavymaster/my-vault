---
title: "glGetProgramiv"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetProgramiv.xml"
license: "OPUBL-1.0"
---

# glGetProgramiv

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetProgramiv.xml). Copyright Copyright 2003-2005 3Dlabs Inc. Ltd. Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetProgramiv — 
 Returns a parameter from a program object

## C Specification

```c
void glGetProgramiv(GLuint program, GLenum pname, GLint *params);
```

## Parameters

**program**

Specifies the program object to be
 queried.

**pname**

Specifies the object parameter. Accepted
 symbolic names are
 `GL_ACTIVE_ATOMIC_COUNTER_BUFFERS`,
 `GL_ACTIVE_ATTRIBUTES`,
 `GL_ACTIVE_ATTRIBUTE_MAX_LENGTH`,
 `GL_ACTIVE_UNIFORMS`,
 `GL_ACTIVE_UNIFORM_BLOCKS`,
 `GL_ACTIVE_UNIFORM_BLOCK_MAX_NAME_LENGTH`,
 `GL_ACTIVE_UNIFORM_MAX_LENGTH`,
 `GL_ATTACHED_SHADERS`,
 `GL_COMPUTE_WORK_GROUP_SIZE`,
 `GL_DELETE_STATUS`,
 `GL_GEOMETRY_LINKED_INPUT_TYPE`,
 `GL_GEOMETRY_LINKED_OUTPUT_TYPE`,
 `GL_GEOMETRY_LINKED_VERTICES_OUT`,
 `GL_GEOMETRY_SHADER_INVOCATIONS`,
 `GL_INFO_LOG_LENGTH`,
 `GL_LINK_STATUS`,
 `GL_PROGRAM_BINARY_RETRIEVABLE_HINT`,
 `GL_PROGRAM_SEPARABLE`,
 `GL_TESS_CONTROL_OUTPUT_VERTICES`,
 `GL_TESS_GEN_MODE`,
 `GL_TESS_GEN_POINT_MODE`,
 `GL_TESS_GEN_SPACING`,
 `GL_TESS_GEN_VERTEX_ORDER`,
 `GL_TRANSFORM_FEEDBACK_BUFFER_MODE`,
 `GL_TRANSFORM_FEEDBACK_VARYINGS`, 
 `GL_TRANSFORM_FEEDBACK_VARYING_MAX_LENGTH` and
 `GL_VALIDATE_STATUS`.

**params**

Returns the requested object parameter.

## Description

`glGetProgramiv`
 returns in `params`
 the value of a parameter for a specific program object. The following parameters are defined:

**GL_ACTIVE_ATOMIC_COUNTER_BUFFERS**

`params` returns the
 number of active attribute atomic counter buffers used by
 `program`.

**GL_ACTIVE_ATTRIBUTES**

`params` returns the
 number of active attribute variables for
 `program`.

**GL_ACTIVE_ATTRIBUTE_MAX_LENGTH**

`params` returns the
 length of the longest active attribute name for
 `program`, including the null
 termination character (i.e., the size of the
 character buffer required to store the longest
 attribute name). If no active attributes exist, 0 is
 returned.

**GL_ACTIVE_UNIFORM_BLOCKS**

`params` returns the
 number of uniform blocks for `program` 
 containing active uniforms.

**GL_ACTIVE_UNIFORM_BLOCK_MAX_NAME_LENGTH**

`params` returns the
 length of the longest active uniform block name
 for `program`, including the
 null termination character (i.e., the size of the
 character buffer required to store the longest
 uniform block name). If no active uniform
 blocks exist, 0 is returned.

**GL_ACTIVE_UNIFORMS**

`params` returns the
 number of active uniform variables for
 `program`.

**GL_ACTIVE_UNIFORM_MAX_LENGTH**

`params` returns the
 length of the longest active uniform variable name
 for `program`, including the
 null termination character (i.e., the size of the
 character buffer required to store the longest
 uniform variable name). If no active uniform
 variables exist, 0 is returned.

**GL_ATTACHED_SHADERS**

`params` returns the
 number of shader objects attached to
 `program`.

**GL_COMPUTE_WORK_GROUP_SIZE**

`params` returns an
 array of three integers containing the local work group size of
 the compute program as specified by its input layout qualifier(s).
 `program` must be the name of a program object
 that has been previously linked successfully and contains a binary
 for the compute shader stage.

**GL_DELETE_STATUS**

`params` returns
 `GL_TRUE` if
 `program` is currently flagged
 for deletion, and `GL_FALSE`
 otherwise.

**GL_GEOMETRY_LINKED_INPUT_TYPE**

`params` returns a symbolic constant indicating
 the primitive type accepted as input to the geometry shader contained in
 `program`.

**GL_GEOMETRY_LINKED_OUTPUT_TYPE**

`params` returns a symbolic constant indicating
 the primitive type that will be output by the geometry shader contained
 in `program`.

**GL_GEOMETRY_LINKED_VERTICES_OUT**

`params` returns the maximum number of vertices
 that the geometry shader in `program` will output.

**GL_GEOMETRY_SHADER_INVOCATIONS**

`params` returns the number of invocations per primitive 
 that the geometry shader in `program` will execute.

**GL_INFO_LOG_LENGTH**

`params` returns the
 number of characters in the information log for
 `program` including the null
 termination character (i.e., the size of the
 character buffer required to store the information
 log). If `program` has no
 information log, a value of 0 is
 returned.

**GL_LINK_STATUS**

`params` returns
 `GL_TRUE` if the last link
 operation on `program` was
 successful, and `GL_FALSE`
 otherwise.

**GL_PROGRAM_BINARY_RETRIEVABLE_HINT**

`params` returns the
 current value of whether the binary retrieval
 hint is enabled for `program`.

**GL_PROGRAM_SEPARABLE**

`params` returns 
 `GL_TRUE` if the program has been flagged
 for use as a separable program object that can be bound to 
 individual shader stages with 
 glUseProgramStages.

**GL_TESS_CONTROL_OUTPUT_VERTICES**

`params` returns the number of vertices
 in the tesselation control shader output patch.

**GL_TESS_GEN_MODE**

`params` returns the primitive mode declared by the 
 tesselation evaluation shader for tesselation primitive generation. 
 This is one of `GL_QUADS`, 
 `GL_TRIANGLES`, or `GL_ISOLINES`.

**GL_TESS_GEN_POINT_MODE**

`params` returns a single boolean, the point mode declared by the 
 tesselation evaluation shader to determine if the tesselation primitive generator emits points.

**GL_TESS_GEN_SPACING**

`params` returns the spacing declared by the 
 tesselation evaluation shader for tesselation primitive generation edge subdivision. 
 This is one of `GL_EQUAL`, 
 `GL_FRACTIONAL_EVEN`, or `GL_FRACTIONAL_ODD`.

**GL_TESS_GEN_VERTEX_ORDER**

`params` returns the vertex order declared by the 
 tesselation evaluation shader for tesselation primitive generation. 
 This is one of `GL_CW`, or `GL_CCW`.

**GL_TRANSFORM_FEEDBACK_BUFFER_MODE**

`params` returns a symbolic constant
 indicating the buffer mode used when transform feedback is active.
 This may be `GL_SEPARATE_ATTRIBS` or
 `GL_INTERLEAVED_ATTRIBS`.

**GL_TRANSFORM_FEEDBACK_VARYINGS**

`params` returns the number of varying
 variables to capture in transform feedback mode for the program.

**GL_TRANSFORM_FEEDBACK_VARYING_MAX_LENGTH**

`params` returns the length of the longest
 variable name to be used for transform feedback, including the null-terminator.

**GL_VALIDATE_STATUS**

`params` returns
 `GL_TRUE` or if the last
 validation operation on
 `program` was successful, and
 `GL_FALSE`
 otherwise.

## Notes

If an error is generated, no change is made to the
 contents of `params`.

## Errors

`GL_INVALID_VALUE`
 is generated if `program`
 is not a value generated by OpenGL.

`GL_INVALID_OPERATION`
 is generated if `program`
 does not refer to a program object.

`GL_INVALID_ENUM`
 is generated if `pname`
 is not an accepted value.

## Associated Gets

glGetActiveAttrib
 with argument `program`

glGetActiveUniform
 with argument `program`

glGetAttachedShaders
 with argument `program`

glGetProgramInfoLog
 with argument `program`

glIsProgram
 ``

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glGetProgramiv | ✔ | ✔ | ✔ | ✔
```

## See Also

glAttachShader,
 glCreateProgram,
 glDeleteProgram,
 glGetShaderiv,
 glLinkProgram,
 glValidateProgram

## Copyright

Copyright 2003-2005 3Dlabs Inc. Ltd. 
 Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in 
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glAttachShader](glAttachShader.md), [glCreateProgram](glCreateProgram.md), [glDeleteProgram](glDeleteProgram.md), [glGetActiveAttrib](glGetActiveAttrib.md), [glGetActiveUniform](glGetActiveUniform.md), [glGetAttachedShaders](glGetAttachedShaders.md), [glGetProgramInfoLog](glGetProgramInfoLog.md), [glGetShaderiv](glGetShaderiv.md), [glLinkProgram](glLinkProgram.md), [glUseProgramStages](glUseProgramStages.md), [glValidateProgram](glValidateProgram.md).
